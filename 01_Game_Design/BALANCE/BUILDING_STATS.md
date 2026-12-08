# BUILDING STATS — 建筑与城防数值

> 文档状态：**CONFIRMED（V1 基础）**
> 最后更新：2026-12-08
> 设计阶段：D1 城池规则 / D6 场景需求（V1 基础定稿）
> 定稿方案：[GAME_DESIGN_PLAN.md](../GAME_DESIGN_PLAN.md)
> 相关决策：[D-020、D-021、D-022、D-024](../../00_Project_Management/DECISIONS.md)

## 1. 文档用途

记录城池建筑的数值边界。当前设计**不为城墙、城门、塔楼设置独立生命值**；破点判定以点位守将生命为准。

## 2. 设计结论

- 可攻击点由守将坐镇；守将生命归零即该点攻破。
- 城墙、城门、塔楼、旗帜、装饰是视觉、阻挡与路线元素，不设独立可破坏数值。
- 牵制小兵有独立生命与攻击，但不算建筑。
- 不设计城墙升级、建造、经营或防御设施养成。
- 建筑的具体尺寸、碰撞与遮挡规则待 D7 技术方案与 D6 场景制作确认。

## 3. 建筑数值表（当前）

| 对象 | 生命 | 攻击 | 防御 | 说明 |
| --- | --- | --- | --- | --- |
| 可攻击点守将 | 见 [UNIT_STATS.md](UNIT_STATS.md) | 见 [UNIT_STATS.md](UNIT_STATS.md) | 见 [UNIT_STATS.md](UNIT_STATS.md) | 生命归零即破点 |
| 城墙 | 无独立数值 | — | — | 视觉/阻挡 |
| 城门 | 无独立数值 | — | — | 视觉/阻挡；不单独破坏 |
| 塔楼 | 无独立数值 | — | — | 视觉/高低层次 |
| 旗帜/装饰 | 无 | — | — | 纯表现 |

## 4. 设计边界

- 不得自行给城墙/城门添加生命值、攻击或破坏规则。
- 若未来需要独立城防设施，必须重新决策并补充设计。
- 建筑不能遮挡守将、小兵、路线与目标环。
- 建筑风格必须符合玩具化战国城池方向。

## 5. 关联文档

- [CASTLE_SYSTEM.md](../CASTLE_SYSTEM.md)
- [UNIT_STATS.md](UNIT_STATS.md)
- [ART_REQUIREMENTS.md](../../02_World_And_Art/ART_REQUIREMENTS.md)
- [ENVIRONMENT_STYLE.md](../../02_World_And_Art/ENVIRONMENT_STYLE.md)

## 6. 文档状态

**CONFIRMED（V1 基础）**：建筑数值边界 V1 基础定稿；当前不设独立建筑生命值。
