"""Eevee preview rendering for test characters (Blender 3.6.22)."""

from __future__ import annotations

import math
from pathlib import Path

import bpy
from mathutils import Vector

from .materials import create_material
from .scene import ensure_collection, look_at, object_world_bounds, position_camera

STUDIO_COLLECTION = "PREVIEW_Studio"


def _ensure_studio_collection(scene):
    return ensure_collection(STUDIO_COLLECTION, scene)


def _studio_objects(scene) -> list:
    collection = bpy.data.collections.get(STUDIO_COLLECTION)
    return list(collection.objects) if collection else []


def remove_studio(scene) -> None:
    collection = bpy.data.collections.get(STUDIO_COLLECTION)
    if collection is None:
        return
    for obj in list(collection.objects):
        data = obj.data
        bpy.data.objects.remove(obj, do_unlink=True)
        if data is not None and getattr(data, "users", 0) == 0:
            try:
                if isinstance(data, bpy.types.Camera):
                    bpy.data.cameras.remove(data)
                elif isinstance(data, bpy.types.Light):
                    bpy.data.lights.remove(data)
                elif isinstance(data, bpy.types.Mesh):
                    bpy.data.meshes.remove(data)
            except Exception:
                pass
    bpy.data.collections.remove(collection)


def setup_studio(
    scene,
    bounds: tuple[Vector, Vector],
    ground: bool = True,
    transparent: bool = True,
    background_hex: str = "#F2E4C8",
):
    """Add camera, lights, optional ground and render settings in PREVIEW_Studio."""
    remove_studio(scene)
    collection = _ensure_studio_collection(scene)
    minimum, maximum = bounds
    center = (minimum + maximum) * 0.5
    size = maximum - minimum
    max_dim = max(size.x, size.y, size.z, 0.5)

    world = scene.world
    if world is None:
        world = bpy.data.worlds.new("PREVIEW_World")
        scene.world = world
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background is not None:
        from .materials import hex_to_linear_rgba

        background.inputs["Color"].default_value = hex_to_linear_rgba(background_hex)
        background.inputs["Strength"].default_value = 0.7

    sun_data = bpy.data.lights.new("PREVIEW_Key", type="SUN")
    sun_data.energy = 4.0
    sun_data.angle = math.radians(6.0)
    sun = bpy.data.objects.new("PREVIEW_Key", sun_data)
    collection.objects.link(sun)
    sun.location = (max_dim * 2.0, -max_dim * 2.5, max_dim * 3.2)
    look_at(sun, center)

    fill_data = bpy.data.lights.new("PREVIEW_Fill", type="AREA")
    fill_data.energy = 90.0 * max(1.0, max_dim)
    fill_data.size = max_dim * 2.0
    fill = bpy.data.objects.new("PREVIEW_Fill", fill_data)
    collection.objects.link(fill)
    fill.location = (-max_dim * 2.0, -max_dim * 1.5, max_dim * 1.6)
    look_at(fill, center)

    ground_obj = None
    if ground:
        bpy.ops.mesh.primitive_plane_add(size=max_dim * 8.0, location=(center.x, center.y, -0.005))
        ground_obj = bpy.context.object
        ground_obj.name = "PREVIEW_Ground"
        for owner in list(ground_obj.users_collection):
            owner.objects.unlink(ground_obj)
        collection.objects.link(ground_obj)
        ground_material = create_material("PREVIEW_GroundMat", "#D8C9A8", roughness=0.85)
        ground_obj.data.materials.append(ground_material)

    camera_data = bpy.data.cameras.new("PREVIEW_Camera")
    camera_data.type = "ORTHO"
    camera = bpy.data.objects.new("PREVIEW_Camera", camera_data)
    collection.objects.link(camera)
    scene.camera = camera

    scene.render.engine = "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = 24
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA" if transparent else "RGB"
    scene.render.film_transparent = transparent
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.render.resolution_percentage = 100

    return {
        "camera": camera,
        "center": center,
        "max_dim": max_dim,
        "ground": ground_obj,
        "lights": [sun, fill],
        "collection": collection,
        "bounds": bounds,
    }


def _configure_camera_view(camera, bounds, azimuth, elevation, zoom=1.25):
    minimum, maximum = bounds
    center = (minimum + maximum) * 0.5
    size = maximum - minimum
    max_dim = max(size.x, size.y, size.z, 0.5)
    camera.data.ortho_scale = max_dim * zoom
    distance = max_dim * 4.0
    position_camera(camera, azimuth, elevation, center, distance)


def render_turnaround(
    scene,
    studio: dict,
    out_dir: Path,
    prefix: str,
    version: str,
    size: int = 512,
) -> list[Path]:
    """Front/right/back/left/iso45 transparent orthographic renders."""
    out_dir.mkdir(parents=True, exist_ok=True)
    camera = studio["camera"]
    bounds = studio["bounds"]
    ground = studio["ground"]
    if ground is not None:
        ground.hide_render = True
    scene.render.film_transparent = True
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.resolution_x = size
    scene.render.resolution_y = size
    views = [
        ("Front", 0.0, 0.0),
        ("Right", 90.0, 0.0),
        ("Back", 180.0, 0.0),
        ("Left", 270.0, 0.0),
        ("Iso45", 45.0, 25.0),
    ]
    outputs = []
    for label, azimuth, elevation in views:
        _configure_camera_view(camera, bounds, azimuth, elevation, zoom=1.3)
        path = out_dir / f"{prefix}_{label}_{version}.png"
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        outputs.append(path)
    return outputs


def render_game_view(
    scene,
    studio: dict,
    out_dir: Path,
    prefix: str,
    version: str,
    size: int = 640,
) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    camera = studio["camera"]
    ground = studio["ground"]
    if ground is not None:
        ground.hide_render = False
    scene.render.film_transparent = False
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = size
    scene.render.resolution_y = size
    _configure_camera_view(camera, studio["bounds"], 45.0, 35.0, zoom=1.6)
    path = out_dir / f"{prefix}_GameView_{version}.png"
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    return path


def render_animation_frames(
    scene,
    arm_obj,
    action,
    frames: list[int],
    out_dir: Path,
    prefix: str,
    version: str,
    size: int = 512,
) -> list[Path]:
    """Render selected action frames in the 45-degree game view."""
    from .animation import set_action

    out_dir.mkdir(parents=True, exist_ok=True)
    studio = setup_studio(scene, object_world_bounds(_character_meshes(scene)), ground=True, transparent=False)
    previous = arm_obj.animation_data.action if arm_obj.animation_data else None
    set_action(arm_obj, action)
    camera = studio["camera"]
    scene.render.film_transparent = False
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = size
    scene.render.resolution_y = size
    outputs = []
    for frame in frames:
        scene.frame_set(frame)
        bpy.context.view_layer.update()
        bounds = object_world_bounds(_character_meshes(scene))
        _configure_camera_view(camera, bounds, 45.0, 35.0, zoom=1.25)
        path = out_dir / f"{prefix}_{action.name}_f{frame:03d}_{version}.png"
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        outputs.append(path)
    set_action(arm_obj, previous)
    remove_studio(scene)
    return outputs


def _character_meshes(scene) -> list:
    """All meshes outside the preview studio collection."""
    studio_names = {obj.name for obj in _studio_objects(scene)}
    return [
        obj
        for obj in scene.objects
        if obj.type == "MESH" and obj.name not in studio_names
    ]
