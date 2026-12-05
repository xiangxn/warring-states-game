#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BLENDER 3.6.22 环境检测脚本（项目专用）

用途
----
在 Blender 后台模式中验证本项目 Blender 自动化工具层所依赖的真实能力：
Blender/Python 版本、bpy API、glTF 导出与回导、Eevee/Workbench/Cycles 渲染、
骨骼蒙皮、Action 动画、.blend 存取、工程路径与报告写入。

本脚本只做检测，不创建正式角色资产，不修改项目设计文档。

运行方式（在项目根目录执行）
---------------------------
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_env_check.py -- \
  --expected-version 3.6.22

参数
----
--out-dir PATH         报告输出目录；默认 09_Testing/Reports/BlenderEnv
--expected-version STR 期望的 Blender 版本；默认 3.6.22
--skip-renders         跳过 Eevee/Workbench/Cycles 实际渲染测试
--skip-draco           跳过 Draco 压缩可用性测试
--cleanup              报告写完后删除证据目录（默认保留）
--strict               把 WARN 视为失败（退出码 2）
--project-root PATH    覆盖项目根目录自动探测

输出
----
BLENDER_ENV_CHECK_<时间戳>.json  结构化检测结果
BLENDER_ENV_CHECK_<时间戳>.md    人读报告
evidence_<时间戳>/               实际渲染图与测试 GLB（默认保留）

退出码
----
0  所有必需检查通过
1  任一必需检查失败
2  --strict 且存在警告
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import shutil
import struct
import sys
import tempfile
import time
import traceback
from datetime import datetime
from pathlib import Path

import bmesh
import bpy

try:
    import numpy as np
except Exception:  # pragma: no cover - Blender 自带 numpy，缺失时降级
    np = None

SCHEMA_VERSION = 1
DEFAULT_EXPECTED_VERSION = "3.6.22"
GLTF_ADDON = "io_scene_gltf2"

REQUIRED_GLTF_PROPS = [
    "export_format",
    "export_yup",
    "export_apply",
    "export_animations",
    "export_animation_mode",
    "export_nla_strips",
    "export_anim_single_armature",
    "export_force_sampling",
    "export_optimize_animation_size",
    "export_rest_position_armature",
    "export_def_bones",
    "export_skins",
    "export_all_influences",
    "export_materials",
    "export_texcoords",
    "export_normals",
    "export_draco_mesh_compression_enable",
    "export_image_format",
]

# 已验证存在于 3.6.22 的导出基线；正式导出参数仍需在资产管线中逐项验证。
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


# ---------------------------------------------------------------------------
# 通用工具
# ---------------------------------------------------------------------------


class Checker:
    """收集检查项并生成摘要。"""

    def __init__(self) -> None:
        self.checks: list[dict] = []
        self.started_at = time.time()

    def add(
        self,
        check_id: str,
        name: str,
        category: str,
        required: bool,
        status: str,
        detail: str,
        duration: float | None = None,
        evidence: dict | None = None,
    ) -> None:
        self.checks.append(
            {
                "id": check_id,
                "name": name,
                "category": category,
                "required": bool(required),
                "status": status,
                "detail": detail,
                "duration_seconds": round(duration, 3) if duration is not None else None,
                "evidence": evidence or {},
            }
        )
        print(f"[{status}] {check_id}: {detail}")

    def summary(self) -> dict:
        counts = {"PASS": 0, "FAIL": 0, "WARN": 0, "SKIP": 0, "INFO": 0}
        for check in self.checks:
            counts[check["status"]] = counts.get(check["status"], 0) + 1
        required_failures = [
            c["id"] for c in self.checks if c["required"] and c["status"] == "FAIL"
        ]
        warnings = [c["id"] for c in self.checks if c["status"] == "WARN"]
        return {
            "total": len(self.checks),
            "counts": counts,
            "required_failures": required_failures,
            "warnings": warnings,
            "passed": not required_failures,
            "elapsed_seconds": round(time.time() - self.started_at, 3),
        }


def run_step(
    checker: Checker,
    check_id: str,
    name: str,
    category: str,
    required: bool,
    fn,
) -> None:
    """执行一个检查函数；函数返回 (status, detail, evidence)。"""
    start = time.perf_counter()
    try:
        status, detail, evidence = fn()
    except Exception as exc:  # 单项异常不阻断其他检查
        status = "FAIL"
        detail = f"{type(exc).__name__}: {exc}"
        evidence = {"traceback": traceback.format_exc(limit=12)}
    checker.add(
        check_id,
        name,
        category,
        required,
        status,
        detail,
        time.perf_counter() - start,
        evidence,
    )


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_glb_json(path: Path) -> dict:
    """读取 GLB 的 JSON chunk，不依赖第三方库。"""
    data = path.read_bytes()
    if len(data) < 20:
        raise ValueError("文件过小，不是有效 GLB")
    magic, version, total_length = struct.unpack("<III", data[:12])
    if magic != 0x46546C67:
        raise ValueError("GLB magic 不正确")
    chunk_length, chunk_type = struct.unpack("<II", data[12:20])
    if chunk_type != 0x4E4F534A:  # 'JSON'
        raise ValueError("GLB 第一个 chunk 不是 JSON")
    doc = json.loads(data[20 : 20 + chunk_length].decode("utf-8"))
    return {
        "asset_version": doc.get("asset", {}).get("version"),
        "generator": doc.get("asset", {}).get("generator"),
        "version": version,
        "declared_length": total_length,
        "actual_length": len(data),
        "document": doc,
    }


