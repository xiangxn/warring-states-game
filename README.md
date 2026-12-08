# warring-states-game

战国题材微信小游戏项目。

> 项目状态：**纯设计阶段（D-024）——D1–D6 与 D7 技术架构均已定稿；实施未启动，暂不创建 Cocos 工程**
> 文档状态：**CONFIRMED**
> 最后更新：2026-12-08

## 文档用途

作为项目入口，说明项目当前状态、已确认范围、目录导航和基本协作约定，并指向详细的设计、美术与管理文档。

## 当前已确认内容

本项目是一款以中国战国时期为背景的微信小游戏，定稿方案名称为 **《战国破城》**。游戏采用真实战国历史国家作为世界观基础，玩家从中山国出发，逐步涉及其他国家。

产品定位为垂直竖屏（9:16）、3/4 俯视、单手操作的轻策略攻城闯关游戏，商业化以 IAA 为主。核心体验围绕“由小国到大国”的城池征伐：单城 1～8 个可攻击点，每关最多选 3 点，守将随机落位，破任意 1 点即胜；全局仅“金币”一种资源，金币购买兵力并支持中途补兵；规划 5 个核心界面；首批四兵种为刀盾兵、弓箭手、骑兵、战国冲车；激励视频可获取金币或城防布防图，布防图默认选中 3 个“相对弱点”但不保证攻下。完整定稿见 [GAME_DESIGN_PLAN.md](01_Game_Design/GAME_DESIGN_PLAN.md)。

视觉方向为清爽、明亮、可爱、精致的卡通 3D，采用 Q 版大头、厚重描边、立体质感与圆润按钮，参考《皇室战争》的整体视觉品质与清晰度，但不复制其任何受版权保护的资产。场景统一采用 45° 等距视角，战斗画面为竖屏 3/4 俯视。

世界观、美术、人物、场景与 UI 设计必须以 [项目世界观与美术基准文档](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)（V1.0）为第一依据；该文档原文完整保留，不得由其他概述文档替代。定稿方案与基准文档游戏层草案的取代关系见 D-021。

UI-01 已按用户提供的 [攻城主界面参考图](05_UI_UX/Battle_UI/Battle_Main_UI_Reference_v01.jpg) 确认布局与视觉方向，说明见 [BATTLE_UI_REFERENCE_v01.md](05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md)。参考图中的金币、兵种消耗与守将数值仅为 UI 示例，不是已批准平衡数值。

## 当前阶段说明

项目已按用户 2026-12-08 指令重置为**纯设计阶段**：

- 保留设计、管理与基准文档。
- 已删除 Demo A、Blender 工具、测试报告、角色/场景资产、发布与参考素材等实施内容，不保留归档（D-023/D-024）。
- 当前工作区没有可运行工程、角色/场景资产、构建产物或测试报告。
- **D1–D6 已定稿为 V1 设计基线**（D-027）：玩法规则、关卡与推图、兵种与守将、金币经济与 IAA、5 个核心界面、美术需求。
- **D7 技术架构已定稿**（Cocos Creator 3.8 LTS + TypeScript，D-031）；用户明确暂不创建 Cocos 工程，实施与排期未启动。
- 设计定稿标准：D1–D6 与 D7 技术架构均已定稿；用户明确启动实施后才创建 Cocos 工程。
- 未制作正式角色、地图、UI、特效或音频资源；没有正式数值、微信小游戏构建或真机验证。

请勿把文档中的方向性描述、参考图或占位目录理解为已完成的功能或已确认的数值。

## 关联文档与快速导航

