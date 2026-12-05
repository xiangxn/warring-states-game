#!/usr/bin/env python3
"""Smoke tests for the Blender automation core modules (Blender 3.6.22)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parents[1]
if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))

import bpy  # noqa: E402

from core.animation import create_action, key_rotation, loop_delta, set_action  # noqa: E402
from core.gltf_export import export_glb  # noqa: E402
from core.gltf_inspect import summarize_glb  # noqa: E402
from core.materials import create_material  # noqa: E402
from core.mesh_builder import (  # noqa: E402
    add_rounded_box,
    add_uv_sphere,
    ensure_uv,
    join_objects,
)
from core.preview import remove_studio, render_turnaround, setup_studio  # noqa: E402
from core.result import BuildResult  # noqa: E402
from core.rigging import bind_auto, create_armature, weight_stats  # noqa: E402
from core.scene import ensure_collection, object_world_bounds, reset_scene  # noqa: E402


def main() -> int:
    out_dir = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else TOOL_DIR / "tests" / "output" / "smoke"
    out_dir.mkdir(parents=True, exist_ok=True)
    result = BuildResult("smoke-tests", {"out_dir": str(out_dir)})

    scene = reset_scene()
    collection = ensure_collection("SMOKE")
    skin = create_material("SMOKE_Skin", "#E0B080", roughness=0.6)
    cloth = create_material("SMOKE_Cloth", "#4F9A79", roughness=0.8)
    box = add_rounded_box("SmokeBody", [0.5, 0.3, 0.8], [0.0, 0.0, 0.6], bevel=0.05, material=cloth, collection=collection)
    head = add_uv_sphere("SmokeHead", 0.25, [0.0, 0.0, 1.2], material=skin, collection=collection)
    merged = join_objects([box, head], "SmokeMerged")
    ensure_uv(merged)
    result.check("mesh.primitives", "PASS" if len(merged.data.vertices) > 0 else "FAIL",
                 f"{len(merged.data.vertices)} vertices, UVs {[uv.name for uv in merged.data.uv_layers]}")

    arm = create_armature(
        "SmokeRig",
        [
            {"name": "Root", "head": [0, 0, 0], "tail": [0, 0, 0.3], "parent": None, "deform": False},
            {"name": "Hips", "head": [0, 0, 0.3], "tail": [0, 0, 0.9], "parent": "Root", "deform": True},
            {"name": "Head", "head": [0, 0, 0.9], "tail": [0, 0, 1.4], "parent": "Hips", "deform": True},
        ],
        collection,
    )
    bind_auto(merged, arm, exclude_bones=("Root",))
    weights = weight_stats(merged)
    result.check("rig.auto_weights", "PASS" if weights["unweighted_vertices"] == 0 else "FAIL",
                 json.dumps(weights))

    action = create_action(arm, "Idle", 1, 20, True)
    pb = arm.pose.bones["Hips"]
    for frame, angle in ((1, 0.0), (10, 8.0), (20, 0.0)):
        key_rotation(pb, frame, x=angle)
    delta, worst = loop_delta(arm, action, 1, 20)
    result.check("anim.loop", "PASS" if delta < 1e-4 else "FAIL",
                 f"delta={delta:.8f} worst={worst}")
    set_action(arm, action)

    glb_path = out_dir / "smoke.glb"
    export_glb(glb_path, objects=[arm, merged])
    summary = summarize_glb(glb_path)
    result.check("gltf.roundtrip", "PASS" if summary["skins"] and summary["animations"] and not summary["issues"] else "FAIL",
                 json.dumps(summary, ensure_ascii=False))

    bounds = object_world_bounds([merged])
    studio = setup_studio(scene, bounds, ground=False, transparent=True)
    try:
        previews = render_turnaround(scene, studio, out_dir, "Smoke", "v01", size=128)
    finally:
        remove_studio(scene)
    result.check("preview.eevee", "PASS" if all(path.stat().st_size > 500 for path in previews) else "FAIL",
                 f"{len(previews)} views")

    result.write(out_dir / "SMOKE_RESULT.json")
    print(f"SMOKE: {result.status}")
    return 0 if result.status != "FAIL" else 1


if __name__ == "__main__":
    sys.exit(main())
