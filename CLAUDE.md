# CLAUDE.md — 项目总指引

> 适用范围：`warring-states-game` 项目的全部设计、资源、开发、测试与发布工作。
> 文档状态：**CONFIRMED**
> 最后更新：2026-12-08
> 最高设计基准：[PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
> 玩法定稿：[GAME_DESIGN_PLAN.md](01_Game_Design/GAME_DESIGN_PLAN.md)（D-020，2026-12-08）
> V1 设计基线：[DESIGN_BASELINE_V1.md](00_Project_Management/DESIGN_BASELINE_V1.md)（D-027，2026-12-08）
> D7 技术架构：[TECHNICAL_ARCHITECTURE.md](01_Game_Design/TECHNICAL_ARCHITECTURE.md)（D-031，2026-12-08）

## 1. 项目基本介绍

`warring-states-game` 是一款以中国战国时期为故事背景的微信小游戏。项目采用真实战国历史国家作为世界观基础，玩家从中山国开始游戏，并逐步接触其他战国国家。历史元素是游戏背景与视觉灵感来源，但本项目不追求严肃的历史模拟。

项目已按 D-024 重置为**纯设计阶段**：保留设计、管理与基准文档；Demo A、Blender 工具、测试报告、角色/场景资产与实施内容已移除，不保留归档。D1–D6 已按 D-027 定稿为 V1 设计基线，D7 技术架构已按 D-031 定稿；但实施未启动，用户明确暂不创建 Cocos 工程。用户单独明确启动实施前，不创建工程、不安装依赖、不制作资产、不编写业务代码。任何未在文档中明确标记为 `CONFIRMED` 的内容都不能被当作既定事实。

## 2. 设计与美术的基准文档（最高优先级）

`02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md`（《战国题材卡通战争小游戏｜项目世界观与美术基准文档》，V1.0）是本项目世界观、美术、人物、场景与 UI 设计的**第一依据和上位文档**。原文必须完整保留，不得遗漏。

强制规则：

1. **所有世界观、美术和人物设计工作，必须优先参考 `PROJECT_WORLD_AND_ART_BIBLE.md`。** 开始相关任务前，先阅读该基准文档，再阅读对应细分文档。
2. 所有细分文档只能由该基准文档派生或在其框架内补充，不得与该基准文档冲突，不得用新写的概述文档替代原文。
3. 不得删除、替换、改名、覆盖、缩编或擅自改写该基准文档的原文及已确认设定。确需修订时，必须取得用户明确授权，并以保留原文、追加修订说明或新建版本的方式进行。
4. 基准文档未覆盖、未确认或存在争议的内容，只能标记为 `DRAFT` 或 `PENDING`，不得自行补成已确认设定。
5. 细分文档与基准文档不一致时，以基准文档为准；必须先修正细分文档，不能反过来改写基准文档。
6. 确需偏离基准文档时，停止实施，说明冲突与理由并请求用户决策；获准后在 `00_Project_Management/DECISIONS.md` 中追加决策记录。
7. 文档优先级为：**用户最新明确决策 > `PROJECT_WORLD_AND_ART_BIBLE.md` > 细分设计文档 > 其他资料与口头说明**。用户的明确决策仍需按第 9 节记录。

由基准文档派生的核心细分文档包括：

- [WORLD_SETTING.md](02_World_And_Art/WORLD_SETTING.md)
- [COUNTRY_SETTING.md](02_World_And_Art/COUNTRY_SETTING.md)
- [ART_DIRECTION.md](02_World_And_Art/ART_DIRECTION.md)
- [CHARACTER_STYLE.md](02_World_And_Art/CHARACTER_STYLE.md)
- [ENVIRONMENT_STYLE.md](02_World_And_Art/ENVIRONMENT_STYLE.md)
- [COLOR_PALETTE.md](02_World_And_Art/COLOR_PALETTE.md)
- [CAMERA_AND_VIEW.md](02_World_And_Art/CAMERA_AND_VIEW.md)
- [ANIMATION_GUIDELINES.md](02_World_And_Art/ANIMATION_GUIDELINES.md)
- [VISUAL_GUIDELINES.md](02_World_And_Art/VISUAL_GUIDELINES.md)
- [UI_GUIDELINES.md](05_UI_UX/UI_GUIDELINES.md)
- [LEVEL_GUIDELINES.md](08_Levels/LEVEL_GUIDELINES.md)

## 3. 已确认的游戏背景与玩法概要

### 3.1 世界观

- 故事背景：中国战国时期。
- 世界观基础：真实战国历史国家。
- 玩家起点：中山国。
- 后续范围：游戏会逐步涉及其他战国国家，出场顺序与呈现方式尚未完全确定。
- 历史处理方式：作为背景使用，不追求严肃历史模拟。
- 基准文档已给出时代氛围、中山国定位、玩家身份、故事主线与史实边界，详见 [WORLD_SETTING.md](02_World_And_Art/WORLD_SETTING.md)。

### 3.2 游戏类型与平台

- 平台：微信小游戏。
- 产品名（定稿方案）：《战国破城》。
- 形态与视角：垂直竖屏（9:16）、3/4 俯视、单手操作。
- 类型：轻策略攻城闯关游戏。
- 商业化：以 IAA（广告变现）为主；激励视频获取金币或城防布防图，轻量、不重度逼氪。
- 核心围绕城池进攻、选点取舍与兵种组合。
- 操作应保持简单，同时保留一定的策略深度。
- 不采用过度复杂的操作体系。

### 3.3 核心攻城规则边界（D-020，2026-12-08 定稿）

- 单座城池拥有 1～8 个可攻击点；早期关卡从 1 个起步，随关卡推进增加，最多 8 个。
- 玩家每关最多选择 3 个攻击点进行进攻。
- 守将随机分配至可攻击点，并非固定守正门；满规模城池最多 8 名守将，前期为 1～3 名。
- 非选中点位仍显示守将，但双方互不攻击；只有选中的点与我方交战。
- 被选中点位上守将的血条被清空，即该攻击点攻破；3 个选中点中任意 1 点攻破即本局胜利；兵力耗尽且未破点即失利。
- 战斗流程为“选点 → 选兵种 → 出兵”，支持中途补兵与动态调整；3 点可分路或集中兵力打同一点。
- 进攻守将时，其身旁随机生成带血条的牵制小兵；可被击杀，也能对我方造成伤害，不是主要破点目标。
- 全局仅“金币”一种核心资源；不设木材、粮草等资源；不设“下一波敌人”波次倒计时。
- 关卡按“由小国到大国逐步吞并”推进；具体国家顺序、章节与关卡数量未定。
- 规划 5 个核心界面：攻城战斗、战国推图/吞并地图、兵营/兵种整备、城防布防图/激励视频侦察弹窗、战局结算。
- 我方首批四兵种：刀盾兵、弓箭手、骑兵、战国冲车；守将按重甲盾卫、劲弩射阵、游击号令、铁壁守城四类各 2 名配置，形成定性克制关系。
- 激励视频可获取城防布防图，默认选中 3 个“相对弱点”；弱点随关卡等级动态变化，不保证攻下。
- 兵种与守将的具体攻击力、生命值、移动速度、部署消耗、克制倍率与关卡数值均未确定，不得自行编造为正式规则。

## 4. 美术风格规范

### 4.1 已确认方向

- 整体视觉语言为《皇室战争》式**清爽、明亮、可爱、精致的卡通 3D**。
- 战斗画面为垂直竖屏（9:16）3/4 俯视；整体采用 Q 版大头、厚重描边、立体质感与圆润按钮，城防与诸侯旗帜玩具化；各攻击点保留充足视觉间距。
- 必须区分“战国题材来源”与“游戏视觉语言”：战国提供国家、历史背景、服装、头盔、甲胄、兵器、建筑、地理与文化元素；卡通 3D 负责造型比例、色彩、材质、可爱度、动作夸张程度、画面清晰度和游戏表现力。
- 角色采用 Q 版卡通比例，可从约 3—4 头身作为初步参考，但不要求所有兵种完全一致；头部略大、表情易读、轮廓清楚。
- 角色、场景与 UI 使用统一的视觉语言；地图、建筑和人物统一采用 45° 等距视角及一致的透视关系。
- 色彩明快，视觉层次清晰；材质干净、风格化，避免脏旧、噪点和过度写实纹理。
- 不同兵种必须有清晰的外轮廓区别，不能只靠换颜色区分。
- 场景采用模块化设计，地图结构清晰，人物与建筑比例协调；场景不能比角色更抢眼。
- 人物角色的造型和动作动画属于核心品质要求，不是开发后期再做修补的装饰项。
- 历史负责提供辨识度，卡通负责提供吸引力，动作负责提供游戏乐趣。

### 4.2 明确不采用的方向

- 不做暗黑写实战争风。
- 不做沉重、压抑、血腥的战场。
- 不做欧洲中世纪骑士、城堡和盔甲风格。
- 不做日本武士、日式战国风格。
- 不做过度复杂、纹饰堆叠的国风设计。
- 不把角色做成博物馆文物复原模型。
- 不为了所谓历史厚重感牺牲画面清晰度和可爱度。

### 4.3 UI 方向

- UI 与游戏画面统一，采用简洁、清晰、易操作的中国战国题材卡通风格。
- 顶栏统一采用单一“金币”显示；全局不显示木材、粮草等资源，不显示波次倒计时。
- 规划 5 个核心界面：攻城战斗、战国推图/吞并地图、兵营/兵种整备、城防布防图/激励视频侦察弹窗、战局结算。
- 攻城战斗界面分为：顶部信息栏（关卡/目标/金币/状态）、中上部城防与守将区、中下部行军与交战区、底部四兵种操作栏（含轻量激励视频/布防图入口）。
- 可适度使用竹简和木牌的形态、青铜器纹样边框、玉石/木材/布帛的色彩联想，以及兵符、印章、旗帜、地图等图形元素。
- 不以西方奇幻魔法宝石为主要视觉体系，不堆叠大量古文字、复杂纹饰和装饰边框，不把所有界面都做成竹简或卷轴。
- UI 优先级：先保证信息可读、主操作醒目、资源与状态易识别、组件规范统一，最后再加入适量战国文化装饰。

### 4.4 原创与版权边界

- 不得直接复制《皇室战争》或其他作品的受版权保护资产。
- 参考对象只用于理解视觉方向与品质标准，不用于描摹、改造或复刻具体角色、场景、UI 和特效。
- 所有正式资源必须来源明确、经过批准并保留版本记录。
- 国家配色、兵种属性和阵营技能属于游戏设计设定（非史实），不得宣称或暗示为已考证的历史事实。

## 5. 目录管理规则

| 目录 | 职责 |
| --- | --- |
| `00_Project_Management/` | 项目定位、路线图、任务、变更、决策、版本和工作流 |
| `01_Game_Design/` | 玩法、规则、战斗、兵种、城池、关卡、成长、商业化及数值设计 |
| `02_World_And_Art/` | 世界观、国家、美术方向、色彩、镜头、角色与环境风格规范，以及正式基准文档 |
| `05_UI_UX/` | UI 规范与 UI-01 主界面参考 |
| `08_Levels/` | 关卡规范与关卡资源占位 |

已按 D-024 删除、当前不存在：`03_Characters/`、`04_Environments/`、`06_Assets/`、`07_Development/`、`09_Testing/`、`10_Releases/`、`11_References/`、`99_Archive/`。

规则：

- 所有项目文件必须位于 `warring-states-game/` 根目录内。
- 当前只新增设计、管理与基准文档；不创建工程、工具、测试、资产、构建或发布目录。
- 不在项目根目录随意放置临时文件；临时内容使用明确命名的暂存区或在任务结束后清理。
- 不覆盖、删除或移动已有文件，除非已核对内容并获得用户明确授权。
- 按 D-024，被移除的实施内容不保留归档副本；设计阶段不重建实施目录。
- `PROJECT_WORLD_AND_ART_BIBLE.md` 必须始终保留在 `02_World_And_Art/`，不得以任何新概述文档替代。
- 恢复任何实施目录（角色、场景、开发、测试、发布等）必须先完成设计、记录决策并获得用户明确授权。

## 6. 文件和资源命名规则

### 6.1 通用命名

- 文件夹：英文 PascalCase 或项目中已经约定的结构名称（如 `00_Project_Management/`、`01_Game_Design/`）。
- 新增 Markdown：全大写英文加下划线，例如 `BATTLE_SYSTEM.md`。
- 图片：`角色名_视角_版本号`，例如 `Unit_Front_v01.png`。
- 动画：`角色名_动作名_版本号`，例如 `Unit_Run_v01.png`。
- 音效：`用途_动作名_版本号`，例如 `Battle_Attack_v01.wav`。
- 建筑与场景资源：`对象名_视图或用途_版本号`，例如 `Zhongshan_Castle_v01.png`。
- 版本号使用可递增编号；未经批准不得用“最终版”等主观描述替代版本号。

### 6.2 禁止事项

- 禁止 `final_final2`、`最新版`、`改好的` 等无法稳定识别的命名。
- 禁止多个不同文件共用“最终版”一类的名称。
- 禁止把未确认资源直接放入任何正式 `export/` 目录。
- 禁止在根目录堆放大体积源文件或临时导出物。

### 6.3 资源阶段

| 阶段 | 含义 |
| --- | --- |
| `concept` | 概念探索，不代表已经采用 |
| `design` | 经确认的设计稿 |
| `model` | 模型或源文件 |
| `animations` | 动画源文件与阶段成果 |
| `effects` | 角色或对象相关特效 |
| `export` | 经过审核、可供游戏使用的最终导出资源 |

资产状态与文档状态是两套概念。资产进入 `approved/` 或正式 `export/` 前必须完成审核；失败或被拒绝的方向应记录在 `rejected/`，不得混入正式资源。

## 7. 文档维护规则

每份设计、规范和管理文档应至少包含：

1. 文档标题。
2. 文档用途。
3. 当前已确认内容。
4. 后续需要补充或确认的内容。
5. 关联文档。
6. 文档状态。

文档状态只能使用：

- `CONFIRMED`：内容已经确认。
- `DRAFT`：初步草案，仍需验证或补充。
- `PENDING`：等待设计或决策，尚不能作为实施依据。
- `NOT_STARTED`：尚未开始。

强制规则：

- 不得把尚未确定的内容写成已确认事实。
- 未纳入 V1 基线的数值、概率、关卡数据、奖励和商业化方案一律视为 `PENDING`。
- 引用未定内容时必须标明状态或待确认点。
- 文档发生实质变更时更新“最后更新”日期。
- 每次完成任务后，至少检查并更新 `TASKS.md`、`CHANGELOG.md`，以及与该任务直接相关的设计、资源和索引文档。
- 已确认设计发生变更时，必须同步记录到 `DECISIONS.md`。
- 派生自基准文档的细分文档，必须在文首标明基准文档及对应基准章节；不得形成与基准文档并列的“第二套设定”。

## 8. 开发工作流程

1. 阅读本文件、`00_Project_Management/WORKFLOW.md`、`02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md`、`01_Game_Design/GAME_DESIGN_PLAN.md` 和当前设计任务直接相关的细分文档。
2. 检查当前设计文档与目录，禁止覆盖未知内容。
3. 明确设计范围、验收标准和未决问题；遇到设计空白时先提问，不自行补规则。
4. 在 `TASKS.md` 中记录或确认任务。
5. 当前只做设计：不创建工程、不安装依赖、不引入第三方 SDK、不制作角色/场景/UI 资产、不编写业务代码。
6. 对设计产出做一致性检查；未确认的内容不得标记为完成。
7. 更新任务状态、变更记录、决策记录及相关文档。
8. 涉及美术规范时，核对是否偏离基准文档与 `VISUAL_GUIDELINES.md`。

## 9. 设计变更审批规则

- 任何已标记为 `CONFIRMED` 的设计，不得由 Claude Code 自行修改。
- 新需求与已确认设计冲突时，停止实施，说明冲突并请求用户决策。
- 将待确认内容升级为正式规则前，必须获得用户明确确认。
- 重大决策经确认后，在 `DECISIONS.md` 中追加决策编号、日期、决策内容、原因和影响范围。
- 不通过直接改写历史决策来掩盖变更；应新增记录并说明其取代或补充了哪项旧决策。
- 文档与实现冲突时以经确认的最新决策记录为准；若仍不清晰，先提问而不是猜测。
- 对 `PROJECT_WORLD_AND_ART_BIBLE.md` 的任何修订，必须单独取得用户授权，并保留原文或旧版本，不得静默覆盖。

## 10. 禁止事项

1. 禁止擅自修改或忽略已确认设定。
2. 禁止删除、替换、改名、覆盖、缩编或擅自改写 `PROJECT_WORLD_AND_ART_BIBLE.md`。
3. 禁止用新建的概述文档替代基准文档，或让细分文档与基准文档形成冲突版本。
4. 禁止编造兵种数值、建筑数值、关卡配置、掉落、难度目标或商业化规则。
5. 禁止用临时美术、占位图或未审核素材冒充正式资源。
6. 禁止复制受版权保护的游戏资产。
7. 禁止未经用户明确授权创建引擎工程、安装依赖或引入第三方 SDK。
8. 禁止在项目目录外创建属于本项目的交付文档。
9. 禁止删除已有文件而不先核对并取得授权。
10. 禁止在未验证的情况下宣称任务完成。
11. 禁止把“可以探索的方向”写成“已经实现的规则”。

## 11. 人物与动画质量原则

- 人物比例、人物造型、动作自然程度、动画连贯性和 45° 场景中的实际可读性均属于核心验收内容。
- 第一个正式角色从当前首批四兵种中选定（见 `UNIT_SYSTEM.md` 与 `GAME_DESIGN_PLAN.md`），具体对象待用户确认；立项后必须完成多视图、关键细节、动作参考、45° 镜头可读性和可运行 3D 模型与基础动画验证。
- 每个基础角色至少规划 Idle、Walk/Run、Attack、Hit、Death；视兵种需要增加 Charge、Block、Shoot、Reload、Victory、Skill 等动作。
- 动作必须有预备、发力、命中、收势的节奏，重心变化自然，武器/盾牌/身体无明显穿插，受击反馈清楚但不血腥。
- 跑步、攻击、受击、死亡等动作必须在角色进入正式导出前完成评审。
- 优先保证轮廓辨识、动作节奏、重量感和方向一致性，不以增加细节代替动作质量。
- 动作资源需要能明确归属到角色、动作、版本和审核状态。
- 未通过动画评审的资源不得进入 `export/`。

## 12. 当前项目阶段

项目当前处于**纯设计阶段（D-024）**，实施暂停：

- 已确认《战国破城》定稿产品方案（D-020/D-021）：竖屏 9:16、IAA、单一金币、1～8 点、每关最多 3 选点（`min(3,N)`）、守将随机落位、非选中点互不交战、破 1 点即胜、中途补兵、牵制小兵、5 个核心界面、四兵种与 8 守将/4 类克制。
- 已确认 UI-01 攻城主界面参考图（D-022）：顶部关卡/金币栏、预选攻城点 3/3、城防与守将区、三条进军路线、底部四兵种卡槽与出兵按钮；参考图中的数值仅为 UI 示例。
- 已按用户指令移除旧角色资产、Demo A、Blender 工具、测试报告、角色/场景资产与实施内容（D-023/D-024），不保留归档。
- 当前工作区只保留 `00_Project_Management/`、`01_Game_Design/`、`02_World_And_Art/`、`05_UI_UX/`、`08_Levels/` 与根文档。
- **D1–D6 已定稿为 V1 设计基线**（D-027）：玩法规则、关卡与推图、兵种与守将、金币经济与 IAA、5 个核心界面、美术需求。
- **D7 技术架构已定稿**（D-031）：`01_Game_Design/TECHNICAL_ARCHITECTURE.md`，以 Cocos Creator 3.8 LTS + TypeScript 为基线；实施与排期未启动。
- 用户明确暂不创建 Cocos 工程；创建工程、安装依赖、接入广告 SDK、制作资产、编写业务代码均需用户单独明确启动。
- 实施阶段保持 `BLOCKED`，不启动。
- 没有可运行工程、正式美术、经过可玩验证的数值、构建产物或测试报告。

## 13. 关联文档

- [PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [GAME_DESIGN_PLAN.md](01_Game_Design/GAME_DESIGN_PLAN.md)
- [TECHNICAL_ARCHITECTURE.md](01_Game_Design/TECHNICAL_ARCHITECTURE.md)
- [BATTLE_UI_REFERENCE_v01.md](05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md)
- [README.md](README.md)
- [DIRECTORY_STRUCTURE.md](DIRECTORY_STRUCTURE.md)
- [PROJECT_OVERVIEW.md](00_Project_Management/PROJECT_OVERVIEW.md)
- [WORKFLOW.md](00_Project_Management/WORKFLOW.md)
- [DECISIONS.md](00_Project_Management/DECISIONS.md)
- [DESIGN_BASELINE_V1.md](00_Project_Management/DESIGN_BASELINE_V1.md)
- [ROADMAP.md](00_Project_Management/ROADMAP.md)
- [TASKS.md](00_Project_Management/TASKS.md)
- [DESIGN_AUDIT.md](00_Project_Management/DESIGN_AUDIT.md)
- [GAME_CONCEPT.md](01_Game_Design/GAME_CONCEPT.md)
- [CORE_GAMEPLAY.md](01_Game_Design/CORE_GAMEPLAY.md)
- [GAME_RULES.md](01_Game_Design/GAME_RULES.md)
- [BATTLE_SYSTEM.md](01_Game_Design/BATTLE_SYSTEM.md)
- [UNIT_SYSTEM.md](01_Game_Design/UNIT_SYSTEM.md)
- [CASTLE_SYSTEM.md](01_Game_Design/CASTLE_SYSTEM.md)
- [LEVEL_DESIGN.md](01_Game_Design/LEVEL_DESIGN.md)
- [MONETIZATION.md](01_Game_Design/MONETIZATION.md)
- [WORLD_SETTING.md](02_World_And_Art/WORLD_SETTING.md)
- [ART_DIRECTION.md](02_World_And_Art/ART_DIRECTION.md)
- [ART_REQUIREMENTS.md](02_World_And_Art/ART_REQUIREMENTS.md)
- [CHARACTER_STYLE.md](02_World_And_Art/CHARACTER_STYLE.md)
- [ANIMATION_GUIDELINES.md](02_World_And_Art/ANIMATION_GUIDELINES.md)
- [CAMERA_AND_VIEW.md](02_World_And_Art/CAMERA_AND_VIEW.md)
- [UI_GUIDELINES.md](05_UI_UX/UI_GUIDELINES.md)
- [LEVEL_GUIDELINES.md](08_Levels/LEVEL_GUIDELINES.md)
