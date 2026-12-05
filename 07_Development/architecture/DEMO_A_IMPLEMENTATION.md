# DEMO A — 基础场景与运行环境实施记录

> 文档状态：**DRAFT**
> 最后更新：2026-12-05
> 文档性质：技术验证实施记录，不是已批准的游戏架构、镜头规范或美术规范
> 上位基准：[PROJECT_WORLD_AND_ART_BIBLE.md](../../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)（V1.0）
> 技术依据：[TECH_STACK.md](TECH_STACK.md)

## 1. 用途与边界

本文记录 Demo A 实际建立的可运行 Cocos Creator 工程、场景组织、摄像机、灯光、材质、测试 UI 和正式角色接入预留。

Demo A 只回答“技术环境能否跑起来”。它**不**包含战斗系统、敌人 AI、关卡流程、数值、经济、正式角色模型、正式动画或最终 UI。所有场景、颜色和镜头数值均属于 **Demo-only 测试输入**，不得视为已确认的游戏规格。

## 2. 工程路径与运行方式

| 项目 | 路径 |
| --- | --- |
| Cocos Creator 工程根目录 | `07_Development/GameClient/` |
| 启动场景 | `07_Development/GameClient/assets/Scenes/DemoA.scene` |
| Demo 配置 | `07_Development/GameClient/assets/resources/DemoA/DemoAConfig.json` |
| 运行时可调材质基底 | `07_Development/GameClient/assets/Materials/DemoBase.mtl` |
| TypeScript 源码 | `07_Development/GameClient/assets/Scripts/` |
| 本地 web-mobile 构建产物 | `07_Development/GameClient/build/web-mobile/`（生成目录，不纳入版本管理） |
| 测试报告 | `09_Testing/Reports/DEMO_A_TEST_REPORT.md` |
| 测试截图 | `09_Testing/Reports/DemoA/` |
| 浏览器冒烟工具 | `07_Development/tools/DemoASmokeTest.mjs` |

工程使用 **Cocos Creator 3.8.6**（3.8 LTS 系列的当前安装补丁版本），TypeScript 严格模式，项目设计分辨率暂定 `1280×720`（测试设置，最终横竖屏未确认）。

### 2.1 构建与预览

```bash
cd 07_Development/GameClient

# 1) 类型检查（使用 Cocos 自带 TypeScript 编译器）
node "/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/Resources/app.asar.unpacked/node_modules/typescript/bin/tsc" \
  --noEmit -p tsconfig.json

# 2) CLI 构建 web-mobile
"/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/MacOS/CocosCreator" \
  --project "$PWD" --build "platform=web-mobile;debug=true"

# 3) 本地静态服务器（推荐使用脚本；会在终端打印占位/GLB 访问 URL）
../tools/serve_web_mobile.sh
# 自定义端口：../tools/serve_web_mobile.sh --port 8124

# 4) 浏览器冒烟测试（另开终端，Node.js 22+）
cd <project-root>
DEMO_A_CHROME="<chrome-or-chromium>" \
  node 07_Development/tools/DemoASmokeTest.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/DemoA
```

服务器脚本的参数（端口、绑定地址、局域网访问）、占位/GLB 两种访问 URL 与故障排查见 [DEV_SERVER_USAGE.md](../tools/DEV_SERVER_USAGE.md)。

Cocos CLI 构建退出码偶见非 0（本项目曾观察到 `36`），以日志中的 `build success` 和构建产物为准；构建成功不代表视觉或正式资产验收通过。

## 3. 场景构成

场景文件本身只包含一个 `DemoA` 节点和 `DemoBootstrap` 组件。运行时由 `DemoBootstrap` 按明确顺序创建灯光、环境、摄像机、角色和测试 HUD。采用该方式的原因：

- 场景中的程序化几何体不需要手工维护大量序列化网格引用；
- 资源替换点集中在 `CharacterViewFactory` 和配置，而不是散落在场景序列化数据中；
- 当前没有正式美术资源，程序化灰盒便于快速验证和清理。

后续产生正式预制体（角色、建筑、地图模块）时，应逐步替换为编辑器内可见的场景/预制体组织；本 Demo 的启动节点结构不是正式架构。

### 3.1 环境

