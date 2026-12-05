"""Build the procedural TOOL_TEST_DUMMY through blockout, model, rig and anim."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import bpy

from commands.test_dummy import build_character, build_rig, create_animations
from core.gltf_export import GLTF_EXPORT_BASELINE, export_glb, write_manifest
from core.gltf_inspect import summarize_glb
from core.log import RunLogger
from core.paths import (
    ensure_dir,
    require_writable_path,
    tool_output_root,
    versioned,
)
from core.preview import (
    remove_studio,
    render_animation_frames,
    render_game_view,
    render_turnaround,
    setup_studio,
)
from core.result import BuildResult, sha256_file
from core.scene import object_world_bounds, reset_scene
from core.validate import validate_character


def load_spec(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _save_blend(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(path))


def _render_turnaround(scene, character, out_dir: Path, prefix: str, version: str, size=512):
    bounds = object_world_bounds(character["meshes"])
    studio = setup_studio(scene, bounds, ground=False, transparent=True)
    try:
        return render_turnaround(scene, studio, out_dir, prefix, version, size=size)
    finally:
        remove_studio(scene)


def _render_game(scene, character, out_dir: Path, prefix: str, version: str, size=640):
    bounds = object_world_bounds(character["meshes"])
    studio = setup_studio(scene, bounds, ground=True, transparent=False)
    try:
        return render_game_view(scene, studio, out_dir, prefix, version, size=size)
    finally:
        remove_studio(scene)


def _record_outputs(result: BuildResult, paths) -> None:
    for path in paths:
        if path is not None and Path(path).is_file():
            result.output(path)


def run(
    *,
    spec_path: str,
    stage: str,
    out_dir: str | None,
    version: str | None,
    force: bool,
    result_json: str | None,
    log_dir: str | None,
) -> int:
    spec = load_spec(spec_path)
    short_name = spec["asset"]["short_name"]
    version = version or spec["asset"]["version"]
    output_root = Path(out_dir).resolve() if out_dir else tool_output_root() / short_name / version
    ensure_dir(output_root)
    preview_dir = output_root / "previews"
    ensure_dir(preview_dir)

    blockout_blend = output_root / versioned(f"{short_name}_Blockout", version, "blend")
    model_blend = output_root / versioned(f"{short_name}_Model", version, "blend")
    rig_blend = output_root / versioned(f"{short_name}_Rig", version, "blend")
    character_blend = output_root / versioned(f"{short_name}_Character", version, "blend")
    glb_path = output_root / versioned(f"{short_name}_Game", version, "glb")
    manifest_path = output_root / versioned(f"{short_name}_Manifest", version, "json")
    result_path = Path(result_json).resolve() if result_json else output_root / versioned(
        f"{short_name}_BuildResult", version, "json"
    )

    planned = [result_path]
    if stage in ("blockout", "all"):
        planned.append(blockout_blend)
    if stage in ("model", "rig", "animations", "all"):
        planned.extend([model_blend, rig_blend] if stage in ("rig", "animations", "all") else [model_blend])
    if stage in ("animations", "all"):
        planned.extend([character_blend, glb_path, manifest_path])
    for path in planned:
        require_writable_path(path, force)

    logger = RunLogger("build-test-character", log_dir)
    result = BuildResult(
        "build-test-character",
        {
            "spec": str(Path(spec_path).resolve()),
            "stage": stage,
            "version": version,
            "output_root": str(output_root),
            "blender_version": bpy.app.version_string,
        },
    )
    result.check("runtime.blender_version", "PASS" if bpy.app.version_string == "3.6.22" else "FAIL",
                 f"Blender {bpy.app.version_string}")
    result.check("spec.load", "PASS", f"loaded {spec_path}")

    try:
        if stage in ("blockout", "all"):
            logger.info("Stage: blockout")
            scene = reset_scene()
            character = build_character(spec, detailed=False)
            _save_blend(blockout_blend)
            previews = _render_turnaround(
                scene, character, preview_dir, f"{short_name}_Blockout", version
            )
            _record_outputs(result, [blockout_blend, *previews])
            result.check("stage.blockout", "PASS", "blockout built and previewed")
            logger.info(f"blockout: {blockout_blend}")
            if stage == "blockout":
                result.write(result_path)
                logger.info(f"result: {result_path}")
                return 0

        logger.info("Stage: detailed model")
        scene = reset_scene()
        character = build_character(spec, detailed=True)
        _save_blend(model_blend)
        previews = _render_turnaround(scene, character, preview_dir, short_name, version)
        game_view = _render_game(scene, character, preview_dir, short_name, version)
        _record_outputs(result, [model_blend, *previews, game_view])
        result.check("stage.model", "PASS", "detailed model built and previewed")
        logger.info(f"model: {model_blend}")

        if stage == "model":
            result.write(result_path)
            logger.info(f"result: {result_path}")
            return 0

        logger.info("Stage: rig")
        arm = build_rig(spec, character)
        _save_blend(rig_blend)
        _record_outputs(result, [rig_blend])
        result.check("stage.rig", "PASS", f"armature {arm.name} built and bound")
        logger.info(f"rig: {rig_blend}")

        if stage == "rig":
            result.write(result_path)
            logger.info(f"result: {result_path}")
            return 0

        logger.info("Stage: animations")
        actions = create_animations(arm, spec)
        _save_blend(character_blend)
        _record_outputs(result, [character_blend])
        result.check("stage.animations", "PASS", f"actions: {sorted(actions)}")
        logger.info(f"character: {character_blend}")

        logger.info("Validate scene")
        stats = validate_character(result, character["meshes"], arm, actions, spec)
        result.metric("character_stats", stats)

        logger.info("Render animation frames")
        frame_plan = {
            "Idle": [1, 30],
            "Walk": [1, 15],
            "Run": [1, 13],
            "Attack": [1, 8, 15, 22],
            "Hit": [1, 5, 10],
            "Death": [1, 16, 28, 45],
        }
        for action_name, frames in frame_plan.items():
            action = actions.get(action_name)
            if action is None:
                continue
            rendered = render_animation_frames(
                scene, arm, action, frames, preview_dir, short_name, version, size=640
            )
            _record_outputs(result, rendered)

        logger.info("Export GLB")
        export_objects = [arm, *character["meshes"]]
        export_glb(glb_path, objects=export_objects)
        summary = summarize_glb(glb_path)
        result.output(glb_path)
        result.metric("glb", summary)
        expected_animations = set(spec["animations"]["actions"].keys())
        exported_animations = set(summary["animation_names"])
        missing = sorted(expected_animations - exported_animations)
        glb_ok = not summary["issues"] and not missing and summary["skins"] > 0
        result.check(
            "glb.structure",
            "PASS" if glb_ok else "FAIL",
            f"GLB {summary['bytes']} bytes; animations={summary['animation_names']}; "
            f"skins={summary['skins']}; materials={summary['materials']}; issues={summary['issues']}"
            + (f"; missing animations={missing}" if missing else ""),
            evidence=summary,
        )

        export_settings = dict(GLTF_EXPORT_BASELINE)
        export_settings["use_selection"] = True
        manifest = {
            "asset": spec["asset"],
            "blender_version": bpy.app.version_string,
            "source_blend": str(character_blend),
            "source_blend_sha256": sha256_file(character_blend),
            "glb": str(glb_path),
            "glb_sha256": sha256_file(glb_path),
            "export_settings": export_settings,
            "glb_summary": summary,
            "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        }
        write_manifest(manifest_path, manifest)
        _record_outputs(result, [manifest_path])

        result.write(result_path)
        _record_outputs(result, [result_path])
        logger.info(f"result: {result_path}")
        logger.info(f"GLB: {glb_path}")
        return 0 if result.status != "FAIL" else 1
    except Exception as exc:
        import traceback

        traceback.print_exc()
        result.check("command.exception", "FAIL", f"{type(exc).__name__}: {exc}")
        result.write(result_path)
        logger.error(f"FAILED: {type(exc).__name__}: {exc}")
        return 1
    finally:
        logger.close()
