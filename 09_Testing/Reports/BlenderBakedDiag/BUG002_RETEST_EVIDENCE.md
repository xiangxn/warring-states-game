# BUG-002 复测证据 — Cocos 3.8.6 baked 骨骼动画

> 文档状态：**DRAFT**
> 复测日期：2026-12-05
> 项目版本：`0.4.1`
> 测试对象：`TOOL_TEST_DUMMY` 测试人物 GLB（非正式角色）
> 关联缺陷：[BUGS.md](../../BUGS.md) BUG-002
> 关联报告：[BLENDER_IMPORT_TEST_REPORT.md](../BLENDER_IMPORT_TEST_REPORT.md) 5.4 节
> 上位流程：[BLENDER_AUTOMATION_WORKFLOW.md](../../../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)

## 1. 用途

保存 BUG-002 复测的截图与运行时数据，用于回答三个问题：

1. Cocos 烘焙管线是否生成了正确的逐帧关节全局矩阵。
2. 播放时使用的帧号是否与采样时间一致。
3. 渲染出的 Attack/Death 姿态是否与 Blender 预览语义一致。

## 2. 目录

| 目录/文件 | 内容 |
| --- | --- |
| `baked/` | 精确时间采样：Death 0/25/50/75/100%，Attack 50%；`diagnostics_baked.json` |
| `nonbaked/` | 非 baked 路径对照：Death 0/25/50/75/100% |
| `playback-baked/` | 正常速度播放截图与 `diagnostics_playback-baked.json`（headless 截图耗时会影响墙钟时间，仅作辅助） |

## 3. 复现命令

```bash
# 精确时间采样（推荐）
DEMO_CLIPS='{"Death":{"duration":1.5,"fractions":[0,0.25,0.5,0.75,1.0]},"Attack":{"duration":1.0,"fractions":[0.5]}}' \
DEMO_A_OUT=09_Testing/Reports/BlenderBakedDiag \
node 07_Development/tools/BlenderAnimationDiagnostics.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/BlenderBakedDiag

# 正常速度播放（辅助）
DEMO_PLAYBACK=1 DEMO_CLIPS='{"Death":{"duration":1.5,"fractions":[0.2,0.5,0.75,1.0]}}' \
node 07_Development/tools/BlenderAnimationDiagnostics.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/BlenderBakedDiag
```

前置：Cocos 3.8.6 `web-mobile` debug 构建已启动在 `127.0.0.1:8123`，URL 使用 `?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01`。

## 4. 关键数据

`diagnostics_baked.json` 中 `viewDebug.bakedModel` 直读 Cocos 运行时关节贴图：

- Death Spine（`Root/Hips/Spine`）`curveData` 46 帧：
  - frame 0：单位矩阵。
  - frame 23（t=0.75）：约 -70.4°（绕 X）。
  - frame 45（t=1.5）：约 -105°（绕 X）。
- Death Chest（`Root/Hips/Spine/Chest`）包含由 Spine 传递的父级旋转，说明烘焙按层级合成全局矩阵。
- `animInfo.data[0]` 帧号与 `state.time` 一致：0.75 → 23，1.5 → 45。
- Attack Chest/UpperArm 曲线在 50% 时包含弓步/刺击旋转，与 Blender `Attack_f015` 预览一致。

## 5. 结论

- baked 路径的关节数据、帧号与渲染姿态均正确；BUG-002 技术根因排除，状态标记 FIXED（web-mobile debug）。
- 非 baked（运行时 `useBakedAnimation=false`）路径在本 glTF 资产上不驱动蒙皮，不作为验收依据。
- 仍需 Cocos Creator 编辑器预览、桌面 GPU 与微信真机回归（T-117）。
- Death 朝镜头前倾，在 45° 等距视角下轮廓可读性一般；属于正式动画设计待改进项，不是导入/烘焙缺陷。

## 6. 文档状态

**DRAFT**：证据由实际运行生成，可复现；仅覆盖本地 macOS + Cocos 3.8.6 `web-mobile` debug + baked 路径，不代表编辑器、真机或正式动画验收。
