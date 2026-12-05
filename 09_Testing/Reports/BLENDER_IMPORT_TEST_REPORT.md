# BLENDER GLB IMPORT TEST REPORT — Blender 3.6.22 → Cocos Creator 3.8.6

> 文档状态：**DRAFT**（web-mobile 视觉复测已完成；Cocos 编辑器与真机动画评审未完成）
> 测试日期：2026-12-05（视觉复测同日）
> 对应项目版本：`0.4.0` 初次测试；`0.4.1` BUG-002 复测
> 测试对象：`TOOL_TEST_DUMMY` 测试人物 GLB，不是正式角色，不是 `export/` 资产
> 上位文档：[BLENDER_AUTOMATION_WORKFLOW.md](../../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)、[DEMO_A_IMPLEMENTATION.md](../../07_Development/architecture/DEMO_A_IMPLEMENTATION.md)

## 1. 结论

**结构导入与动画片段读取：通过。**
**web-mobile baked 动画视觉复测：通过（2026-12-05，见 5.4）。**
**Cocos 编辑器与微信真机视觉回归：待 T-117，未完成。**

本次验证确认：

- Blender 3.6.22 生成的测试人物 GLB 可以被 Cocos Creator 3.8.6 导入为 `gltf-scene` 预制体。
- 模型、8 个材质、23 根骨骼、1 个 skin 和 6 个动画片段（Idle / Walk / Run / Attack / Hit / Death）均存在。
- 在 Demo A 中通过 URL 覆盖切换到 GLB 预制体后，6 个状态均能播放对应片段，状态时间推进，无缺失片段警告、无运行时错误。
- 关键导入设置：**启用 `promoteSingleRootNode`**。Blender glTF 会在模型根与骨骼之间生成 Armature 包装节点；不提升单根节点时，Cocos 3.8.6 的骨骼动画可能播放时间轴但不驱动蒙皮。启用后，骨骼与网格直接挂在预制体根下，动画路径与 skeleton 路径一致，角色姿态开始产生可见变化。
- 一次性动作在 Cocos 导入设置中改为 **Normal（非循环）**，循环动作保持 Loop。

**未通过/未完成：**

- 初次登记中的“Death 直立/未倒地”经复测修正：Death 数据与播放正常，前半段为朝向 45° 镜头的前倾，轮廓存在前缩；75–100% 可见明显折叠倒地。详见 5.4。
- 视觉动画仍需在 Cocos Creator 编辑器预览与真机/微信环境中人工评审（T-117）；非 baked（实时计算）路径在本资产上不驱动蒙皮，不作为验收依据。
- 未做性能、包体、DrawCall、动画混合、多单位同屏和微信真机测试。
- 本测试不构成正式角色、正式动画或 `export/` 批准。

## 2. 测试环境

| 项目 | 内容 |
| --- | --- |
| 操作系统 | macOS 12.7.4，Intel Iris Pro |
| Blender | 3.6.22（Python 3.10.13） |
| Cocos Creator | 3.8.6（CLI 导入与构建） |
| 构建目标 | `web-mobile`，debug |
| 浏览器 | Playwright Chromium headless shell 1217（SwiftShader WebGL）；另做可见 Chrome 硬件 WebGL 对照 |
| 自动化工具 | `07_Development/tools/BlenderImportSmokeTest.mjs`（Node.js 22+ / CDP） |
| 设计分辨率 | 1280 × 720（Demo-only） |

## 3. 测试资产

| 项目 | 值 |
| --- | --- |
| 源 GLB | [TestDummy_Game_v01.glb](../../07_Development/GameClient/assets/resources/Characters/TestDummy/TestDummy_Game_v01.glb) |
| GLB 大小 | 602,712 字节 |
| GLB 三角面 | 10,898 |
| 网格 / 材质 | 7 个网格 / 8 个材质 |
| 骨骼 / skin | 23 根骨骼 / 1 个 skin |
| 动画片段 | `Attack`、`Death`、`Hit`、`Idle`、`Run`、`Walk`，各 69 条通道 |
| Blender 源（测试输出） | [TestDummy_Character_v01.blend](../../07_Development/tools/blender/tests/output/TestDummy/v01/TestDummy_Character_v01.blend) |
| 证据副本 | [BlenderTestDummy/](BlenderTestDummy/)：GLB、manifest、BuildResult、最终 `.blend`、previews |
| Blender manifest（测试输出） | [TestDummy_Manifest_v01.json](../../07_Development/tools/blender/tests/output/TestDummy/v01/TestDummy_Manifest_v01.json) |
| Cocos prefab 路径 | `Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01` |
| Cocos 导入设置 | `promoteSingleRootNode: true`；Idle/Walk/Run = Loop；Attack/Hit/Death = Normal |