| 元素 | Demo 设置 |
| --- | --- |
| 草地平台 | 12 × 12 单位，厚 0.3，顶部位于 y=0 |
| 网格 | 2 单位一格，细线略高于地面，用于尺度参照 |
| 边框 | 四边浅木/石色低矮边框 |
| 装饰 | 3 组低模石块、4 组草丛、1 个简易训练旗；均避开中心巡逻路径 |
| 占位角色 | 程序化几何体，身高约 2.2–2.4 单位，使用独立配色，明确不代表正式中山国长矛兵 |
| 接地阴影 | 角色脚下半透明椭圆 blob shadow（Demo-only），移动时跟随 |

### 3.2 摄像机

使用**正交投影**和固定俯角，水平旋转受限以保证等距构图：

| 参数 | 数值 |
| --- | --- |
| 投影 | Orthographic |
| 俯角 | 45°（固定） |
| 默认水平角 | 45° |
| 水平角范围 | 15°–75° |
| 水平步进 | 15° |
| 默认 orthoHeight | 8.2 |
| orthoHeight 范围 | 5.2–12.0 |
| 缩放步进 | 0.9 |
| 观察目标 | `(0, 0.95, 0)` |
| 摄像机距离 | 26 |
| 近 / 远裁剪 | 0.1 / 200 |
| 平滑 | 指数插值，系数 10 |

`orthoHeight` 是 Cocos 正交相机的视野半高参数，不是地面尺寸或最终屏幕占比承诺。

### 3.3 灯光与背景

| 项目 | Demo 设置 |
| --- | --- |
| 主光源 | DirectionalLight，色 `#FFF4DE`，照度 80000，位置 `(8, 12, 6)`，指向原点 |
| 环境光 | 天空色 `#75A3CC`、地面反照 `#3D3629`、skyIllum 22000 |
| 天空盒 | 关闭 |
| 雾 | 关闭 |
| 相机清屏色 | `#BEE4F3` |
| 阴影模式 | 配置为 shadow map（1024、PCF 2、固定区域 15、距离 30、饱和度 0.65） |
| 可见接地阴影 | 角色 blob shadow，颜色 `#26311F`，alpha 0.26 |

**已知情况**：在当前 web-mobile + Builtin pipeline + headless SwiftShader 环境中，实时阴影贴图参数已正确写入运行时（`light.shadowEnabled = true`、场景阴影类型为 ShadowMap），但没有观察到可辨识的地面投影阴影。角色和石块的可读性目前主要依赖方向光曲面明暗与 blob contact shadow。实时阴影是否可用于最终方案，需要在下一阶段用编辑器/真机继续验证，本记录不宣称其已通过。

### 3.4 测试 HUD

运行时创建独立 Canvas 和 UI 正交摄像机：

- 底部工具栏：`Zoom In`、`Zoom Out`、`Rotate Left`、`Rotate Right`、`Reset Camera`；`Idle`、`Walk`、`Run`、`Attack`、`Hit`、`Death`。
- 左上状态卡：显示 YAW、ORTHO、PITCH、角色状态、占位视图类型和朝向。
- 按钮使用 `Graphics + Label` 程序化绘制，不依赖图片资源；触控事件按 `TOUCH_START/END/CANCEL` 处理。
- 底部面板高 132 设计像素；摄像机按钮 116 × 52、间距 8，角色按钮 98 × 52、间距 6（6 个状态位共享右侧宽度）；该尺寸满足桌面测试，但移动端最终触控尺寸和安全区仍待确认。
- 设计分辨率 `1280×720` 横屏为 Demo 测试设置，不代表最终微信小游戏横竖屏决策。

## 4. 核心脚本职责

