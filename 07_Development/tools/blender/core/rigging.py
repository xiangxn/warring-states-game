"""Armature creation and skinning for Blender 3.6.22.

3.6 uses Bone Layers; Blender 4.x Bone Collections do not exist here. Hard
surface parts use rigid 100% weights, while the body mesh uses automatic
weights with a 4-influence limit.
"""

from __future__ import annotations

import bpy
from mathutils import Vector

from .scene import set_active


def create_armature(name: str, bones_spec: list[dict], collection=None):
    arm_data = bpy.data.armatures.new(name)
    arm = bpy.data.objects.new(name, arm_data)
    if collection is not None:
        collection.objects.link(arm)
    else:
        bpy.context.scene.collection.objects.link(arm)
    set_active(arm)
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        edit_bones = arm_data.edit_bones
        for entry in bones_spec:
            bone = edit_bones.new(entry["name"])
            bone.head = tuple(entry["head"])
            bone.tail = tuple(entry["tail"])
            bone.roll = float(entry.get("roll", 0.0))
            bone.use_deform = bool(entry.get("deform", True))
            parent_name = entry.get("parent")
            if parent_name:
                parent = edit_bones.get(parent_name)
                if parent is None:
                    raise ValueError(
                        f"Bone {entry['name']} references missing parent {parent_name}"
                    )
                bone.parent = parent
                bone.use_connect = bool(entry.get("connected", False))
    finally:
        bpy.ops.object.mode_set(mode="OBJECT")
    arm.show_in_front = True
    return arm


def _select_pair(mesh_obj, arm_obj, active):
    bpy.ops.object.select_all(action="DESELECT")
    mesh_obj.select_set(True)
    arm_obj.select_set(True)
    bpy.context.view_layer.objects.active = active


def bind_auto(mesh_obj, arm_obj, exclude_bones=()):
    """Bind a body mesh with automatic weights, excluding non-body bones."""
    excluded = set(exclude_bones)
    states = {}
    for name in excluded:
        bone = arm_obj.data.bones.get(name)
        if bone is not None:
            states[name] = bone.use_deform
            bone.use_deform = False
    try:
        _select_pair(mesh_obj, arm_obj, arm_obj)
        bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    finally:
        for name, state in states.items():
            bone = arm_obj.data.bones.get(name)
            if bone is not None:
                bone.use_deform = state

    for name in excluded:
        group = mesh_obj.vertex_groups.get(name)
        if group is not None:
            mesh_obj.vertex_groups.remove(group)

    fill_unweighted_vertices(
        mesh_obj,
        arm_obj,
        candidate_bones=[
            bone.name
            for bone in arm_obj.data.bones
            if bone.use_deform and bone.name not in excluded
        ],
    )
    set_active(mesh_obj)
    bpy.ops.object.vertex_group_limit_total(limit=4)
    bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    return mesh_obj


def _point_segment_distance(point: Vector, start: Vector, end: Vector) -> float:
    segment = end - start
    length_squared = segment.length_squared
    if length_squared <= 1e-12:
        return (point - start).length
    t = max(0.0, min(1.0, (point - start).dot(segment) / length_squared))
    closest = start + segment * t
    return (point - closest).length


def fill_unweighted_vertices(mesh_obj, arm_obj, candidate_bones=None) -> int:
    """Assign unweighted vertices to the nearest deform bone (rigid fallback)."""
    if mesh_obj.type != "MESH":
        return 0
    if candidate_bones is None:
        candidate_bones = [
            bone.name for bone in arm_obj.data.bones if bone.use_deform
        ]
    candidate_bones = [name for name in candidate_bones if arm_obj.data.bones.get(name)]
    if not candidate_bones:
        return 0
    segments = []
    for name in candidate_bones:
        bone = arm_obj.data.bones[name]
        segments.append((name, bone.head_local.copy(), bone.tail_local.copy()))
    arm_inverse = arm_obj.matrix_world.inverted()
    filled = 0
    for vertex in mesh_obj.data.vertices:
        if sum(entry.weight for entry in vertex.groups) > 1e-6:
            continue
        point = arm_inverse @ (mesh_obj.matrix_world @ vertex.co)
        nearest_name = min(
            segments,
            key=lambda entry: _point_segment_distance(point, entry[1], entry[2]),
        )[0]
        group = mesh_obj.vertex_groups.get(nearest_name)
        if group is None:
            group = mesh_obj.vertex_groups.new(name=nearest_name)
        group.add([vertex.index], 1.0, "REPLACE")
        filled += 1
    return filled


def bind_rigid(obj, arm_obj, bone_name: str):
    """Bind a hard-surface object 100% to one deform bone."""
    if arm_obj.data.bones.get(bone_name) is None:
        raise ValueError(f"Missing bone for rigid bind: {bone_name}")
    for group in list(obj.vertex_groups):
        obj.vertex_groups.remove(group)
    group = obj.vertex_groups.new(name=bone_name)
    group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")

    modifier = obj.modifiers.get("Armature")
    if modifier is None:
        modifier = obj.modifiers.new("Armature", "ARMATURE")
    modifier.object = arm_obj
    modifier.use_vertex_groups = True

    obj.parent = arm_obj
    obj.matrix_parent_inverse = arm_obj.matrix_world.inverted()
    return obj


def weight_stats(mesh_obj) -> dict:
    unweighted = 0
    max_influences = 0
    group_names = {group.index: group.name for group in mesh_obj.vertex_groups}
    for vertex in mesh_obj.data.vertices:
        influences = [entry for entry in vertex.groups if entry.weight > 1e-6]
        max_influences = max(max_influences, len(influences))
        if sum(entry.weight for entry in influences) <= 1e-6:
            unweighted += 1
    used_groups = sorted(
        {
            group_names[entry.group]
            for vertex in mesh_obj.data.vertices
            for entry in vertex.groups
            if entry.group in group_names
        }
    )
    return {
        "vertices": len(mesh_obj.data.vertices),
        "unweighted_vertices": unweighted,
        "max_influences": max_influences,
        "groups": used_groups,
    }


def bone_names(arm_obj) -> list[str]:
    return [bone.name for bone in arm_obj.data.bones]


def bone_parent_map(arm_obj) -> dict:
    return {bone.name: (bone.parent.name if bone.parent else None) for bone in arm_obj.data.bones}
