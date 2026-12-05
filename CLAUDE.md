# CLAUDE.md — 项目总指引

> 适用范围：`warring-states-game` 项目的全部设计、资源、开发、测试与发布工作。
> 文档状态：**CONFIRMED**
> 最后更新：2026-12-05
> 最高设计基准：[PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)

## 1. 项目基本介绍

`warring-states-game` 是一款以中国战国时期为故事背景的微信小游戏。项目采用真实战国历史国家作为世界观基础，玩家从中山国开始游戏，并逐步接触其他战国国家。历史元素是游戏背景与视觉灵感来源，但本项目不追求严肃的历史模拟。

当前阶段建立了项目目录、文档体系与正式的世界观/美术基准，并已按用户授权建立 Demo A 技术验证工程与占位场景；没有正式游戏业务、可玩版本、正式美术成品或已批准数值。Demo A 的场景、镜头、占位角色和测试 UI 均为技术验证输入，不是正式设计。任何未在文档中明确标记为 `CONFIRMED` 的内容都不能被当作既定事实。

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
- 类型：轻策略攻城游戏。
- 核心围绕城池进攻、防御与兵种组合。
- 操作应保持简单，同时保留一定的策略深度。
- 不采用过度复杂的操作体系。

### 3.3 核心攻城规则边界

- 一座城池可以拥有超过三个攻击点。
- 玩家每关只能选择三个攻击点进行进攻。
- 城池可以配置不同的防御设施与布防组合。
- 关卡可以引入随机布防及随机步数等机制；这些机制当前只是允许探索的设计方向，具体规则尚未定案。
- 兵种的具体攻击力、生命值、移动速度、部署消耗、克制关系与关卡数值均未确定，不得自行编造为正式规则。

## 4. 美术风格规范

### 4.1 已确认方向

- 整体视觉语言为《皇室战争》式**清爽、明亮、可爱、精致的卡通 3D**。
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
- 可适度使用竹简和木牌的形态、青铜器纹样边框、玉石/木材/布帛的色彩联想，以及兵符、印章、旗帜、地图等图形元素。
- 不以西方奇幻魔法宝石为主要视觉体系，不堆叠大量古文字、复杂纹饰和装饰边框，不把所有界面都做成竹简或卷轴。
- UI 优先级：先保证信息可读、主操作醒目、资源与状态易识别、组件规范统一，最后再加入适量战国文化装饰。

### 4.4 原创与版权边界

- 不得直接复制《皇室战争》或其他作品的受版权保护资产。
- 参考对象只用于理解视觉方向与品质标准，不用于描摹、改造或复刻具体角色、场景、UI 和特效。
- 所有正式资源必须来源明确、经过批准并保留版本记录。
- 国家配色、兵种属性和阵营技能属于游戏设计提案，不得宣称或暗示为已考证的历史事实。

## 5. 目录管理规则

| 目录 | 职责 |
| --- | --- |
| `00_Project_Management/` | 项目定位、路线图、任务、变更、决策、版本和工作流 |
| `01_Game_Design/` | 玩法、规则、战斗、兵种、城池、关卡、成长、商业化及数值设计 |
| `02_World_And_Art/` | 世界观、国家、美术方向、色彩、镜头、角色与环境风格规范，以及正式基准文档 |
| `03_Characters/` | 角色索引及角色级概念、设计、模型、动画、特效和导出资源 |
| `04_Environments/` | 地图、地形、城池、战场建筑与场景导出资源 |
| `05_UI_UX/` | UI 规范及各界面资源 |
| `06_Assets/` | 音频、通用 VFX、字体、材质、贴图和通用资源 |
| `07_Development/` | 技术文档、未来源代码、配置、测试代码与工具 |
| `08_Levels/` | 关卡规范、模板、章节、敌方布局与随机配置 |
| `09_Testing/` | 测试计划、缺陷记录、分类测试与测试报告 |
| `10_Releases/` | 构建产物、截图、发布说明与提审材料 |
| `11_References/` | 仅用于研究的参考素材，不作为正式资源直接使用 |
| `99_Archive/` | 已废弃但仍需保留可追溯性的内容 |