| 文件 | 职责 |
| --- | --- |
| [DemoBootstrap.ts](../GameClient/assets/Scripts/Core/DemoBootstrap.ts) | 启动编排；加载配置、配置场景全局、创建灯光/环境/相机/角色/HUD；暴露测试 API |
| [DemoConfigTypes.ts](../GameClient/assets/Scripts/Config/DemoConfigTypes.ts) | 配置类型与 demo-only 默认值 |
| [DemoConfigLoader.ts](../GameClient/assets/Scripts/Config/DemoConfigLoader.ts) | 从 `resources` 加载 JSON，按默认类型深合并并做范围归一化；失败回退默认值 |
| [IsometricCameraRig.ts](../GameClient/assets/Scripts/Camera/IsometricCameraRig.ts) | 正交 45° 摄像机、平滑缩放/旋转、角度限制、重置 |
| [EnvironmentBuilder.ts](../GameClient/assets/Scripts/Scene/EnvironmentBuilder.ts) | 地面、网格、边框、石块、草丛、训练旗 |
| [DemoPrimitiveFactory.ts](../GameClient/assets/Scripts/Scene/DemoPrimitiveFactory.ts) | 程序化网格缓存、MeshRenderer 创建、阴影开关 |
| [DemoMaterialFactory.ts](../GameClient/assets/Scripts/Scene/DemoMaterialFactory.ts) | 从材质资产克隆 standard 材质并设置颜色；创建 blob 阴影 unlit 材质 |
| [CharacterTypes.ts](../GameClient/assets/Scripts/Characters/CharacterTypes.ts) | 六种状态、`ICharacterView` 表现接口、调试状态类型 |
| [PlaceholderCharacterView.ts](../GameClient/assets/Scripts/Characters/PlaceholderCharacterView.ts) | 占位几何角色与程序化动作模拟 |
| [GlbCharacterView.ts](../GameClient/assets/Scripts/Characters/GlbCharacterView.ts) | 导入 GLB/FBX prefab 的 Animation 适配器 |
| [CharacterViewFactory.ts](../GameClient/assets/Scripts/Characters/CharacterViewFactory.ts) | 按配置选择 GLB/占位视图；GLB 失败回退占位 |
| [TestCharacterController.ts](../GameClient/assets/Scripts/Characters/TestCharacterController.ts) | 角色根节点位置、朝向、巡逻、状态计时与自动回到 Idle |
| [UiFactory.ts](../GameClient/assets/Scripts/UI/UiFactory.ts) | Canvas、UI 摄像机、Label、圆角面板工具 |
| [DemoButton.ts](../GameClient/assets/Scripts/UI/DemoButton.ts) | 程序化按钮、选中/按下状态、触控事件 |
| [DemoHud.ts](../GameClient/assets/Scripts/UI/DemoHud.ts) | 测试工具栏、状态卡、按钮回调与状态刷新 |

## 5. 正式角色接入接口

### 5.1 分层

```text
TestCharacter 节点
└── TestCharacterController      ← 游戏侧：位置、朝向、状态、计时、巡逻
    └── ModelMount               ← 配置化：缩放、Y 轴偏移、模型局部位置
        ├── PlaceholderModel     ← 当前占位实现（ICharacterView）
        └── PlaceholderGround    ← 当前占位接地阴影
```

正式 GLB/FBX 模型只替换 `ICharacterView` 实现，不影响控制器、摄像机、配置加载或 HUD。

### 5.2 状态契约

`CharacterState` 预留六种状态：

```text
idle / walk / run / attack / hit / death
```

UI 提供 `Idle / Walk / Run / Attack / Hit / Death` 六个测试按钮，点击后按默认参数正常速度播放；`__DEMO_A__.sampleCharacterClip()` 等精确时间采样接口继续保留，用于控制台诊断与截图。

### 5.3 接入 Blender 角色的步骤

1. 在 Blender 中完成中山国长矛兵的模型、材质、骨骼、蒙皮和 Idle/Walk/Run/Attack/Hit/Death 动画。
2. 导出 GLB（或按项目管线导出的 FBX），导入 Cocos Creator 3.8.6。
3. 将生成的 prefab 放入 `assets/resources/Characters/Spearman/`（目录在角色正式立项时建立）。
4. 确认 prefab 上的 `Animation` / `SkeletalAnimation` 组件包含命名明确的六个 clip。
5. 在 `DemoAConfig.json` 中设置：
   - `character.view`: `"glb"`
   - `character.glbPrefabPath`: `"Characters/Spearman/Spearman_<版本>"`（不带扩展名）
   - `character.animationClips`: 状态到 clip 名称的映射
   - `character.scale`、`yawOffsetDegrees`、`modelOffset`、`spawn`
6. 运行场景；如果 prefab 或 clip 缺失，`GlbCharacterView` 会记录警告，工厂回退到占位角色，场景仍可运行。

