# DIRECTORY STRUCTURE — 项目目录结构说明

> 文档状态：**CONFIRMED**
> 最后更新：2026-12-05

## 1. 文档用途

说明 `warring-states-game` 当前的实际目录结构、各目录职责以及主要文件的状态，作为项目导航和新增文件时的放置依据。

本文档记录的是**目录与文件层面的实际现状**，不代表目录中的预留位置已经有可用资源，也不代表任何 `PENDING` / `DRAFT` 的设计内容已经确认。目录结构的调整须同步更新本文档。

## 2. 当前已确认内容

### 2.1 根目录总览

```text
warring-states-game/
├── .gitignore
├── .claude/skills/            # 项目级第三方 Agent Skills
├── CLAUDE.md                  # Claude Code 项目总指引
├── README.md                  # 项目入口与快速导航
├── DIRECTORY_STRUCTURE.md     # 本文档：目录结构与说明
├── 00_Project_Management/     # 项目管理文档
├── 01_Game_Design/            # 游戏设计与数值占位
├── 02_World_And_Art/          # 世界观、美术规范与基准文档
├── 03_Characters/             # 角色索引与角色资源目录
├── 04_Environments/           # 地图、城池与战场资源目录
├── 05_UI_UX/                  # UI/UX 规范与界面资源目录
├── 06_Assets/                 # 音频、VFX、字体、材质等通用资产
├── 07_Development/            # 技术文档与未来源代码目录
├── 08_Levels/                 # 关卡规范、章节与配置目录
├── 09_Testing/                # 测试计划、缺陷与测试分类
├── 10_Releases/               # 构建、截图、发布说明与提审材料
├── 11_References/             # 仅供研究的参考素材
└── 99_Archive/                # 已废弃但需保留追溯的内容
```

说明：

- 所有空目录通过 `.gitkeep` 保留；`.gitkeep` 只表示“目录已预留”，不代表已有资源。
- 已在 `07_Development/GameClient/` 建立 Demo A 技术验证工程；它包含基础 3D 场景、占位角色和测试 UI，没有正式游戏业务、正式美术资源或已批准数值。
- 目录编号 `00`—`11`、`99` 为项目既定结构，新增一级目录需经确认。`.claude/skills/` 是用户指示安装的项目级 Agent Skills 目录，不属于游戏内容目录。

### 2.2 根目录文件

| 文件 | 说明 | 状态 |
| --- | --- | --- |
| [CLAUDE.md](CLAUDE.md) | Claude Code 必须遵守的项目总指引，含基准文档优先级、命名、审批与禁止事项 | CONFIRMED |
| [README.md](README.md) | 项目入口，说明项目现状、导航与协作约定 | CONFIRMED |
| [DIRECTORY_STRUCTURE.md](DIRECTORY_STRUCTURE.md) | 本目录结构说明文档 | CONFIRMED |
| `.gitignore` | Git 忽略规则；当前目录不是 Git 仓库，规则为后续初始化预留 | — |

### 2.3 `00_Project_Management/` — 项目管理

| 文件 | 说明 | 状态 |
| --- | --- | --- |
| [PROJECT_OVERVIEW.md](00_Project_Management/PROJECT_OVERVIEW.md) | 项目定位、平台、玩法与当前阶段概览 | DRAFT |
| [ROADMAP.md](00_Project_Management/ROADMAP.md) | 阶段一至阶段八的路线图与推进状态 | DRAFT |
| [TASKS.md](00_Project_Management/TASKS.md) | 任务编号、范围、状态与维护规则 | DRAFT |
| [WORKFLOW.md](00_Project_Management/WORKFLOW.md) | 设计、资源与开发协作流程 | CONFIRMED |
| [CHANGELOG.md](00_Project_Management/CHANGELOG.md) | 项目级变更记录，按版本倒序排列 | CONFIRMED |
| [DECISIONS.md](00_Project_Management/DECISIONS.md) | 已确认决策、原因与影响范围 | CONFIRMED |
| [VERSION.md](00_Project_Management/VERSION.md) | 当前版本号、版本含义与管理约定 | DRAFT |