def png_stats(path: Path) -> dict:
    """读取渲染 PNG 的像素统计，用于确认真实输出而不是空图。"""
    img = bpy.data.images.load(str(path), check_existing=False)
    try:
        width, height = img.size
        if np is not None:
            buffer = np.empty(width * height * 4, dtype=np.float32)
            img.pixels.foreach_get(buffer)
            pixels = buffer.reshape(-1, 4)
            alpha = pixels[:, 3]
            rgb = pixels[:, :3]
            stats = {
                "alpha_min": float(alpha.min()),
                "alpha_max": float(alpha.max()),
                "alpha_mean": float(alpha.mean()),
                "rgb_min": float(rgb.min()),
                "rgb_max": float(rgb.max()),
                "rgb_mean": float(rgb.mean()),
                "rgb_std": float(rgb.std()),
            }
        else:  # 无 numpy 时降级为纯 Python 统计
            values = list(img.pixels)
            alphas = values[3::4]
            rgbs = [v for i, v in enumerate(values) if i % 4 != 3]
            mean = sum(rgbs) / max(1, len(rgbs))
            variance = sum((v - mean) ** 2 for v in rgbs) / max(1, len(rgbs))
            stats = {
                "alpha_min": min(alphas),
                "alpha_max": max(alphas),
                "alpha_mean": sum(alphas) / max(1, len(alphas)),
                "rgb_min": min(rgbs),
                "rgb_max": max(rgbs),
                "rgb_mean": mean,
                "rgb_std": variance**0.5,
            }
        stats.update(
            {
                "width": width,
                "height": height,
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
        return stats
    finally:
        bpy.data.images.remove(img)


# ---------------------------------------------------------------------------
# 场景与渲染辅助
# ---------------------------------------------------------------------------


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene


def make_material(name: str, color: tuple[float, float, float], roughness: float = 0.5):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf is not None:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = 0.0
    return mat


def look_at(obj, target) -> None:
    import mathutils

    direction = mathutils.Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def position_camera(cam, azimuth_deg: float, target=(0.0, 0.0, 1.0), distance: float = 6.0) -> None:
    """把正交相机放到指定水平方位角并朝向目标。"""
    import math
    import mathutils

    angle = math.radians(azimuth_deg)
    cam.location = (
        distance * math.sin(angle),
        -distance * math.cos(angle),
        target[2] + 2.4,
    )
    look_at(cam, mathutils.Vector(target))


def build_render_scene():
    """一个最小 Eevee 预览场景：球体 + 材质 + 太阳 + 正交相机。"""
    scene = reset_scene()
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1.0, location=(0, 0, 1))
    sphere = bpy.context.object
    sphere.name = "EnvCheckPreviewSphere"
    bpy.ops.object.shade_smooth()
    sphere.data.materials.append(make_material("EnvCheckPreviewMat", (0.16, 0.52, 0.36), 0.45))

    bpy.ops.object.light_add(type="SUN", location=(3.0, -4.0, 6.0))
    sun = bpy.context.object
    sun.data.energy = 4.0
    sun.data.angle = 0.2
    sun.rotation_euler = (0.7, 0.1, 0.6)

    world = bpy.data.worlds.new("EnvCheckWorld")
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg is not None:
        bg.inputs["Color"].default_value = (0.05, 0.05, 0.05, 1.0)
        bg.inputs["Strength"].default_value = 0.5
    scene.world = world

    cam_data = bpy.data.cameras.new("EnvCheckCam")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = 3.0
    cam = bpy.data.objects.new("EnvCheckCam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    return scene, cam


def configure_render(scene, engine: str, width: int, height: int, transparent: bool) -> None:
    scene.render.engine = engine
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = transparent
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA" if transparent else "RGB"
    if engine == "BLENDER_EEVEE":
        scene.eevee.taa_render_samples = 16


def render_still(scene, path: Path, engine: str, width: int, height: int, transparent: bool) -> float:
    configure_render(scene, engine, width, height, transparent)
    scene.render.filepath = str(path)
    start = time.perf_counter()
    bpy.ops.render.render(write_still=True)
    return time.perf_counter() - start


def render_view(scene, cam, path: Path, azimuth_deg: float, engine: str = "BLENDER_EEVEE") -> dict:
    position_camera(cam, azimuth_deg)
    duration = render_still(scene, path, engine, 128, 128, transparent=True)
    stats = png_stats(path)
    stats["duration_seconds"] = round(duration, 3)
    stats["azimuth_deg"] = azimuth_deg
    return stats


# ---------------------------------------------------------------------------
# 测试场景构建
# ---------------------------------------------------------------------------


def build_skinned_scene(action_name: str = "Idle"):
    """构建带材质、UV、骨骼、蒙皮和 Action 的最小测试角色。"""
    scene = reset_scene()

    mesh = bpy.data.meshes.new("EnvCheckMesh")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0.0, 0.0, 0.5))
    bm.to_mesh(mesh)
    bm.free()
    mesh.uv_layers.new(name="UVMap")
    for index, loop in enumerate(mesh.loops):
        mesh.uv_layers.active.data[index].uv = (
            loop.vertex_index % 2,
            (loop.vertex_index // 2) % 2,
        )
    body = bpy.data.objects.new("EnvCheckBody", mesh)
    scene.collection.objects.link(body)
    mesh.materials.append(make_material("EnvCheckBodyMat", (0.15, 0.5, 0.35), 0.4))

    arm_data = bpy.data.armatures.new("EnvCheckRig")
    arm = bpy.data.objects.new("EnvCheckRig", arm_data)
    scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    root = arm_data.edit_bones.new("root")
    root.head = (0.0, 0.0, 0.0)
    root.tail = (0.0, 0.0, 1.0)
    child = arm_data.edit_bones.new("child")
    child.head = (0.0, 0.0, 1.0)
    child.tail = (0.0, 0.0, 2.0)
    child.parent = root
    bpy.ops.object.mode_set(mode="OBJECT")

    vertex_group = body.vertex_groups.new(name="child")
    vertex_group.add(list(range(len(mesh.vertices))), 1.0, "REPLACE")
    modifier = body.modifiers.new("Armature", "ARMATURE")
    modifier.object = arm
    body.parent = arm

    arm.animation_data_create()
    action = bpy.data.actions.new(action_name)
    arm.animation_data.action = action
    pose_bone = arm.pose.bones["child"]
    pose_bone.rotation_mode = "XYZ"
    for frame, angle in ((1, 0.0), (10, 0.35), (20, 0.0)):
        pose_bone.rotation_euler = (angle, 0.0, 0.0)
        pose_bone.keyframe_insert(data_path="rotation_euler", frame=frame)
    action.use_fake_user = True

    scene.frame_start = 1
    scene.frame_end = 20
    return scene, arm, body, action


def export_glb(path: Path, **overrides) -> None:
    params = dict(GLTF_EXPORT_BASELINE)
    params.update(overrides)
    bpy.ops.export_scene.gltf(filepath=str(path), **params)


# ---------------------------------------------------------------------------
# 检查项
# ---------------------------------------------------------------------------


def check_runtime(checker: Checker, expected_version: str, env: dict) -> None:
    def version_check():
        actual = bpy.app.version_string
        env["blender_version"] = actual
        env["blender_version_tuple"] = list(bpy.app.version)
        if actual == expected_version:
            return "PASS", f"Blender {actual}，与期望版本精确匹配", {}
        if actual.startswith("3.6") and expected_version.startswith("3.6"):
            return "WARN", f"Blender {actual}，属于 3.6 系列但不是 {expected_version}", {}
        return "FAIL", f"Blender {actual}，与项目要求的 {expected_version} 不匹配", {}

    run_step(checker, "runtime.blender_version", "Blender 版本", "runtime", True, version_check)

    def background_check():
        env["background"] = bool(bpy.app.background)
        if bpy.app.background:
            return "PASS", "处于后台模式（bpy.app.background=True）", {}
        return "WARN", "当前不在后台模式；自动化命令应使用 -b", {}

    run_step(checker, "runtime.background", "后台模式", "runtime", True, background_check)

    def python_check():
        py = sys.version_info
        env["python_version"] = sys.version.split()[0]
        env["python_executable"] = sys.executable
        if py >= (3, 10):
            return "PASS", f"Python {env['python_version']}", {"executable": sys.executable}
        return "FAIL", f"Python {env['python_version']} 过低（需要 3.10+）", {}

    run_step(checker, "runtime.python", "Python 版本", "runtime", True, python_check)

    def platform_check():
        mac_ver = platform.mac_ver()[0] or "unknown"
        env.update(
            {
                "platform": platform.platform(),
                "machine": platform.machine(),
                "macos_version": mac_ver,
                "cpu_count": os.cpu_count(),
            }
        )
        try:
            total = os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE")
            env["ram_gb"] = round(total / (1024**3), 1)
        except Exception:
            env["ram_gb"] = None
        return (
            "INFO",
            f"{platform.machine()} / macOS {mac_ver} / CPU {os.cpu_count()} 核 / RAM {env.get('ram_gb')} GB",
            {},
        )

    run_step(checker, "runtime.platform", "平台信息", "runtime", False, platform_check)

    def module_check():
        modules = {}
        for name in ("bmesh", "mathutils", "bpy_extras", "numpy", "addon_utils"):
            try:
                __import__(name)
                modules[name] = True
            except Exception as exc:
                modules[name] = f"{type(exc).__name__}: {exc}"
        env["modules"] = modules
        missing = [name for name, ok in modules.items() if ok is not True]
        if not missing:
            version = np.__version__ if np is not None else "unavailable"
            return "PASS", f"核心模块可用；numpy {version}", {"modules": modules}
        return "FAIL", f"缺失模块：{missing}", {"modules": modules}

    run_step(checker, "runtime.modules", "Python 核心模块", "runtime", True, module_check)

    def build_options_check():
        names = [
            "cycles",
            "codec_ffmpeg",
            "openmp",
            "opencolorio",
            "opensubdiv",
            "usd",
            "alembic",
            "haru",
            "image_openexr",
        ]
        options = {}
        for name in names:
            try:
                options[name] = bool(getattr(bpy.app.build_options, name))
            except Exception:
                options[name] = None
        env["build_options"] = options
        return "INFO", f"构建选项：{options}", {"build_options": options}

    run_step(checker, "runtime.build_options", "Blender 构建选项", "runtime", False, build_options_check)


def check_api(checker: Checker, env: dict) -> None:
    def bpy_surface():
        attributes = {
            "bpy.app.version": hasattr(bpy.app, "version"),
            "bpy.data": hasattr(bpy, "data"),
            "bpy.ops": hasattr(bpy, "ops"),
            "bpy.types": hasattr(bpy, "types"),
            "bpy.context": hasattr(bpy, "context"),
        }
        env["bpy_surface"] = attributes
        if all(attributes.values()):
            return "PASS", "bpy 核心 API 可用", attributes
        return "FAIL", f"缺少 bpy API：{attributes}", attributes

    run_step(checker, "api.bpy_surface", "bpy 核心 API", "api", True, bpy_surface)

    def armature_collections():
        scene = reset_scene()
        arm_data = bpy.data.armatures.new("EnvCheckBoneCollections")
        arm = bpy.data.objects.new("EnvCheckBoneCollections", arm_data)
        scene.collection.objects.link(arm)
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode="EDIT")
        bone = arm_data.edit_bones.new("root")
        bone.head = (0, 0, 0)
        bone.tail = (0, 0, 1)
        bpy.ops.object.mode_set(mode="OBJECT")
        collections = hasattr(arm_data, "collections")
        layers = hasattr(arm_data, "layers")
        if collections:
            detail = "骨骼集合（Bone Collections）API 可用"
        elif layers:
            detail = "使用 3.6 骨骼层（Bone Layers）API；4.x 的 Bone Collections 在 3.6.22 不存在"
        else:
            detail = "未发现骨骼集合或骨骼层 API"
        return ("PASS" if (collections or layers) else "WARN"), detail, {
            "bone_collections": collections,
            "bone_layers": layers,
        }

    run_step(checker, "api.bone_collections", "骨骼集合 API", "api", False, armature_collections)

    def action_api():
        _, arm, _, action = build_skinned_scene("EnvCheckAction")
        fcurves = len(action.fcurves)
        frame_range = list(action.frame_range)
        fake_user = bool(action.use_fake_user)
        nla_ok = True
        try:
            track = arm.animation_data.nla_tracks.new()
            track.name = "EnvCheckTrack"
            strip = track.strips.new("EnvCheckStrip", 1, action)
            nla_ok = strip is not None
        except Exception:
            nla_ok = False
        ok = fcurves > 0 and fake_user
        detail = (
            f"Action 关键帧曲线 {fcurves} 条，范围 {frame_range}，fake_user={fake_user}，NLA={nla_ok}"
        )
        return ("PASS" if ok else "FAIL"), detail, {
            "fcurves": fcurves,
            "frame_range": frame_range,
            "fake_user": fake_user,
            "nla": nla_ok,
        }

    run_step(checker, "api.action_keyframes", "Action 关键帧 API", "api", True, action_api)

    def auto_weights():
        scene = reset_scene()
        mesh = bpy.data.meshes.new("EnvCheckAutoMesh")
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 0.5))
        bm.to_mesh(mesh)
        bm.free()
        body = bpy.data.objects.new("EnvCheckAutoBody", mesh)
        scene.collection.objects.link(body)

        arm_data = bpy.data.armatures.new("EnvCheckAutoRig")
        arm = bpy.data.objects.new("EnvCheckAutoRig", arm_data)
        scene.collection.objects.link(arm)
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode="EDIT")
        root = arm_data.edit_bones.new("root")
        root.head = (0, 0, 0)
        root.tail = (0, 0, 1)
        child = arm_data.edit_bones.new("child")
        child.head = (0, 0, 1)
        child.tail = (0, 0, 2)
        child.parent = root
        bpy.ops.object.mode_set(mode="OBJECT")

        bpy.ops.object.select_all(action="DESELECT")
        body.select_set(True)
        arm.select_set(True)
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.parent_set(type="ARMATURE_AUTO")

        groups = [g.name for g in body.vertex_groups]
        modifiers = [m.type for m in body.modifiers]
        unweighted = 0
        for vertex in mesh.vertices:
            if sum(group.weight for group in vertex.groups) <= 1e-6:
                unweighted += 1
        ok = bool(groups) and "ARMATURE" in modifiers
        detail = (
            f"自动权重生成 {len(groups)} 个顶点组、修改器 {modifiers}；未加权顶点 {unweighted}"
        )
        return ("PASS" if ok else "FAIL"), detail, {
            "groups": groups,
            "modifiers": modifiers,
            "unweighted_vertices": unweighted,
        }

    run_step(checker, "api.auto_weights", "自动权重绑定", "api", True, auto_weights)


