# Blender 环境检测报告（3.6.22）

- 报告时间：2026-12-05T20:03:55+08:00
- 检测脚本：`07_Development/tools/blender/blender_env_check.py`
- 脚本 SHA-256：`4333d354ab0156c1aeabe01b95df3ff74c2aa7fc2f69471e7aa428254bcb3486`
- 期望版本：`3.6.22`
- 结论：**通过**
- 用时：5.245 秒

## 1. 摘要

| 状态 | 数量 |
| --- | --- |
| PASS | 22 |
| FAIL | 0 |
| WARN | 0 |
| SKIP | 0 |
| INFO | 4 |

## 2. 环境信息

| 项目 | 值 |
| --- | --- |
| Blender 版本 | 3.6.22 |
| bpy 版本元组 | [3, 6, 22] |
| Python | 3.10.13 |
| 平台 | macOS-12.7.4-x86_64-i386-64bit |
| CPU / RAM | 8 核 / 16.0 GB |
| 项目根目录 | /Users/necklace/work/projects/Mini-games/warring-states-game |
| 磁盘剩余 | 191.1 GB |
| 渲染引擎枚举 | ['BLENDER_EEVEE'] |
| 构建选项 | {'cycles': True, 'codec_ffmpeg': True, 'openmp': True, 'opencolorio': True, 'opensubdiv': True, 'usd': True, 'alembic': True, 'haru': True, 'image_openexr': True} |

## 3. 检查明细

| 编号 | 检查项 | 必需 | 状态 | 耗时(s) | 结果 |
| --- | --- | --- | --- | --- | --- |
| `runtime.blender_version` | Blender 版本 | 是 | **PASS** | 0.0 | Blender 3.6.22，与期望版本精确匹配 |
| `runtime.background` | 后台模式 | 是 | **PASS** | 0.0 | 处于后台模式（bpy.app.background=True） |
| `runtime.python` | Python 版本 | 是 | **PASS** | 0.0 | Python 3.10.13 |
| `runtime.platform` | 平台信息 | 否 | **INFO** | 0.016 | x86_64 / macOS 12.7.4 / CPU 8 核 / RAM 16.0 GB |
| `runtime.modules` | Python 核心模块 | 是 | **PASS** | 0.0 | 核心模块可用；numpy 1.23.5 |
| `runtime.build_options` | Blender 构建选项 | 否 | **INFO** | 0.0 | 构建选项：{'cycles': True, 'codec_ffmpeg': True, 'openmp': True, 'opencolorio': True, 'opensubdiv': True, 'usd': True, 'alembic': True, 'haru': True, 'image_openexr': True} |
| `api.bpy_surface` | bpy 核心 API | 是 | **PASS** | 0.0 | bpy 核心 API 可用 |
| `api.bone_collections` | 骨骼集合 API | 否 | **PASS** | 0.073 | 使用 3.6 骨骼层（Bone Layers）API；4.x 的 Bone Collections 在 3.6.22 不存在 |
| `api.action_keyframes` | Action 关键帧 API | 是 | **PASS** | 0.051 | Action 关键帧曲线 3 条，范围 [1.0, 20.0]，fake_user=True，NLA=True |
| `api.auto_weights` | 自动权重绑定 | 是 | **PASS** | 0.053 | 自动权重生成 2 个顶点组、修改器 ['ARMATURE']；未加权顶点 0 |
| `gltf.addon` | glTF 插件 | 是 | **PASS** | 0.001 | glTF 插件已启用，版本 (3, 6, 28) |
| `gltf.operators` | glTF operator | 是 | **PASS** | 0.0 | glTF 导入与导出 operator 均存在 |
| `gltf.export_props` | GLB 导出参数兼容性 | 是 | **PASS** | 0.0 | 18 项必需导出参数全部存在 |
| `gltf.roundtrip` | GLB 导出与回导 | 是 | **PASS** | 0.174 | GLB 5340 字节；animations=['Idle']，skins=1，materials=1，节点 ['EnvCheckBody']，顶点属性=完整；回导 objects=[('EnvCheckRig', 'ARMATURE'), ('EnvCheckBody', 'MESH')]，actions=['Idle_EnvCheckRig'] |
| `gltf.draco` | Draco 可用性（可选） | 否 | **PASS** | 0.072 | Draco 压缩可用（仅验证可用性，未决定正式采用） |
| `render.engines` | 渲染引擎枚举 | 否 | **INFO** | 0.0 | 枚举到的渲染引擎：['BLENDER_EEVEE']（实际可用性以渲染测试为准） |
| `render.eevee` | Eevee 后台渲染 | 是 | **PASS** | 3.438 | Eevee 渲染 eevee_front.png：128x128，alpha[0.00,1.00]，rgb_std=0.258，耗时 3.38s；参数 {'taa_render_samples': True, 'use_gtao': True, 'use_soft_shadows': True, 'shadow_cube_size': True} |
| `render.multiview` | 多视角预览渲染 | 是 | **PASS** | 0.491 | 4 个视角渲染完成，不同图像 4/4；front 0.106s/15633B，side 0.107s/15406B，back 0.106s/14827B，iso45 0.105s/15787B |
| `render.workbench` | Workbench 渲染（降级方案） | 否 | **PASS** | 0.662 | Workbench 渲染 64x64，4234B，耗时 0.60s |
| `render.cycles` | Cycles CPU 渲染（备选） | 否 | **PASS** | 0.105 | Cycles CPU 渲染 64x64，5395B，耗时 0.04s |
| `render.gpu_info` | GPU 信息 | 否 | **INFO** | 0.0 | GPU 信息：{'backend': 'OPENGL', 'vendor': 'Intel Inc.', 'renderer': 'Intel Iris Pro OpenGL Engine', 'version': '4.1 INTEL-18.8.16'} |
| `io.blend_roundtrip` | .blend 存取 | 是 | **PASS** | 0.106 | .blend 保存/打开成功，397268 字节；objects=['EnvCheckBlendCube']，materials=['EnvCheckBlendMat'] |
| `project.paths` | 项目路径 | 是 | **PASS** | 0.0 | 项目根目录与关键路径有效：/Users/necklace/work/projects/Mini-games/warring-states-game |
| `io.disk_space` | 磁盘空间 | 否 | **PASS** | 0.0 | 项目所在磁盘剩余 191.1 GB |
| `io.write_permission` | 输出目录写权限 | 是 | **PASS** | 0.001 | 报告目录可写：/Users/necklace/work/projects/Mini-games/warring-states-game/09_Testing/Reports/BlenderEnv/evidence_20261205_200349 |
| `report.write` | 报告写入 | 是 | **PASS** | None | 计划写入 /Users/necklace/work/projects/Mini-games/warring-states-game/09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.json / /Users/necklace/work/projects/Mini-games/warring-states-game/09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md |

