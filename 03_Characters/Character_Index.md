# CHARACTER INDEX — 人物资源索引

> 文档状态：**DRAFT**
> 最后更新：2026-12-05
> 上位基准：[PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)（V1.0）
> 基准章节：§2.4、§4
> 本文性质：基准文档的细分展开，不替代原文

## 1. 文档用途与基准优先级

集中索引角色资源、设计状态、动画状态和最终导出状态，避免把预留目录误认为已完成角色。当前没有任何具名角色设定、设计稿、模型、动画或正式资源。

- 基准文档是角色方向、国家归属与首批兵种的第一依据。
- 本文中的资源分类名不等于正式名称、国家归属、战斗定位或数值。
- 基准文档中的“建议”“暂定”内容，本文保持同样状态。

## 2. 已确认的资源分类

项目初始结构预留了玩家主将、Spearman、Shieldman、Archer、Demolition，以及敌方 Infantry、Elite 资源分类。资源分类名称不代表正式国家归属、战斗定位或完整玩法机制。

目前除 Spearman 外，其他角色目录只建立分类层级，尚未建立概念、设计、模型、动画、特效和导出子目录。是否按 Spearman 的完整资源结构扩展，待各角色正式立项时确认。

## 3. 基准文档的首批兵种方向

基准文档建议先建立以下基础兵种：长矛兵、盾兵、弩兵、剑兵、骑兵、战车单位（后续特色单位）。完整定义、视觉辨识重点与现有目录对应关系见 [CHARACTER_STYLE.md](../02_World_And_Art/CHARACTER_STYLE.md) 第 5 节。

资源目录对应摘要：

| 基准兵种方向 | 现有目录 | 状态 |
| --- | --- | --- |
| 长矛兵 | `Infantry/Spearman/` | 语义对应；基准文档建议首个角色为中山国长矛兵，正式确认待批准 |
| 盾兵 | `Infantry/Shieldman/` | 语义对应；定位与数值待设计 |
| 弩兵 | `Infantry/Archer/` | 目录名为 Archer；正式远程定位按基准文档校准为弩兵方向，命名是否调整待确认 |
| 剑兵 | 无 | 待立项 |
| 骑兵 | 无 | 待立项；人物与马匹统一卡通风格 |
| 战车单位 | 无 | 后续特色单位，是否首发待确认 |
| 工程/特殊攻城 | 可能与 `Infantry/Demolition/` 相关 | 目录名不代表正式定位 |

## 4. 角色资产索引

| 人物名称 | 所属国家 | 兵种/类别 | 角色定位 | 设计状态 | 动画状态 | 最终资源状态 | 对应目录 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Player_General | 中山国（基准文档设定玩家为虚构的中山国年轻统帅；资源名不代表正式身份） | 玩家主将 | 待设计（PENDING） | 未开始（NOT_STARTED） | 未开始（NOT_STARTED） | 无正式资源 | [Player_General/](Player_General/) |
| Spearman | 中山国（基准文档建议首个角色为中山国长矛兵；待正式确认） | 长矛兵 / 玩家步兵资源分类 | 基础近战单位（基准文档方向） | 未开始（NOT_STARTED）；已建立规格文档 | 未开始（NOT_STARTED） | 无正式资源 | [Infantry/Spearman/](Infantry/Spearman/) |
| Shieldman | 待定 | 盾兵 / 玩家步兵资源分类 | 防御单位（基准文档方向） | 未开始（NOT_STARTED） | 未开始（NOT_STARTED） | 无正式资源 | [Infantry/Shieldman/](Infantry/Shieldman/) |
| Archer | 待定 | 弩兵方向 / 玩家步兵资源分类 | 远程单位（基准文档方向；正式定位待确认） | 未开始（NOT_STARTED） | 未开始（NOT_STARTED） | 无正式资源 | [Infantry/Archer/](Infantry/Archer/) |
| Demolition | 待定 | 玩家步兵资源分类 | 待设计（PENDING；不得由目录名推断工程/爆破定位） | 未开始（NOT_STARTED） | 未开始（NOT_STARTED） | 无正式资源 | [Infantry/Demolition/](Infantry/Demolition/) |
| Enemy Infantry | 待定 | 敌方步兵资源分类 | 待设计（PENDING） | 未开始（NOT_STARTED） | 未开始（NOT_STARTED） | 无正式资源 | [Enemies/Infantry/](Enemies/Infantry/) |
| Enemy Elite | 待定 | 敌方精英资源分类 | 待设计（PENDING） | 未开始（NOT_STARTED） | 未开始（NOT_STARTED） | 无正式资源 | [Enemies/Elite/](Enemies/Elite/) |

## 5. 字段说明

- **所属国家**：除基准文档明确的方向外，多数角色仍未确认。玩家从中山国开始，并不意味着所有角色都属于中山国。
- **角色定位**：基准文档给出了首批兵种的美术与轮廓方向；具体战斗作用、数值和机制仍未设计。
- **设计状态**：尚无批准的角色设计稿。
- **动画状态**：尚无待机、跑动、攻击、受击或死亡动画。
- **最终资源状态**：所有 `export/` 均为空，仅有 `.gitkeep` 目录占位。
- **对应目录**：目录存在本身不代表内部已有资产。

## 6. 可用资源现状

| 资源层级 | 当前情况 |
| --- | --- |
| 概念设计 | 无正式概念图或批准方向 |
| 设计稿 | 无 |
| 模型/源文件 | 无 |
| 动画 | 无 |
| 特效 | 无 |
| 正式导出 | 无 |

## 7. 新增角色流程

1. 确认角色名称、国家、类别与战斗定位（设计未确认前不得凭目录名称推定）。
2. 核对基准文档与 [CHARACTER_STYLE.md](../02_World_And_Art/CHARACTER_STYLE.md)，确认角色属于已确认的兵种方向。
3. 建立角色目录及与 Spearman 一致的必要子目录。
4. 创建 `CHARACTER_SPEC.md`。
5. 完成概念设计与审核。
6. 完成 45° 视角、比例、材质和动作规划验证。
7. 完成模型/动画/特效并审核。
8. 仅将批准且通过技术检查的资源移至 `export/`。
9. 更新本索引与相关任务、变更记录。

## 8. 待补充内容

- 首个正式角色（基准文档建议中山国长矛兵）的确认与角色规格。
- 首批兵种（长矛兵、盾兵、弩兵、剑兵、骑兵、战车单位）的正式名称、国家归属与战斗定位。
- 各国角色阵容与出场关系。
- 角色比例尺、视图规范和色彩方案。
- 每角色动画清单和技术规格。
- 批准记录、版本记录和正式导出台账。

## 9. 关联文档

- [PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [CHARACTER_STYLE.md](../02_World_And_Art/CHARACTER_STYLE.md)
- [WORLD_SETTING.md](../02_World_And_Art/WORLD_SETTING.md)
- [Spearman CHARACTER_SPEC](Infantry/Spearman/CHARACTER_SPEC.md)
- [UNIT_SYSTEM.md](../01_Game_Design/UNIT_SYSTEM.md)
- [ANIMATION_GUIDELINES.md](../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [VISUAL_GUIDELINES.md](../02_World_And_Art/VISUAL_GUIDELINES.md)
- [UNIT_STATS.md](../01_Game_Design/BALANCE/UNIT_STATS.md)

## 10. 文档状态

**DRAFT**：索引结构、资源分类、基准文档首批兵种方向与首个角色建议已记录；没有任何人物设计或资产完成，正式角色名称、国家归属、定位与资源状态仍待推进。
