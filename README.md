# warring-states-game

战国题材微信小游戏项目。

> 项目状态：**基础设施阶段 + Demo A 技术验证**
> 文档状态：**CONFIRMED**
> 最后更新：2026-12-05

## 文档用途

作为项目入口，说明项目当前状态、已确认范围、目录导航和基本协作约定，并指向详细的设计、美术与开发文档。

## 当前已确认内容

本项目是一款以中国战国时期为背景的微信小游戏。游戏采用真实战国历史国家作为世界观基础，玩家从中山国出发，逐步涉及其他国家。游戏类型为轻策略攻城游戏，核心体验围绕城池进攻、防御和兵种组合展开。

视觉方向为清爽、明亮、可爱、精致的卡通 3D，采用 Q 版表现，参考《皇室战争》的整体视觉品质与清晰度，但不复制其任何受版权保护的资产。场景统一采用 45° 等距视角。

世界观、美术、人物、场景与 UI 设计必须以 [项目世界观与美术基准文档](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)（V1.0）为第一依据；该文档原文完整保留，不得由其他概述文档替代。

## 当前阶段说明

目前完成了项目目录、管理文档、设计文档模板、正式世界观与美术基准、美术规范与资源索引框架、正式技术栈记录，以及第一个可运行的 **Demo A 技术验证工程**：

- 已确认技术栈：Cocos Creator 3.8 LTS、TypeScript、Blender、GLB / glTF 2.0、微信开发者工具、Git，第一阶段数据管理采用本地 JSON + 微信本地存储。技术栈细节见 [TECH_STACK.md](07_Development/architecture/TECH_STACK.md)。
- 已在 `07_Development/GameClient/` 建立 Cocos Creator 3.8.6 工程；Demo A 包含 12×12 测试场地、方向光/环境光、45° 正交摄像机、程序化占位角色和无图片依赖的测试 HUD。
- Demo A 已完成 web-mobile 构建、TypeScript 类型检查、工程体检和 21 项浏览器交互断言；详见 [Demo A 测试报告](09_Testing/Reports/DEMO_A_TEST_REPORT.md)。
- 已按 D-012 确定 Blender 3.6.22 为当前 3D 生产版本，并完成 Blender 自动化工具层 **Phase 2–6**：环境检测、CLI/核心模块、测试人物（10,898 三角面、8 材质、23 骨骼、6 动作）、Blender 结构检查 20/20、GLB 导出与 Cocos 3.8.6 结构导入 14/14、项目 Skill。仍未制作正式角色；Demo A 的 web-mobile baked 路径已复测 Attack/Death 与 Blender 数据一致（BUG-002 FIXED），Cocos 编辑器与真机回归仍待 T-117；非 baked 路径不驱动蒙皮。
- 尚无正式游戏玩法代码、战斗系统、敌人 AI、关卡或经济系统。
- 未制作正式角色、地图、UI、动画、特效或音频资源；Demo A 中的角色和环境均为临时灰盒。
- 未完成微信小游戏构建、微信开发者工具导入、真机适配或性能验证；本机未检测到微信开发者工具。
- 实时阴影在 Demo A 当前测试环境中未观察到可辨识投影，已记录为待验证问题。
- 尚无任何已批准的兵种数值、关卡数据或商业化方案。
- 路线图中所有开发阶段均处于待推进状态；Demo A 是前置技术验证，不代表阶段一已完成。

请勿把目录中的预留位置或 Demo A 临时参数理解为已经完成的功能、正式架构或已确认的设计。

## 本地预览 Demo A

构建完成后，用项目脚本启动本地静态服务器（默认 `8123` 端口），终端会打印占位角色和测试人物 GLB 的访问 URL：

```bash
07_Development/tools/serve_web_mobile.sh
```

```text
http://127.0.0.1:8123/
http://127.0.0.1:8123/?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01
```

端口、绑定地址、局域网访问、HUD 的 Hit/Death 按钮和控制台精确采样命令见 [本地服务器使用说明](07_Development/tools/DEV_SERVER_USAGE.md)；构建命令见 [Demo A 实施记录](07_Development/architecture/DEMO_A_IMPLEMENTATION.md)。

## 关联文档与快速导航

