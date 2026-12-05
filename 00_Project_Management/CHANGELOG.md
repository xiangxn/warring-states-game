# CHANGELOG — 变更记录

> 文档状态：**CONFIRMED**
> 最后更新：2026-12-05

## 1. 文档用途

记录项目层面的新增、修改、移除和重要修复。变更记录按时间倒序排列。它记录实际发生的工作，不代表对应阶段或游戏功能已经完成验收。

## 2. 记录规范

- 使用版本号关联 [VERSION.md](VERSION.md)。
- 每条变更包含日期、类型和可核查内容。
- 条目只描述真正完成并验证的工作。
- 未完成或未验证事项标记为待办，不写入“已完成”。
- 已确认设计的变化同时关联 [DECISIONS.md](DECISIONS.md) 中的决策编号。

## 3. 变更历史

### 0.4.1 — 2026-12-05

**BUG-002 复测：Cocos baked 骨骼动画数据与 Attack/Death 视觉验证；诊断工具扩展**

新增 / 修改：

- 扩展 `07_Development/tools/BlenderAnimationDiagnostics.mjs`：新增精确时间采样（`state.time` + `speed=0` + `sample()`）、正常速度播放（`DEMO_PLAYBACK=1`）和运行时烘焙关节矩阵读取（`BakedSkinningModel._jointsMedium.animInfos[...].curveData`）。
- Demo A 调试接口新增 `sampleCharacterClip`、`resumeCharacter`、`setCameraOrtho`；`GlbCharacterView` 增加 baked 帧号、逐关节曲线、bounds 帧数与渲染器绑定信息输出，仅用于 Demo 诊断。
- Demo A 测试 HUD 增加 `Hit`、`Death` 两个默认参数按钮（正常速度播放），底栏改为 6 个状态按钮并调整角色按钮宽度；控制台精确时间采样接口保留。`DemoASmokeTest.mjs` 的按钮坐标与 Hit/Death 断言同步更新。
- 新增 `07_Development/tools/serve_web_mobile.sh` 与配套 [DEV_SERVER_USAGE.md](../07_Development/tools/DEV_SERVER_USAGE.md)：统一 Demo A `web-mobile` 启动命令，打印占位/GLB 访问 URL，支持端口、绑定地址、构建目录覆盖与缺失构建提示；README、DIRECTORY_STRUCTURE、DEMO_A_IMPLEMENTATION 已引用。
- 新增 `09_Testing/Reports/BlenderBakedDiag/`（baked/nonbaked/playback 截图与 diagnostics JSON）和 `09_Testing/Reports/BlenderJointProbes/`（单关节 Probe 过程证据）。
- 更新 `BUGS.md`（BUG-002 → FIXED，补充复测记录与修正说明）、`BLENDER_IMPORT_TEST_REPORT.md`（5.4 复测、6.4 证据、结论与文档状态）、`TASKS.md`（T-114/T-117 说明）、`BLENDER_AUTOMATION_WORKFLOW.md`、`BLENDER_TOOLS_USAGE.md` 与 blender-automation Skill。

验证结果：