### 2.4 `01_Game_Design/` — 游戏设计

| 文件 | 说明 | 状态 |
| --- | --- | --- |
| [GAME_CONCEPT.md](01_Game_Design/GAME_CONCEPT.md) | 游戏概念与题材定位 | DRAFT |
| [CORE_GAMEPLAY.md](01_Game_Design/CORE_GAMEPLAY.md) | 核心玩法循环与已确认边界 | DRAFT |
| [GAME_RULES.md](01_Game_Design/GAME_RULES.md) | 当前确认规则与未决规则 | DRAFT |
| [LEVEL_DESIGN.md](01_Game_Design/LEVEL_DESIGN.md) | 关卡设计方向与框架 | DRAFT |
| [BATTLE_SYSTEM.md](01_Game_Design/BATTLE_SYSTEM.md) | 战斗系统设计占位 | PENDING |
| [UNIT_SYSTEM.md](01_Game_Design/UNIT_SYSTEM.md) | 兵种体系设计占位 | PENDING |
| [CASTLE_SYSTEM.md](01_Game_Design/CASTLE_SYSTEM.md) | 城池与防御体系设计占位 | PENDING |
| [RANDOM_SYSTEM.md](01_Game_Design/RANDOM_SYSTEM.md) | 随机布防、随机步数等机制占位 | PENDING |
| [PROGRESSION.md](01_Game_Design/PROGRESSION.md) | 成长与推进体系占位 | PENDING |
| [MONETIZATION.md](01_Game_Design/MONETIZATION.md) | 商业化方案占位 | PENDING |
| [BALANCE/](01_Game_Design/BALANCE/) | 数值设计目录，全部为占位 | — |
| — [BATTLE_BALANCE.md](01_Game_Design/BALANCE/BATTLE_BALANCE.md) | 战斗平衡数值占位 | PENDING |
| — [UNIT_STATS.md](01_Game_Design/BALANCE/UNIT_STATS.md) | 兵种数值占位 | PENDING |
| — [BUILDING_STATS.md](01_Game_Design/BALANCE/BUILDING_STATS.md) | 建筑数值占位 | PENDING |

### 2.5 `02_World_And_Art/` — 世界观与美术规范

| 文件/目录 | 说明 | 状态 |
| --- | --- | --- |
| [PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md) | **最高设计基准**《项目世界观与美术基准文档》V1.0，原文完整保留 | V1.0 方向已确认 |
| [WORLD_SETTING.md](02_World_And_Art/WORLD_SETTING.md) | 世界设定：时代氛围、中山国、玩家身份、故事主线 | DRAFT |
| [COUNTRY_SETTING.md](02_World_And_Art/COUNTRY_SETTING.md) | 国家设定与视觉识别方向 | DRAFT |
| [ART_DIRECTION.md](02_World_And_Art/ART_DIRECTION.md) | 美术方向、品质标准与禁止方向 | DRAFT |
| [CHARACTER_STYLE.md](02_World_And_Art/CHARACTER_STYLE.md) | 角色风格、比例、差异化与动作要求 | DRAFT |
| [ENVIRONMENT_STYLE.md](02_World_And_Art/ENVIRONMENT_STYLE.md) | 地图、地形、城池与战场建筑风格规范 | DRAFT |
| [COLOR_PALETTE.md](02_World_And_Art/COLOR_PALETTE.md) | 色彩规范与国家配色方向 | DRAFT |
| [CAMERA_AND_VIEW.md](02_World_And_Art/CAMERA_AND_VIEW.md) | 45° 等距视角与镜头规范 | DRAFT |
| [ANIMATION_GUIDELINES.md](02_World_And_Art/ANIMATION_GUIDELINES.md) | 角色动画规范与审核要求 | DRAFT |
| [VISUAL_GUIDELINES.md](02_World_And_Art/VISUAL_GUIDELINES.md) | 视觉制作、验收与审核流程 | DRAFT |
| `VISUAL_SAMPLES/approved/` | 已批准视觉样例目录（空） | 已预留 |
| `VISUAL_SAMPLES/rejected/` | 被否决视觉样例目录（空） | 已预留 |
| `VISUAL_SAMPLES/style_reference/` | 风格参考样例目录（空） | 已预留 |