## 4. 能力检查结果

- Blender 3.6.22 后台启动与 bpy 脚本执行：**PASS**
- bpy 核心 API：**PASS**
- 自动权重绑定（ARMATURE_AUTO）：**PASS**
- Action 关键帧与 NLA：**PASS**
- GLB 导出（材质/UV/蒙皮/动画）与回导：**PASS**
- Eevee 后台渲染：**PASS**
- 四视角 PNG 预览：**PASS**
- Workbench 降级渲染：**PASS**
- Cycles CPU 备选渲染：**PASS**
- .blend 保存与重新打开：**PASS**
- 报告与证据文件写入：**PASS**

## 5. 已知限制与未验证事项

- 本报告只验证 Blender 3.6.22 自动化所需的技术能力，不代表角色建模、动画质量或 Cocos Creator 集成已经通过。
- gpu.platform 在部分后台环境可能不可用；Eevee 实际渲染测试是图形能力的有效证据。
- 本机为 Intel Iris Pro + macOS 12.7.4，Metal 能力有限并会输出兼容性警告；不得据此推断 Apple Silicon 或新版 GPU 的表现。
- GLB 导出基线参数已在本次检测中实际使用；正式资产导出参数仍需在角色管线中逐项验收。
- Cocos Creator 3.8.6 导入、动画片段命名、材质表现、比例与 45° 镜头可读性未在本次检测中验证。
- 角色造型、面部、盔甲、武器和动作质量不属于环境检测范围。
- 未验证微信小游戏构建、真机性能与包体。

## 6. 证据文件

- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/cycles_smoke.png`（5395 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/eevee_back.png`（14827 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/eevee_front.png`（15633 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/eevee_iso45.png`（15787 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/eevee_side.png`（15406 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/roundtrip_draco.glb`（4148 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/roundtrip_scene.blend`（397268 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/roundtrip_skinned.glb`（5340 字节）
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/workbench_smoke.png`（4234 字节）

## 7. 复现命令

```bash
cd /Users/necklace/work/projects/Mini-games/warring-states-game
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python 07_Development/tools/blender/blender_env_check.py -- \
  --expected-version 3.6.22
```

## 8. 关联文档

- [BLENDER_AUTOMATION_WORKFLOW.md](../../../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)
- [TECH_STACK.md](../../../07_Development/architecture/TECH_STACK.md)
- [TEST_PLAN.md](../../TEST_PLAN.md)
- [DECISIONS.md](../../../00_Project_Management/DECISIONS.md)

## 9. 文档状态

**PASS（环境检测结果）**：本次实际执行通过；结论仅覆盖 Blender 3.6.22 自动化工具层所需的基础技术能力。