- Cocos 3.8.6 `web-mobile` debug 构建成功；`tsc --noEmit` 0 错误；GLB 导入结构断言 14/14 PASS；Demo A 冒烟测试 21/21 PASS（Hit/Death 按钮点击路径已验证）。
- 服务器脚本：`--help`、非法端口、缺失构建错误路径通过；默认端口启动后 `index.html` 返回 200；停止后端口释放。
- 修复测试脚本的无头 Chrome 清理：`BlenderImportSmokeTest.mjs`、`DemoASmokeTest.mjs`、`BlenderAnimationDiagnostics.mjs` 改为 detached 进程组启动，退出时对整组发送 `SIGTERM` + `SIGKILL`；DemoASmokeTest 21/21 后确认无 Playwright 进程残留。已清理本次发现的两个遗留浏览器进程树（其中 GPU 进程约 500%+ CPU）。
- Death 烘焙关节数据正确：Spine 曲线 46 帧，frame 0 单位矩阵、frame 23 约 -70.4°、frame 45 约 -105°；Chest 曲线包含 Spine 传递的父级旋转；采样帧号与 `state.time` 一致（0.75 → 23，1.5 → 45）。
- 精确时间截图显示 Death 0–50% 前倾、75–100% 折叠倒地，Attack 50% 弓步刺击，与 Blender 预览语义一致。
- 修正：“Death 全程直立”是前半段朝向镜头前倾造成的误判；Cocos baked 路径未丢失关节数据或层级映射。
- 已知限制：运行时切换 `useBakedAnimation=false` 的实时计算路径在本 glTF 资产上不驱动蒙皮；当前只支持并验收默认 baked 路径。
- 编辑器预览、桌面 GPU 与微信真机回归仍待 T-117；`09_Testing/Reports/` 下诊断产物为技术验证证据，不是正式资源。

### 0.4.0 — 2026-12-05

**Blender 3.6.22 自动化工具层 Phase 2–6：测试人物、GLB 与 Cocos 导入、项目 Skill**

新增 / 修改：

- 新增 Blender 自动化工具层：`blender_cli.py`、`core/`（路径、日志、结果、场景、网格、材质、骨骼、动画、预览、GLB 导出/检查、校验）、`commands/`、`specs/TEST_DUMMY_SPEC.json`、`tests/run_smoke_tests.py`、`BLENDER_TOOLS_USAGE.md`。
- 新增 `TOOL_TEST_DUMMY` 测试人物流程：blockout、精修模型、8 材质、23 骨骼、自动/刚性蒙皮、Idle/Walk/Run/Attack/Hit/Death 六动作、四视角/45°/关键帧预览、GLB、manifest 与 BuildResult。模型 10,898 三角面、7 网格、GLB 602,712 字节；Blender 结构检查 20/20 PASS。
- 新增 `07_Development/tools/BlenderImportSmokeTest.mjs` 与 Cocos GLB 导入测试：14/14 结构断言通过（prefab 加载、6 片段、状态切换、无缺失片段/运行时错误）。
- 新增 `apply_cocos_import_settings.py`：自动设置 `promoteSingleRootNode=true`、Idle/Walk/Run Loop、Attack/Hit/Death Normal，避免手工改 `.meta`。
- 新增项目级 Skill：`.claude/skills/blender-automation/SKILL.md`，并更新 `SKILL_SOURCES.md`。
- 新增 [BLENDER_IMPORT_TEST_REPORT.md](../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)、`09_Testing/Reports/BlenderImport/` 六张状态截图，以及 `09_Testing/Reports/BlenderTestDummy/` 最终测试人物证据副本（GLB/manifest/BuildResult/Character `.blend`/previews）。
- Demo A 增加 Demo-only URL 覆盖 `?demoView=glb&demoGlbPath=...`、GLB 调试信息、HUD 徽标改为 `TEST BUILD · DEMO ASSET`。
- 同步更新 `CLAUDE.md`、`README.md`、`DIRECTORY_STRUCTURE.md`、`TASKS.md`、`DEMO_A_IMPLEMENTATION.md`、`TEST_PLAN.md`、`BUGS.md`、`TECH_STACK.md` 与 Blender 架构/使用文档。

验证结果：

- Blender smoke test：PASS（网格/UV、自动权重 0 未加权、Action 循环、GLB 检查、EEVEE 五视角）。
- 测试人物构建：Blender 结构检查 20/20 PASS；GLB 含 7 网格、8 材质、23 关节、6 动画；Death 全帧最低 z=-0.0487（软上限 -0.08）。
- Cocos 3.8.6 CLI 构建成功；`tsc --noEmit` 0 错误；GLB 导入结构断言 14/14 PASS。
- 关键导入发现：Blender glTF 的 Armature 包装节点会导致 Cocos 动画不驱动蒙皮；启用 `promoteSingleRootNode` 后修复绑定；一次性动作需设为 Normal。

