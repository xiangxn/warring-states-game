"""Structural validation for the procedural test character."""

from __future__ import annotations

import math

import bpy

from .animation import (
    action_has_scale_curves,
    action_summary,
    check_action_nan,
    loop_delta,
    reset_pose,
    root_motion_delta,
    set_action,
)
from .result import BuildResult
from .rigging import weight_stats
from .scene import object_world_bounds


def mesh_stats(obj) -> dict:
    mesh = obj.data
    mesh.calc_loop_triangles()
    minimum, maximum = object_world_bounds([obj])
    return {
        "name": obj.name,
        "vertices": len(mesh.vertices),
        "triangles": len(mesh.loop_triangles),
        "materials": [material.name if material else None for material in mesh.materials],
        "uv_layers": [layer.name for layer in mesh.uv_layers],
        "bounds_min": [round(v, 4) for v in minimum],
        "bounds_max": [round(v, 4) for v in maximum],
    }


def scene_character_stats(meshes, arm) -> dict:
    minimum, maximum = object_world_bounds(meshes)
    total_triangles = 0
    for obj in meshes:
        obj.data.calc_loop_triangles()
        total_triangles += len(obj.data.loop_triangles)
    materials = sorted(
        {
            material.name
            for obj in meshes
            for material in obj.data.materials
            if material is not None
        }
    )
    return {
        "mesh_count": len(meshes),
        "bones": len(arm.data.bones),
        "bone_names": [bone.name for bone in arm.data.bones],
        "triangles": total_triangles,
        "materials": materials,
        "bounds_min": [round(v, 4) for v in minimum],
        "bounds_max": [round(v, 4) for v in maximum],
        "height": round(maximum.z - minimum.z, 4),
        "width": round(maximum.x - minimum.x, 4),
        "depth": round(maximum.y - minimum.y, 4),
    }