### 2.6 `03_Characters/` — 角色资源

```text
03_Characters/
├── Character_Index.md             # 人物资源索引（DRAFT）
├── Player_General/                # 玩家主将资源目录（空）
├── Infantry/
│   ├── Spearman/                  # 第一个正式角色（基准建议）
│   │   ├── CHARACTER_SPEC.md      # 角色规格（PENDING）
│   │   ├── concept/               # 概念探索（空）
│   │   ├── design/                # 设计稿（空）
│   │   ├── model/                 # 模型源文件（空）
│   │   ├── animations/            # 动画源文件（空）
│   │   │   ├── idle/  run/  attack/  hit/  death/
│   │   ├── effects/               # 角色特效（空）
│   │   └── export/                # 审核后导出资源（空）
│   ├── Archer/                    # 弓兵资源目录（空）
│   ├── Shieldman/                 # 盾兵资源目录（空）
│   └── Demolition/                # 爆破兵资源目录（空）
└── Enemies/
    ├── Infantry/                  # 敌方步兵（空）
    └── Elite/                     # 敌方精英（空）
```

说明：所有资源子目录目前只有 `.gitkeep`，没有任何角色成品或已批准资源。`CHARACTER_SPEC.md` 仍为 `PENDING`，其中内容不得视为已确认设定。

### 2.7 `04_Environments/` — 环境与城池资源

| 目录 | 说明 | 状态 |
| --- | --- | --- |
| [Environment_Index.md](04_Environments/Environment_Index.md) | 地图、地形、城池与建筑资源索引 | DRAFT |
| `Battlefield/Ground/` | 战场地面资源目录（空） | 已预留 |
| `Battlefield/Obstacles/` | 战场障碍物资源目录（空） | 已预留 |
| `Battlefield/Props/` | 战场道具资源目录（空） | 已预留 |
| `Castles/City_Walls/` | 城墙资源目录（空） | 已预留 |
| `Castles/Gates/` | 城门资源目录（空） | 已预留 |
| `Castles/Towers/` | 塔楼资源目录（空） | 已预留 |
| `Castles/Defensive_Buildings/` | 防御建筑资源目录（空） | 已预留 |
| `Castles/Zhongshan/` | 中山国城池资源目录（空） | 已预留 |
| `Maps/Terrain/` | 地图地形资源目录（空） | 已预留 |
| `Maps/Decorations/` | 地图装饰资源目录（空） | 已预留 |
| `Maps/Map_Templates/` | 地图模板资源目录（空） | 已预留 |
| `Export/` | 审核后的场景导出资源（空） | 已预留 |

### 2.8 `05_UI_UX/` — UI/UX

| 目录 | 说明 | 状态 |
| --- | --- | --- |
| [UI_GUIDELINES.md](05_UI_UX/UI_GUIDELINES.md) | UI 视觉原则、组件与界面清单规范 | DRAFT |
| `Main_Menu/` | 主菜单界面资源（空） | 已预留 |
| `Battle_UI/` | 战斗界面资源（空） | 已预留 |
| `Level_Selection/` | 关卡选择界面资源（空） | 已预留 |
| `Unit_Selection/` | 兵种选择界面资源（空） | 已预留 |
| `Victory_Defeat/` | 胜利/失败界面资源（空） | 已预留 |
| `Shop/` | 商店界面资源（空） | 已预留 |
| `Country_Map/` | 国家地图界面资源（空） | 已预留 |
| `Buttons/` | 按钮组件资源（空） | 已预留 |
| `Icons/` | 图标资源（空） | 已预留 |
| `Export/` | 审核后的 UI 导出资源（空） | 已预留 |