| 入口 | 说明 |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | Claude Code 必须遵守的项目总指引 |
| [DIRECTORY_STRUCTURE.md](DIRECTORY_STRUCTURE.md) | 当前设计工作区目录与文档状态 |
| [世界观与美术基准文档](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md) | 世界观、美术、人物、场景与 UI 的最高设计依据 |
| [定稿产品方案](01_Game_Design/GAME_DESIGN_PLAN.md) | 《战国破城》产品定位、5 界面、核心机制、IAA、兵种守将与推进路线（CONFIRMED） |
| [V1 设计基线](00_Project_Management/DESIGN_BASELINE_V1.md) | D1–D6 定稿范围、规则决定、调优边界与 D7 技术架构（D-027） |
| [D7 技术架构](01_Game_Design/TECHNICAL_ARCHITECTURE.md) | Cocos Creator 工程架构、战斗模拟、配置存档、微信适配、资源与性能、测试构建（CONFIRMED） |
| [项目概览](00_Project_Management/PROJECT_OVERVIEW.md) | 定位、平台、玩法与当前设计阶段 |
| [路线图](00_Project_Management/ROADMAP.md) | 设计定稿阶段 D1–D7 与设计后的实施路线 |
| [任务清单](00_Project_Management/TASKS.md) | 当前设计任务与实施任务状态 |
| [设计审计](00_Project_Management/DESIGN_AUDIT.md) | D1–D6 完整性与一致性审计记录 |
| [决策记录](00_Project_Management/DECISIONS.md) | 已确认决策及影响范围 |
| [工作流程](00_Project_Management/WORKFLOW.md) | 设计、资源与开发协作流程 |
| [游戏概念](01_Game_Design/GAME_CONCEPT.md) | 游戏概念与题材定位 |
| [核心玩法](01_Game_Design/CORE_GAMEPLAY.md) | 核心玩法循环与已确认边界 |
| [游戏规则](01_Game_Design/GAME_RULES.md) | 当前确认的规则与未决规则 |
| [战斗系统](01_Game_Design/BATTLE_SYSTEM.md) | 战斗流程、胜负与待设计内容 |
| [城池系统](01_Game_Design/CASTLE_SYSTEM.md) | 攻击点、守将与城防边界 |
| [兵种系统](01_Game_Design/UNIT_SYSTEM.md) | 四兵种、守将体系与待设计数值 |
| [关卡设计](01_Game_Design/LEVEL_DESIGN.md) | 推图顺序、点位梯度与关卡框架 |
| [商业化](01_Game_Design/MONETIZATION.md) | IAA 方向、激励视频与待定参数 |
| [美术方向](02_World_And_Art/ART_DIRECTION.md) | 视觉目标与禁止项 |
| [美术需求](02_World_And_Art/ART_REQUIREMENTS.md) | D6 角色/场景/UI/VFX/音频资源清单与规格 |
| [角色风格](02_World_And_Art/CHARACTER_STYLE.md) | 首批四兵种与角色规范 |
| [UI 规范](05_UI_UX/UI_GUIDELINES.md) | UI 视觉原则与 5 个核心界面 |
| [攻城战斗主界面参考](05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md) | UI-01 布局与视觉参考（D-022） |
| [关卡规范](08_Levels/LEVEL_GUIDELINES.md) | 关卡设计边界 |

## 根目录结构

```text
warring-states-game/
├── CLAUDE.md
├── README.md
├── DIRECTORY_STRUCTURE.md
├── .gitignore
├── 00_Project_Management/     # 项目管理
├── 01_Game_Design/            # 游戏设计
├── 02_World_And_Art/          # 世界观与美术基准
├── 05_UI_UX/                  # UI 规范与主界面参考
└── 08_Levels/                 # 关卡规范
```

已按 D-024 删除的目录：`03_Characters/`、`04_Environments/`、`06_Assets/`、`07_Development/`、`09_Testing/`、`10_Releases/`、`11_References/`、`99_Archive/`。

## 约定

- 所有项目文件保留在项目根目录内。
- 新增 Markdown 使用大写英文加下划线命名。
- 当前只新增设计、管理与基准文档；不创建工程、工具、测试、资产、构建或发布目录。
- 未确认的设计与数值必须标记为 `PENDING`，不得伪装为既定规则。
- 被移除的实施内容不保留归档副本；设计定稿前不恢复实施目录。

## 后续需要补充的内容

- D1–D6 V1 基线的后续调优意见与测试结论。
- 实施启动后的工程创建、实施排期、性能实测与广告供应商评估；当前不创建 Cocos 工程。
- 正式角色、场景、UI、动画、特效与音频资源制作。
- 可玩原型的战斗平衡与试玩调优。

以上内容尚未完成或尚待确认，详细状态见各专项文档。

## 开始工作前

请先阅读 [CLAUDE.md](CLAUDE.md)、[WORKFLOW.md](00_Project_Management/WORKFLOW.md)、[GAME_DESIGN_PLAN.md](01_Game_Design/GAME_DESIGN_PLAN.md) 与 [PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)。D1–D6 与 D7 技术架构已定稿，但当前不创建工程、不安装依赖、不制作资产、不编写业务代码；用户明确启动实施前，不进入实施。

## 文档状态

**CONFIRMED**：README 所记录的项目背景、当前仓库状态和导航信息与本次交付一致。它不表示任何待补充设计已经完成。
