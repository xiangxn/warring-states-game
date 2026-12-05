"""Action / keyframe helpers with loop and motion checks (Blender 3.6.22)."""

from __future__ import annotations

import math

import bpy


def ensure_animation_data(arm_obj):
    if arm_obj.animation_data is None:
        arm_obj.animation_data_create()
    return arm_obj.animation_data


def reset_pose(arm_obj) -> None:
    for pose_bone in arm_obj.pose.bones:
        pose_bone.rotation_mode = "XYZ"
        pose_bone.rotation_euler = (0.0, 0.0, 0.0)
        pose_bone.location = (0.0, 0.0, 0.0)
        pose_bone.scale = (1.0, 1.0, 1.0)


def create_action(arm_obj, name: str, frame_start: int, frame_end: int, loop: bool):
    ensure_animation_data(arm_obj)
    old = bpy.data.actions.get(name)
    if old is not None:
        bpy.data.actions.remove(old)
    action = bpy.data.actions.new(name)
    action.use_fake_user = True
    action.use_frame_range = True
    action.frame_start = frame_start
    action.frame_end = frame_end
    arm_obj.animation_data.action = action
    scene = bpy.context.scene
    scene.frame_start = frame_start
    scene.frame_end = frame_end
    reset_pose(arm_obj)
    action["loop"] = bool(loop)
    return action


def set_action(arm_obj, action) -> None:
    """Assign an action and clear channels it does not key.

    Blender does not reset unkeyed pose channels when switching actions. Without
    this reset, a Death-only Root rotation would leak into Idle/Run previews.
    """
    ensure_animation_data(arm_obj)
    reset_pose(arm_obj)
    arm_obj.animation_data.action = action
    if action is not None:
        bpy.context.scene.frame_start = int(action.frame_start)
        bpy.context.scene.frame_end = int(action.frame_end)
    bpy.context.view_layer.update()


def key_rotation(pose_bone, frame: int, x=0.0, y=0.0, z=0.0) -> None:
    pose_bone.rotation_mode = "XYZ"
    pose_bone.rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
    pose_bone.keyframe_insert(data_path="rotation_euler", frame=frame)


def key_location(pose_bone, frame: int, x=0.0, y=0.0, z=0.0) -> None:
    pose_bone.location = (x, y, z)
    pose_bone.keyframe_insert(data_path="location", frame=frame)


def set_interpolation(action, mode: str = "BEZIER", handle: str = "AUTO_CLAMPED") -> None:
    for fcurve in action.fcurves:
        for point in fcurve.keyframe_points:
            point.interpolation = mode
            if mode == "BEZIER":
                point.handle_left_type = handle
                point.handle_right_type = handle
        fcurve.update()


def action_curve_paths(action) -> list[str]:
    return sorted({fcurve.data_path for fcurve in action.fcurves})


def action_has_scale_curves(action) -> bool:
    return any(path.endswith("scale") or path == "scale" for path in action_curve_paths(action))


def _pose_snapshot(arm_obj, frame: int) -> dict:
    bpy.context.scene.frame_set(frame)
    bpy.context.view_layer.update()
    return {
        pose_bone.name: pose_bone.matrix.copy()
        for pose_bone in arm_obj.pose.bones
    }


def loop_delta(arm_obj, action, frame_start: int, frame_end: int):
    """Return max absolute matrix-element difference between first/last frame."""
    previous = arm_obj.animation_data.action if arm_obj.animation_data else None
    set_action(arm_obj, action)
    first = _pose_snapshot(arm_obj, frame_start)
    last = _pose_snapshot(arm_obj, frame_end)
    max_delta = 0.0
    worst_bone = None
    for name, start_matrix in first.items():
        end_matrix = last.get(name)
        if end_matrix is None:
            continue
        delta = max(
            abs(start_matrix[row][col] - end_matrix[row][col])
            for row in range(4)
            for col in range(4)
        )
        if delta > max_delta:
            max_delta = delta
            worst_bone = name
    set_action(arm_obj, previous)
    return max_delta, worst_bone


def root_motion_delta(arm_obj, action, frame_start: int, frame_end: int):
    """Return max location delta of Root/Hips between first/last frame (meters)."""
    previous = arm_obj.animation_data.action if arm_obj.animation_data else None
    set_action(arm_obj, action)
    bpy.context.scene.frame_set(frame_start)
    bpy.context.view_layer.update()
    start = {
        name: arm_obj.pose.bones[name].location.copy()
        for name in ("Root", "Hips")
        if name in arm_obj.pose.bones
    }
    bpy.context.scene.frame_set(frame_end)
    bpy.context.view_layer.update()
    end = {
        name: arm_obj.pose.bones[name].location.copy()
        for name in ("Root", "Hips")
        if name in arm_obj.pose.bones
    }
    max_delta = 0.0
    for name, start_loc in start.items():
        end_loc = end[name]
        max_delta = max(
            max_delta,
            (end_loc - start_loc).length,
        )
    set_action(arm_obj, previous)
    return max_delta


def check_action_nan(action) -> bool:
    for fcurve in action.fcurves:
        for point in fcurve.keyframe_points:
            values = (point.co.x, point.co.y)
            if any(math.isnan(value) or math.isinf(value) for value in values):
                return True
    return False


def action_summary(action) -> dict:
    return {
        "name": action.name,
        "frame_range": [float(v) for v in action.frame_range],
        "fcurves": len(action.fcurves),
        "loop": bool(action.get("loop", False)),
        "scale_curves": action_has_scale_curves(action),
        "nan": check_action_nan(action),
    }
