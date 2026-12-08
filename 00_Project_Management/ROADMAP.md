# ROADMAP — 项目路线图

> 文档状态：**CONFIRMED**
> 最后更新：2026-12-08
> 定稿方案：[GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)
> 设计基线：[DESIGN_BASELINE_V1.md](DESIGN_BASELINE_V1.md)
> 相关决策：[D-020、D-021、D-022、D-023、D-024、D-027](DECISIONS.md)

## 1. 文档用途

定义项目从设计到发布的阶段方向，并记录各阶段当前状态。路线图不代表功能已经完成或规则已经确认，也不构成开发授权。

## 2. 当前状态

- 项目已按用户 2026-12-08 指令重置为**纯设计工作区**（D-024）。
- **D1–D6 已定稿为 V1 设计基线**（D-027）；D7 技术实施方案与排期待后续讨论。
- 当前没有可运行工程、角色/场景资产、构建产物或测试报告。
- 实施阶段在 D7 完成并获得用户明确授权前不启动。

## 3. 设计阶段（D1–D7）

| 编号 | 设计交付 | 主要文档 | 状态 |
| --- | --- | --- | --- |
| D1 | 玩法规则闭环 | [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)、[BATTLE_SYSTEM.md](../01_Game_Design/BATTLE_SYSTEM.md)、[CASTLE_SYSTEM.md](../01_Game_Design/CASTLE_SYSTEM.md)、[RANDOM_SYSTEM.md](../01_Game_Design/RANDOM_SYSTEM.md) | V1 基础定稿 |
| D2 | 关卡与推图 | [LEVEL_DESIGN.md](../01_Game_Design/LEVEL_DESIGN.md)、[LEVEL_GUIDELINES.md](../08_Levels/LEVEL_GUIDELINES.md) | V1 基础定稿 |
| D3 | 兵种与守将 | [UNIT_SYSTEM.md](../01_Game_Design/UNIT_SYSTEM.md)、[UNIT_STATS.md](../01_Game_Design/BALANCE/UNIT_STATS.md) | V1 基础定稿 |
| D4 | 金币经济与 IAA | [MONETIZATION.md](../01_Game_Design/MONETIZATION.md)、[PROGRESSION.md](../01_Game_Design/PROGRESSION.md)、[BATTLE_BALANCE.md](../01_Game_Design/BALANCE/BATTLE_BALANCE.md) | V1 基础定稿 |
| D5 | 五个核心界面 | [UI_GUIDELINES.md](../05_UI_UX/UI_GUIDELINES.md)、[BATTLE_UI_REFERENCE_v01.md](../05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md) | V1 基础定稿 |
| D6 | 美术需求与视觉规范 | [ART_REQUIREMENTS.md](../02_World_And_Art/ART_REQUIREMENTS.md) | V1 基础定稿 |
| D7 | 技术实施方案与排期 | 待制定 | TODO，待用户讨论 |

**设计基线**：D1–D6 已按 D-027 定稿为 V1 基础；后续调优须记录版本与原因。D7 完成并获得用户授权后才进入实施。

## 4. D7 之后的实施阶段（未启动）

D7 完成并获得用户明确授权后，再按实施计划推进。预计顺序：

1. 核心战斗原型与“破 1 点即胜”闭环。
2. 关卡梯度与守将克制落地。
3. 其余 4 个核心界面与 IAA 广告钩子接入。
4. 经济数值平衡与试玩调优。
5. 微信小游戏适配、测试与发布准备。

具体范围、时间与验收标准在 D7 制定；当前不创建任务编号、不排期。

## 5. 待补充内容

- D1–D6 V1 基线的后续调优意见与测试结论。
- D7 技术方案、性能预算、微信适配、广告 SDK/合规与实施排期。
- 团队分工、生产规模与预算。
- 首个角色（刀盾兵）、首个场景（第 1 关·郑）与首套 UI（UI-01）的制作排期。

## 6. 关联文档

- [GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)
- [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)
- [TASKS.md](TASKS.md)
- [DECISIONS.md](DECISIONS.md)
- [WORKFLOW.md](WORKFLOW.md)
- [PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)

## 7. 文档状态

**CONFIRMED**：D1–D6 已定稿为 V1 设计基线；D7 与实施阶段未启动。禁止把本文件当作开发授权。