def check_gltf(checker: Checker, evidence_dir: Path, skip_draco: bool) -> None:
    def addon_check():
        import addon_utils

        default_enabled, loaded = addon_utils.check(GLTF_ADDON)
        version = None
        try:
            module = addon_utils.enable(GLTF_ADDON, default_set=True, persistent=True)
            bl_info = getattr(module, "bl_info", {}) if module else {}
            version = bl_info.get("version")
        except Exception:
            for mod in addon_utils.modules():
                if mod.__name__ == GLTF_ADDON:
                    version = getattr(mod, "bl_info", {}).get("version")
                    break
        if default_enabled and loaded:
            return "PASS", f"glTF 插件已启用，版本 {version}", {"version": version}
        return "FAIL", "glTF 插件未启用", {"default_enabled": default_enabled, "loaded": loaded}

    run_step(checker, "gltf.addon", "glTF 插件", "gltf", True, addon_check)

    def operator_check():
        exporter = hasattr(bpy.ops.export_scene, "gltf")
        importer = hasattr(bpy.ops.import_scene, "gltf")
        if exporter and importer:
            return "PASS", "glTF 导入与导出 operator 均存在", {}
        return "FAIL", f"operator 缺失：export={exporter}, import={importer}", {}

    run_step(checker, "gltf.operators", "glTF operator", "gltf", True, operator_check)

    def props_check():
        props = bpy.ops.export_scene.gltf.get_rna_type().properties
        missing = [name for name in REQUIRED_GLTF_PROPS if name not in props]
        if not missing:
            return "PASS", f"{len(REQUIRED_GLTF_PROPS)} 项必需导出参数全部存在", {}
        return "FAIL", f"缺失导出参数：{missing}", {"missing": missing}

    run_step(checker, "gltf.export_props", "GLB 导出参数兼容性", "gltf", True, props_check)

    def roundtrip():
        _, arm, body, action = build_skinned_scene("Idle")
        glb_path = evidence_dir / "roundtrip_skinned.glb"
        export_glb(glb_path)
        parsed = read_glb_json(glb_path)
        doc = parsed["document"]
        animations = doc.get("animations", [])
        skins = doc.get("skins", [])
        materials = doc.get("materials", [])
        meshes = doc.get("meshes", [])
        nodes = doc.get("nodes", [])
        primitives = [p for mesh in meshes for p in mesh.get("primitives", [])]
        attributes = [set(p.get("attributes", {}).keys()) for p in primitives]
        required_attrs = {"POSITION", "NORMAL", "TEXCOORD_0", "JOINTS_0", "WEIGHTS_0"}
        has_attrs = any(required_attrs.issubset(attrs) for attrs in attributes)
        animation_names = [a.get("name") for a in animations]
        skinned_nodes = [n.get("name") for n in nodes if "skin" in n]
        ok = (
            parsed["asset_version"] == "2.0"
            and bool(animations)
            and bool(skins)
            and bool(materials)
            and has_attrs
            and any(name and "Idle" in name for name in animation_names)
        )
        detail = (
            f"GLB {glb_path.stat().st_size} 字节；animations={animation_names}，"
            f"skins={len(skins)}，materials={len(materials)}，节点 {skinned_nodes}，"
            f"顶点属性={'完整' if has_attrs else attributes}"
        )
        evidence = {
            "glb": str(glb_path),
            "bytes": glb_path.stat().st_size,
            "sha256": sha256_file(glb_path),
            "asset_version": parsed["asset_version"],
            "generator": parsed["generator"],
            "animations": animation_names,
            "skins": len(skins),
            "materials": [m.get("name") for m in materials],
            "mesh_count": len(meshes),
            "skinned_nodes": skinned_nodes,
            "vertex_attributes": [sorted(attrs) for attrs in attributes],
        }
        if not ok:
            return "FAIL", detail, evidence

        # 回导验证
        reset_scene()
        bpy.ops.import_scene.gltf(filepath=str(glb_path))
        imported_objects = list(bpy.context.scene.objects)
        armatures = [o for o in imported_objects if o.type == "ARMATURE"]
        meshes_in = [o for o in imported_objects if o.type == "MESH"]
        imported_actions = [a.name for a in bpy.data.actions]
        imported_materials = [m.name for m in bpy.data.materials]
        imported_bones = [b.name for b in armatures[0].data.bones] if armatures else []
        imported_uvs = [uv.name for uv in meshes_in[0].data.uv_layers] if meshes_in else []
        imported_groups = [g.name for g in meshes_in[0].vertex_groups] if meshes_in else []
        import_ok = (
            bool(armatures)
            and bool(meshes_in)
            and any("Idle" in name for name in imported_actions)
            and bool(imported_materials)
            and bool(imported_uvs)
            and bool(imported_groups)
        )
        evidence.update(
            {
                "import_objects": [(o.name, o.type) for o in imported_objects],
                "import_actions": imported_actions,
                "import_materials": imported_materials,
                "import_bones": imported_bones,
                "import_uvs": imported_uvs,
                "import_vertex_groups": imported_groups,
            }
        )
        detail += f"；回导 objects={[(o.name, o.type) for o in imported_objects]}，actions={imported_actions}"
        return ("PASS" if import_ok else "FAIL"), detail, evidence

    run_step(checker, "gltf.roundtrip", "GLB 导出与回导", "gltf", True, roundtrip)

    if not skip_draco:

        def draco_check():
            _, _, _, _ = build_skinned_scene("Idle")
            glb_path = evidence_dir / "roundtrip_draco.glb"
            export_glb(
                glb_path,
                export_draco_mesh_compression_enable=True,
                export_draco_mesh_compression_level=6,
            )
            parsed = read_glb_json(glb_path)
            extensions = parsed["document"].get("extensionsUsed", [])
            if "KHR_draco_mesh_compression" in extensions:
                return "PASS", "Draco 压缩可用（仅验证可用性，未决定正式采用）", {
                    "glb": str(glb_path),
                    "extensions": extensions,
                    "bytes": glb_path.stat().st_size,
                }
            return "WARN", f"Draco 导出未产生压缩扩展：{extensions}", {"extensions": extensions}

        run_step(checker, "gltf.draco", "Draco 可用性（可选）", "gltf", False, draco_check)