### 2.9 `06_Assets/` — 通用资产

| 目录 | 说明 | 状态 |
| --- | --- | --- |
| `Audio/BGM/` | 背景音乐（空） | 已预留 |
| `Audio/SFX/` | 音效（空） | 已预留 |
| `Audio/Voice/` | 语音（空） | 已预留 |
| `VFX/Combat/` | 战斗特效（空） | 已预留 |
| `VFX/Environment/` | 环境特效（空） | 已预留 |
| `VFX/Explosion/` | 爆炸特效（空） | 已预留 |
| `Fonts/` | 字体资源（空） | 已预留 |
| `Materials/` | 材质资源（空） | 已预留 |
| `Textures/` | 贴图资源（空） | 已预留 |
| `Common/` | 其他通用资源（空） | 已预留 |

### 2.10 `07_Development/` — 技术与代码

| 文件/目录 | 说明 | 状态 |
| --- | --- | --- |
| [SYSTEM_ARCHITECTURE.md](07_Development/architecture/SYSTEM_ARCHITECTURE.md) | 系统架构设计占位；已注明 Demo A 不是正式架构 | PENDING |
| [TECH_STACK.md](07_Development/architecture/TECH_STACK.md) | 正式技术栈：七项已确认技术、技术边界、待确定/待验证项与第一阶段验证计划；确认范围仅限七项技术选型 | CONFIRMED |
| [BLENDER_AUTOMATION_WORKFLOW.md](07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md) | Blender 3.6.22 自动化工具层架构、命令契约、角色分阶段流程、质量门禁、MCP 与 Skill 预留；Phase 2–6 已实现，Phase 5 web-mobile baked 视觉复测通过（BUG-002 FIXED），编辑器/真机待 T-117 | DRAFT |
| [DEMO_A_IMPLEMENTATION.md](07_Development/architecture/DEMO_A_IMPLEMENTATION.md) | Demo A 工程、场景、相机、灯光、角色接入接口与已知问题实施记录 | DRAFT |
| `GameClient/` | **Demo A Cocos Creator 3.8.6 技术验证工程** | 可运行，Demo-only |
| `config/` | 配置文件目录（空） | 已预留 |
| `src/core/` | 核心框架代码（空） | 已预留 |
| `src/battle/` | 战斗逻辑代码（空） | 已预留 |
| `src/buildings/` | 建筑逻辑代码（空） | 已预留 |
| `src/characters/` | 角色逻辑代码（空） | 已预留 |
| `src/effects/` | 特效逻辑代码（空） | 已预留 |
| `src/audio/` | 音频逻辑代码（空） | 已预留 |
| `src/levels/` | 关卡逻辑代码（空） | 已预留 |
| `src/maps/` | 地图逻辑代码（空） | 已预留 |
| `src/ui/` | UI 逻辑代码（空） | 已预留 |
| `src/data/` | 数据定义（空） | 已预留 |
| `src/utils/` | 通用工具（空） | 已预留 |
| `tests/` | 测试代码（空） | 已预留 |
| [tools/blender/](07_Development/tools/blender/) | Blender 3.6.22 自动化工具：`blender_env_check.py`、`blender_cli.py`、`apply_cocos_import_settings.py`、`core/`、`commands/`、`specs/TEST_DUMMY_SPEC.json`、`tests/`、`BLENDER_TOOLS_USAGE.md`；测试输出在 `tests/output/`（gitignored） | 本地工具 |
| [tools/BlenderImportSmokeTest.mjs](07_Development/tools/BlenderImportSmokeTest.mjs) | 基于 Node.js 22+ / CDP 的 Cocos GLB 导入与状态播放测试工具；不是游戏运行时依赖 | 本地工具 |
| [tools/BlenderAnimationDiagnostics.mjs](07_Development/tools/BlenderAnimationDiagnostics.mjs) | 基于 Node.js 22+ / CDP 的骨骼动画诊断工具：精确时间采样、正常速度播放、烘焙关节矩阵读取；不是游戏运行时依赖 | 本地工具 |
| [tools/DemoASmokeTest.mjs](07_Development/tools/DemoASmokeTest.mjs) | 基于 Node.js 22+ / CDP 的 Demo A 浏览器交互冒烟工具；不是游戏运行时依赖 | 本地工具 |
| [tools/serve_web_mobile.sh](07_Development/tools/serve_web_mobile.sh) | 启动 Demo A `web-mobile` 本地静态服务器，打印占位/GLB URL，支持端口与绑定地址；不是游戏运行时依赖 | 本地工具 |
| [tools/DEV_SERVER_USAGE.md](07_Development/tools/DEV_SERVER_USAGE.md) | 本地服务器脚本的参数、访问 URL、调试命令与故障排查 | DRAFT |