诊断用对照资产（`CocosAnimProbe`、`CocosAnimProbe_Flat`、`TestDummy_SingleMesh`、`TestDummy_Flat`）仅用于定位 Cocos 导入/动画问题，不是正式资源，也不应作为后续生产基准。

## 4. 自动化断言结果

共 **14/14 PASS**（`BlenderImportSmokeTest.mjs`）：

| # | 断言 | 结果 |
| --- | --- | --- |
| 1 | Demo A 就绪 | PASS |
| 2 | GLB 视图被选中（`viewKind = glb`） | PASS |
| 3 | 初始片段为 `Idle` | PASS |
| 4 | 控制台出现 GLB prefab 加载日志 | PASS |
| 5 | Walk 状态播放 `Walk` | PASS |
| 6 | Run 状态播放 `Run` | PASS |
| 7 | Attack 状态播放 `Attack` | PASS |
| 8 | Attack 自动回到 Idle | PASS |
| 9 | Hit 状态播放 `Hit` | PASS |
| 10 | Hit 自动回到 Idle | PASS |
| 11 | Death 状态播放 `Death` | PASS |
| 12 | Death 自动回到 Idle | PASS |
| 13 | 无缺失 GLB 动画片段警告 | PASS |
| 14 | 无运行时错误 | PASS |

补充检查：

- Cocos Creator 3.8.6 CLI 构建成功（`build success`）。
- TypeScript `tsc --noEmit`：0 错误。
- GLB 结构检查：`asset.version = 2.0`，skin、JOINTS_0、WEIGHTS_0、TEXCOORD_0 和 6 个动画均存在，无结构 issue。
- Cocos 运行时确认：`SkeletalAnimation` 组件启用，7 个 `SkinnedMeshRenderer` 均绑定到动画（`animationUsers = 7`），当前 baked state 时间推进。

## 5. 视觉验证与已知问题

### 5.1 已观察到的变化

- Idle：角色直立，长矛竖直；材质与比例在 45° 场景中可读。
- Walk/Run：角色姿态、武器角度和身体倾向产生可见变化；说明骨骼动画已实际驱动蒙皮。
- Death：0–50% 可见朝向镜头的前倾与身体压缩，75–100% 可见明显折叠倒地；与 Blender 预览的倒地方向一致，但 45° 视角下的轮廓可读性一般。详见 5.4。

### 5.2 原未解决项（BUG-002）与复测结论

- 初次登记时认为 Attack 刺击幅度未复现、Death 未倒地。2026-12-05 复测（5.4）确认：Cocos baked 路径的关节数据、帧号和渲染姿态均正常，Attack/Death 与 Blender 预览语义一致；“Death 全程直立”是仅观察 0–50% 前倾姿态造成的误判。
- 原假设“Cocos 3.8.6 对根骨骼/根运动的烘焙处理不同”未被数据支持：Death 的 Spine/Chest 全局矩阵已按层级正确合成并写入关节贴图。
- 仍需 Cocos Creator 编辑器预览、桌面 GPU 和微信真机回归（T-117）；正式动画验收还要求改善 Death 在 45° 镜头下的轮廓可读性。正式角色制作前不得据此宣称动画验收通过。

### 5.3 关键导入设置说明

Blender 的 glTF 导出会在模型根与骨骼/网格之间保留 Armature 对象节点。Cocos 3.8.6 的 glTF 转换器支持 `promoteSingleRootNode`；本项目在 GLB 的 Cocos 导入元数据中启用它后，Armature 包装层被移除，骨骼动画开始实际驱动蒙皮。后续所有 Blender GLB 导入 Cocos 时都应先检查该设置，并确认：

- 预制体根下直接是 `Root` 骨骼与各网格节点，而不是 `TestDummy_Rig` 包装层。
- 动画片段路径以 `Root/...` 开始，与 Skeleton 关节路径一致。
- 一次性动作的 wrapMode 为 Normal，循环动作为 Loop。

### 5.4 BUG-002 复测记录（2026-12-05，web-mobile，baked 路径）

