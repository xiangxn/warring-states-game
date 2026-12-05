# BUGS — 缺陷记录

> 文档状态：**DRAFT**
> 最后更新：2026-12-05

## 1. 文档用途

记录游戏开发阶段的缺陷、复现条件、修复状态和验证结果。当前有一个 Demo A 技术验证构建和 Blender 测试人物 GLB 导入验证；BUG-001（实时阴影）仍未关闭，BUG-002（Cocos 骨骼动画视觉表现）已在 web-mobile debug 构建中完成修复与回归，Cocos 编辑器与微信真机回归待 T-117。尚未进行正式游戏功能测试。

## 2. 当前缺陷汇总

| 指标 | 数量 |
| --- | --- |
| 已知未关闭缺陷 | 1 |
| 已修复待验证缺陷 | 1 |
| 已关闭缺陷 | 0 |
| 已登记但未复现缺陷 | 0 |

**说明**：上述数量只反映当前已执行的技术验证范围；玩法、正式动画、微信平台和真机测试尚未执行，不能据此认为游戏质量已经通过验证。

## 3. 缺陷记录格式

每条缺陷应包含：

- 缺陷编号。
- 标题。
- 严重程度。
- 状态。
- 影响版本/构建号。
- 复现环境。
- 前置条件。
- 复现步骤。
- 实际结果。
- 预期结果。
- 影响范围。
- 关联需求或文档。
- 负责人（如适用）。
- 修复版本与回归结果。

## 4. 状态约定

| 状态 | 含义 |
| --- | --- |
| `NEW` | 新登记，尚未分诊 |
| `TRIAGED` | 已确认并评估影响 |
| `IN_PROGRESS` | 正在处理 |
| `FIXED` | 已提交修复，待验证 |
| `VERIFIED` | 已通过回归验证 |
| `CLOSED` | 已关闭 |
| `REOPENED` | 验证失败或问题复现 |

严重程度分级与响应时间尚未确认，应在有可运行版本前补充。

## 5. 未关闭与待验证缺陷

### BUG-001 — Demo A 实时阴影贴图未产生可辨识投影

- 严重程度：待定义（技术验证阻塞项，不阻塞 Demo A 其余验收）
- 状态：TRIAGED
- 影响版本/构建：项目 `0.2.1`（Demo A 工程自 `0.2.0` 起未变），本地 `web-mobile` debug 构建
- 复现环境：Cocos Creator 3.8.6 + Builtin pipeline + Headless Chromium 1217（SwiftShader）；测试见 [DEMO_A_TEST_REPORT.md](Reports/DEMO_A_TEST_REPORT.md)
- 前置条件：Demo A 场景加载；`shadowMode = "shadowMap"`
- 复现步骤：
  1. 构建并启动 Demo A 的 `web-mobile` 产物。
  2. 检查运行时 `light.shadowEnabled = true`、`scene.globals.shadows.type = ShadowMap`、地面 `MeshRenderer.receiveShadow = ON`。
  3. 观察角色、石块、旗杆与地面接触区域。
- 实际结果：未见可辨识的实时方向光投影阴影；角色脚下只能看到程序化 blob contact shadow。
- 预期结果：角色和场景物件在地面产生与主光源方向一致的柔和阴影，阴影不过黑。
- 影响范围：Demo A 场景接地感与光照验证；不影响相机控制、角色状态、UI 或构建。
- 关联文档：[DEMO_A_IMPLEMENTATION.md](../07_Development/architecture/DEMO_A_IMPLEMENTATION.md)
- 修复记录：尚未修复。已确认运行时阴影参数和接收/投射标志已设置，根因未定位；需在编辑器、普通桌面 GPU 和微信真机分别复测，排除 headless SwiftShader 或 Builtin pipeline 阴影配置因素。
- 回归结果：未修复，无回归。

### BUG-002 — Cocos 3.8.6 中测试人物 GLB 的 Attack/Death 视觉表现与 Blender 预览不一致

- 严重程度：待定义（动画管线验收阻塞项；不阻塞 GLB 结构导入）
- 状态：FIXED（web-mobile debug 构建已回归；Cocos 编辑器与微信真机回归待 T-117）
- 影响版本/构建：项目 `0.4.0`；Blender 3.6.22 测试人物 GLB；本地 Cocos 3.8.6 `web-mobile` debug 构建
- 复现环境：Cocos Creator 3.8.6 + Builtin/custom pipeline；Playwright Chromium headless shell（SwiftShader）和可见 Chrome 硬件 WebGL 均复现；测试见 [BLENDER_IMPORT_TEST_REPORT.md](Reports/BLENDER_IMPORT_TEST_REPORT.md)
- 前置条件：
  1. GLB 导入设置启用 `promoteSingleRootNode`，否则骨骼动画可能完全不定型。
  2. Demo A 通过 `?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01` 加载测试 GLB。
  3. 动画片段已导入，Idle/Walk/Run 为 Loop，Attack/Hit/Death 为 Normal。
- 复现步骤：
  1. 构建测试人物并复制 GLB 到 `GameClient/assets/resources/Characters/TestDummy/`。
  2. Cocos 构建 `web-mobile`，启动静态服务器。
  3. 运行 `BlenderImportSmokeTest.mjs`，分别触发 Attack 和 Death。
  4. 对比 `09_Testing/Reports/BlenderImport/` 截图与 `tools/blender/tests/output/TestDummy/v01/previews/` 的 Blender 预览。
