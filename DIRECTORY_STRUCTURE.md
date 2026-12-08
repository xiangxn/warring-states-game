# DIRECTORY STRUCTURE — 项目目录结构说明

> 文档状态：**CONFIRMED**
> 最后更新：2026-12-08

## 1. 文档用途

说明 `warring-states-game` 当前的实际目录结构、各目录职责以及主要文件状态，作为项目导航和新增文件时的放置依据。

本文档记录**纯设计阶段**的实际现状。项目已按 D-024 删除 Demo A、Blender 工具、测试报告、角色/场景资产、发布与参考素材等实施内容；当前没有可运行工程、资产或构建产物。

## 2. 当前目录总览

```text
warring-states-game/
├── CLAUDE.md                  # 项目总指引
├── README.md                  # 项目入口
├── DIRECTORY_STRUCTURE.md     # 本文件
├── .gitignore
├── 00_Project_Management/     # 项目管理
├── 01_Game_Design/            # 游戏设计
├── 02_World_And_Art/          # 世界观与美术基准
├── 05_UI_UX/                  # UI 规范与主界面参考
└── 08_Levels/                 # 关卡规范
```

以下目录已按 D-024 删除，当前不存在：

- `03_Characters/`、`04_Environments/`、`06_Assets/`
- `07_Development/`、`09_Testing/`
- `10_Releases/`、`11_References/`、`99_Archive/`

后续如需恢复实施目录，必须等设计定稿并获得用户明确授权，重新规划后建立，不得直接沿用旧结构。

## 3. 目录与文件说明

### 3.1 `00_Project_Management/`

| 文件 | 说明 | 状态 |
| --- | --- | --- |
| [PROJECT_OVERVIEW.md](00_Project_Management/PROJECT_OVERVIEW.md) | 项目定位、平台、玩法、美术方向与当前阶段 | CONFIRMED |
| [ROADMAP.md](00_Project_Management/ROADMAP.md) | 设计定稿阶段 D1–D7 与设计后的四阶段实施路线 | CONFIRMED |
| [TASKS.md](00_Project_Management/TASKS.md) | 设计任务与实施任务状态 | CONFIRMED |
| [DESIGN_BASELINE_V1.md](00_Project_Management/DESIGN_BASELINE_V1.md) | D1–D6 的 V1 设计基线、定稿决定与调优边界 | CONFIRMED |
| [DECISIONS.md](00_Project_Management/DECISIONS.md) | 已确认决策与影响范围 | CONFIRMED |
| [DESIGN_AUDIT.md](00_Project_Management/DESIGN_AUDIT.md) | D1–D6 设计完整性与一致性审计记录 | CONFIRMED |
| [CHANGELOG.md](00_Project_Management/CHANGELOG.md) | 项目级变更记录 | CONFIRMED |
| [VERSION.md](00_Project_Management/VERSION.md) | 当前版本号与版本含义 | CONFIRMED |
| [WORKFLOW.md](00_Project_Management/WORKFLOW.md) | 设计、资源与开发协作流程 | CONFIRMED |

### 3.2 `01_Game_Design/`

| 文件 | 说明 | 状态 |
| --- | --- | --- |
| [GAME_DESIGN_PLAN.md](01_Game_Design/GAME_DESIGN_PLAN.md) | 《战国破城》定稿产品方案：定位、5 界面、核心机制、IAA、兵种守将、推进路线 | CONFIRMED |
| [TECHNICAL_ARCHITECTURE.md](01_Game_Design/TECHNICAL_ARCHITECTURE.md) | D7 技术架构：Cocos Creator、双场景、战斗模拟、配置存档、广告 Mock、资源性能、测试构建 | CONFIRMED（实施未启动） |
| [GAME_CONCEPT.md](01_Game_Design/GAME_CONCEPT.md) | 游戏概念与题材定位 | CONFIRMED（V1 基础） |
| [CORE_GAMEPLAY.md](01_Game_Design/CORE_GAMEPLAY.md) | 核心玩法循环与已确认边界 | CONFIRMED（V1 基础） |
| [GAME_RULES.md](01_Game_Design/GAME_RULES.md) | 单局规则闭环 | CONFIRMED（V1 基础） |
| [BATTLE_SYSTEM.md](01_Game_Design/BATTLE_SYSTEM.md) | 战斗流程、胜负与数值基线 | CONFIRMED（V1 基础） |
| [CASTLE_SYSTEM.md](01_Game_Design/CASTLE_SYSTEM.md) | 攻击点、守将与城防边界 | CONFIRMED（V1 基础） |
| [UNIT_SYSTEM.md](01_Game_Design/UNIT_SYSTEM.md) | 四兵种、守将体系与克制关系 | CONFIRMED（V1 基础） |
| [LEVEL_DESIGN.md](01_Game_Design/LEVEL_DESIGN.md) | 12 关 4 章关卡表与配置 | CONFIRMED（V1 基础） |
| [PROGRESSION.md](01_Game_Design/PROGRESSION.md) | 金币、兵营整备与推图推进 | CONFIRMED（V1 基础） |
| [RANDOM_SYSTEM.md](01_Game_Design/RANDOM_SYSTEM.md) | 随机守将落位、牵制小兵与相对弱点 | CONFIRMED（V1 基础） |
| [MONETIZATION.md](01_Game_Design/MONETIZATION.md) | IAA 方向、激励视频与金币经济基线 | CONFIRMED（V1 基础） |
| [BALANCE/](01_Game_Design/BALANCE/) | 数值设计目录：兵种、建筑与战斗平衡 V1 基线 | CONFIRMED（V1 基础） |