已知问题：

- BUG-002：Cocos 中 Attack/Death 的视觉表现与 Blender 预览不一致，Death 倒地可读性未验收；需 Cocos 编辑器/桌面 GPU/微信真机复测。不得以结构断言通过宣称动画验收通过。

明确未包含：

- 未制作 CHAR-001 中山国长矛兵或其他正式角色、正式动画或正式美术。
- 未将任何资产放入 `03_Characters/.../export/`。
- 未完成 Cocos 动画视觉验收、微信开发者工具构建、真机测试或性能测试。
- 未安装第三方 Blender 插件、Python 包或 SDK；未引入 MCP 服务器。
- 未升级或更换 Blender 版本；未使用 Blender 4.x/5.x API。
- 未修改 `PROJECT_WORLD_AND_ART_BIBLE.md` 原文。
- 未执行 Git 初始化、提交或推送；本任务未改动仓库状态。

### 0.3.0 — 2026-12-05

**Blender 3.6.22 自动化工具层 Phase 1：环境检测与架构设计**

新增 / 修改：

- 新增 `07_Development/tools/blender/blender_env_check.py`：在 Blender 3.6.22 后台模式实际检测版本、Python、bpy API、glTF 插件与导出参数、GLB 导出/回导、自动权重、Action/NLA、EEVEE 多视角渲染、Workbench/Cycles 备选渲染、`.blend` 存取、项目路径与报告写入；输出 JSON/Markdown 报告与证据文件。
- 新增 `07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md`（DRAFT）：定义工具层目录、模块职责、命令契约、数据驱动规格、角色分阶段流程、骨骼/动画/预览/GLB 导出提案、质量门禁、幂等与文件安全、Cocos 验证计划、MCP 与 Skill 预留。
- 新增环境检测报告与证据：`09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.json`、同名 `.md`，以及 `evidence_20261205_200349/`（四视角 EEVEE PNG、Workbench/Cycles 渲染、测试 GLB、测试 `.blend`）。
- 在 `DECISIONS.md` 追加 D-012：Blender 3.6.22 为当前 3D 生产版本；采用 bpy 命令行自动化工具层；不使用 4.x/5.x API；工具细节与参数仍待验证。
- 同步更新 `TASKS.md`（T-107、T-110 完成；T-111–T-116 后续阶段）、`VERSION.md`、`README.md`、`DIRECTORY_STRUCTURE.md`、`TEST_PLAN.md`、`CLAUDE.md` 的当前阶段与关联文档。
- 在 `.gitignore` 中增加 Python 缓存与 Blender 工具运行/测试输出忽略规则。

验证结果：

- 环境检测脚本退出码 `0`；必需检查全部通过：22 项 PASS、4 项 INFO、0 FAIL、0 WARN。
- Blender 3.6.22 / Python 3.10.13 / glTF 3.6.28 实测匹配；GLB 含材质、UV、JOINTS/WEIGHTS、skin 与 `Idle` 动画，并成功回导。
- EEVEE 四视角渲染、Workbench、Cycles CPU、自动权重、Action/NLA、`.blend` 保存与重开均实测通过；详细结果见环境检测报告。
- 首轮检测曾因测试相机未定位和证据集合无法 JSON 序列化而失败；修正脚本后重新执行通过，报告中记录的是最终成功运行。

明确未包含：

- 未制作中山国长矛兵或其他正式角色、模型、骨骼、材质或动画；未生成完整角色。
- 未修改 Demo A 工程、场景、脚本、配置或构建产物；未执行 Cocos GLB 导入验证。
- 未安装第三方 Blender 插件、Python 包或 SDK；未引入 MCP 服务器。
- 未升级或更换 Blender 版本；未使用 Blender 4.x/5.x API。
- 未把工具输出放入任何正式 `export/`。
- 未修改 `PROJECT_WORLD_AND_ART_BIBLE.md` 原文。
- 未初始化 Git 仓库，未提交或推送。