2026-12-05 已用 Blender 3.6.22 的 `TOOL_TEST_DUMMY` 测试人物 GLB 完成一次结构接入验证（不是正式角色）：

- 测试 GLB 位于 `assets/resources/Characters/TestDummy/TestDummy_Game_v01.glb`；Cocos 生成的 prefab 路径为 `Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01`。
- 为不修改默认占位配置，`DemoConfigLoader` 支持 Demo-only URL 覆盖：
  `?demoView=glb&demoGlbPath=<prefabPath>`；可选 `&demoBaked=0` 关闭 baked 骨骼动画用于诊断。
- **Cocos 导入设置必须启用 `promoteSingleRootNode`**，否则 Blender 的 Armature 包装节点会导致动画时间轴播放但不驱动蒙皮。本项目测试 GLB 的 `.meta` 已启用；一次性动作 wrapMode 设为 Normal，循环动作设为 Loop。
- `GlbCharacterView.getDebugInfo()` 暴露片段名、baked 状态、动画时间、绑定渲染器数量与烘焙关节矩阵/帧号，供 `__DEMO_A__.snapshot()` 调试；依赖 Cocos 3.8.6 内部结构，仅限 Demo 诊断，不是正式游戏接口。
- 结构断言 14/14 通过；web-mobile baked 路径 Attack/Death 视觉复测与 Blender 数据一致（BUG-002 FIXED，编辑器/真机回归待 T-117）；非 baked 路径不驱动蒙皮。完整记录见 [BLENDER_IMPORT_TEST_REPORT.md](../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)。
- 尚未用正式 Spearman GLB/FBX 完成接入；真实导入、骨骼缩放、材质、动画质量、性能与 45° 可读性仍需正式验证。

### 5.4 配置项（`DemoAConfig.json`）

- `screen`：设计分辨率（Demo 临时）。
- `camera`：俯角、水平角、角度范围、距离、目标、orthoHeight、缩放范围、平滑、清屏色。
- `lighting`：主光颜色/照度/位置、环境色、阴影模式/颜色/贴图尺寸/PCF/距离/固定区域。
- `environment`：地面尺寸/厚度、网格步长、草地/网格/边框/石块/草丛/木材/布料颜色。
- `character`：视图类型、GLB 路径、缩放、朝向偏移、模型偏移、出生点、巡逻宽度、速度、转身速度、状态时长、clip 映射、占位调色板。
- `ui`：标题、副标题、是否显示 profiler、是否暴露测试 API。

配置加载失败或字段类型不匹配时回退到 `DEFAULT_DEMO_A_CONFIG`，不会把坏的 JSON 直接注入场景。

## 6. 测试与调试接口

`DemoBootstrap` 在 `ui.exposeTestApi` 为 true 时暴露：

```js
globalThis.__DEMO_A__.snapshot()
globalThis.__DEMO_A__.pressCamera('zoomIn' | 'zoomOut' | 'rotateLeft' | 'rotateRight' | 'reset')
globalThis.__DEMO_A__.pressCharacter('idle' | 'walk' | 'run' | 'attack' | 'hit' | 'death')
globalThis.__DEMO_A__.reset()
```

该 API 只用于 Demo 自动化和调试，不是正式游戏接口，正式版本应移除或加调试门禁。

## 7. 已完成验证

- Cocos Creator 3.8.6 CLI 成功导入工程并构建 `web-mobile`。
- Cocos 自带 TypeScript 编译 `tsc --noEmit`：0 项目错误（`skipLibCheck: true`）。
- `cocos_doctor.py`：0 errors / 0 warnings。
- Headless Chromium 真实 WebGL 渲染。
- 21 项相机/角色/预留状态/控制台断言全部通过；详见测试报告。

## 8. 尚未完成 / 已知问题