说明：`tools/blender/` 是开发工具区，使用 Python 包惯例的小写 snake_case；它不是游戏资源目录，也不存放运行时资产。`tests/output/` 与 `runs/` 为可再生输出，已在 `.gitignore` 忽略；需要作为证据的预览/报告应另行复制到 `09_Testing/Reports/`。

#### `07_Development/GameClient/` — Demo A 工程

```text
GameClient/
├── package.json                # Cocos 工程元数据（3.8.6）
├── tsconfig.json               # TypeScript strict + skipLibCheck
├── settings/                   # Cocos 设计分辨率、引擎模块、当前场景
├── assets/
│   ├── Scenes/DemoA.scene      # 启动场景（DemoBootstrap）
│   ├── Scripts/
│   │   ├── Core/               # 启动编排
│   │   ├── Config/             # 类型、默认值、JSON 加载/校验
│   │   ├── Camera/             # 45° 正交相机控制
│   │   ├── Scene/              # 程序化环境、网格与材质
│   │   ├── Characters/         # 角色视图接口、占位实现、GLB 适配、测试控制器
│   │   └── UI/                 # 运行时 Canvas、测试按钮与 HUD
│   ├── Materials/DemoBase.mtl  # 保证 builtin-standard 进入构建
│   ├── resources/DemoA/        # DemoAConfig.json
│   └── resources/Characters/   # TestDummy 测试 GLB 与诊断 GLB（Demo-only，不是正式资源）
├── build/                      # 本地构建产物；生成目录，已在工程 .gitignore 忽略
└── library/ temp/ local/       # Cocos 生成缓存；不纳入版本管理
```

说明：Cocos 工程的 `assets/`、`settings/` 等目录名是引擎固定结构，属于项目命名规则的既有例外。`src/` 下的空目录仍是未来话题分区，不是已批准的模块接口；Demo A 代码不能反推为正式架构。所有场景、相机、颜色、占位角色和测试 UI 参数均为 Demo-only。

### 2.11 `08_Levels/` — 关卡

| 文件/目录 | 说明 | 状态 |
| --- | --- | --- |
| [LEVEL_GUIDELINES.md](08_Levels/LEVEL_GUIDELINES.md) | 关卡生产规范与设计边界 | DRAFT |
| `Chapters/Chapter_01/` | 第一章关卡目录（空） | 已预留 |
| `Chapters/Chapter_02/` | 第二章关卡目录（空） | 已预留 |
| `Chapters/Chapter_03/` | 第三章关卡目录（空） | 已预留 |
| `Enemy_Layouts/` | 敌方布防配置（空） | 已预留 |
| `Random_Configurations/` | 随机布防/随机步数配置（空） | 已预留 |
| `Templates/` | 关卡模板（空） | 已预留 |

### 2.12 `09_Testing/` — 测试