规则：

- 所有项目文件必须位于 `warring-states-game/` 根目录内。
- 不在项目根目录随意放置临时文件；临时内容使用明确命名的暂存区或在任务结束后清理。
- 不覆盖、删除或移动已有文件，除非已核对内容并获得用户明确授权。
- 废弃内容移入 `99_Archive/` 并说明归档原因，不直接删除历史。
- 正式资源不得从 `11_References/` 直接流入 `export/`。
- `PROJECT_WORLD_AND_ART_BIBLE.md` 必须始终保留在 `02_World_And_Art/`，不得以任何新概述文档替代。

## 6. 文件和资源命名规则

### 6.1 通用命名

- 文件夹：英文 PascalCase 或项目中已经约定的结构名称。`07_Development/src/` 等既有小写结构目录是已约定例外。
- 新增 Markdown：全大写英文加下划线，例如 `BATTLE_SYSTEM.md`。
- 项目初始结构明确指定的 `Character_Index.md` 与 `Environment_Index.md` 保留原文件名。
- 图片：`角色名_视角_版本号`，例如 `Spearman_Front_v01.png`。
- 动画：`角色名_动作名_版本号`，例如 `Spearman_Run_v01.png`。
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
- 数值、概率、关卡数据、奖励和商业化方案在获得明确批准前一律视为 `PENDING`。
- 引用未定内容时必须标明状态或待确认点。
- 文档发生实质变更时更新“最后更新”日期。
- 每次完成任务后，至少检查并更新 `TASKS.md`、`CHANGELOG.md`，以及与该任务直接相关的设计、资源和索引文档。
- 已确认设计发生变更时，必须同步记录到 `DECISIONS.md`。
- 派生自基准文档的细分文档，必须在文首标明基准文档及对应基准章节；不得形成与基准文档并列的“第二套设定”。

## 8. 开发工作流程

1. 阅读本文件、`00_Project_Management/WORKFLOW.md`、`02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md`、`07_Development/architecture/TECH_STACK.md` 和当前任务直接相关的细分文档。涉及 Blender 3D 资产制作时，还必须阅读 `07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md` 与 `07_Development/tools/blender/BLENDER_TOOLS_USAGE.md`，优先使用 `.claude/skills/blender-automation/` 技能和 `07_Development/tools/blender/` 工具，并先运行环境检测脚本确认 Blender 3.6.22 环境可用。
2. 检查当前目录和已有实现，禁止覆盖未知内容。
3. 明确任务范围、验收标准和未决问题；遇到设计空白时先提问，不自行补规则。
4. 在 `TASKS.md` 中记录或确认任务。
5. 只实施已经批准的范围。技术栈已确认；除已获用户明确授权的 Demo A 工程（`07_Development/GameClient/`）外，不擅自创建新的引擎工程、安装依赖或引入第三方 SDK。
6. 实际运行检查和验收；未验证的内容不得宣称完成。
7. 更新任务状态、变更记录、决策记录及相关文档。
8. 对涉及正式美术资源的任务，执行 `02_World_And_Art/VISUAL_GUIDELINES.md` 的审核流程，并先核对是否偏离基准文档。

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
- 基准文档建议：第一个正式角色从中山国长矛兵开始，并作为后续所有兵种的统一美术基准。该角色正式立项后，必须完成多视图、关键细节、动作参考、45° 镜头可读性和可运行 3D 模型与基础动画验证。
- 每个基础角色至少规划 Idle、Walk/Run、Attack、Hit、Death；视兵种需要增加 Charge、Block、Shoot、Reload、Victory、Skill 等动作。
- 动作必须有预备、发力、命中、收势的节奏，重心变化自然，武器/盾牌/身体无明显穿插，受击反馈清楚但不血腥。
- 跑步、攻击、受击、死亡等动作必须在角色进入正式导出前完成评审。
- 优先保证轮廓辨识、动作节奏、重量感和方向一致性，不以增加细节代替动作质量。
- 动作资源需要能明确归属到角色、动作、版本和审核状态。
- 未通过动画评审的资源不得进入 `export/`。

