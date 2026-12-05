"""Procedural TOOL_TEST_DUMMY character used to validate the pipeline.

This is deliberately a generic cartoon training soldier, not the Zhongshan
Spearman. All dimensions and colors come from TEST_DUMMY_SPEC.json and are
marked TOOL_TEST_ONLY / PROVISIONAL.
"""

from __future__ import annotations

import math

import bpy

from core.animation import (
    create_action,
    key_location,
    key_rotation,
    reset_pose,
    set_interpolation,
)
from core.materials import build_test_dummy_materials
from core.mesh_builder import (
    add_cone,
    add_cylinder,
    add_rounded_box,
    add_uv_sphere,
    ensure_uv,
    join_objects,
    recalculate_normals,
)
from core.rigging import bind_auto, bind_rigid, create_armature
from core.scene import ensure_collection


def _body(spec, mats, collection, detailed: bool):
    p = spec["proportions"]
    parts = [
        add_rounded_box(
            "Body_Torso",
            p["torso_size"],
            p["torso_center"],
            bevel=0.07,
            material=mats["cloth"],
            collection=collection,
        ),
        add_rounded_box(
            "Body_Hips",
            p["hips_size"],
            p["hips_center"],
            bevel=0.05,
            material=mats["cloth_dark"],
            collection=collection,
        ),
        add_rounded_box(
            "Body_Belt",
            [0.40, 0.30, 0.06],
            [0.0, 0.0, 0.64],
            bevel=0.02,
            material=mats["leather"],
            collection=collection,
        ),
    ]
    for side, sign in (("L", 1.0), ("R", -1.0)):
        x = sign * p["arm_x"]
        parts.extend(
            [
                add_uv_sphere(
                    f"Body_UpperArm_{side}",
                    0.09,
                    [x, 0.0, 0.83],
                    scale=(1.0, 1.0, 1.55),
                    material=mats["cloth"],
                    collection=collection,
                ),
                add_uv_sphere(
                    f"Body_LowerArm_{side}",
                    0.075,
                    [x, 0.0, 0.58],
                    scale=(1.0, 1.0, 1.6),
                    material=mats["skin"],
                    collection=collection,
                ),
                add_uv_sphere(
                    f"Body_UpperLeg_{side}",
                    0.105,
                    [sign * p["leg_x"], 0.0, 0.37],
                    scale=(1.0, 1.0, 1.45),
                    material=mats["cloth_dark"],
                    collection=collection,
                ),
                add_uv_sphere(
                    f"Body_LowerLeg_{side}",
                    0.085,
                    [sign * p["leg_x"], 0.0, 0.19],
                    scale=(1.0, 1.0, 1.55),
                    material=mats["cloth_dark"],
                    collection=collection,
                ),
            ]
        )
        if detailed:
            parts.extend(
                [
                    add_uv_sphere(
                        f"Body_ShoulderPad_{side}",
                        0.12,
                        [sign * 0.27, 0.0, p["shoulder_z"]],
                        scale=(1.15, 0.9, 0.7),
                        material=mats["metal"],
                        collection=collection,
                    ),
                    add_rounded_box(
                        f"Body_Bracer_{side}",
                        [0.12, 0.12, 0.075],
                        [x, 0.0, 0.65],
                        bevel=0.02,
                        material=mats["leather"],
                        collection=collection,
                    ),
                    add_rounded_box(
                        f"Body_ShinGuard_{side}",
                        [0.13, 0.10, 0.13],
                        [sign * p["leg_x"], -0.07, 0.21],
                        bevel=0.02,
                        material=mats["leather"],
                        collection=collection,
                    ),
                ]
            )

    if detailed:
        parts.extend(
            [
                add_rounded_box(
                    "Body_ChestPlateUpper",
                    [0.36, 0.07, 0.14],
                    [0.0, -0.17, 0.90],
                    bevel=0.025,
                    material=mats["metal"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Body_ChestPlateLower",
                    [0.34, 0.07, 0.12],
                    [0.0, -0.17, 0.75],
                    bevel=0.025,
                    material=mats["leather"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Body_BackPlate",
                    [0.36, 0.06, 0.28],
                    [0.0, 0.17, 0.84],
                    bevel=0.025,
                    material=mats["leather"],
                    collection=collection,
                ),
                add_cylinder(
                    "Body_Collar",
                    0.16,
                    0.045,
                    [0.0, 0.0, 1.035],
                    vertices=20,
                    material=mats["cloth"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Body_SkirtFront",
                    [0.26, 0.04, 0.14],
                    [0.0, -0.15, 0.50],
                    bevel=0.02,
                    material=mats["leather"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Body_SkirtBack",
                    [0.26, 0.04, 0.14],
                    [0.0, 0.15, 0.50],
                    bevel=0.02,
                    material=mats["leather"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Body_SkirtSideL",
                    [0.04, 0.20, 0.14],
                    [0.20, 0.0, 0.50],
                    bevel=0.015,
                    material=mats["leather"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Body_SkirtSideR",
                    [0.04, 0.20, 0.14],
                    [-0.20, 0.0, 0.50],
                    bevel=0.015,
                    material=mats["leather"],
                    collection=collection,
                ),
            ]
        )

    body = join_objects(parts, spec["objects"]["body"])
    ensure_uv(body)
    recalculate_normals(body)
    return body


def _head(spec, mats, collection, detailed: bool):
    p = spec["proportions"]
    center = p["head_center"]
    parts = [
        add_uv_sphere(
            "Head_Skull",
            p["head_radius"],
            center,
            scale=(1.0, 0.95, 1.0),
            segments=24,
            rings=16,
            material=mats["skin"],
            collection=collection,
        ),
        add_uv_sphere(
            "Head_EyeWhiteL",
            0.055,
            [0.10, -0.255, 1.38],
            scale=(1.0, 0.65, 1.0),
            segments=12,
            rings=8,
            material=mats["eye_white"],
            collection=collection,
        ),
        add_uv_sphere(
            "Head_EyeWhiteR",
            0.055,
            [-0.10, -0.255, 1.38],
            scale=(1.0, 0.65, 1.0),
            segments=12,
            rings=8,
            material=mats["eye_white"],
            collection=collection,
        ),
        add_uv_sphere(
            "Head_PupilL",
            0.026,
            [0.10, -0.298, 1.38],
            segments=8,
            rings=6,
            material=mats["eye_dark"],
            collection=collection,
        ),
        add_uv_sphere(
            "Head_PupilR",
            0.026,
            [-0.10, -0.298, 1.38],
            segments=8,
            rings=6,
            material=mats["eye_dark"],
            collection=collection,
        ),
        add_uv_sphere(
            "Head_HelmetCap",
            0.31,
            [0.0, 0.0, 1.57],
            scale=(1.0, 1.0, 0.42),
            segments=24,
            rings=12,
            material=mats["metal"],
            collection=collection,
        ),
    ]
    if detailed:
        parts.extend(
            [
                add_uv_sphere(
                    "Head_EarL",
                    0.06,
                    [0.28, 0.0, 1.33],
                    scale=(0.6, 0.8, 1.0),
                    segments=12,
                    rings=8,
                    material=mats["skin"],
                    collection=collection,
                ),
                add_uv_sphere(
                    "Head_EarR",
                    0.06,
                    [-0.28, 0.0, 1.33],
                    scale=(0.6, 0.8, 1.0),
                    segments=12,
                    rings=8,
                    material=mats["skin"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Head_BrowL",
                    [0.10, 0.025, 0.025],
                    [0.10, -0.272, 1.47],
                    bevel=0.008,
                    material=mats["eye_dark"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Head_BrowR",
                    [0.10, 0.025, 0.025],
                    [-0.10, -0.272, 1.47],
                    bevel=0.008,
                    material=mats["eye_dark"],
                    collection=collection,
                ),
                add_uv_sphere(
                    "Head_Nose",
                    0.04,
                    [0.0, -0.295, 1.32],
                    scale=(1.0, 0.8, 0.8),
                    segments=12,
                    rings=8,
                    material=mats["skin"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Head_Mouth",
                    [0.11, 0.02, 0.024],
                    [0.0, -0.282, 1.23],
                    bevel=0.006,
                    material=mats["eye_dark"],
                    collection=collection,
                ),
                add_cylinder(
                    "Head_HelmetBrim",
                    0.34,
                    0.04,
                    [0.0, 0.0, 1.47],
                    vertices=24,
                    material=mats["metal"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Head_Crest",
                    [0.06, 0.20, 0.10],
                    [0.0, 0.0, 1.70],
                    bevel=0.02,
                    material=mats["cloth"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Head_CheekGuardL",
                    [0.05, 0.12, 0.16],
                    [0.28, -0.05, 1.30],
                    bevel=0.015,
                    material=mats["metal"],
                    collection=collection,
                ),
                add_rounded_box(
                    "Head_CheekGuardR",
                    [0.05, 0.12, 0.16],
                    [-0.28, -0.05, 1.30],
                    bevel=0.015,
                    material=mats["metal"],
                    collection=collection,
                ),
            ]
        )
    head = join_objects(parts, spec["objects"]["head"])
    ensure_uv(head)
    recalculate_normals(head)
    return head


def _hand(spec, mats, collection, side: str, sign: float, detailed: bool):
    p = spec["proportions"]
    parts = [
        add_uv_sphere(
            f"Hand_{side}_Palm",
            0.095,
            [sign * p["arm_x"], 0.0, p["hand_z"]],
            scale=(0.9, 1.0, 1.15),
            material=mats["skin"],
            collection=collection,
        )
    ]
    if detailed:
        parts.append(
            add_uv_sphere(
                f"Hand_{side}_Thumb",
                0.038,
                [sign * (p["arm_x"] + 0.045), -0.05, p["hand_z"] + 0.02],
                segments=12,
                rings=8,
                material=mats["skin"],
                collection=collection,
            )
        )
    name = spec["objects"]["hand_l" if side == "L" else "hand_r"]
    hand = join_objects(parts, name)
    ensure_uv(hand)
    recalculate_normals(hand)
    return hand


def _foot(spec, mats, collection, side: str, sign: float):
    p = spec["proportions"]
    parts = [
        add_rounded_box(
            f"Foot_{side}_Boot",
            [0.19, 0.30, 0.12],
            [sign * p["leg_x"], -0.06, p["foot_z"]],
            bevel=0.04,
            material=mats["leather"],
            collection=collection,
        ),
        add_rounded_box(
            f"Foot_{side}_Toe",
            [0.17, 0.10, 0.08],
            [sign * p["leg_x"], -0.19, 0.05],
            bevel=0.025,
            material=mats["leather"],
            collection=collection,
        ),
    ]
    name = spec["objects"]["foot_l" if side == "L" else "foot_r"]
    foot = join_objects(parts, name)
    ensure_uv(foot)
    recalculate_normals(foot)
    return foot


def _spear(spec, mats, collection, detailed: bool):
    p = spec["proportions"]
    bottom = p["spear_bottom_z"]
    top = p["spear_top_z"]
    depth = top - bottom
    center = (bottom + top) * 0.5
    x = p["spear_x"]
    parts = [
        add_cylinder(
            "Spear_Shaft",
            0.024,
            depth,
            [x, 0.0, center],
            vertices=12,
            material=mats["wood"],
            collection=collection,
        ),
        add_cylinder(
            "Spear_Collar",
            0.045,
            0.05,
            [x, 0.0, top - 0.14],
            vertices=16,
            material=mats["metal"],
            collection=collection,
        ),
        add_cone(
            "Spear_Head",
            0.075,
            0.0,
            0.24,
            [x, 0.0, top - 0.02],
            vertices=16,
            material=mats["metal"],
            collection=collection,
        ),
    ]
    if detailed:
        parts.append(
            add_cylinder(
                "Spear_Grip",
                0.032,
                0.24,
                [x, 0.0, 0.55],
                vertices=12,
                material=mats["leather"],
                collection=collection,
            )
        )
    spear = join_objects(parts, spec["objects"]["spear"])
    ensure_uv(spear)
    recalculate_normals(spear)
    return spear


def build_character(spec: dict, detailed: bool):
    scene = bpy.context.scene
    scene.render.fps = int(spec["animations"]["fps"])
    scene.render.fps_base = 1.0
    collection = ensure_collection("CHAR_TestDummy")
    mats = build_test_dummy_materials(spec)
    body = _body(spec, mats, collection, detailed)
    head = _head(spec, mats, collection, detailed)
    hand_l = _hand(spec, mats, collection, "L", 1.0, detailed)
    hand_r = _hand(spec, mats, collection, "R", -1.0, detailed)
    foot_l = _foot(spec, mats, collection, "L", 1.0)
    foot_r = _foot(spec, mats, collection, "R", -1.0)
    spear = _spear(spec, mats, collection, detailed)
    meshes = [body, head, hand_l, hand_r, foot_l, foot_r, spear]
    return {
        "collection": collection,
        "materials": mats,
        "body": body,
        "head": head,
        "hand_l": hand_l,
        "hand_r": hand_r,
        "foot_l": foot_l,
        "foot_r": foot_r,
        "spear": spear,
        "meshes": meshes,
    }


def build_rig(spec: dict, character: dict):
    collection = character["collection"]
    arm = create_armature(spec["objects"]["armature"], spec["bones"], collection)
    bind_auto(
        character["body"],
        arm,
        exclude_bones=("Root", "WeaponSocket", "Toe.L", "Toe.R"),
    )
    bind_rigid(character["head"], arm, "Head")
    bind_rigid(character["hand_l"], arm, "Hand.L")
    bind_rigid(character["hand_r"], arm, "Hand.R")
    bind_rigid(character["foot_l"], arm, "Foot.L")
    bind_rigid(character["foot_r"], arm, "Foot.R")
    bind_rigid(character["spear"], arm, spec["weapon"]["socket_bone"])
    character["armature"] = arm
    return arm


# ---------------------------------------------------------------------------
# Animations (angles are degrees in each bone's local space)
# ---------------------------------------------------------------------------


def _key_common(arm, frame, *, chest_x=0.0, chest_y=0.0, head_x=0.0, head_y=0.0,
                hips_y=0.0, hips_x=0.0, spine_x=None, arm_l=0.0, arm_r=0.0,
                lower_l=0.0, lower_r=0.0, socket_x=0.0):
    pb = arm.pose.bones
    key_location(pb["Hips"], frame, y=hips_y)
    key_rotation(pb["Hips"], frame, x=hips_x)
    key_rotation(pb["Spine"], frame, x=spine_x if spine_x is not None else chest_x * 0.4)
    key_rotation(pb["Chest"], frame, x=chest_x, y=chest_y)
    key_rotation(pb["Head"], frame, x=head_x, y=head_y)
    key_rotation(pb["UpperArm.L"], frame, x=arm_l)
    key_rotation(pb["UpperArm.R"], frame, x=arm_r)
    key_rotation(pb["LowerArm.L"], frame, x=lower_l)
    key_rotation(pb["LowerArm.R"], frame, x=lower_r)
    key_rotation(pb["WeaponSocket"], frame, x=socket_x)


def _key_legs(arm, frame, leg_l=0.0, leg_r=0.0, knee_l=0.0, knee_r=0.0,
              foot_l=0.0, foot_r=0.0):
    pb = arm.pose.bones
    key_rotation(pb["UpperLeg.L"], frame, x=leg_l)
    key_rotation(pb["UpperLeg.R"], frame, x=leg_r)
    key_rotation(pb["LowerLeg.L"], frame, x=knee_l)
    key_rotation(pb["LowerLeg.R"], frame, x=knee_r)
    key_rotation(pb["Foot.L"], frame, x=foot_l)
    key_rotation(pb["Foot.R"], frame, x=foot_r)


def _idle(arm, spec):
    start, end = 1, 60
    action = create_action(arm, "Idle", start, end, True)
    frames = [
        # frame, bob, spine/chest lean, head nod, arm swing, twist
        (1, 0.0, 0.0, 0.0, 0.0, 0.0),
        (15, 0.006, 1.0, 1.5, 2.0, -1.5),
        (30, 0.009, 2.0, 2.5, 3.0, -2.5),
        (45, 0.004, 1.0, 1.0, 1.0, -1.0),
        (60, 0.0, 0.0, 0.0, 0.0, 0.0),
    ]
    for frame, bob, lean, head, arm_swing, twist in frames:
        _key_common(
            arm, frame,
            chest_x=lean, chest_y=twist, head_x=head, head_y=-twist,
            hips_y=bob, arm_l=arm_swing, arm_r=-arm_swing,
            lower_l=2.0, lower_r=2.0, socket_x=arm_swing * 0.4,
        )
    set_interpolation(action)
    return action


def _walk(arm, spec):
    start, end = 1, 30
    action = create_action(arm, "Walk", start, end, True)
    poses = [
        (1, -22, 22, 5, 28, 18, -18, 5, 4, 0.0, -8, 10),
        (8, 0, 0, 12, 12, 0, 0, 5, 0, 0.018, 0, 0),
        (15, 22, -22, 28, 5, -18, 18, 5, -4, 0.0, 10, -8),
        (22, 0, 0, 12, 12, 0, 0, 5, 0, 0.018, 0, 0),
        (30, -22, 22, 5, 28, 18, -18, 5, 4, 0.0, -8, 10),
    ]
    for frame, leg_l, leg_r, knee_l, knee_r, arm_l, arm_r, lean, twist, bob, foot_l, foot_r in poses:
        _key_common(
            arm, frame,
            chest_x=lean, chest_y=twist, head_x=-lean * 0.3, head_y=-twist * 0.5,
            hips_y=bob, arm_l=arm_l, arm_r=arm_r, lower_l=6, lower_r=6,
            socket_x=-arm_r * 0.2,
        )
        _key_legs(arm, frame, leg_l, leg_r, knee_l, knee_r, foot_l, foot_r)
    set_interpolation(action)
    return action


def _run(arm, spec):
    start, end = 1, 24
    action = create_action(arm, "Run", start, end, True)
    poses = [
        (1, -38, 38, 15, 55, 30, -30, 12, 6, 0.01, -14, 16),
        (7, 0, 0, 30, 30, 0, 0, 14, 0, 0.06, 0, 0),
        (13, 38, -38, 55, 15, -30, 30, 12, -6, 0.01, 16, -14),
        (19, 0, 0, 30, 30, 0, 0, 14, 0, 0.06, 0, 0),
        (24, -38, 38, 15, 55, 30, -30, 12, 6, 0.01, -14, 16),
    ]
    for frame, leg_l, leg_r, knee_l, knee_r, arm_l, arm_r, lean, twist, bob, foot_l, foot_r in poses:
        _key_common(
            arm, frame,
            chest_x=lean, chest_y=twist, head_x=-lean * 0.35, head_y=-twist * 0.4,
            hips_y=bob, arm_l=arm_l, arm_r=arm_r, lower_l=18, lower_r=18,
            socket_x=-arm_r * 0.25,
        )
        _key_legs(arm, frame, leg_l, leg_r, knee_l, knee_r, foot_l, foot_r)
    set_interpolation(action)
    return action


def _attack(arm, spec):
    start, end = 1, 30
    action = create_action(arm, "Attack", start, end, False)
    poses = [
        # frame, chest_x, chest_y, arm_r, lower_r, arm_l, lower_l, socket_x, hips_x
        (1, 2, 0, 0, 5, 0, 5, 0, 0),
        (8, -8, 32, 55, -35, -25, 15, -25, -3),
        (15, 16, -28, -80, -5, -45, 5, 100, 6),
        (22, 5, -8, -25, 5, -15, 5, 30, 1),
        (30, 2, 0, 0, 5, 0, 5, 0, 0),
    ]
    for frame, chest_x, chest_y, arm_r, lower_r, arm_l, lower_l, socket_x, hips_x in poses:
        _key_common(
            arm, frame,
            chest_x=chest_x, chest_y=chest_y, head_x=-chest_x * 0.2, head_y=-chest_y * 0.3,
            hips_x=hips_x, arm_l=arm_l, arm_r=arm_r, lower_l=lower_l, lower_r=lower_r,
            socket_x=socket_x,
        )
        _key_legs(arm, frame, leg_l=-8 if frame in (8, 15) else 0,
                  leg_r=6 if frame in (8, 15) else 0,
                  knee_l=8, knee_r=8, foot_l=0, foot_r=0)
    set_interpolation(action)
    return action


def _hit(arm, spec):
    start, end = 1, 15
    action = create_action(arm, "Hit", start, end, False)
    poses = [
        (1, 0, 0, 0, 0, 0),
        (5, -18, -20, 10, -10, -15),
        (10, -6, -8, 4, -4, -5),
        (15, 0, 0, 0, 0, 0),
    ]
    for frame, chest_x, head_x, arm_l, arm_r, socket_x in poses:
        _key_common(
            arm, frame,
            chest_x=chest_x, head_x=head_x, hips_x=chest_x * 0.25,
            arm_l=arm_l, arm_r=arm_r, lower_l=5, lower_r=5, socket_x=socket_x,
        )
        _key_legs(arm, frame, leg_l=0, leg_r=0, knee_l=4, knee_r=4, foot_l=0, foot_r=0)
    set_interpolation(action)
    return action


def _death(arm, spec):
    start, end = 1, 45
    action = create_action(arm, "Death", start, end, False)
    poses = [
        # frame, spine_x, chest_x, head_x, leg_l, leg_r, knee_l, knee_r, arm_l, arm_r
        (1, 0, 0, 0, 0, 0, 0, 0, 0, 0),
        (8, -10, 10, 8, -25, -25, 55, 55, -10, -10),
        (16, -45, -5, -5, -30, -25, 60, 50, 15, 10),
        (28, -85, -10, -8, -35, -30, 65, 55, 25, 20),
        (38, -105, -10, -6, -30, -25, 60, 50, 20, 15),
        (45, -105, -10, -6, -30, -25, 60, 50, 20, 15),
    ]
    for frame, spine_x, chest_x, head_x, leg_l, leg_r, knee_l, knee_r, arm_l, arm_r in poses:
        _key_common(
            arm, frame,
            spine_x=spine_x, chest_x=chest_x, head_x=head_x,
            arm_l=arm_l, arm_r=arm_r, lower_l=8, lower_r=8, socket_x=-15,
        )
        _key_legs(arm, frame, leg_l, leg_r, knee_l, knee_r, foot_l=0, foot_r=0)
    set_interpolation(action)
    return action


def create_animations(arm, spec):
    actions = {
        "Idle": _idle(arm, spec),
        "Walk": _walk(arm, spec),
        "Run": _run(arm, spec),
        "Attack": _attack(arm, spec),
        "Hit": _hit(arm, spec),
        "Death": _death(arm, spec),
    }
    arm.animation_data.action = None
    reset_pose(arm)
    bpy.context.scene.frame_set(1)
    return actions