### 3.3 `02_World_And_Art/`

| 文件 | 说明 | 状态 |
| --- | --- | --- |
| [PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md) | **最高设计基准**：世界观、美术、人物、场景、UI 方向；原文保留 | V1.0 |
| [WORLD_SETTING.md](02_World_And_Art/WORLD_SETTING.md) | 世界设定与故事背景 | CONFIRMED（V1 基础） |
| [COUNTRY_SETTING.md](02_World_And_Art/COUNTRY_SETTING.md) | 国家设定与推图方向 | CONFIRMED（V1 基础） |
| [ART_DIRECTION.md](02_World_And_Art/ART_DIRECTION.md) | 美术方向与生产原则 | CONFIRMED（V1 基础） |
| [ART_REQUIREMENTS.md](02_World_And_Art/ART_REQUIREMENTS.md) | D6 角色/场景/UI/VFX/音频资源清单、规格与优先级 | CONFIRMED（V1 基础） |
| [CHARACTER_STYLE.md](02_World_And_Art/CHARACTER_STYLE.md) | 角色风格、首批四兵种与验收标准 | CONFIRMED（V1 基础） |
| [ENVIRONMENT_STYLE.md](02_World_And_Art/ENVIRONMENT_STYLE.md) | 场景与建筑设计方向 | CONFIRMED（V1 基础） |
| [COLOR_PALETTE.md](02_World_And_Art/COLOR_PALETTE.md) | 色彩方向 | CONFIRMED（V1 基础） |
| [CAMERA_AND_VIEW.md](02_World_And_Art/CAMERA_AND_VIEW.md) | 45° 等距与竖屏 3/4 取景 | CONFIRMED（V1 基础） |
| [ANIMATION_GUIDELINES.md](02_World_And_Art/ANIMATION_GUIDELINES.md) | 动作设计原则 | CONFIRMED（V1 基础） |
| [VISUAL_GUIDELINES.md](02_World_And_Art/VISUAL_GUIDELINES.md) | 视觉审核与命名规范 | CONFIRMED（V1 基础） |

### 3.4 `05_UI_UX/`

| 文件/目录 | 说明 | 状态 |
| --- | --- | --- |
| [UI_GUIDELINES.md](05_UI_UX/UI_GUIDELINES.md) | UI 视觉原则、5 个核心界面与组件规范 | CONFIRMED（V1 基础） |
| [Battle_UI/BATTLE_UI_REFERENCE_v01.md](05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md) | UI-01 攻城主界面参考说明（D-022） | CONFIRMED（参考） |
| [Battle_UI/Battle_Main_UI_Reference_v01.jpg](05_UI_UX/Battle_UI/Battle_Main_UI_Reference_v01.jpg) | 用户提供的攻城主界面参考图（756×1344） | 参考图已归档 |
| `Battle_UI/` 等其他子目录 | 未来 UI 资源占位，当前无正式资源 | 已预留 |

### 3.5 `08_Levels/`

| 文件/目录 | 说明 | 状态 |
| --- | --- | --- |
| [LEVEL_GUIDELINES.md](08_Levels/LEVEL_GUIDELINES.md) | 关卡规则边界、点位梯度与生产检查 | CONFIRMED（V1 基础） |
| `Templates/`、`Enemy_Layouts/`、`Random_Configurations/` | 未来关卡资源占位，当前为空 | 已预留 |

## 4. 文档状态速查

| 状态 | 文档 |
| --- | --- |
| CONFIRMED | `CLAUDE.md`、`README.md`、`DIRECTORY_STRUCTURE.md`、`WORKFLOW.md`、`CHANGELOG.md`、`DECISIONS.md`、`PROJECT_OVERVIEW.md`、`ROADMAP.md`、`TASKS.md`、`VERSION.md`、`DESIGN_BASELINE_V1.md`、`GAME_DESIGN_PLAN.md`、`BATTLE_UI_REFERENCE_v01.md`（UI 参考）、`PROJECT_WORLD_AND_ART_BIBLE.md`（V1.0） |
| CONFIRMED（V1 基础） | `01_Game_Design/` 全部设计文档与 `BALANCE/`、`02_World_And_Art/` 全部细分规范、`UI_GUIDELINES.md`、`LEVEL_GUIDELINES.md` |
| CONFIRMED | `TECHNICAL_ARCHITECTURE.md`（D7 技术架构；实施未启动） |
| PENDING / NOT_STARTED | 正式美术资源、UI 视觉稿、关卡布局、广告 SDK/合规、实施排期与 Cocos 工程 |

## 5. 目录管理规则（当前阶段）

- 当前只新增设计、管理与基准文档；不创建工程、工具、测试、资产、构建或发布目录。
- 新增 Markdown 使用全大写英文加下划线；`GAME_DESIGN_PLAN.md` 等既有文件保留原名。
- 不再保留 `03_Characters/`、`04_Environments/` 等旧资产索引；角色与场景资源在 D7 完成并获授权后重新规划。
- 任何实施目录的恢复都必须先记录决策并获得用户明确授权。
- 不保留被删除内容的归档副本（D-024）。

## 6. 关联文档

- [README.md](README.md)
- [CLAUDE.md](CLAUDE.md)
- [PROJECT_OVERVIEW.md](00_Project_Management/PROJECT_OVERVIEW.md)
- [ROADMAP.md](00_Project_Management/ROADMAP.md)
- [GAME_DESIGN_PLAN.md](01_Game_Design/GAME_DESIGN_PLAN.md)

## 7. 文档状态

**CONFIRMED**：本文件记录 2026-12-08 纯设计工作区的实际目录结构；后续目录调整须同步更新本文件。