def check_rendering(checker: Checker, evidence_dir: Path, skip_renders: bool, env: dict) -> None:
    def engines():
        items = bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items
        ids = [item.identifier for item in items]
        env["render_engines_enumerated"] = ids
        return "INFO", f"枚举到的渲染引擎：{ids}（实际可用性以渲染测试为准）", {"engines": ids}

    run_step(checker, "render.engines", "渲染引擎枚举", "render", False, engines)

    if skip_renders:
        checker.add("render.eevee", "Eevee 后台渲染", "render", False, "SKIP", "按参数跳过")
        checker.add("render.multiview", "多视角预览渲染", "render", False, "SKIP", "按参数跳过")
        checker.add("render.workbench", "Workbench 渲染", "render", False, "SKIP", "按参数跳过")
        checker.add("render.cycles", "Cycles CPU 渲染", "render", False, "SKIP", "按参数跳过")
        return

    def eevee():
        scene, cam = build_render_scene()
        # 设置并确认 3.6 Eevee 关键参数存在
        settings = {
            "taa_render_samples": hasattr(scene.eevee, "taa_render_samples"),
            "use_gtao": hasattr(scene.eevee, "use_gtao"),
            "use_soft_shadows": hasattr(scene.eevee, "use_soft_shadows"),
            "shadow_cube_size": hasattr(scene.eevee, "shadow_cube_size"),
        }
        position_camera(cam, 0.0)
        out = evidence_dir / "eevee_front.png"
        duration = render_still(scene, out, "BLENDER_EEVEE", 128, 128, transparent=True)
        stats = png_stats(out)
        env["eevee_settings"] = settings
        ok = stats["alpha_min"] < 0.1 and stats["alpha_max"] > 0.9 and stats["rgb_std"] > 0.02
        detail = (
            f"Eevee 渲染 {out.name}：{stats['width']}x{stats['height']}，"
            f"alpha[{stats['alpha_min']:.2f},{stats['alpha_max']:.2f}]，"
            f"rgb_std={stats['rgb_std']:.3f}，耗时 {duration:.2f}s；参数 {settings}"
        )
        return ("PASS" if ok else "FAIL"), detail, {"stats": stats, "file": str(out), "settings": settings}

    run_step(checker, "render.eevee", "Eevee 后台渲染", "render", True, eevee)

    def multiview():
        scene, cam = build_render_scene()
        views = {}
        for name, azimuth in (("front", 0), ("side", 90), ("back", 180), ("iso45", 45)):
            out = evidence_dir / f"eevee_{name}.png"
            views[name] = render_view(scene, cam, out, azimuth)
        hashes = {name: data["sha256"] for name, data in views.items()}
        distinct = len(set(hashes.values()))
        all_valid = all(
            data["alpha_max"] > 0.9 and data["rgb_std"] > 0.02 for data in views.values()
        )
        ok = distinct == len(views) and all_valid
        detail = (
            f"4 个视角渲染完成，不同图像 {distinct}/4；"
            + "，".join(
                f"{name} {data['duration_seconds']}s/{data['bytes']}B"
                for name, data in views.items()
            )
        )
        return ("PASS" if ok else "FAIL"), detail, {"views": views, "distinct": distinct}

    run_step(checker, "render.multiview", "多视角预览渲染", "render", True, multiview)

    def workbench():
        scene, cam = build_render_scene()
        position_camera(cam, 45.0)
        out = evidence_dir / "workbench_smoke.png"
        duration = render_still(scene, out, "BLENDER_WORKBENCH", 64, 64, transparent=False)
        stats = png_stats(out)
        ok = stats["bytes"] > 500 and stats["rgb_std"] > 0.005
        return ("PASS" if ok else "FAIL"), (
            f"Workbench 渲染 {stats['width']}x{stats['height']}，{stats['bytes']}B，耗时 {duration:.2f}s"
        ), {"stats": stats, "file": str(out)}

    run_step(checker, "render.workbench", "Workbench 渲染（降级方案）", "render", False, workbench)

    def cycles():
        import addon_utils

        try:
            addon_utils.enable("cycles", default_set=True, persistent=True)
        except Exception:
            pass
        scene, cam = build_render_scene()
        position_camera(cam, 45.0)
        scene.render.engine = "CYCLES"
        scene.cycles.samples = 4
        scene.cycles.device = "CPU"
        out = evidence_dir / "cycles_smoke.png"
        duration = render_still(scene, out, "CYCLES", 64, 64, transparent=False)
        stats = png_stats(out)
        ok = stats["bytes"] > 500 and stats["rgb_std"] > 0.005
        return ("PASS" if ok else "FAIL"), (
            f"Cycles CPU 渲染 {stats['width']}x{stats['height']}，{stats['bytes']}B，耗时 {duration:.2f}s"
        ), {"stats": stats, "file": str(out)}

    run_step(checker, "render.cycles", "Cycles CPU 渲染（备选）", "render", False, cycles)

    def gpu_info():
        try:
            import gpu

            try:
                info = {
                    "backend": gpu.platform.backend_type_get(),
                    "vendor": gpu.platform.vendor_get(),
                    "renderer": gpu.platform.renderer_get(),
                    "version": gpu.platform.version_get(),
                }
                return "INFO", f"GPU 信息：{info}", info
            except Exception as exc:
                return (
                    "INFO",
                    f"后台模式下 GPU API 不可用（{type(exc).__name__}: {exc}）；以 Eevee 实际渲染结果为准",
                    {"background_unavailable": True},
                )
        except Exception as exc:
            return "INFO", f"GPU 模块不可用：{exc}", {}

    run_step(checker, "render.gpu_info", "GPU 信息", "render", False, gpu_info)