- 实际结果：
  - 6 个动画片段均被读取和播放，状态时间推进，7 个 SkinnedMeshRenderer 已绑定，无缺失片段/运行时错误。
  - Run/Walk 能看到姿态变化；Attack 的刺击幅度与 Death 的倒地轮廓没有达到 Blender 预览效果；Death 截图中的身体折叠可读性不足。
- 预期结果：Cocos 中应能清楚看到 Attack 的蓄势/刺击/回收和 Death 的失稳/倒地，且与 Blender 预览的姿态语义一致。
- 影响范围：动画管线视觉验收、正式角色动作设计；不影响 GLB 结构、材质、骨骼和片段命名。
- 关联文档：[BLENDER_IMPORT_TEST_REPORT.md](Reports/BLENDER_IMPORT_TEST_REPORT.md)、[ANIMATION_GUIDELINES.md](../02_World_And_Art/ANIMATION_GUIDELINES.md)、[BLENDER_AUTOMATION_WORKFLOW.md](../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)
- 修复记录：部分缓解。启用 `promoteSingleRootNode` 后动画开始驱动蒙皮；将一次性动作改为 Normal 避免提前循环；Death 从依赖 Hips/根骨骼改为由 Spine/Chest/腿部驱动。2026-12-05 复测确认这些处理已使 baked 路径与 Blender 数据一致，技术根因排除；详见下方复测记录。
- 回归结果：结构断言 14/14 仍通过；2026-12-05 web-mobile baked 视觉复测通过；Cocos 编辑器/真机回归待 T-117。
- 复测记录（2026-12-05，web-mobile debug，baked 路径）：
  - 方法：在 `BlenderAnimationDiagnostics.mjs` 中新增精确时间采样与运行时烘焙关节数据读取（`BakedSkinningModel._jointsMedium.animInfos[...].curveData`），直接检查 Cocos 端每帧关节全局矩阵，并与 Blender 预览对照。证据见 [BlenderBakedDiag/](Reports/BlenderBakedDiag/) 与 [复测证据说明](Reports/BlenderBakedDiag/BUG002_RETEST_EVIDENCE.md)。
  - 数据：Death 的 Spine 曲线共 46 帧；第 0 帧为单位矩阵，第 23 帧约为 -70.4°（绕 X），第 45 帧为 -105°；Chest 曲线包含由 Spine 传递的父级旋转，说明烘焙管线按层级正确合成全局矩阵。采样时 `animInfo.data[0]` 与 `state.time` 对应的帧号一致（t=0.75 → frame 23，t=1.5 → frame 45）。
  - 表现：Death 在 0/25/50/75/100% 精确时间截图呈渐进前倾/折叠，100% 时头部压向胸前，与 Blender `Death_f016/f028/f045` 预览语义一致；Attack 在 50% 呈弓步刺击，与 `Attack_f015` 预览一致。
  - 修正：此前“Death 全程直立”的判断不成立。Death 前半段是朝 45° 镜头方向的前倾，存在前缩，单看 0–50% 容易误读为直立；75–100% 的倒地折叠实际存在。根因不是关节数据或 Cocos 烘焙映射丢失；在开启 `promoteSingleRootNode`、一次性动作设为 Normal、Death 改由 Spine/Chest/腿驱动后，最终表现已与 Blender 数据一致。
  - 已知限制：运行时把 `useBakedAnimation` 切换为 `false` 的实时计算路径在本 glTF 导入资产上不驱动蒙皮（截图保持静止）。当前 Demo A 与正式接入均使用默认 baked 路径；非 baked 路径不作为验收依据，需在正式角色阶段单独评估。
  - 残余质量项：Death 的前倾倒地朝向镜头，在 45° 等距视角下轮廓可读性一般；这是动作设计与镜头可读性问题，不是导入/烘焙缺陷，留给正式动画规范（[ANIMATION_GUIDELINES.md](../02_World_And_Art/ANIMATION_GUIDELINES.md)）处理。
  - 修复版本/构建：项目 `0.4.1`；Cocos Creator 3.8.6 `web-mobile` debug；仍待 T-117 的编辑器预览、桌面 GPU 与微信真机回归。

## 6. 已修复/已关闭缺陷

当前没有已关闭（`CLOSED`）的缺陷。BUG-002 状态为 `FIXED`，仍保留在第 5 节等待 T-117 的编辑器/真机回归验证；验证通过后再移入本节并标记 `VERIFIED`/`CLOSED`。

## 7. 记录模板

```markdown
### BUG-XXX — 标题

- 严重程度：待定义
- 状态：NEW
- 影响版本/构建：
- 复现环境：
- 前置条件：
- 复现步骤：
  1.
- 实际结果：
- 预期结果：
- 影响范围：
- 关联文档：
- 修复记录：
- 回归结果：
```

## 8. 处理原则

- 未确认设计引起的问题先作为设计问题处理，不擅自创造规则修复。
- 视觉和动画缺陷必须记录，不得因为属于“表现层”而忽略。
- 修复后需要回归验证，不能只凭提交说明关闭缺陷。
- 不删除历史缺陷；错误登记应标记为关闭并说明原因。
- 不以降低测试范围的方式让缺陷数量看起来更少。

## 9. 关联文档

- [TEST_PLAN.md](TEST_PLAN.md)
- [ANIMATION_GUIDELINES.md](../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [WORKFLOW.md](../00_Project_Management/WORKFLOW.md)
- [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)
- [Reports/](Reports/)

## 10. 文档状态

**DRAFT**：缺陷记录机制已建立；BUG-001 仍未关闭；BUG-002 已在 web-mobile debug 构建中修复并回归，等待 Cocos 编辑器与微信真机复测（T-117）。其余游戏功能尚未进入测试，缺陷数据不完整。
