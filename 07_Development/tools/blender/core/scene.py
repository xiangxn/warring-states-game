"""Scene, collection and object helpers for Blender 3.6.22."""

from __future__ import annotations

import math

import bpy
from mathutils import Vector


def reset_scene():
    """Start from an empty factory scene (deterministic rebuild)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene


def ensure_collection(name: str, scene=None):
    scene = scene or bpy.context.scene
    collection = bpy.data.collections.get(name)
    if collection is None:
        collection = bpy.data.collections.new(name)
        scene.collection.children.link(collection)
    return collection


def clear_collection(name: str) -> None:
    """Remove only the named collection and its objects (idempotent rebuild)."""
    collection = bpy.data.collections.get(name)
    if collection is None:
        return
    for obj in list(collection.objects):
        data = obj.data
        bpy.data.objects.remove(obj, do_unlink=True)
        if data is not None and getattr(data, "users", 0) == 0:
            try:
                if isinstance(data, bpy.types.Mesh):
                    bpy.data.meshes.remove(data)
                elif isinstance(data, bpy.types.Armature):
                    bpy.data.armatures.remove(data)
            except Exception:
                pass
    bpy.data.collections.remove(collection)


def move_to_collection(obj, collection) -> None:
    for owner in list(obj.users_collection):
        owner.objects.unlink(obj)
    collection.objects.link(obj)


def set_active(obj) -> None:
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def select_only(obj) -> None:
    set_active(obj)


def apply_transform(obj, location: bool = True) -> None:
    set_active(obj)
    bpy.ops.object.transform_apply(
        location=location,
        rotation=True,
        scale=True,
    )


def look_at(obj, target: Vector) -> None:
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def position_camera(
    cam,
    azimuth_deg: float,
    elevation_deg: float,
    target: Vector,
    distance: float,
) -> None:
    """Place an orthographic camera on a spherical orbit and aim at target."""
    azimuth = math.radians(azimuth_deg)
    elevation = math.radians(elevation_deg)
    horizontal = distance * math.cos(elevation)
    cam.location = (
        target.x + horizontal * math.sin(azimuth),
        target.y - horizontal * math.cos(azimuth),
        target.z + distance * math.sin(elevation),
    )
    look_at(cam, target)


def object_world_bounds(objects) -> tuple[Vector, Vector]:
    """Axis-aligned bounds from evaluated meshes (armature deformation applied)."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    minimum = Vector((math.inf, math.inf, math.inf))
    maximum = Vector((-math.inf, -math.inf, -math.inf))
    found = False
    for obj in objects:
        if obj is None or obj.type != "MESH":
            continue
        eval_obj = obj.evaluated_get(depsgraph)
        mesh = eval_obj.to_mesh()
        matrix = eval_obj.matrix_world
        try:
            for vertex in mesh.vertices:
                point = matrix @ vertex.co
                minimum.x = min(minimum.x, point.x)
                minimum.y = min(minimum.y, point.y)
                minimum.z = min(minimum.z, point.z)
                maximum.x = max(maximum.x, point.x)
                maximum.y = max(maximum.y, point.y)
                maximum.z = max(maximum.z, point.z)
                found = True
        finally:
            eval_obj.to_mesh_clear()
    if not found:
        return Vector((0, 0, 0)), Vector((0, 0, 0))
    return minimum, maximum


def frame_set(scene, frame: int) -> None:
    scene.frame_set(frame)
    bpy.context.view_layer.update()


def add_sun(scene, name="KeyLight", energy=4.0, rotation=(0.8, 0.1, 0.6)):
    light_data = bpy.data.lights.new(name, type="SUN")
    light_data.energy = energy
    light_data.angle = math.radians(8)
    light = bpy.data.objects.new(name, light_data)
    scene.collection.objects.link(light)
    light.rotation_euler = rotation
    return light


def add_area_fill(scene, name="FillLight", energy=120.0, location=(3.0, -4.0, 3.0), size=4.0):
    light_data = bpy.data.lights.new(name, type="AREA")
    light_data.energy = energy
    light_data.size = size
    light = bpy.data.objects.new(name, light_data)
    scene.collection.objects.link(light)
    light.location = location
    look_at(light, Vector((0.0, 0.0, 1.0)))
    return light