1. **实时阴影**：shadow map 已配置但当前环境未观察到投影；需要编辑器/真机进一步验证或改用经确认的方案。当前只有 blob contact shadow。
2. **微信小游戏构建**：本机未安装微信开发者工具（未检测到可用安装），未执行 `wechatgame` 构建、导入、预览或真机测试。
3. **屏幕方向与安全区**：横屏 1280×720 仅为 Demo 设置；最终横/竖屏、设计分辨率、安全区、触控尺寸未确认。
4. **移动端触控**：当前只通过浏览器鼠标事件验证按钮；真实触摸、按下反馈、长按和遮挡未测试。
5. **真实 GLB/FBX**：测试人物 GLB 已完成结构导入和 14/14 断言；web-mobile baked 路径已通过关节矩阵直读与精确时间截图复测，Attack/Death 与 Blender 数据一致（BUG-002 FIXED）；Cocos 编辑器/真机回归待 T-117，非 baked 路径不驱动蒙皮。正式 Spearman GLB/FBX 仍未接入，骨骼缩放、材质、动画质量和性能仍需验证。
6. **性能数据**：headless SwiftShader 的帧率没有参考价值；未测包体、内存、DrawCall 在目标设备上的表现。
7. **编辑器 GUI**：工程通过 CLI 导入/构建验证，未进行人工编辑器操作验收。
8. **UI 与美术**：测试 HUD、占位角色、环境颜色均为 Demo 临时内容，不应作为正式 UI/角色/场景评审依据。
9. **版本与工具**：Blender 版本已按 D-012 确认为 3.6.22；Blender 自动化工具层 Phase 2–6 已实施，Phase 5 结构导入与 web-mobile baked 视觉复测通过（BUG-002 FIXED），Cocos 编辑器/真机待 T-117，环境报告见 [BLENDER_ENV_CHECK_20261205_200349.md](../../09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md)，工具与导入说明见 [BLENDER_TOOLS_USAGE.md](../tools/blender/BLENDER_TOOLS_USAGE.md)，架构见 [BLENDER_AUTOMATION_WORKFLOW.md](BLENDER_AUTOMATION_WORKFLOW.md)。此前安装的 Blender 技能面向 Blender 5.2+，已因本机环境不适用而全部卸载；当前保留 Cocos Creator 技能，并新增项目自建的 [blender-automation](../../.claude/skills/blender-automation/SKILL.md) 技能。记录见 [.claude/skills/SKILL_SOURCES.md](../../.claude/skills/SKILL_SOURCES.md)。

## 9. 下一阶段建议

1. 完成 T-117：在 Cocos Creator 编辑器预览、桌面 GPU 和微信真机上回归测试人物 baked 动画；核对 Death 在 45° 镜头下的轮廓可读性；确认 `promoteSingleRootNode`、wrapMode 与烘焙设置。通过后再确认首个长矛兵的参考图与建模规范。
2. 完成中山国长矛兵的低模、骨骼、六种动画和 GLB 导出；按第 5.3 节接入并替换配置。
3. 在编辑器预览、微信开发者工具和至少一台真机上验证 45° 可读性、动作质量和帧率。
4. 决定横竖屏、安全区、UI 触控尺寸和正式镜头参数。
5. 验证并决定实时阴影方案（shadow map / planar / blob + 烘焙），避免携带无效开销。
6. 执行 `wechatgame` 构建并记录包体、加载、触摸和音频行为。
7. 只有在以上验证通过并获得确认后，才将临时镜头、角色和 UI 参数升级为正式规范。

## 10. 本次新增/修改文件

### 10.1 Demo A 工程（新增）

工程骨架与配置：

- `07_Development/GameClient/package.json`
- `07_Development/GameClient/tsconfig.json`
- `07_Development/GameClient/.gitignore`
- `07_Development/GameClient/settings/1.2.0/packages/engine.json`
- `07_Development/GameClient/settings/v2/packages/project.json`
- `07_Development/GameClient/settings/v2/packages/scene.json`
- Cocos 构建时自动生成的 `settings/v2/packages/` 其余配置（builder、device、engine、information、program）

场景、材质、配置：

- `07_Development/GameClient/assets/Scenes/DemoA.scene`
- `07_Development/GameClient/assets/Materials/DemoBase.mtl`
- `07_Development/GameClient/assets/resources/DemoA/DemoAConfig.json`
- 上述资源及所有脚本、文件夹对应的 `.meta` 文件（由人工固定 UUID 或 Cocos 导入生成）

TypeScript 源码：