| 文件/目录 | 说明 | 状态 |
| --- | --- | --- |
| [TEST_PLAN.md](09_Testing/TEST_PLAN.md) | 测试范围与待定标准；已记录 Demo A 测试状态 | DRAFT |
| [BUGS.md](09_Testing/BUGS.md) | 缺陷记录；当前含 BUG-001 实时阴影问题 | DRAFT |
| `Gameplay/` | 玩法测试记录（空） | 已预留 |
| `Animation/` | 动画评审与测试记录（空） | 已预留 |
| `Performance/` | 性能测试记录（空） | 已预留 |
| `Device_Compatibility/` | 设备兼容性测试记录（空） | 已预留 |
| [Reports/DEMO_A_TEST_REPORT.md](09_Testing/Reports/DEMO_A_TEST_REPORT.md) | Demo A 技术运行与交互测试报告 | DRAFT |
| `Reports/DemoA/` | Demo A 浏览器渲染测试截图（v01）；含新增 Hit/Death 按钮证据 | 测试证据 |
| [Reports/BlenderEnv/](09_Testing/Reports/BlenderEnv/) | Blender 3.6.22 环境检测的 JSON/Markdown 报告与证据目录（EEVEE 四视角 PNG、Workbench/Cycles 渲染、测试 GLB 与 `.blend`）；生成物，不是正式美术 | 测试证据 |
| [Reports/BLENDER_IMPORT_TEST_REPORT.md](09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md) | 测试人物 GLB 导入 Cocos 3.8.6 的结构/片段/视觉验证报告；结构 14/14 通过，web-mobile baked 视觉复测通过（BUG-002 FIXED），编辑器/真机待 T-117 | DRAFT |
| `Reports/BlenderImport/` | Cocos GLB 导入测试的 6 张状态截图（Idle/Walk/Run/Attack/Hit/Death） | 测试证据 |
| `Reports/BlenderTestDummy/` | 最终测试人物证据副本：GLB、manifest、BuildResult、Character `.blend` 与 previews；不是正式角色资源 | 测试证据 |
| `Reports/BlenderBakedDiag/` | BUG-002 复测证据：baked/nonbaked/playback 截图与 diagnostics JSON（含逐关节曲线、帧号） | 测试证据 |
| `Reports/BlenderJointProbes/` | 单关节 Probe 排查过程截图与 JSON；不作为最终关节映射结论 | 测试证据 |

### 2.13 `10_Releases/` — 发布

| 目录 | 说明 | 状态 |
| --- | --- | --- |
| `Builds/` | 构建产物（空） | 已预留 |
| `Screenshots/` | 发布截图（空） | 已预留 |
| `Release_Notes/` | 发布说明（空） | 已预留 |
| `Submission/` | 微信平台提审材料（空） | 已预留 |

### 2.14 `11_References/` — 参考素材

| 目录 | 说明 | 状态 |
| --- | --- | --- |
| `Historical/Warring_States/` | 战国历史参考资料（空） | 已预留 |
| `Character_References/` | 角色参考资料（空） | 已预留 |
| `Environment_References/` | 场景参考资料（空） | 已预留 |
| `UI_References/` | UI 参考资料（空） | 已预留 |
| `Games/Clash_Royale/` | 《皇室战争》视觉方向研究资料（空） | 已预留 |

说明：本目录仅用于研究，不得作为正式资源直接使用，也不得复制受版权保护的资产。

### 2.15 `99_Archive/` — 归档

| 目录 | 说明 | 状态 |
| --- | --- | --- |
| `99_Archive/` | 已废弃但需保留追溯性的内容；当前为空 | 已预留 |

### 2.16 `.claude/skills/` — 项目级 Agent Skills

| 内容 | 说明 |
| --- | --- |
| `cocos-creator/` | Cocos Creator 3.8.x / COCOS 4 开发工作流、API 速查与工程体检技能；来源和许可证见 [SKILL_SOURCES.md](.claude/skills/SKILL_SOURCES.md) |
| `blender-automation/` | 项目自建的 Blender 3.6.22 自动化资产工作流技能；调用 `07_Development/tools/blender/`，不复制第三方 4.x/5.x API |
| `SKILL_SOURCES.md` | 第三方与本项目自建技能的来源、安装/创建、许可证与卸载记录 |

