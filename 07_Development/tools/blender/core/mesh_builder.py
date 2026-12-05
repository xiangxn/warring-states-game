"""Procedural mesh primitives for the test-character pipeline (Blender 3.6.22).

All primitives are created with bpy.ops, transforms are applied, and the
resulting objects live in world/armature space with a clean origin. This keeps
skinning and rigid binding deterministic and avoids object-scale drift.
"""

from __future__ import annotations

import math

import bpy

from .scene import apply_transform, move_to_collection, set_active


def _finish(obj, name: str, material, collection, smooth: bool, location: bool = True):
    obj.name = name
    if obj.data is not None:
        obj.data.name = name + "_Mesh"
    if material is not None:
        obj.data.materials.clear()
        obj.data.materials.append(material)
    if collection is not None:
        move_to_collection(obj, collection)
    apply_transform(obj, location=location)
    if smooth and obj.type == "MESH":
        set_active(obj)
        bpy.ops.object.shade_smooth()
        if hasattr(obj.data, "use_auto_smooth"):
            obj.data.use_auto_smooth = True
            obj.data.auto_smooth_angle = math.radians(60.0)
    return obj


def add_uv_sphere(
    name: str,
    radius: float,
    location,
    scale=(1.0, 1.0, 1.0),
    segments: int = 16,
    rings: int = 10,
    material=None,
    collection=None,
    smooth: bool = True,
):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=segments,
        ring_count=rings,
        radius=radius,
        location=location,
    )
    obj = bpy.context.object
    obj.scale = scale
    return _finish(obj, name, material, collection, smooth)


def add_rounded_box(
    name: str,
    size,
    location,
    bevel: float = 0.03,
    bevel_segments: int = 3,
    rotation=(0.0, 0.0, 0.0),
    material=None,
    collection=None,
    smooth: bool = True,
):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location, rotation=rotation)
    obj = bpy.context.object
    obj.scale = size
    set_active(obj)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    if bevel > 0.0:
        modifier = obj.modifiers.new("Bevel", "BEVEL")
        modifier.width = bevel
        modifier.segments = bevel_segments
        modifier.limit_method = "NONE"
        bpy.ops.object.modifier_apply(modifier=modifier.name)
    return _finish(obj, name, material, collection, smooth)


def add_cylinder(
    name: str,
    radius: float,
    depth: float,
    location,
    rotation=(0.0, 0.0, 0.0),
    vertices: int = 16,
    material=None,
    collection=None,
    smooth: bool = True,
):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices,
        radius=radius,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.object
    return _finish(obj, name, material, collection, smooth)


def add_cone(
    name: str,
    radius1: float,
    radius2: float,
    depth: float,
    location,
    rotation=(0.0, 0.0, 0.0),
    vertices: int = 16,
    material=None,
    collection=None,
    smooth: bool = True,
):
    bpy.ops.mesh.primitive_cone_add(
        vertices=vertices,
        radius1=radius1,
        radius2=radius2,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.object
    return _finish(obj, name, material, collection, smooth)


def add_plane(
    name: str,
    size: float,
    location=(0.0, 0.0, 0.0),
    material=None,
    collection=None,
):
    bpy.ops.mesh.primitive_plane_add(size=size, location=location)
    obj = bpy.context.object
    return _finish(obj, name, material, collection, smooth=False)


def join_objects(objects, name: str):
    """Join objects into one mesh; transforms are applied first."""
    objects = [obj for obj in objects if obj is not None]
    if not objects:
        raise ValueError("join_objects received no objects")
    for obj in objects:
        apply_transform(obj, location=True)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
    active = objects[0]
    bpy.context.view_layer.objects.active = active
    bpy.ops.object.join()
    active = bpy.context.object
    active.name = name
    active.data.name = name + "_Mesh"
    bpy.ops.object.select_all(action="DESELECT")
    active.select_set(True)
    bpy.context.view_layer.objects.active = active
    return active


def ensure_uv(obj, angle_limit_deg: float = 66.0, margin: float = 0.02) -> None:
    """Create a UV map via Smart UV Project (verified on 3.6.22 background)."""
    if obj.type != "MESH":
        return
    if obj.data.uv_layers:
        return
    set_active(obj)
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.smart_project(
            angle_limit=math.radians(angle_limit_deg),
            island_margin=margin,
        )
    finally:
        bpy.ops.object.mode_set(mode="OBJECT")


def recalculate_normals(obj) -> None:
    if obj.type != "MESH":
        return
    set_active(obj)
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.normals_make_consistent(inside=False)
    finally:
        bpy.ops.object.mode_set(mode="OBJECT")


def set_flat(obj) -> None:
    if obj.type != "MESH":
        return
    set_active(obj)
    bpy.ops.object.shade_flat()
    if hasattr(obj.data, "use_auto_smooth"):
        obj.data.use_auto_smooth = False
