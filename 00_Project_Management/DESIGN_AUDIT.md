# DESIGN AUDIT — D1–D6 设计完整性与一致性审计

> 文档状态：**CONFIRMED**（审计记录）
> 最后更新：2026-12-08
> 审计范围：`00_Project_Management/`、`01_Game_Design/`、`02_World_And_Art/`、`05_UI_UX/`、`08_Levels/` 全部设计文档
> 审计依据：[GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)、[PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
> 相关决策：[D-020～D-027](DECISIONS.md)

## 1. 审计目的

在用户确认 V1 设计基线前，检查 D1–D6 设计文档的**完整性**（每个交付是否有明确规则、流程、数值基线与边界）与**统一性**（跨文档的数字、术语、关卡、兵种、经济、UI 与美术方向是否一致）。

## 2. 审计方法

1. 以 `GAME_DESIGN_PLAN.md` 为入口，逐项核对 D1–D6 交付文档。
2. 交叉比对关键数字：攻击点数量、选点数量、章节/关卡、守将数量与类别池、兵种/守将数值、克制倍率、金币收支、广告次数、升级/库存成本。
3. 检查规则闭环：选点 → 出兵/补兵 → 交战 → 破点/失败 → 结算。
4. 检查 UI 流程与规则、经济、关卡是否对应。
5. 检查基准文档与 02_World_And_Art 是否仍含旧玩法内容。
6. 运行全项目 Markdown 链接检查、过时术语扫描与状态/任务/版本一致性检查。

## 3. 审计结论

**结论：D1–D6 设计文档内部一致；已按 D-027 定稿为 V1 设计基线。**

- 全部设计文档链接有效，**0 个缺失链接**。
- 未发现旧角色、旧第一章防守关、守城/粮草资源、长矛或旧 UI 生产清单残留。
- D1–D6 的状态在 `GAME_DESIGN_PLAN`、`ROADMAP`、`TASKS`、`PROJECT_OVERVIEW`、`README`、`CLAUDE`、`VERSION`、`CHANGELOG` 中一致。
- 数值已随 D-027 纳入 V1 基线，可在实施阶段按平衡验证调优；调优前不得静默改写。

## 4. 一致性核对表

| 检查项 | 涉及文档 | 结果 |
| --- | --- | --- |
| 核心循环与单局流程 | GAME_DESIGN_PLAN ↔ GAME_RULES ↔ BATTLE_SYSTEM ↔ CORE_GAMEPLAY ↔ UI_GUIDELINES | 一致 |
| 攻击点 1～8、每关 min(3,N) | GAME_DESIGN_PLAN ↔ GAME_RULES ↔ CASTLE_SYSTEM ↔ LEVEL_DESIGN ↔ UI_GUIDELINES | 一致（已修正固定“3 个目标”表述） |
| 12 关 4 章与点位梯度 | LEVEL_DESIGN ↔ LEVEL_GUIDELINES ↔ WORLD_SETTING ↔ COUNTRY_SETTING ↔ BIBLE ↔ ENVIRONMENT_STYLE | 一致 |
| 守将数量/类别池 | LEVEL_DESIGN ↔ RANDOM_SYSTEM ↔ UNIT_SYSTEM ↔ UNIT_STATS ↔ ART_REQUIREMENTS | 一致（每关类别池已精确到数量） |
| 四兵种与守将数值 | UNIT_SYSTEM ↔ UNIT_STATS ↔ BATTLE_SYSTEM ↔ UI_GUIDELINES ↔ ART_REQUIREMENTS | 一致 |
| 克制矩阵与伤害公式 | UNIT_SYSTEM ↔ UNIT_STATS ↔ BATTLE_SYSTEM | 一致 |
| 牵制小兵初始/上限/间隔 | GAME_RULES ↔ BATTLE_SYSTEM ↔ CASTLE_SYSTEM ↔ RANDOM_SYSTEM ↔ UNIT_STATS | 一致（游击号令例外已统一） |
| 金币收支与奖励 | MONETIZATION ↔ PROGRESSION ↔ BATTLE_BALANCE ↔ UI_GUIDELINES | 一致 |
| 广告入口/次数/奖励 | GAME_DESIGN_PLAN ↔ MONETIZATION ↔ UI_GUIDELINES | 一致（已补战斗补金币入口） |
| 兵种升级/库存成本 | UNIT_SYSTEM ↔ UNIT_STATS ↔ MONETIZATION ↔ PROGRESSION | 一致 |
| 5 个核心界面与导航 | GAME_DESIGN_PLAN ↔ UI_GUIDELINES ↔ BATTLE_UI_REFERENCE | 一致 |
| UI-01 参考图与动态点位数 | BATTLE_UI_REFERENCE ↔ UI_GUIDELINES ↔ GAME_RULES | 一致（已标注参考图为 3/3 示例） |
| 基准文档与 02 目录 | BIBLE ↔ WORLD/COUNTRY/ART/CHARACTER/ENVIRONMENT/COLOR/ANIMATION/VISUAL ↔ ART_REQUIREMENTS | 一致（旧内容已清理） |
| 状态/版本/任务 | GAME_DESIGN_PLAN ↔ ROADMAP ↔ TASKS ↔ VERSION ↔ CHANGELOG ↔ README ↔ CLAUDE | 一致 |

## 5. 本次审计修正

1. **GAME_DESIGN_PLAN 状态陈旧**：将“国家顺序/数值/广告/界面仍 PENDING”改为指向 D2–D5 V1 基线；UI 表状态改为 D5 V1 基础。
2. **固定 3 目标表述**：全项目统一为 `min(3, N)`；1～2 点位关卡显示 1/1 或 2/2。
3. **术语统一**：兵种卡槽统一为“库存 + 冷却”，移除“充能”。
4. **相对弱点**：统一为“3 个，点位数少于 3 时标出全部”。
5. **库存软锁**：补充“四兵种库存均为 0 时提示兵营补货；保底军饷只补金币，不补库存”。
6. **战斗补金币**：补充战斗底栏金币不足时的看视频补金币入口（1 次/局，计入每日 5 次）。
7. **关卡类别池**：D2 表精确到每关重甲/劲弩/游击/铁壁数量；RANDOM 说明“有数量按数量，无数量才用权重”。
8. **守将示例名**：在 UNIT_SYSTEM 增加 8 名守将示例编制，标注历史人物仅为设计示例。
9. **章节难度系数**：统一为 1.0 / 1.25 / 1.5 / 1.8，D2/D3/D4 一致。
10. **D-026 基准文档同步**：更新并简化 BIBLE 与 02_World_And_Art，删除守城、粮草、旧第一章、长矛与旧 UI 生产清单；保留核心美术原则。
11. **D-021 历史记录补注**：说明 D-026 后续更新了基准文档 §1.3/§8；旧记录保留为历史。
12. **链接与术语检查**：全项目 0 缺失链接；无旧角色残留。

## 6. V1 基线确认结果（D-027）

以下内容已在 D-027 中随 D1–D6 一并确认为 V1 基线；实施阶段可调优的边界见 [DESIGN_BASELINE_V1.md](DESIGN_BASELINE_V1.md)：

- D2：12 关 4 章国家顺序、点位梯度、每关守将类别池与难度系数。
- D3：四兵种/守将数值、克制矩阵、牵制小兵参数、升级/库存成本。
- D4：金币收支、首通/重复奖励、广告次数/奖励、保底军饷、战败安慰金。
- D5：5 个界面的布局、流程、状态与 UI-01 参考图一致性。
- D6：角色/场景/UI/VFX/音频清单、优先级与规格。
- 守将 V1 工作名采用“类型 + 甲/乙”；历史人物示例名仅作可选文案，最终使用另行确认。

## 7. 仍属 D7/后续的内容

- 技术架构、数据结构、性能预算、微信适配与实施排期。
- 广告 SDK、平台审核、合规与未成年人保护。
- 每关地图布局、路线、碰撞与寻路实现。
- 存档字段、版本迁移与广告计数实现。
- 正式 UI 视觉稿、字号、色值、图标与动效。
- 正式角色/场景/UI 资产制作与评审。
- 内购、主将成长、每日任务等未设计内容。

## 8. 关联文档

- [GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)
- [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)
- [BATTLE_SYSTEM.md](../01_Game_Design/BATTLE_SYSTEM.md)
- [LEVEL_DESIGN.md](../01_Game_Design/LEVEL_DESIGN.md)
- [UNIT_SYSTEM.md](../01_Game_Design/UNIT_SYSTEM.md)
- [UNIT_STATS.md](../01_Game_Design/BALANCE/UNIT_STATS.md)
- [MONETIZATION.md](../01_Game_Design/MONETIZATION.md)
- [UI_GUIDELINES.md](../05_UI_UX/UI_GUIDELINES.md)
- [ART_REQUIREMENTS.md](../02_World_And_Art/ART_REQUIREMENTS.md)
- [DECISIONS.md](DECISIONS.md)

## 9. V1 定稿后的状态同步

2026-12-08，按用户授权（D-027）完成 V1 定稿收尾：

- 16 份 D1–D6 专项文档与 9 份世界观/美术细分文档的状态由 `DRAFT` 升级为 `CONFIRMED（V1 基础）`。
- 统一清除“设计提案 / 待用户评审 / 提案值”等与 V1 定稿冲突的表述；技术规格、正式色值、关卡布局等仍明确标为后续验证。
- `GAME_DESIGN_PLAN`、`DESIGN_BASELINE_V1`、`TASKS`、`ROADMAP`、`PROJECT_OVERVIEW`、`README`、`CLAUDE`、`DIRECTORY_STRUCTURE`、`VERSION`、`CHANGELOG` 状态同步。
- 再次执行全项目链接检查与旧内容扫描；结果记录于 0.14.0 变更。

## 10. 文档状态

**CONFIRMED**：本次审计已实际执行并记录；D1–D6 已在审计后按 D-027 定稿为 V1 设计基线，实施仍需 D7 与用户明确授权。