def check_io(checker: Checker, project_root: Path, evidence_dir: Path, env: dict) -> None:
    def blend_roundtrip():
        scene = reset_scene()
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.5))
        cube = bpy.context.object
        cube.name = "EnvCheckBlendCube"
        cube.data.materials.append(make_material("EnvCheckBlendMat", (0.4, 0.3, 0.2), 0.6))
        path = evidence_dir / "roundtrip_scene.blend"
        bpy.ops.wm.save_as_mainfile(filepath=str(path))
        saved_size = path.stat().st_size
        reset_scene()
        bpy.ops.wm.open_mainfile(filepath=str(path))
        names = [o.name for o in bpy.context.scene.objects]
        materials = [m.name for m in bpy.data.materials]
        ok = "EnvCheckBlendCube" in names and "EnvCheckBlendMat" in materials
        return ("PASS" if ok else "FAIL"), (
            f".blend 保存/打开成功，{saved_size} 字节；objects={names}，materials={materials}"
        ), {"file": str(path), "bytes": saved_size, "objects": names, "materials": materials}

    run_step(checker, "io.blend_roundtrip", ".blend 存取", "io", True, blend_roundtrip)

    def project_paths():
        required = [
            "CLAUDE.md",
            "DIRECTORY_STRUCTURE.md",
            "02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md",
            "07_Development",
            "03_Characters",
            "09_Testing",
        ]
        status = {rel: (project_root / rel).exists() for rel in required}
        missing = [rel for rel, ok in status.items() if not ok]
        env["project_root"] = str(project_root)
        env["project_paths"] = status
        if missing:
            return "FAIL", f"项目根目录 {project_root} 缺少：{missing}", status
        return "PASS", f"项目根目录与关键路径有效：{project_root}", status

    run_step(checker, "project.paths", "项目路径", "io", True, project_paths)

    def disk_space():
        usage = shutil.disk_usage(project_root)
        free_gb = round(usage.free / (1024**3), 1)
        env["disk_free_gb"] = free_gb
        status = "PASS" if free_gb >= 2.0 else "WARN"
        return status, f"项目所在磁盘剩余 {free_gb} GB", {
            "free_gb": free_gb,
            "total_gb": round(usage.total / (1024**3), 1),
        }

    run_step(checker, "io.disk_space", "磁盘空间", "io", False, disk_space)

    def write_permission():
        probe = evidence_dir / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return "PASS", f"报告目录可写：{evidence_dir}", {"dir": str(evidence_dir)}

    run_step(checker, "io.write_permission", "输出目录写权限", "io", True, write_permission)