## 12. 当前项目阶段

项目处于基础设施阶段，并已完成 Demo A 技术验证：

- 已建立目录与文档框架。
- 已纳入正式世界观与美术基准文档 V1.0，并据此建立细分文档。
- 已确认正式技术栈：Cocos Creator 3.8 LTS、TypeScript、Blender、GLB / glTF 2.0、微信开发者工具、Git，以及第一阶段本地 JSON + 微信本地存储；详见 [TECH_STACK.md](07_Development/architecture/TECH_STACK.md)。
- 已按用户授权在 `07_Development/GameClient/` 建立 Cocos Creator 3.8.6 技术验证工程；Demo A 包含基础 3D 场景、45° 正交摄像机、灯光、程序化占位角色、测试 HUD 和角色视图接入接口。实施与测试记录见 [DEMO_A_IMPLEMENTATION.md](07_Development/architecture/DEMO_A_IMPLEMENTATION.md) 和 [DEMO_A_TEST_REPORT.md](09_Testing/Reports/DEMO_A_TEST_REPORT.md)。
- 已按 D-012 确定 Blender 3.6.22 为当前 3D 生产版本，并完成 Blender 自动化工具层 Phase 2–6：CLI/核心模块、测试人物（10,898 三角面、8 材质、23 骨骼、6 动作）、Blender 结构检查 20/20、GLB 导出、Cocos 3.8.6 结构导入 14/14 与项目 Skill。web-mobile baked 路径的 Attack/Death 已通过关节矩阵直读与精确时间截图复测（BUG-002 FIXED）；Cocos 编辑器与真机回归待 T-117；非 baked 路径不驱动蒙皮。尚未制作正式角色或动画，工具层参数与流程仍为 `DRAFT`。
- Demo A 不是正式游戏、正式架构或阶段一完成的证明；相机、屏幕方向、颜色、占位角色和测试 UI 均为临时验证参数。实时阴影、微信小游戏构建、真机和真实 GLB/FBX 接入仍未验证。
- 路线图阶段一至阶段八均待推进。
- 未制作正式美术成品，未实现战斗、关卡、经济或正式数值，未完成微信平台适配。

## 13. 关联文档

- [PROJECT_WORLD_AND_ART_BIBLE.md](02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [README.md](README.md)
- [PROJECT_OVERVIEW.md](00_Project_Management/PROJECT_OVERVIEW.md)
- [WORKFLOW.md](00_Project_Management/WORKFLOW.md)
- [DECISIONS.md](00_Project_Management/DECISIONS.md)
- [ROADMAP.md](00_Project_Management/ROADMAP.md)
- [WORLD_SETTING.md](02_World_And_Art/WORLD_SETTING.md)
- [ART_DIRECTION.md](02_World_And_Art/ART_DIRECTION.md)
- [CHARACTER_STYLE.md](02_World_And_Art/CHARACTER_STYLE.md)
- [ANIMATION_GUIDELINES.md](02_World_And_Art/ANIMATION_GUIDELINES.md)
- [TECH_STACK.md](07_Development/architecture/TECH_STACK.md)
- [SYSTEM_ARCHITECTURE.md](07_Development/architecture/SYSTEM_ARCHITECTURE.md)
- [DEMO_A_IMPLEMENTATION.md](07_Development/architecture/DEMO_A_IMPLEMENTATION.md)
- [DEMO_A_TEST_REPORT.md](09_Testing/Reports/DEMO_A_TEST_REPORT.md)
- [BLENDER_AUTOMATION_WORKFLOW.md](07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)
- [BLENDER_TOOLS_USAGE.md](07_Development/tools/blender/BLENDER_TOOLS_USAGE.md)
- [Blender 环境检测报告](09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md)
- [Blender GLB 导入测试报告](09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)
- [blender-automation Skill](.claude/skills/blender-automation/SKILL.md)
- [BUGS.md](09_Testing/BUGS.md) BUG-002