说明：这些是开发者工具，不是游戏运行时代码或正式项目资产。曾安装的 28 个 Blender 技能因本机 Blender 3.6.22 与技能要求的 5.2+ 不匹配，已于 2026-12-05 按用户指示全部卸载；当前保留 Cocos Creator 技能和本项目自建的 `blender-automation` 技能。Blender 版本已按 D-012 确定为 3.6.22。

### 2.17 文档状态速查

| 状态 | 文档 |
| --- | --- |
| CONFIRMED | `CLAUDE.md`、`README.md`、`DIRECTORY_STRUCTURE.md`、`WORKFLOW.md`、`CHANGELOG.md`、`DECISIONS.md`、`PROJECT_WORLD_AND_ART_BIBLE.md`（V1.0，方向已确认）、`TECH_STACK.md`（仅七项技术选型） |
| DRAFT | `PROJECT_OVERVIEW.md`、`ROADMAP.md`、`TASKS.md`、`VERSION.md`、`GAME_CONCEPT.md`、`CORE_GAMEPLAY.md`、`GAME_RULES.md`、`LEVEL_DESIGN.md`、全部 `02_World_And_Art/` 细分规范、`Character_Index.md`、`Environment_Index.md`、`UI_GUIDELINES.md`、`LEVEL_GUIDELINES.md`、`TEST_PLAN.md`、`BUGS.md`、`DEMO_A_IMPLEMENTATION.md`、`DEMO_A_TEST_REPORT.md`、`BLENDER_AUTOMATION_WORKFLOW.md`、`BLENDER_IMPORT_TEST_REPORT.md`、`BLENDER_TOOLS_USAGE.md`、`blender-automation/SKILL.md` |
| PENDING | `BATTLE_SYSTEM.md`、`UNIT_SYSTEM.md`、`CASTLE_SYSTEM.md`、`RANDOM_SYSTEM.md`、`PROGRESSION.md`、`MONETIZATION.md`、`BALANCE/` 全部文档、`CHARACTER_SPEC.md`、`SYSTEM_ARCHITECTURE.md` |

## 3. 后续需要补充的内容

- 新目录或文件加入后，同步更新本文档的树形结构与说明表。
- Demo A 工程已建立在 `07_Development/GameClient/`；后续正式工程结构、资源路径、构建产物和分包策略仍需在架构批准后补充。
- Blender 工具层后续阶段的文件变化（更多命令、正式角色 spec、Cocos 导入工具）需同步更新；`tests/output/` 为可再生输出，不作为正式资源。
- Cocos `TestDummy` 测试资源与诊断 GLB 目前为 Demo-only；是否保留、归档或清理需用户确认。
- 角色、场景、UI、音频资源进入制作后，将对应目录的“已预留”状态更新为实际资源与审核状态；`GameClient/assets` 中的 Demo 占位内容不占用正式资源目录。
- 如目录编号或职责需要调整，先记录决策再修改，并同步 `CLAUDE.md` 的目录管理规则。

## 4. 关联文档

- [CLAUDE.md](CLAUDE.md)
- [README.md](README.md)
- [PROJECT_OVERVIEW.md](00_Project_Management/PROJECT_OVERVIEW.md)
- [WORKFLOW.md](00_Project_Management/WORKFLOW.md)
- [PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [TECH_STACK.md](07_Development/architecture/TECH_STACK.md)
- [VERSION.md](00_Project_Management/VERSION.md)
- [CHANGELOG.md](00_Project_Management/CHANGELOG.md)

## 5. 文档状态

**CONFIRMED**：本文档记录的目录结构、文件清单和文档状态已按 2026-12-05 的实际文件系统核对，包含了 Demo A 工程、测试报告/截图、Blender 工具层 Phase 2–6 文件与环境/GLB 导入报告，以及项目级 Agent Skills。它只描述目录现状，不代表其中标记为 `DRAFT` 或 `PENDING` 的设计内容已经确认，也不代表 Demo A 或 Blender 工具层测试输出是正式架构或正式美术。