### 0.2.1 — 2026-12-05

**卸载不适用的 Blender Agent Skills**

新增 / 修改：

- 按用户指示删除项目 `.claude/skills/` 下全部 28 个 `blender-*` 技能目录，以及对应的 Blender MIT 许可证副本。
- 卸载原因：这些技能面向 Blender 5.2 LTS+，当前开发机安装的是 Blender 3.6.22，用户确认本机环境不适合安装对应 Blender 版本；继续保留会增加误用 5.x API 说明的风险。
- 保留 Cocos Creator skill、其 MIT 许可证和 `.claude/skills/SKILL_SOURCES.md`；来源记录中增加 Blender 技能的安装与卸载追溯。
- 同步更新 `DIRECTORY_STRUCTURE.md`、`DEMO_A_IMPLEMENTATION.md`、`DEMO_A_TEST_REPORT.md`、`VERSION.md` 中关于 Blender 技能和版本风险的表述。

明确未包含：

- 未修改 Demo A 工程、场景、脚本、配置、构建产物或测试证据。
- 未改变 Cocos Creator 3.8.6 工程和 21 项浏览器测试结果。
- 未安装其他 Blender 版本、未引入替代 Blender 技能或工具。
- 未修改 `PROJECT_WORLD_AND_ART_BIBLE.md` 原文。
- 未初始化 Git 仓库，未提交或推送。

### 0.2.0 — 2026-12-05

**Demo A：基础场景与运行环境技术验证**

新增 / 修改：

- 在 `07_Development/GameClient/` 建立首个 Cocos Creator 3.8.6 + TypeScript 工程，工程 UUID、设计分辨率、启动场景和资源 `.meta` 已纳入版本管理。
- 新增 `assets/Scenes/DemoA.scene`：启动节点挂载 `DemoBootstrap`，运行时创建场景、摄像机、灯光、占位角色和测试 HUD。
- 新增程序化测试场地：12×12 草地平台、2 单位网格、边框、石块、草丛和训练旗；全部为 Demo 灰盒，不是正式美术。
- 新增正交 45° 等距摄像机：默认 pitch/yaw 45°、orthoHeight 8.2；支持 Zoom In/Out、Rotate Left/Right、Reset，水平角限制 15°–75°，缩放范围 5.2–12。
- 新增方向光、环境光、天空/雾关闭、清屏色、shadow map 配置和角色 blob contact shadow；实时阴影在测试环境中尚未观察到，已记录为待验证问题。
- 新增程序化占位角色，支持 Idle/Walk/Run/Attack 程序化动作和 Hit/Death 预留状态；角色根节点、模型挂载点、视图接口和控制器分离。
- 新增 `CharacterViewFactory` / `GlbCharacterView`：预留 Blender GLB/FBX prefab 接入、缩放/朝向/偏移配置和缺失资源回退。
- 新增运行时测试 HUD：相机五项操作、角色四项状态按钮、状态卡和 `__DEMO_A__` 调试 API；按钮使用 Graphics + Label，无图片依赖。
- 新增 `assets/resources/DemoA/DemoAConfig.json` 与类型化加载/深合并/回退逻辑，集中管理相机、灯光、环境、角色和 UI 参数。
- 新增 `assets/Materials/DemoBase.mtl`，确保构建包含 `builtin-standard` 着色器。
- 新增 `07_Development/tools/DemoASmokeTest.mjs`：基于 Node.js 22+ WebSocket 和 Chrome DevTools Protocol 的浏览器交互测试工具，不引入第三方依赖。
- 新增 `07_Development/architecture/DEMO_A_IMPLEMENTATION.md` 实施记录和 `09_Testing/Reports/DEMO_A_TEST_REPORT.md` 测试报告；截图保存在 `09_Testing/Reports/DemoA/`。
- 更新 `.claude/skills/`：按用户指示安装 Cocos Creator skill 与 28 个 Blender skills，并新增 `SKILL_SOURCES.md` 记录来源、提交和许可证；未执行第三方安装器。
- 同步更新 `TASKS.md`（T-106 与后续候选任务）、`VERSION.md`、`README.md`、`DIRECTORY_STRUCTURE.md`、`TEST_PLAN.md`、`ROADMAP.md`、`SYSTEM_ARCHITECTURE.md` 和 `BUGS.md`。

