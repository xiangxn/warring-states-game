---
name: blender-automation
description: "warring-states-game 项目专属的 Blender 3.6.22 自动化 3D 资产工作流。用于通过 bpy 命令行完成场景/网格、材质、骨骼蒙皮、Action 动画、多视角预览、GLB 导出、质量检查，以及 Cocos Creator 3.8.6 的 GLB 导入验证。当用户提到 Blender 3.6.22、bpy、blender_cli、程序化角色/场景、骨骼动画、GLB 导出、Blender 预览、Cocos 模型导入或本项目 3D 资产管线时使用。"
license: "Project-internal (warring-states-game)"
compatibility: "Blender 3.6.22 at /Applications/Blender.app/Contents/MacOS/Blender; macOS Intel; no third-party Blender addons. Blender 4.x/5.x APIs are out of scope."
allowed-tools: Read Write Edit Bash Glob Grep
metadata:
  author: warring-states-game
  version: "1.0.0"
  scope: "Blender 3.6.22, GLB/glTF 2.0, Cocos Creator 3.8.6"
---

# Blender 3.6.22 自动化资产技能

本技能是项目 3D 资产工作的**入口与规范**。底层能力已经实现在
`07_Development/tools/blender/`；本技能负责调用这些工具、按阶段推进并执行质量门禁，
**不要在本技能中重新实现建模/导出代码**。

## 何时使用

适用：

- 使用 Blender 3.6.22 创建或修改角色/场景/材质/骨骼/动画资产。
- 运行或扩展 `blender_env_check.py`、`blender_cli.py` 或 `core/` 工具。
- 生成预览图、检查 GLB、导出测试资产、准备 Cocos 导入验证。
- 排查 Blender 3.6.22 与 Blender 4.x/5.x API 差异、GLB 导出或 Cocos 骨骼动画问题。

不适用：

- 正式游戏逻辑、Cocos TypeScript 业务代码（使用 `cocos-creator` 技能）。
- 正式角色设计/美术批准（必须走项目设计审核）。
- 未经用户授权创建新引擎工程、安装依赖或引入第三方 Blender 插件。

## 强制前置

1. 阅读项目 [CLAUDE.md](../../../CLAUDE.md) 和
   [BLENDER_AUTOMATION_WORKFLOW.md](../../../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)。
2. 阅读 [BLENDER_TOOLS_USAGE.md](../../../07_Development/tools/blender/BLENDER_TOOLS_USAGE.md)。
3. 运行环境检测；必需检查失败时停止：

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_env_check.py -- \
  --expected-version 3.6.22
```

4. 确认当前任务属于已登记范围；正式角色仍需 `CHARACTER_SPEC.md` 批准和用户启动指令。

## 工具调用

### 构建测试人物

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_cli.py -- \
  build-test-character --stage <blockout|model|rig|animations|all> --force
```

- 默认输出 `07_Development/tools/blender/tests/output/TestDummy/v01/`。
- `tests/output/` 是测试产物，不是正式资产。
- 不覆盖已有文件，除非显式 `--force`；正式目录不由本命令写入。

### 检查 GLB

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_cli.py -- \
  inspect-glb --glb <path.glb> --result-json <out.json>
```

### 工具自测

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/tests/run_smoke_tests.py -- /tmp/ws_smoke
```

## 3.6.22 API 边界

- 只用 bpy、bmesh、mathutils、bpy_extras 和 Python 标准库；numpy 作为 Blender 自带依赖。
- **禁止**使用 Blender 4.x/5.x 专属 API。已确认真实差异示例：
  - 3.6.22 使用 **Bone Layers**；`Bone Collections`（4.x）不存在。
  - 不假设 4.x 的 glTF 导出参数存在；以 `blender_env_check.py` 和操作符检查为准。
- 新增 API 用法必须先在 3.6.22 后台实际执行，再写入工具/规范。
- 不安装第三方 Blender 插件或依赖未验证的脚本。

## 资产阶段与门禁

```text
Spec（数据驱动，标记 DRAFT/PROVISIONAL）
  → Blockout（比例/轮廓/45° 可读性）
  → Model（细节/部件/UV/法线）
  → Materials（干净色块/材质区分）
  → Rig（骨架/蒙皮/权重/武器挂点）
  → Animations（Idle/Walk/Run/Attack/Hit/Death）
  → Previews（多视角/45° 关键帧）
  → GLB + Manifest + 结构检查
  → Cocos 导入验证
  → 人工视觉/动画评审 → 批准 → 才可进入 export/
```

强制规则：

- 不得一次性生成完整正式角色；未通过上一阶段门禁不得进入下一阶段。
- 自动检查只证明结构存在，不能代替视觉、动画、Cocos 集成与真机审核。
- 未审核资源不得放入 `03_Characters/.../export/`。
- 源 `.blend`、预览、GLB、manifest、结果 JSON 必须可追溯；不覆盖历史版本。

## 建模与材质要点

