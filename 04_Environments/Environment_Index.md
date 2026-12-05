# ENVIRONMENT INDEX — 场景资源索引

> 文档状态：**DRAFT**
> 最后更新：2026-12-05

## 1. 文档用途

集中索引地图、城池、城墙、城门、塔楼、防御建筑及战场资源状态。所有条目目前仅代表目录或玩法对象已预留，不代表已存在正式场景美术资源。

## 2. 已确认边界

- 地图、建筑和人物统一采用 45° 等距视角。
- 场景采用模块化设计。
- 城池可以拥有超过三个攻击点，玩家每关只能选择三个攻击点。
- 城池可以配置不同防御设施和布防组合。
- 玩家起点为中山国，但中山国城池的具体视觉和关卡定位尚未设计。
- 不得复制其他作品的受保护场景、建筑或 UI 资产。

## 3. 场景资源索引

| 资源名称 | 类别 | 所属地图/国家 | 设计状态 | 最终资源状态 | 对应目录 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 地图模板 | 地图结构 | 待定 | NOT_STARTED | 无正式资源 | [Maps/Map_Templates/](Maps/Map_Templates/) | 模块化布局规范待设计 |
| 地形 | 地图地形 | 待定 | NOT_STARTED | 无正式资源 | [Maps/Terrain/](Maps/Terrain/) | 地形类型和尺寸待设计 |
| 场景装饰 | 地图装饰 | 待定 | NOT_STARTED | 无正式资源 | [Maps/Decorations/](Maps/Decorations/) | 不得遮挡战斗信息 |
| 中山国城池 | 城池 | 中山国（玩家起点） | NOT_STARTED | 无正式资源 | [Castles/Zhongshan/](Castles/Zhongshan/) | 具体视觉与结构待定 |
| 城墙 | 城池防御设施 | 通用/待定 | NOT_STARTED | 无正式资源 | [Castles/City_Walls/](Castles/City_Walls/) | 功能与规格待设计 |
| 城门 | 城池防御设施 | 通用/待定 | NOT_STARTED | 无正式资源 | [Castles/Gates/](Castles/Gates/) | 功能与规格待设计 |
| 塔楼 | 城池防御设施 | 通用/待定 | NOT_STARTED | 无正式资源 | [Castles/Towers/](Castles/Towers/) | 功能与规格待设计 |
| 防御建筑 | 城池防御设施 | 通用/待定 | NOT_STARTED | 无正式资源 | [Castles/Defensive_Buildings/](Castles/Defensive_Buildings/) | 玩法类型与数量待设计 |
| 战场地面 | 战场环境 | 待定 | NOT_STARTED | 无正式资源 | [Battlefield/Ground/](Battlefield/Ground/) | 可读性和模块规格待定 |
| 战场障碍 | 战场环境 | 待定 | NOT_STARTED | 无正式资源 | [Battlefield/Obstacles/](Battlefield/Obstacles/) | 是否影响战斗规则待定 |
| 战场道具 | 战场环境 | 待定 | NOT_STARTED | 无正式资源 | [Battlefield/Props/](Battlefield/Props/) | 功能与美术方向待定 |
| 场景正式导出 | 导出资源 | 通用/待定 | NOT_STARTED | 无正式资源 | [Export/](Export/) | 只允许审核通过资源进入 |

## 4. 状态说明

- **设计状态**：尚无经过批准的场景设计稿。
- **最终资源状态**：当前没有任何模型、贴图、地图或特效成品。
- **对应目录**：目录已建立，内部仅有 `.gitkeep` 占位文件。
- **所属国家/地图**：除中山国与玩家起点的关系外，具体归属和关卡用途均未确认。
- **“通用/待定”**：表示资源分类可能跨场景使用，不代表已经设计为通用资产。

## 5. 现有资源规模

| 类型 | 数量 |
| --- | --- |
| 已批准地图模板 | 0 |
| 已批准城池设计 | 0 |
| 已完成城墙、城门或防御建筑资产 | 0 |
| 已完成地形或战场资产 | 0 |
| 正式导出场景资产 | 0 |

数量为 0 表示本阶段尚未生产美术资源，不代表项目不计划制作这些内容。

## 6. 命名与导出门槛

正式场景资源命名应使用：

- 建筑或对象名称 + 视图/用途 + 版本号。
- 示例：`Zhongshan_Castle_v01.png`。
- 不得使用 `final`、`最终版`、`final_final2` 等命名。
- 概念、设计、模型、导出资源分别存放，不混用目录。
- 只有经过视觉、比例、45° 视角和技术检查的资源才能进入正式 `export/`。

具体导出格式、尺寸和压缩标准待技术验证。

## 7. 待补充内容

- 中山国城池的正式设计。
- 其他国家城池与地图资源。
- 地图模块规格和拼接规范。
- 城墙、城门、塔楼及防御建筑的功能和视觉分类。
- 攻击点的美术表现。
- 地形、障碍与道具的关卡用途。
- 场景资源命名台账、版本和审核记录。
- 导出格式、性能和内存预算。

## 8. 关联文档

- [ENVIRONMENT_STYLE.md](../02_World_And_Art/ENVIRONMENT_STYLE.md)
- [CAMERA_AND_VIEW.md](../02_World_And_Art/CAMERA_AND_VIEW.md)
- [VISUAL_GUIDELINES.md](../02_World_And_Art/VISUAL_GUIDELINES.md)
- [CASTLE_SYSTEM.md](../01_Game_Design/CASTLE_SYSTEM.md)
- [LEVEL_DESIGN.md](../01_Game_Design/LEVEL_DESIGN.md)
- [COUNTRY_SETTING.md](../02_World_And_Art/COUNTRY_SETTING.md)
- [BUILDING_STATS.md](../01_Game_Design/BALANCE/BUILDING_STATS.md)

## 9. 文档状态

**DRAFT**：场景索引和资源分类已建立；所有地图、城池与建筑资产均未开始制作，玩法功能与尺寸参数待设计。