def validate_character(
    result: BuildResult,
    meshes,
    arm,
    actions: dict,
    spec: dict,
) -> dict:
    if arm.animation_data is not None:
        arm.animation_data.action = None
    reset_pose(arm)
    bpy.context.scene.frame_set(1)
    bpy.context.view_layer.update()
    stats = scene_character_stats(meshes, arm)
    spear_name = spec.get("objects", {}).get("spear")
    body_meshes = [obj for obj in meshes if obj.name != spear_name]
    body_min, body_max = object_world_bounds(body_meshes)
    stats["body_height"] = round(body_max.z - body_min.z, 4)
    stats["body_bounds_min"] = [round(v, 4) for v in body_min]
    stats["body_bounds_max"] = [round(v, 4) for v in body_max]
    result.metric("character", stats)

    # Mesh names / materials / UVs
    expected_objects = spec.get("objects", {})
    object_map = {obj.name: obj for obj in meshes}
    expected_mesh_names = [
        name for key, name in expected_objects.items() if key != "armature"
    ]
    missing_objects = [name for name in expected_mesh_names if name not in object_map]
    result.check(
        "mesh.objects",
        "PASS" if not missing_objects else "FAIL",
        f"mesh objects: {sorted(object_map)}" + (f"; missing {missing_objects}" if missing_objects else ""),
        evidence={"mesh_stats": [mesh_stats(obj) for obj in meshes]},
    )
    uv_missing = [obj.name for obj in meshes if not obj.data.uv_layers]
    result.check(
        "mesh.uv",
        "PASS" if not uv_missing else "FAIL",
        "all meshes have UV layers" if not uv_missing else f"missing UVs: {uv_missing}",
    )
    triangle_limit = spec.get("qa", {}).get("max_triangles", 20000)
    result.check(
        "mesh.triangles",
        "PASS" if stats["triangles"] <= triangle_limit else "WARN",
        f"{stats['triangles']} triangles (soft limit {triangle_limit})",
    )

    # Bounds / ground / height
    height_target = float(spec["proportions"]["total_height"])
    tolerance = float(spec.get("qa", {}).get("height_tolerance", 0.15))
    height_ok = abs(stats["body_height"] - height_target) <= tolerance
    result.check(
        "mesh.height",
        "PASS" if height_ok else "WARN",
        f"body height {stats['body_height']} m vs target {height_target} ±{tolerance} m",
        required=False,
    )
    min_z = stats["bounds_min"][2]
    feet_ok = -0.03 <= min_z <= 0.03
    result.check(
        "mesh.ground_contact",
        "PASS" if feet_ok else "FAIL",
        f"lowest mesh point z={min_z} (expected near 0)",
    )

    # Bones
    required_bones = [entry["name"] for entry in spec["bones"] if entry.get("required", True)]
    missing_bones = [name for name in required_bones if arm.data.bones.get(name) is None]
    result.check(
        "rig.bones",
        "PASS" if not missing_bones else "FAIL",
        f"{len(arm.data.bones)} bones; missing {missing_bones}" if missing_bones else f"{len(arm.data.bones)} bones present",
        evidence={"bone_names": stats["bone_names"]},
    )
    socket = arm.data.bones.get(spec["weapon"]["socket_bone"])
    socket_ok = socket is not None and socket.parent is not None and socket.parent.name == "Hand.R"
    result.check(
        "rig.weapon_socket",
        "PASS" if socket_ok else "FAIL",
        f"weapon socket parent: {socket.parent.name if socket and socket.parent else None}",
    )

    # Weights
    weight_summaries = {}
    weight_ok = True
    for obj in meshes:
        summary = weight_stats(obj)
        weight_summaries[obj.name] = summary
        if summary["unweighted_vertices"] > 0 or summary["max_influences"] > 4:
            weight_ok = False
    result.check(
        "rig.weights",
        "PASS" if weight_ok else "FAIL",
        "all meshes weighted, max 4 influences"
        if weight_ok
        else "weight issues: "
        + str(
            {
                name: summary
                for name, summary in weight_summaries.items()
                if summary["unweighted_vertices"] or summary["max_influences"] > 4
            }
        ),
        evidence={"weights": weight_summaries},
    )
    if spear_name and spear_name in object_map:
        groups = [group.name for group in object_map[spear_name].vertex_groups]
        result.check(
            "rig.weapon_binding",
            "PASS" if spec["weapon"]["socket_bone"] in groups else "FAIL",
            f"spear vertex groups: {groups}",
        )

    # Actions
    expected_actions = spec["animations"]["actions"]
    missing_actions = [name for name in expected_actions if name not in actions]
    result.check(
        "anim.actions",
        "PASS" if not missing_actions else "FAIL",
        f"actions: {sorted(actions)}" if not missing_actions else f"missing actions: {missing_actions}",
        evidence={"actions": [action_summary(action) for action in actions.values()]},
    )

    loop_issues = []
    for name, entry in expected_actions.items():
        action = actions.get(name)
        if action is None:
            continue
        start, end = int(entry["start"]), int(entry["end"])
        action_range = [int(round(v)) for v in action.frame_range]
        if action_range != [start, end]:
            loop_issues.append(f"{name} frame range {action_range} != [{start},{end}]")
        if action_has_scale_curves(action):
            loop_issues.append(f"{name} has scale curves")
        if check_action_nan(action):
            loop_issues.append(f"{name} has NaN/Inf keyframes")
        if entry.get("loop"):
            delta, worst = loop_delta(arm, action, start, end)
            if delta > 1e-4:
                loop_issues.append(f"{name} loop delta {delta:.6f} on {worst}")
            motion = root_motion_delta(arm, action, start, end)
            if motion > 1e-4:
                loop_issues.append(f"{name} root motion {motion:.6f} m")
    result.check(
        "anim.quality",
        "PASS" if not loop_issues else "FAIL",
        "frame ranges, loop closure, root motion, scale and NaN checks passed"
        if not loop_issues
        else "; ".join(loop_issues),
    )

    # Death ground penetration
    death = actions.get("Death")
    if death is not None:
        entry = expected_actions.get("Death", {})
        start = int(entry.get("start", death.frame_start))
        end = int(entry.get("end", death.frame_end))
        set_action(arm, death)
        bpy.context.scene.frame_set(end)
        bpy.context.view_layer.update()
        minimum, maximum = object_world_bounds(meshes)
        result.check(
            "anim.death_ground",
            "PASS" if minimum.z >= -0.08 else "WARN",
            f"Death final frame lowest z={round(minimum.z, 4)} m (soft floor -0.08)",
            required=False,
        )
        lowest = float("inf")
        worst_frame = None
        for frame in range(start, end + 1, 3):
            bpy.context.scene.frame_set(frame)
            bpy.context.view_layer.update()
            frame_min, _ = object_world_bounds(meshes)
            if frame_min.z < lowest:
                lowest = frame_min.z
                worst_frame = frame
        result.check(
            "anim.death_ground_all_frames",
            "PASS" if lowest >= -0.08 else "WARN",
            f"Death lowest z across frames={round(lowest, 4)} at frame {worst_frame}",
            required=False,
        )
        set_action(arm, None)

    return stats