复测目的：区分“Cocos 烘焙数据错误”“采样时间/帧号错误”和“动作本身可读性不足”，确认 Attack/Death 是否真实复现 Blender 数据。

方法：

1. 扩展 `BlenderAnimationDiagnostics.mjs`：支持精确时间采样（`state.time` + `speed=0` + `sample()`）、正常速度播放采样，以及从 `BakedSkinningModel._jointsMedium` 读取 Cocos 端实际使用的每帧关节全局矩阵与当前帧号。
2. 对 Death 在 0/25/50/75/100% 采样并与 Blender `Death_f016/f028/f045` 预览对照；对 Attack 在 50% 采样并与 `Attack_f015` 对照。
3. 重跑 `BlenderImportSmokeTest.mjs` 结构回归，14/14 断言保持 PASS。

关键结果：

| 检查项 | 结果 |
| --- | --- |
| Death Spine 关节曲线 | 46 帧；frame 0 单位矩阵，frame 23 约 -70.4°，frame 45 约 -105°（绕 X） |
| Death Chest 关节曲线 | 包含 Spine 传递的父级旋转，说明烘焙按层级合成全局矩阵 |
| 采样帧号 | t=0.75 → frame 23；t=1.5 → frame 45，与 `state.time` 一致 |
| Death 渲染 | 0–50% 前倾/压缩，75–100% 明显折叠倒地；与 Blender 预览方向、幅度一致 |
| Attack 渲染 | 50% 呈弓步刺击，与 `Attack_f015` 预览一致 |
| 结构回归 | 14/14 PASS |

证据目录：[BlenderBakedDiag/](BlenderBakedDiag/)（baked 精确采样、nonbaked 对照、playback 截图与 diagnostics JSON）。关节级 Probe 诊断保留在 [BlenderJointProbes/](BlenderJointProbes/)，用于记录排查过程；probe 截图受 headless 渲染与运行时采样影响，不能单独作为关节映射结论，最终以关节矩阵直读结果为准。

结论与残余项：

- BUG-002 的技术根因已排除：Cocos 3.8.6 默认 baked 路径能正确读取并播放该 GLB 的 Attack/Death 数据。
- 非 baked（运行时 `useBakedAnimation = false`）路径在本 glTF 导入资产上不驱动蒙皮，当前不作为验收或生产路径；正式角色阶段若需要动画混合/实时计算，必须单独验证。
- Death 朝镜头前倾，45° 等距视角下轮廓可读性一般；属于动作设计/镜头可读性问题，需在正式动画规范中处理。
- 仍需 T-117 的 Cocos 编辑器预览、桌面 GPU 与微信真机回归。

## 6. 证据

### 6.1 Cocos 截图

以下截图来自 `BlenderImportSmokeTest.mjs` 的 headless SwiftShader 运行，保存在 `09_Testing/Reports/BlenderImport/`：

- [BlenderImport_Idle_v01.png](BlenderImport/BlenderImport_Idle_v01.png)
- [BlenderImport_Walk_v01.png](BlenderImport/BlenderImport_Walk_v01.png)
- [BlenderImport_Run_v01.png](BlenderImport/BlenderImport_Run_v01.png)
- [BlenderImport_Attack_v01.png](BlenderImport/BlenderImport_Attack_v01.png)
- [BlenderImport_Hit_v01.png](BlenderImport/BlenderImport_Hit_v01.png)
- [BlenderImport_Death_v01.png](BlenderImport/BlenderImport_Death_v01.png)

### 6.2 Blender 预览对照

源资产预览保存在 `07_Development/tools/blender/tests/output/TestDummy/v01/previews/`，并已复制到 [BlenderTestDummy/previews/](BlenderTestDummy/previews/)：

- `TestDummy_Front_v01.png`、`TestDummy_Right_v01.png`、`TestDummy_Back_v01.png`、`TestDummy_Left_v01.png`、`TestDummy_Iso45_v01.png`
- `TestDummy_GameView_v01.png`
- `TestDummy_Attack_f001/f008/f015/f022_v01.png`
- `TestDummy_Death_f001/f016/f028/f045_v01.png`

### 6.3 测试人物证据副本

`09_Testing/Reports/BlenderTestDummy/` 保存本次最终测试人物的可追溯副本：

