# 单关节 Probe 诊断证据 — BUG-002 排查过程

> 文档状态：**DRAFT**
> 日期：2026-12-05
> 关联缺陷：[BUGS.md](../../BUGS.md) BUG-002
> 关联报告：[BLENDER_IMPORT_TEST_REPORT.md](../BLENDER_IMPORT_TEST_REPORT.md)
> 最终结论依据：[BlenderBakedDiag/BUG002_RETEST_EVIDENCE.md](../BlenderBakedDiag/BUG002_RETEST_EVIDENCE.md)

## 1. 用途

记录 BUG-002 排查期间用单关节极限旋转 Probe 判断 Cocos 是否应用特定关节（Root/Hips/Spine/Chest/UpperArm.R/WeaponSocket/UpperLeg.L）的过程。本目录是过程证据，不是最终结论。

## 2. 产物

- `baked/`：7 个 Probe 在 50% 时间点的 headless 截图与 `diagnostics_baked.json`。
- Probe GLB：`07_Development/GameClient/assets/resources/Characters/TestDummyProbes/TestDummy_Probes.glb`（Demo-only 诊断资产）。

Probe 生成方式：从 `TestDummy_Character_v01.blend` 为每根目标骨骼创建 0° → -90° → 0° 的 1 秒 Action，导出为单独 GLB；Cocos 侧逐个播放并采样 50%。

## 3. 局限

headless SwiftShader 渲染、截图耗时、精确时间采样与关节贴图上传时序都会影响截图，因此 Probe 截图不能单独用于判断关节映射。排查中一度据此推测“Hips/Spine 未应用”，但该推测后来被运行时关节矩阵直读否定。

## 4. 结论

最终结论以 `diagnostics_baked.json` 中 Cocos 实际使用的逐关节 `curveData`、帧号和渲染姿态为准：Death/Attack 的 baked 数据与 Blender 预览一致，BUG-002 技术根因排除。本目录仅保留用于追溯排查路径，不作为验收或生产依据。

## 5. 文档状态

**DRAFT**：过程证据；不构成关节映射或动画验收结论。