| 入口 | 说明 |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | Claude Code 必须遵守的项目总指引 |
| [DIRECTORY_STRUCTURE.md](DIRECTORY_STRUCTURE.md) | 当前项目目录结构、各目录职责与文档状态说明 |
| [世界观与美术基准文档](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md) | 世界观、美术、人物、场景与 UI 的最高设计依据 |
| [项目概览](00_Project_Management/PROJECT_OVERVIEW.md) | 定位、平台、玩法与阶段 |
| [路线图](00_Project_Management/ROADMAP.md) | 阶段一至阶段八的推进状态 |
| [任务清单](00_Project_Management/TASKS.md) | 当前任务与状态 |
| [决策记录](00_Project_Management/DECISIONS.md) | 已确认决策及影响范围 |
| [工作流程](00_Project_Management/WORKFLOW.md) | 设计、资源与开发协作流程 |
| [核心玩法](01_Game_Design/CORE_GAMEPLAY.md) | 已确认玩法边界与待设计问题 |
| [游戏规则](01_Game_Design/GAME_RULES.md) | 当前确认的规则与未决规则 |
| [美术方向](02_World_And_Art/ART_DIRECTION.md) | 视觉目标与禁止项 |
| [人物索引](03_Characters/Character_Index.md) | 人物资源状态 |
| [场景索引](04_Environments/Environment_Index.md) | 地图与建筑资源状态 |
| [UI 规范](05_UI_UX/UI_GUIDELINES.md) | UI 视觉原则与界面清单 |
| [关卡规范](08_Levels/LEVEL_GUIDELINES.md) | 关卡设计边界 |
| [技术栈](07_Development/architecture/TECH_STACK.md) | 已确认技术选型、技术边界与第一阶段验证计划 |
| [Blender 自动化工作流](07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md) | Blender 3.6.22 工具层架构、角色分阶段流程、质量门禁与 Cocos 验证计划 |
| [Blender 工具使用说明](07_Development/tools/blender/BLENDER_TOOLS_USAGE.md) | 环境检测、测试人物构建、GLB 检查、Cocos 导入设置与已知问题 |
| [本地服务器使用说明](07_Development/tools/DEV_SERVER_USAGE.md) | 启动 Demo A web-mobile 静态服务器、占位/GLB URL、端口参数与故障排查 |
| [Blender 环境检测报告](09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md) | 3.6.22 实测环境、GLB/EEVEE/自动权重等检查结果与证据 |
| [Blender GLB 导入测试报告](09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md) | 测试人物 GLB 的 Cocos 3.8.6 结构导入、动画片段与视觉验证（含 BUG-002） |
| [Demo A 实施记录](07_Development/architecture/DEMO_A_IMPLEMENTATION.md) | 工程路径、场景/相机/灯光参数、角色接入接口与已知问题 |
| [Demo A 测试报告](09_Testing/Reports/DEMO_A_TEST_REPORT.md) | 21 项交互断言、截图证据、构建与类型检查结果 |
| [测试计划](09_Testing/TEST_PLAN.md) | 测试范围与待定标准 |

## 根目录结构

```text
warring-states-game/
├── CLAUDE.md
├── README.md
├── DIRECTORY_STRUCTURE.md     # 目录结构与说明
├── .gitignore
├── .claude/skills/            # 项目级第三方 Agent Skills
├── 00_Project_Management/     # 项目管理
├── 01_Game_Design/            # 游戏设计
├── 02_World_And_Art/          # 世界观与美术规范
├── 03_Characters/             # 角色资源
├── 04_Environments/           # 环境与城池资源
├── 05_UI_UX/                  # UI/UX 资源
├── 06_Assets/                 # 通用资产
├── 07_Development/            # 工程与技术文档
├── 08_Levels/                 # 关卡资源
├── 09_Testing/                # 测试与缺陷
├── 10_Releases/               # 构建、截图与发布材料
├── 11_References/             # 参考素材
└── 99_Archive/                # 归档
```

空目录通过 `.gitkeep` 保留。资源目录中的 `.gitkeep` 只表示“目录已预留”，不代表已有可用资源。

## 约定

- 所有项目文件保留在项目根目录内。
- 新增 Markdown 使用大写英文加下划线命名；项目初始指定的 `Character_Index.md` 与 `Environment_Index.md` 为既定例外。
- 所有正式资源必须经过审核，并按 `角色名_用途_版本号` 等规则命名。
- 未确认的美术素材不得进入正式 `export/`。
- 未确认的设计与数值必须标记为 `PENDING`，不得伪装为既定规则。

## 后续需要补充的内容

- 目标用户、单局循环、战斗规则、胜负条件及完整关卡体系。
- 所有兵种、建筑和关卡的正式数值。
- 角色、场景、UI、特效和音频的正式设计及资源。
- 系统架构、微信小游戏适配细节与测试标准。
- 商业化、成长体系和长期内容规划。

以上内容均为待设计或待确认，详细状态见各专项文档。

## 开始工作前

请先阅读 [CLAUDE.md](CLAUDE.md)、[WORKFLOW.md](00_Project_Management/WORKFLOW.md) 与 [TECH_STACK.md](07_Development/architecture/TECH_STACK.md)。进行任何 Blender 3D 资产工作前，还必须阅读 [BLENDER_AUTOMATION_WORKFLOW.md](07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md) 与 [BLENDER_TOOLS_USAGE.md](07_Development/tools/blender/BLENDER_TOOLS_USAGE.md)，并先运行环境检测；项目级工作流见 [blender-automation Skill](.claude/skills/blender-automation/SKILL.md)。Demo A 工程与基础场景已获用户授权并完成技术验证；正式战斗、关卡、数值、微信发布、第三方依赖、新的引擎工程和正式角色资产仍需要用户明确授权，不能以 Demo A 或 Blender 工具层 Phase 2–6 的测试结果作为扩大范围的依据。BUG-002 已在 web-mobile baked 构建中修复并回归，但 Cocos 编辑器/真机视觉回归（T-117）未完成前，不得宣称正式动画管线验收通过。

## 文档状态

**CONFIRMED**：README 所记录的项目背景、当前仓库状态和导航信息与本次交付一致。它不表示任何待补充设计已经完成。
