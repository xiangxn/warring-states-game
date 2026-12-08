# ROADMAP — 项目路线图

> 文档状态：**CONFIRMED**
> 最后更新：2026-12-08
> 定稿方案：[GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)
> 设计基线：[DESIGN_BASELINE_V1.md](DESIGN_BASELINE_V1.md)
> 相关决策：[D-020、D-021、D-022、D-023、D-024、D-027、D-028、D-029、D-030、D-031](DECISIONS.md)

## 1. 文档用途

定义项目从设计到发布的阶段方向，并记录各阶段当前状态。路线图不代表功能已经完成或规则已经确认，也不构成开发授权。

## 2. 当前状态

- 项目已按用户 2026-12-08 指令重置为**纯设计工作区**（D-024）。
- **D1–D6 已定稿为 V1 设计基线**（D-027）；**D7 技术架构已定稿**（D-031），实施未启动，暂不创建 Cocos 工程。
- 当前没有可运行工程、角色/场景资产、构建产物或测试报告。
- 实施阶段在用户明确启动前不启动；D7 技术架构定稿不等于实施授权。

## 3. 设计阶段（D1–D7）

| 编号 | 设计交付 | 主要文档 | 状态 |
| --- | --- | --- | --- |
| D1 | 玩法规则闭环 | [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)、[BATTLE_SYSTEM.md](../01_Game_Design/BATTLE_SYSTEM.md)、[CASTLE_SYSTEM.md](../01_Game_Design/CASTLE_SYSTEM.md)、[RANDOM_SYSTEM.md](../01_Game_Design/RANDOM_SYSTEM.md) | V1 基础定稿 |
| D2 | 关卡与推图 | [LEVEL_DESIGN.md](../01_Game_Design/LEVEL_DESIGN.md)、[LEVEL_GUIDELINES.md](../08_Levels/LEVEL_GUIDELINES.md) | V1 基础定稿 |
| D3 | 兵种与守将 | [UNIT_SYSTEM.md](../01_Game_Design/UNIT_SYSTEM.md)、[UNIT_STATS.md](../01_Game_Design/BALANCE/UNIT_STATS.md) | V1 基础定稿 |
| D4 | 金币经济与 IAA | [MONETIZATION.md](../01_Game_Design/MONETIZATION.md)、[PROGRESSION.md](../01_Game_Design/PROGRESSION.md)、[BATTLE_BALANCE.md](../01_Game_Design/BALANCE/BATTLE_BALANCE.md) | V1 基础定稿 |
| D5 | 五个核心界面 | [UI_GUIDELINES.md](../05_UI_UX/UI_GUIDELINES.md)、[BATTLE_UI_REFERENCE_v01.md](../05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md) | V1 基础定稿 |
| D6 | 美术需求与视觉规范 | [ART_REQUIREMENTS.md](../02_World_And_Art/ART_REQUIREMENTS.md) | V1 基础定稿 |
| D7 | 技术架构 | [TECHNICAL_ARCHITECTURE.md](../01_Game_Design/TECHNICAL_ARCHITECTURE.md) | CONFIRMED（实施未启动） |

**设计基线**：D1–D6 已按 D-027 定稿为 V1 基础；D7 技术架构已按 D-031 定稿。实施阶段仍未启动，需用户单独明确授权后才创建 Cocos 工程。

## 4. D7 之后的实施阶段（未启动）

D7 技术架构已定稿；用户明确启动实施后，再按实施计划推进。预计顺序：

1. 核心战斗原型与“破 1 点即胜”闭环。
2. 关卡梯度与守将克制落地。
3. 其余 4 个核心界面与广告接口/Mock 接入。
4. 经济数值平衡与试玩调优。
5. 微信小游戏适配、测试与发布准备。

具体范围、时间与验收标准在实施启动后制定；当前不创建任务编号、不排期。

## 5. 待补充内容

- D1–D6 V1 基线的后续调优意见与测试结论。
- 实施启动后的工程创建、排期、性能实测、微信适配与广告供应商评估；当前不创建 Cocos 工程。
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

**CONFIRMED**：D1–D6 已定稿为 V1 设计基线；D7 技术架构已定稿（D-031）。实施阶段未启动，暂不创建 Cocos 工程。禁止把本文件当作开发授权。