# ---------------------------------------------------------------------------
# 报告
# ---------------------------------------------------------------------------


def md_cell(value) -> str:
    """转义 Markdown 表格单元格内容。"""
    return str(value).replace("|", "\\|").replace("\n", "<br>")


def build_report(checker: Checker, env: dict, args, report_paths: dict) -> tuple[dict, str]:
    summary = checker.summary()
    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    script_path = Path(__file__).resolve()
    report = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "script_path": str(script_path),
        "script_sha256": sha256_file(script_path),
        "expected_blender_version": args.expected_version,
        "overall": "PASS" if summary["passed"] else "FAIL",
        "summary": summary,
        "environment": env,
        "checks": checker.checks,
        "report_files": report_paths,
        "evidence_cleanup": bool(args.cleanup),
        "command": " ".join(sys.argv),
        "notes": [
            "本报告只验证 Blender 3.6.22 自动化所需的技术能力，不代表角色建模、动画质量或 Cocos Creator 集成已经通过。",
            "gpu.platform 在部分后台环境可能不可用；Eevee 实际渲染测试是图形能力的有效证据。",
            "本机为 Intel Iris Pro + macOS 12.7.4，Metal 能力有限并会输出兼容性警告；不得据此推断 Apple Silicon 或新版 GPU 的表现。",
            "GLB 导出基线参数已在本次检测中实际使用；正式资产导出参数仍需在角色管线中逐项验收。",
        ],
    }

    lines: list[str] = []
    lines.append("# Blender 环境检测报告（3.6.22）")
    lines.append("")
    lines.append(f"- 报告时间：{generated_at}")
    lines.append(f"- 检测脚本：`07_Development/tools/blender/blender_env_check.py`")
    lines.append(f"- 脚本 SHA-256：`{report['script_sha256']}`")
    lines.append(f"- 期望版本：`{args.expected_version}`")
    lines.append(f"- 结论：**{'通过' if summary['passed'] else '未通过'}**")
    lines.append(f"- 用时：{summary['elapsed_seconds']} 秒")
    lines.append("")
    lines.append("## 1. 摘要")
    lines.append("")
    lines.append("| 状态 | 数量 |")
    lines.append("| --- | --- |")
    for key in ("PASS", "FAIL", "WARN", "SKIP", "INFO"):
        lines.append(f"| {key} | {summary['counts'].get(key, 0)} |")
    lines.append("")
    if summary["required_failures"]:
        lines.append(f"**必需检查失败：** {', '.join(summary['required_failures'])}")
        lines.append("")
    if summary["warnings"]:
        lines.append(f"**警告：** {', '.join(summary['warnings'])}")
        lines.append("")

    lines.append("## 2. 环境信息")
    lines.append("")
    lines.append("| 项目 | 值 |")
    lines.append("| --- | --- |")
    env_rows = [
        ("Blender 版本", env.get("blender_version")),
        ("bpy 版本元组", env.get("blender_version_tuple")),
        ("Python", env.get("python_version")),
        ("平台", env.get("platform")),
        ("CPU / RAM", f"{env.get('cpu_count')} 核 / {env.get('ram_gb')} GB"),
        ("项目根目录", env.get("project_root")),
        ("磁盘剩余", f"{env.get('disk_free_gb')} GB"),
        ("渲染引擎枚举", env.get("render_engines_enumerated")),
        ("构建选项", env.get("build_options")),
    ]
    for key, value in env_rows:
        lines.append(f"| {key} | {md_cell(value)} |")
    lines.append("")

    lines.append("## 3. 检查明细")
    lines.append("")
    lines.append("| 编号 | 检查项 | 必需 | 状态 | 耗时(s) | 结果 |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for check in checker.checks:
        detail = md_cell(check["detail"])
        lines.append(
            f"| `{check['id']}` | {check['name']} | {'是' if check['required'] else '否'} | "
            f"**{check['status']}** | {check['duration_seconds']} | {detail} |"
        )
    lines.append("")

    lines.append("## 4. 能力检查结果")
    lines.append("")

    def status_of(check_id: str) -> str:
        for check in checker.checks:
            if check["id"] == check_id:
                return check["status"]
        return "SKIP"

    capabilities = [
        ("runtime.blender_version", "Blender 3.6.22 后台启动与 bpy 脚本执行"),
        ("api.bpy_surface", "bpy 核心 API"),
        ("api.auto_weights", "自动权重绑定（ARMATURE_AUTO）"),
        ("api.action_keyframes", "Action 关键帧与 NLA"),
        ("gltf.roundtrip", "GLB 导出（材质/UV/蒙皮/动画）与回导"),
        ("render.eevee", "Eevee 后台渲染"),
        ("render.multiview", "四视角 PNG 预览"),
        ("render.workbench", "Workbench 降级渲染"),
        ("render.cycles", "Cycles CPU 备选渲染"),
        ("io.blend_roundtrip", ".blend 保存与重新打开"),
        ("report.write", "报告与证据文件写入"),
    ]
    for check_id, text in capabilities:
        lines.append(f"- {text}：**{status_of(check_id)}**")
    lines.append("")

    lines.append("## 5. 已知限制与未验证事项")
    lines.append("")
    for note in report["notes"]:
        lines.append(f"- {note}")
    lines.append("- Cocos Creator 3.8.6 导入、动画片段命名、材质表现、比例与 45° 镜头可读性未在本次检测中验证。")
    lines.append("- 角色造型、面部、盔甲、武器和动作质量不属于环境检测范围。")
    lines.append("- 未验证微信小游戏构建、真机性能与包体。")
    lines.append("")

    lines.append("## 6. 证据文件")
    lines.append("")
    evidence_dir = Path(report_paths["evidence_dir"])
    if args.cleanup:
        lines.append("- 本次运行使用 `--cleanup`：证据目录在报告写入后删除，不保留。")
    elif evidence_dir.exists():
        for file in sorted(evidence_dir.iterdir()):
            if file.is_file():
                try:
                    display_path = file.relative_to(Path(report_paths["project_root"]))
                except ValueError:
                    display_path = file
                lines.append(f"- `{display_path}`（{file.stat().st_size} 字节）")
    else:
        lines.append("- 证据目录不存在。")
    lines.append("")

    lines.append("## 7. 复现命令")
    lines.append("")
    lines.append("```bash")
    lines.append(f"cd {report_paths['project_root']}")
    lines.append(
        "/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup "
        "--disable-autoexec --python-exit-code 1 "
        "--python 07_Development/tools/blender/blender_env_check.py -- \\"
    )
    lines.append(f"  --expected-version {args.expected_version}")
    lines.append("```")
    lines.append("")

    lines.append("## 8. 关联文档")
    lines.append("")
    lines.append("- [BLENDER_AUTOMATION_WORKFLOW.md](../../../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)")
    lines.append("- [TECH_STACK.md](../../../07_Development/architecture/TECH_STACK.md)")
    lines.append("- [TEST_PLAN.md](../../TEST_PLAN.md)")
    lines.append("- [DECISIONS.md](../../../00_Project_Management/DECISIONS.md)")
    lines.append("")
    lines.append("## 9. 文档状态")
    lines.append("")
    if summary["passed"]:
        lines.append(
            "**PASS（环境检测结果）**：本次实际执行通过；结论仅覆盖 Blender 3.6.22 自动化工具层所需的基础技术能力。"
        )
    else:
        lines.append(
            "**FAIL（环境检测结果）**：存在必需检查失败；在修复或获得用户决策前，不开始后续角色资产自动化。"
        )
    lines.append("")

    return report, "\n".join(lines)


# ---------------------------------------------------------------------------
# 入口
# ---------------------------------------------------------------------------


def detect_project_root(script_path: Path) -> Path:
    for candidate in script_path.parents:
        if (candidate / "CLAUDE.md").is_file() and (candidate / "07_Development").is_dir():
            return candidate
    return Path.cwd()


def parse_args() -> argparse.Namespace:
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    parser = argparse.ArgumentParser(description="Blender 3.6.22 环境检测")
    parser.add_argument(
        "--out-dir",
        default=None,
        help="报告输出目录；默认 <project>/09_Testing/Reports/BlenderEnv",
    )
    parser.add_argument("--expected-version", default=DEFAULT_EXPECTED_VERSION)
    parser.add_argument("--skip-renders", action="store_true")
    parser.add_argument("--skip-draco", action="store_true")
    parser.add_argument("--cleanup", action="store_true")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--project-root", default=None)
    return parser.parse_args(argv)


def main() -> int:
    args = parse_args()
    script_path = Path(__file__).resolve()
    project_root = (
        Path(args.project_root).resolve()
        if args.project_root
        else detect_project_root(script_path)
    )
    out_dir = (
        Path(args.out_dir).resolve()
        if args.out_dir
        else project_root / "09_Testing" / "Reports" / "BlenderEnv"
    )
    out_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_base = out_dir / f"BLENDER_ENV_CHECK_{timestamp}"
    evidence_dir = out_dir / f"evidence_{timestamp}"
    evidence_dir.mkdir(parents=True, exist_ok=True)

    env: dict = {}
    checker = Checker()
    print("=== BLENDER ENVIRONMENT CHECK START ===")
    print(f"project_root={project_root}")
    print(f"out_dir={out_dir}")
    print(f"command={' '.join(sys.argv)}")

    try:
        check_runtime(checker, args.expected_version, env)
        check_api(checker, env)
        check_gltf(checker, evidence_dir, args.skip_draco)
        check_rendering(checker, evidence_dir, args.skip_renders, env)
        check_io(checker, project_root, evidence_dir, env)

        report_paths = {
            "project_root": str(project_root),
            "out_dir": str(out_dir),
            "evidence_dir": str(evidence_dir),
            "json": f"{report_base}.json",
            "markdown": f"{report_base}.md",
        }
        checker.add(
            "report.write",
            "报告写入",
            "io",
            True,
            "PASS",
            f"计划写入 {report_base}.json / {report_base}.md",
            None,
            {"evidence_dir": str(evidence_dir)},
        )
        report, markdown = build_report(checker, env, args, report_paths)

        Path(report_paths["json"]).write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        Path(report_paths["markdown"]).write_text(markdown, encoding="utf-8")

        summary = checker.summary()
        print("=== BLENDER ENVIRONMENT CHECK SUMMARY ===")
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        print(f"JSON report: {report_paths['json']}")
        print(f"Markdown report: {report_paths['markdown']}")
        print(f"Evidence dir: {evidence_dir}")

        if args.cleanup:
            shutil.rmtree(evidence_dir, ignore_errors=True)
            print(f"Evidence dir removed (--cleanup): {evidence_dir}")

        if summary["required_failures"]:
            return 1
        if args.strict and summary["warnings"]:
            return 2
        return 0
    except Exception:
        traceback.print_exc()
        return 1
    finally:
        print("=== BLENDER ENVIRONMENT CHECK END ===")


if __name__ == "__main__":
    sys.exit(main())
