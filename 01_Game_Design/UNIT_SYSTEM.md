# UNIT SYSTEM — 兵种系统

> 文档状态：**PENDING**
> 最后更新：2026-12-05
> 上位基准：[PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)（V1.0）
> 基准章节：§4.3

## 1. 文档用途

记录兵种系统的当前已知资源和设计空白。本文不定义兵种定位、技能、攻击关系或任何数值。

## 2. 已确认的资源分类

以下分类来自项目初始目录结构，属于资源管理范围，不等于战斗机制已经确定：

| 分类 | 初始资源目录 | 当前可确认信息 | 未确认内容 |
| --- | --- | --- | --- |
| 玩家主将 | `03_Characters/Player_General/` | 已预留玩家主将资源位置；基准文档设定玩家为虚构的中山国年轻军事统帅 | 正式姓名、具体造型、战斗作用、是否亲自上阵、成长方式 |
| Spearman | `03_Characters/Infantry/Spearman/` | 已预留角色目录和详细规格文档；属于玩家步兵资源分类 | 正式名称、定位、武器细节、数值、技能、部署规则 |
| Shieldman | `03_Characters/Infantry/Shieldman/` | 已预留玩家步兵资源分类 | 与 Spearman 的玩法差异、防御机制及全部数值 |
| Archer | `03_Characters/Infantry/Archer/` | 已预留玩家步兵资源分类 | 射程、攻击方式、数值与与其他兵种的关系 |
| Demolition | `03_Characters/Infantry/Demolition/` | 已预留玩家步兵资源分类 | 功能定位、目标、效果范围及全部数值 |
| Enemy Infantry | `03_Characters/Enemies/Infantry/` | 已预留敌方步兵资源分类 | 敌方兵种构成、AI 行为、数值与关卡用法 |
| Enemy Elite | `03_Characters/Enemies/Elite/` | 已预留敌方精英资源分类 | 精英定义、出现条件、机制与数值 |

目录名称是资源组织名称，不应自动视为面向玩家的正式文案或最终定位。

### 2.1 基准文档的首批兵种方向

基准文档建议先建立以下基础兵种（美术与角色方向，不是战斗数值或正式规则）：

- 长矛兵：近战基础单位，轮廓由长矛和头盔构成。
- 盾兵：防御单位，以大盾牌和稳重姿态形成辨识度。
- 弩兵：远程单位，突出战国弩的结构特征。
- 剑兵：灵活近战单位，动作敏捷。
- 骑兵：高机动单位，人物与马匹都采用统一卡通风格。
- 战车单位：后续特色单位，需结合关卡和性能决定是否进入首发版本。

现有资源目录 `Spearman`、`Shieldman`、`Archer` 可分别对应长矛兵、盾兵、弩兵的语义方向；`Archer` 的正式定位需按基准文档校准为弩兵方向，目录命名是否调整待确认。`Demolition` 不代表正式工程/爆破定位。剑兵、骑兵和战车单位尚无独立目录。以上对应关系不构成战斗定位或数值确认，详见 [CHARACTER_STYLE.md](../02_World_And_Art/CHARACTER_STYLE.md)。

## 3. 当前确认的边界

- 兵种组合是核心玩法的组成部分。
- 视觉上，不同兵种必须具有清晰区别。
- 同一人物的造型和动作必须符合战国历史元素与卡通 3D、Q 版比例方向。
- 人物动作质量是核心品质要求，且需验证 45° 场景中的实际效果。
- 任何具体属性、机制、克制和部署规则均未确认。

## 4. 待设计内容

### 4.1 战斗定位

- 每种兵种的目标、职责、操作难度和团队作用。
- 兵种之间的协同、克制和反制方式。
- 是否区分普通兵、精英兵和首领。
- 玩家主将是否作为战场单位存在。

### 4.2 数值与成长

- 生命值、攻击力、攻击速度、移动速度、射程等基础属性。
- 部署消耗、冷却、编队上限或其他限制。
- 等级、升星、装备、技能或养成方式。
- 获得方式、稀有度与成长曲线。

### 4.3 战斗行为

- 自动攻击、主动技能或玩家指令的范围。
- 目标选择、寻路、阻挡、集火及撤退规则。
- 受击、硬直、死亡和复活规则。
- 兵种在城防环境中的交互方式。

### 4.4 资源与表现

- 每个兵种的正式名称、国家归属和叙事身份。
- 武器、盔甲、配色和轮廓区分方案。
- 站立、跑动、攻击、受击和死亡等动画规格。
- 特效、音效和 UI 图标规范。

## 5. 数值状态

所有兵种数值均为 **PENDING**。禁止在本文件、配置或原型中填入推测数值并当作正式数据。任何后续数值必须进入 [BALANCE/UNIT_STATS.md](BALANCE/UNIT_STATS.md) 并标明版本与审核状态。

## 6. 关联文档

- [PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [CORE_GAMEPLAY.md](CORE_GAMEPLAY.md)
- [BATTLE_SYSTEM.md](BATTLE_SYSTEM.md)
- [UNIT_STATS.md](BALANCE/UNIT_STATS.md)
- [Character_Index.md](../03_Characters/Character_Index.md)
- [Spearman CHARACTER_SPEC](../03_Characters/Infantry/Spearman/CHARACTER_SPEC.md)
- [CHARACTER_STYLE.md](../02_World_And_Art/CHARACTER_STYLE.md)
- [ANIMATION_GUIDELINES.md](../02_World_And_Art/ANIMATION_GUIDELINES.md)

## 7. 文档状态

**PENDING**：资源分类已预留，但兵种玩法设计尚未开始。除“兵种需有清晰视觉区别”和“动作质量为核心要求”外，不得将任何兵种定位或数值视为已确认。