验证结果：

- Cocos Creator 3.8.6 CLI 导入并构建 `web-mobile` 成功；构建产物位于被忽略的 `GameClient/build/web-mobile/`。
- Cocos 自带 TypeScript 编译器 `tsc --noEmit -p tsconfig.json`：项目类型错误 0。
- `cocos_doctor.py`：0 错误、0 警告。
- Headless Chromium WebGL 实测 21/21 交互断言通过：相机四项功能、旋转边界、角色四状态、Hit/Death 预留状态、无运行时错误。

明确未包含：

- 未制作正式中山国长矛兵、正式模型、骨骼、材质或动画。
- 未真实导入 GLB/FBX 资产；只实现并验证了接入接口与回退路径。
- 未实现战斗、敌人 AI、关卡、经济、正式数值或正式 UI。
- 未执行微信小游戏构建；本机未检测到微信开发者工具，未做微信真机、触摸、安全区、音频或性能测试。
- 未验证实时阴影可辨识投影；未用 headless 帧率声称性能达标。
- 未将 Demo 相机、屏幕方向、颜色、占位角色或 UI 参数升级为正式规范。
- 未初始化 Git 仓库，未提交或推送。
- 未修改 `PROJECT_WORLD_AND_ART_BIBLE.md` 原文。

### 0.1.3 — 2026-12-05

**纳入正式技术栈**

新增 / 修改：

- 将 `07_Development/architecture/TECH_STACK.md` 从 `PENDING` 占位更新为正式技术栈文档，记录七项已确认技术：Cocos Creator 3.8 LTS、TypeScript、Blender、GLB / glTF 2.0、微信开发者工具、Git、第一阶段本地 JSON + 微信本地存储。
- 在技术栈文档中区分“已确认 / 待验证 / 待确定”，补充引擎、语言、3D 工具、资源格式、微信环境、数据管理、Git、架构原则、性能质量要求和第一阶段技术验证计划。
- 在 `DECISIONS.md` 新增 D-011，记录技术栈确认及其边界；明确本决策不授权创建工程、安装依赖或引入未确认技术。
- 同步更新 `DIRECTORY_STRUCTURE.md`（TECH_STACK 状态与说明）、`README.md`、`PROJECT_OVERVIEW.md`、`ROADMAP.md`、`SYSTEM_ARCHITECTURE.md`、`TASKS.md`（T-105 完成记录）、`VERSION.md`，以及相关设计与角色文档中的技术状态表述。
- 明确后续技术栈变更需用户批准并追加决策记录。

明确未包含：

- 未初始化 Cocos Creator 工程。
- 未安装依赖，未修改 `package.json`。
- 未生成游戏代码或角色模型、动画。
- 未修改目录结构，未移动、删除或重命名任何现有文件。
- 未初始化 Git 仓库，未执行提交或推送。
- 未将“待确定”技术写成已确认选型，未把 30～50 个角色写成正式性能承诺。
- 未修改 `PROJECT_WORLD_AND_ART_BIBLE.md` 原文。

### 0.1.2 — 2026-12-05

**新增根目录项目目录结构说明文档**

新增 / 修改：

- 新增根目录 `DIRECTORY_STRUCTURE.md`，按实际文件系统记录 `00_Project_Management/` 至 `99_Archive/` 的完整目录树、各目录职责、主要文件说明与文档状态速查。
- 在 `README.md` 快速导航表中加入目录结构文档入口，并在根目录结构树中补充该文件。
- 同步更新 `TASKS.md`（T-002 完成记录）与 `VERSION.md`（当前版本 `0.1.2`）。