- `TestDummy_Game_v01.glb`、`TestDummy_Manifest_v01.json`、`TestDummy_BuildResult_v01.json`
- `TestDummy_Character_v01.blend`（最终含骨骼/动画源文件）
- `previews/`（四视角、45°、game view、Attack/Death 关键帧）

`tests/output/` 中的 blockout/model/rig 阶段文件可由 `build-test-character` 重新生成，未全部复制。

### 6.4 动画诊断证据（2026-12-05）

- [BUG002_RETEST_EVIDENCE.md](BlenderBakedDiag/BUG002_RETEST_EVIDENCE.md)：复测目的、命令、关键数据与结论。
- [BlenderBakedDiag/baked/](BlenderBakedDiag/baked/)：Death 0/25/50/75/100% 与 Attack 50% 精确时间截图及 `diagnostics_baked.json`（含每帧关节矩阵、帧号、曲线信息）。
- [BlenderBakedDiag/nonbaked/](BlenderBakedDiag/nonbaked/)：非 baked 路径对照截图。
- [BlenderBakedDiag/playback-baked/](BlenderBakedDiag/playback-baked/)：正常速度播放截图（headless SwiftShader 下截图耗时会影响墙钟时间，仅作辅助）。
- [BlenderAnimationDiagnostics/](BlenderAnimationDiagnostics/)：初轮诊断截图（其中“Death 直立”的解读已在 5.4 修正，保留用于追溯）。
- [BlenderJointProbes/](BlenderJointProbes/)：单关节 Probe 排查记录（过程证据，结论以关节矩阵直读为准）。

## 7. 复现步骤

```bash
# 1) Blender 环境检测
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_env_check.py -- \
  --expected-version 3.6.22

# 2) 构建测试人物（含 blockout/model/rig/animations/previews/GLB）
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_cli.py -- \
  build-test-character --stage all --force

# 3) 将测试 GLB 复制到 Demo A 测试资源目录（Demo-only）
cp 07_Development/tools/blender/tests/output/TestDummy/v01/TestDummy_Game_v01.glb \
  07_Development/GameClient/assets/resources/Characters/TestDummy/

# 4) 让 Cocos 首次导入生成 .glb.meta，然后应用必需设置：
python3 07_Development/tools/blender/apply_cocos_import_settings.py \
  --meta 07_Development/GameClient/assets/resources/Characters/TestDummy/TestDummy_Game_v01.glb.meta
#    该脚本设置 promoteSingleRootNode=true，
#    Idle/Walk/Run = Loop，Attack/Hit/Death = Normal；
#    然后构建 web-mobile
"/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/MacOS/CocosCreator" \
  --project "$PWD/07_Development/GameClient" --build "platform=web-mobile;debug=true"

# 5) 启动静态服务器并运行 GLB 导入测试
07_Development/tools/serve_web_mobile.sh
# 另开终端：
node 07_Development/tools/BlenderImportSmokeTest.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/BlenderImport
```

## 8. 未覆盖范围

- 正式美术审核、正式角色设计、正式动画评审。
- Cocos Creator 编辑器预览（人工）与真机/微信小游戏运行。
- 多单位同屏、动画混合、状态机、性能、包体、DrawCall。
- 微信开发者工具导入、触摸、安全区、音频、生命周期。
- 正式 `export/` 交付与任何“已批准”资产状态。

## 9. 关联文档

- [BUGS.md](../BUGS.md) BUG-002
- [TEST_PLAN.md](../TEST_PLAN.md)
- [BLENDER_AUTOMATION_WORKFLOW.md](../../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)
- [DEMO_A_IMPLEMENTATION.md](../../07_Development/architecture/DEMO_A_IMPLEMENTATION.md)
- [ANIMATION_GUIDELINES.md](../../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [VISUAL_GUIDELINES.md](../../02_World_And_Art/VISUAL_GUIDELINES.md)

## 10. 文档状态

**DRAFT（结构验证与 web-mobile baked 视觉复测通过；编辑器/真机评审未完成）**：GLB 导入、材质/骨骼/动画资产读取、6 个片段播放和状态切换、Attack/Death 的关节数据与姿态对照均已实际验证；`promoteSingleRootNode` 与一次性动作 wrapMode 是必需设置。Cocos 编辑器预览、桌面 GPU 与微信真机回归仍待 T-117；Death 在 45° 镜头下的轮廓可读性属于正式动画设计待改进项。本报告不表示正式角色或动画已经通过验收。