- `assets/Scripts/Core/DemoBootstrap.ts`
- `assets/Scripts/Config/DemoConfigTypes.ts`
- `assets/Scripts/Config/DemoConfigLoader.ts`
- `assets/Scripts/Camera/IsometricCameraRig.ts`
- `assets/Scripts/Scene/DemoMaterialFactory.ts`
- `assets/Scripts/Scene/DemoPrimitiveFactory.ts`
- `assets/Scripts/Scene/EnvironmentBuilder.ts`
- `assets/Scripts/Characters/CharacterTypes.ts`
- `assets/Scripts/Characters/PlaceholderCharacterView.ts`
- `assets/Scripts/Characters/GlbCharacterView.ts`
- `assets/Scripts/Characters/CharacterViewFactory.ts`
- `assets/Scripts/Characters/TestCharacterController.ts`
- `assets/Scripts/UI/UiFactory.ts`
- `assets/Scripts/UI/DemoButton.ts`
- `assets/Scripts/UI/DemoHud.ts`

生成目录（不纳入版本管理）：

- `GameClient/library/`、`GameClient/temp/`、`GameClient/local/`、`GameClient/build/`、`GameClient/profiles/`

### 10.2 工具、测试与文档（新增/修改）

新增：

- `07_Development/tools/DemoASmokeTest.mjs`
- `07_Development/architecture/DEMO_A_IMPLEMENTATION.md`
- `09_Testing/Reports/DEMO_A_TEST_REPORT.md`
- `09_Testing/Reports/DemoA/DemoA_Initial_v01.png`
- `09_Testing/Reports/DemoA/DemoA_Walk_v01.png`
- `09_Testing/Reports/DemoA/DemoA_Run_v01.png`
- `09_Testing/Reports/DemoA/DemoA_Attack_v01.png`
- `09_Testing/Reports/DemoA/DemoA_Camera_ZoomRotate_v01.png`
- `09_Testing/Reports/DemoA/DemoA_Final_v01.png`
- `.claude/skills/cocos-creator/`
- `.claude/skills/SKILL_SOURCES.md`
- `.claude/skills/LICENSES/cocos-creator-skill-MIT.txt`

曾安装的 28 个 Blender 技能已于同日按用户指示卸载，不作为最终交付内容保留。

修改（同步状态、任务、目录、测试与已知问题）：

- `CLAUDE.md`
- `README.md`
- `DIRECTORY_STRUCTURE.md`
- `00_Project_Management/TASKS.md`
- `00_Project_Management/CHANGELOG.md`
- `00_Project_Management/VERSION.md`
- `00_Project_Management/ROADMAP.md`
- `00_Project_Management/PROJECT_OVERVIEW.md`
- `07_Development/architecture/TECH_STACK.md`
- `07_Development/architecture/SYSTEM_ARCHITECTURE.md`
- `09_Testing/TEST_PLAN.md`
- `09_Testing/BUGS.md`

未修改：

- `02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md` 原文。
- 任何正式设计、美术规范、兵种数值、关卡或商业方案。
- Git 仓库未初始化，未提交或推送。

完整变更摘要见 [CHANGELOG.md](../../00_Project_Management/CHANGELOG.md) 的 `0.2.1` 条目（包含 `0.2.0` Demo A 记录）；目录状态见 [DIRECTORY_STRUCTURE.md](../../DIRECTORY_STRUCTURE.md)。

## 11. 关联文档

- [PROJECT_WORLD_AND_ART_BIBLE.md](../../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [TECH_STACK.md](TECH_STACK.md)
- [CAMERA_AND_VIEW.md](../../02_World_And_Art/CAMERA_AND_VIEW.md)
- [COLOR_PALETTE.md](../../02_World_And_Art/COLOR_PALETTE.md)
- [CHARACTER_STYLE.md](../../02_World_And_Art/CHARACTER_STYLE.md)
- [ANIMATION_GUIDELINES.md](../../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [TEST_PLAN.md](../../09_Testing/TEST_PLAN.md)
- [DEMO_A_TEST_REPORT.md](../../09_Testing/Reports/DEMO_A_TEST_REPORT.md)

## 12. 文档状态

**DRAFT**：Demo A 已实际构建和运行验证，但场景、镜头、占位角色与测试 UI 均未作为正式项目规格批准；实时阴影、微信构建、真机、触摸和真实 GLB 接入仍未验证。