明确未包含：

- 未修改任何设计、美术或数值内容。
- 未创建工程、代码或资源。
- 未改动目录结构本身。

### 0.1.1 — 2026-12-05

**世界观与美术基准纳入及细分文档同步**

新增 / 修改：

- 确认正式基准文档《战国题材卡通战争小游戏｜项目世界观与美术基准文档》V1.0 完整保留在 `02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md`，原文未作删改。
- 在 `CLAUDE.md` 中新增“设计与美术的基准文档（最高优先级）”章节，明确所有世界观、美术和人物设计必须优先参考该基准文档，并规定原文保真、冲突处理与修订审批规则。
- 按基准文档更新 `WORLD_SETTING.md`：补充时代氛围、中山国定位、玩家身份、故事主线、三阶段扩展、史实边界、第一章草案与历史参考方向。
- 按基准文档更新 `ART_DIRECTION.md`：补充卡通 3D 风格定义、画面关键词、禁止方向、3—4 头身参考、场景/UI 方向、国家视觉识别、生产顺序、3D 资产验收与十条原则。
- 按基准文档更新 `CHARACTER_STYLE.md`：补充角色总原则、战国元素、首批基础兵种、差异化要求、动作清单与首个角色（中山国长矛兵）验收标准。
- 按基准文档更新 `COUNTRY_SETTING.md`、`COLOR_PALETTE.md`、`ENVIRONMENT_STYLE.md`、`CAMERA_AND_VIEW.md`、`ANIMATION_GUIDELINES.md`、`VISUAL_GUIDELINES.md`。
- 按基准文档更新 `05_UI_UX/UI_GUIDELINES.md`、`08_Levels/LEVEL_GUIDELINES.md`、`03_Characters/Character_Index.md`、`03_Characters/Infantry/Spearman/CHARACTER_SPEC.md` 及 `01_Game_Design/` 相关文档的基准引用。
- 在 `DECISIONS.md` 中新增 D-010，正式确立基准文档的权威性与冲突处理规则。

明确未包含：

- 未修改基准文档原文。
- 未创建角色、场景、UI、特效或音频正式资源。
- 未确定兵种数值、关卡数据、随机规则或商业化方案。
- 未创建游戏工程、安装依赖或编写业务代码。
- 未把基准文档中的“建议/暂定/提案”内容升级为已确认事实。

### 0.1.0 — 2026-12-05

**项目基础设施初始化**

新增：

- 建立 `warring-states-game` 根目录和完整项目目录骨架。
- 建立项目管理文档：项目概览、路线图、任务清单、变更记录、决策记录、版本记录和工作流程。
- 建立游戏设计文档框架：概念、核心玩法、规则、战斗、兵种、城池、随机、关卡、成长、商业化及数值占位文档。
- 建立世界观与美术规范文档：世界设定、国家设定、美术方向、视觉规范、色彩、镜头、角色、环境与动画规范。
- 建立人物索引、Spearman 角色规格文档和人物资源目录。
- 建立场景资源索引与地图、城池、战场目录。
- 建立 UI、通用资产、开发、关卡、测试、发布、参考与归档目录。
- 新增 `.gitignore` 与空目录保留用的 `.gitkeep`。

明确未包含：

- 未编写游戏业务代码。
- 未创建 Cocos Creator 或其他游戏引擎工程。
- 未安装 npm、yarn 或其他开发依赖。
- 未生成角色、地图、UI、音效或特效资源。
- 未确定兵种数值、关卡数据、随机规则或商业化方案。
- 未进入路线图阶段一。

## 4. 关联文档

- [VERSION.md](VERSION.md)
- [TASKS.md](TASKS.md)
- [DECISIONS.md](DECISIONS.md)
- [ROADMAP.md](ROADMAP.md)

## 5. 文档状态

**CONFIRMED**：已记录本次基础设施变更的实际范围；后续条目须在对应工作完成并验证后追加。
