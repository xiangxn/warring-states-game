"""GLB export wrapper using the Blender 3.6.22 glTF addon."""

from __future__ import annotations

import json
from pathlib import Path

import bpy

from .result import sha256_file

GLTF_EXPORT_BASELINE = dict(
    export_format="GLB",
    use_selection=False,
    export_apply=False,
    export_yup=True,
    export_animations=True,
    export_animation_mode="ACTIONS",
    export_nla_strips=False,
    export_anim_single_armature=True,
    export_force_sampling=True,
    export_optimize_animation_size=True,
    export_rest_position_armature=True,
    export_skins=True,
    export_all_influences=False,
    export_def_bones=False,
    export_materials="EXPORT",
    export_texcoords=True,
    export_normals=True,
    export_draco_mesh_compression_enable=False,
)


def select_objects(objects) -> None:
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
    if objects:
        bpy.context.view_layer.objects.active = objects[0]


def export_glb(path: str | Path, objects=None, **overrides) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    params = dict(GLTF_EXPORT_BASELINE)
    params.update(overrides)
    if objects is not None:
        select_objects(objects)
        params["use_selection"] = True
    bpy.ops.export_scene.gltf(filepath=str(target), **params)
    return target


def write_manifest(path: str | Path, payload: dict) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return target


def file_hashes(*paths: str | Path) -> dict:
    return {str(Path(path)): sha256_file(path) for path in paths if Path(path).is_file()}