- Q 版比例、头部略大、轮廓清楚；测试人物与正式角色都必须有正/侧/背/45° 结构。
- 硬表面（头盔、护甲、武器）优先刚性绑定；软体使用自动权重并清理。
- 每个顶点最多 4 个影响；0 个未加权顶点；不缩放骨骼。
- 材质使用 Principled BSDF；干净色块；不堆叠写实噪点/复杂纹饰。
- 角色面向 Blender -Y，脚底在 (0,0,0)，+Z 向上；最终以 Cocos 实际镜头复测。

## 骨骼/动画要点

- 骨骼命名、层级、挂点在测试人物中先固化，再复用到正式兵种。
- 武器通过 `WeaponSocket`（父级 `Hand.R`）绑定；攻击动作检查握持/穿插。
- 每个基础角色至少 Idle、Walk/Run、Attack、Hit、Death；测试人物当前为六动作。
- 循环动作首尾一致；一次性动作不循环（Cocos 导入设置 wrapMode=Normal）。
- 动作必须有预备、发力、命中、收势；死亡要有失稳/倒地可读性。
- 导出的 GLB 动画片段名必须与状态映射一致；不得把伤害判定写进模型资产。

## Cocos 3.8.6 导入（重要）

Blender glTF 会生成 Armature 包装节点；Cocos 3.8.6 必须启用：

1. **Promote Single Root Node = 开启**（GLB `.meta` 的 `userData.promoteSingleRootNode: true`）。
   - 否则可能“动画时间轴在跑但蒙皮不动”。
   - 启用后预制体根下应直接是 `Root` 与各网格节点，无 `TestDummy_Rig` 包装层。
2. **Idle/Walk/Run = Loop；Attack/Hit/Death = Normal**。
   - 可用 `python3 07_Development/tools/blender/apply_cocos_import_settings.py --meta <glb.meta>` 重复应用这两项设置。
3. 导入后检查：Skeleton 关节 23、动画片段 6、SkinnedMeshRenderer 绑定数、clip 名称。
4. 运行 `07_Development/tools/BlenderImportSmokeTest.mjs`，结构断言必须全过。
5. **Baked 动画检索要点**：Cocos 默认 baked 路径可正常播放该 GLB 的 Attack/Death（2026-12-05 直读关节矩阵与精确时间截图验证，BUG-002 FIXED）。
   - 非 baked（运行时 `useBakedAnimation=false`）在本 glTF 导入资产上不驱动蒙皮；不得把非 baked 结果当作验收依据。
   - 排查顺序：先看 `BakedSkinningModel._jointsMedium.animInfos[...].curveData` 与 `animInfo.data[0]` 帧号，再用 `BlenderAnimationDiagnostics.mjs` 精确时间采样截图；不要只凭“看起来直立”判断。
   - 仍需 Cocos 编辑器预览、桌面 GPU 和微信真机人工回归（T-117）；不得以结构断言通过宣称正式动画验收通过。

## 质量检查清单

结构（自动）：

- [ ] Blender 3.6.22 环境检测通过。
- [ ] 对象命名/集合/原点/朝向/脚底接地。
- [ ] 三角面、材质数、UV、法线、非流形/重叠面（可检测部分）。
- [ ] 骨骼命名/层级、武器挂点、未加权顶点=0、每顶点影响≤4。
- [ ] Action 名称/帧范围/循环闭合/根位移/NaN/无缩放曲线。
- [ ] GLB：asset 2.0、skin、JOINTS/WEIGHTS、材质、6 片段、名称正确。
- [ ] manifest/结果 JSON/日志/预览齐全。

视觉/动画（人工）：

- [ ] 正/侧/背/45° 轮廓与结构完整。
- [ ] 面部、手部、武器、装备可读，无穿插。
- [ ] Idle/Run/Attack/Hit/Death 在 45° 与小屏下可读。
- [ ] 动作有重心/节奏，武器不脱手，死亡不血腥。
- [ ] Cocos 中材质、比例、朝向、片段和变形正确。
- [ ] 未验证项如实记录（BUGS/TEST_PLAN）。

## 输出与命名

- 角色资源：`03_Characters/<Category>/<Role>/` 下的 `model/`、`animations/`、`export/`。
- 测试输出：`07_Development/tools/blender/tests/output/<Asset>/<version>/`（gitignored）。
- 预览图：`角色名_视角_版本号.png`、`角色名_动作_f###_版本号.png`。
- GLB：`角色名_Game_版本号.glb`；manifest 同步版本。
- 禁止 `final`、`最终版`、`改好的` 等命名。

## 参考

- [BLENDER_AUTOMATION_WORKFLOW.md](../../../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)
- [BLENDER_TOOLS_USAGE.md](../../../07_Development/tools/blender/BLENDER_TOOLS_USAGE.md)
- [BLENDER_IMPORT_TEST_REPORT.md](../../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)
- [BLENDER_ENV_CHECK_20261205_200349.md](../../../09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md)
- [CHARACTER_STYLE.md](../../../02_World_And_Art/CHARACTER_STYLE.md)
- [ANIMATION_GUIDELINES.md](../../../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [VISUAL_GUIDELINES.md](../../../02_World_And_Art/VISUAL_GUIDELINES.md)
- [BUGS.md](../../../09_Testing/BUGS.md)（BUG-002）
