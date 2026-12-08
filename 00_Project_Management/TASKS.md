# TASKS — 任务清单

> 文档状态：**CONFIRMED**
> 最后更新：2026-12-08
> 当前阶段：D1–D6 已定稿为 V1 设计基线；D7 技术架构已定稿；实施未启动
> 定稿方案：[GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)
> 设计基线：[DESIGN_BASELINE_V1.md](DESIGN_BASELINE_V1.md)
> 技术架构：[TECHNICAL_ARCHITECTURE.md](../01_Game_Design/TECHNICAL_ARCHITECTURE.md)
> 相关决策：[D-011、D-020、D-021、D-022、D-023、D-024、D-027、D-028、D-029、D-030、D-031](DECISIONS.md)

## 1. 文档用途

记录当前设计阶段的任务与状态。旧任务历史已按用户 2026-12-08 指令清理，不再保留；本文件只保留当前设计与后续实施任务。

## 2. 任务状态约定

| 状态 | 含义 |
| --- | --- |
| `TODO` | 已识别，尚未开始 |
| `IN_PROGRESS` | 正在执行 |
| `BLOCKED` | 等待用户决策、评审或外部条件 |
| `DONE` | 已完成；设计任务表示已纳入 V1 基线，不代表实施授权 |

## 3. 当前设计任务

| 编号 | 设计交付 | 范围 | 状态 | 产出 |
| --- | --- | --- | --- | --- |
| T-150 | D1 玩法规则闭环 | 选点、出兵、补兵、交战、破点、胜负、失败、暂停/重试 | **DONE（V1 定稿）** | [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)、[BATTLE_SYSTEM.md](../01_Game_Design/BATTLE_SYSTEM.md)、[CASTLE_SYSTEM.md](../01_Game_Design/CASTLE_SYSTEM.md)、[RANDOM_SYSTEM.md](../01_Game_Design/RANDOM_SYSTEM.md) |
| T-151 | D2 关卡与推图 | 12 关 4 章、点位 1～8、守将配置、难度系数、首关教学 | **DONE（V1 定稿）** | [LEVEL_DESIGN.md](../01_Game_Design/LEVEL_DESIGN.md)、[LEVEL_GUIDELINES.md](../08_Levels/LEVEL_GUIDELINES.md) |
| T-152 | D3 兵种与守将 | 四兵种、四类守将、克制矩阵、牵制小兵、升级与库存 | **DONE（V1 定稿）** | [UNIT_SYSTEM.md](../01_Game_Design/UNIT_SYSTEM.md)、[UNIT_STATS.md](../01_Game_Design/BALANCE/UNIT_STATS.md) |
| T-153 | D4 金币经济与 IAA | 金币收支、奖励、广告频次/奖励、保底军饷、平衡目标 | **DONE（V1 定稿）** | [MONETIZATION.md](../01_Game_Design/MONETIZATION.md)、[PROGRESSION.md](../01_Game_Design/PROGRESSION.md)、[BATTLE_BALANCE.md](../01_Game_Design/BALANCE/BATTLE_BALANCE.md) |
| T-154 | D5 五个核心界面 | UI-01～UI-05 布局、流程、状态、组件、文案、适配 | **DONE（V1 定稿）** | [UI_GUIDELINES.md](../05_UI_UX/UI_GUIDELINES.md)、[BATTLE_UI_REFERENCE_v01.md](../05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md) |
| T-155 | D6 美术需求 | 四兵种、八守将、小兵、城池、场景、UI、VFX、音频清单与规格 | **DONE（V1 定稿）** | [ART_REQUIREMENTS.md](../02_World_And_Art/ART_REQUIREMENTS.md) |
| T-156 | D1–D6 V1 设计基线确认 | 用户确认 D1–D6 可作为第一版本基础，剩余基础设计由 Claude 评估定稿 | **DONE** | [DESIGN_BASELINE_V1.md](DESIGN_BASELINE_V1.md)、[D-027](DECISIONS.md) |
| T-157 | D7 技术架构 | 引擎架构、数据结构、性能预算、微信适配、广告接口/Mock | **DONE（CONFIRMED）** | [TECHNICAL_ARCHITECTURE.md](../01_Game_Design/TECHNICAL_ARCHITECTURE.md)；D-031 定稿 |
| T-158 | 实施阶段 | 按 D7 方案创建工程、开发、资产制作与测试 | **BLOCKED** | 等用户明确启动；D-031 明确暂不创建 Cocos 工程 |
| T-159 | D7 实施排期与启动准备 | 排期、人力、工程创建前置清单 | **BLOCKED** | 待用户明确启动后再制定 |

## 4. V1 基线调优关注点

- **D1**：选点数量、出兵/补兵节奏、失败判定、暂停/退出按 V1 基线执行；实施阶段验证手感。
- **D2**：12 关 4 章的国家顺序、点位梯度、难度系数为 V1 基线；关卡布局在生产阶段落地。
- **D3**：四兵种/守将数值、克制矩阵、牵制小兵强度为 V1 基线；按测试调优。
- **D4**：金币收支、广告频次/奖励、保底军饷、升级/库存成本为 V1 基线；须符合平台合规。
- **D5**：5 个界面的布局、流程、状态以 UI-01 参考图与本文为准；视觉稿在制作阶段细化。
- **D6**：角色/场景/UI/VFX/音频清单与优先级为 V1 基线；首个角色刀盾兵、首个场景第 1 关·郑、首套 UI-01。

## 5. 任务维护规则

- 设计阶段只推进 D1–D7，不创建工程、不安装依赖、不制作资产。
- 完成任务必须检查文档完整性、内部一致性与链接。
- 设计任务标记 `DONE` 表示已纳入 V1 基线，不代表获得实施授权。
- 设计变更需更新 `CHANGELOG.md`；重大决策更新 `DECISIONS.md`。
- V1 基线内的数值可调优；未覆盖内容必须保持 `DRAFT`/`PENDING`，不得写成正式规则。

## 6. 关联文档

- [ROADMAP.md](ROADMAP.md)
- [WORKFLOW.md](WORKFLOW.md)
- [CHANGELOG.md](CHANGELOG.md)
- [DECISIONS.md](DECISIONS.md)
- [GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)
- [TECHNICAL_ARCHITECTURE.md](../01_Game_Design/TECHNICAL_ARCHITECTURE.md)

## 7. 文档状态

**CONFIRMED**：D1–D6 已定稿为 V1 设计基线；D7 技术架构已定稿（D-031）；实施阶段与排期保持 `BLOCKED`，暂不创建 Cocos 工程。
