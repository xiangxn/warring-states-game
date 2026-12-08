# CHANGELOG — 变更记录

> 文档状态：**CONFIRMED**
> 最后更新：2026-12-08

## 1. 文档用途

记录项目层面的新增、修改、移除和重要修复。变更记录按时间倒序排列。它记录实际发生的工作，不代表对应阶段或游戏功能已经完成验收。

## 2. 记录规范

- 使用版本号关联 [VERSION.md](VERSION.md)。
- 每条变更包含日期、类型和可核查内容。
- 条目只描述真正完成并验证的工作。
- 未完成或未验证事项标记为待办，不写入“已完成”。
- 已确认设计的变化同时关联 [DECISIONS.md](DECISIONS.md) 中的决策编号。

## 3. 变更历史

### 0.16.0 — 2026-12-08

**D7 技术架构定稿（D-031）**

- [TECHNICAL_ARCHITECTURE.md](../01_Game_Design/TECHNICAL_ARCHITECTURE.md) 状态升级为 `CONFIRMED`，作为后续实施的技术依据。
- 用户明确暂不创建 Cocos 工程；实施阶段保持 `BLOCKED`，创建工程/安装依赖/接广告 SDK/制作资产/编写代码均需用户单独启动。
- `TASKS`：T-157 D7 技术架构 `DONE（CONFIRMED）`；T-158 实施 `BLOCKED`；新增 T-159 排期与启动准备 `BLOCKED`。
- 同步 `VERSION`、`ROADMAP`、`PROJECT_OVERVIEW`、`README`、`CLAUDE`、`DIRECTORY_STRUCTURE`、`GAME_DESIGN_PLAN`、`DESIGN_BASELINE_V1`。
- 新增决策 D-031。

边界：未创建 Cocos 工程、未安装依赖、未接入广告 SDK、未制作资产、未编写业务代码。

### 0.15.3 — 2026-12-08

**相机视觉与 CI 调整（D-030）**

- 相机不再把 FOV/俯角/水平旋转写成用户需要理解或确认的参数；改为“按参考图/《皇室战争》式 3/4 俯视实现，参数由开发按 756×1344 截图调试”，验收看画面相似度。
- 1～8 点位规则继续有效：3 点严格对应参考图，其他数量左右对称扩展。
- 明确 V1 不搭 CI；配置校验与核心纯逻辑单测在本地/构建前运行。
- 新增决策 D-030；同步 `TASKS`、`VERSION`、`ROADMAP`、`PROJECT_OVERVIEW`、`GAME_DESIGN_PLAN`。

边界：未创建 Cocos 工程、未安装依赖、未接入广告 SDK、未制作资产、未编写业务代码。

### 0.15.2 — 2026-12-08

**D7 技术细化：相机、点位、性能预算与工程实践（D-029）**

- 相机固定为透视 3/4 俯视（FOV 30°、俯角 45°、水平旋转 45°），不再提供正交方案；以 756×1344 参考图截图对齐验收。
- 1～8 个攻击点全部使用参考图城池锚点：3 点严格对应左塔/城门/右塔，其他数量左右对称扩展；补齐 1～8 点位规则表。
- 性能预算直接确定：低端 30 fps、中高端 60 fps；draw calls ≤50/80/110，三角面 ≤80k/120k/160k，骨骼 ≤24/32/40，贴图内存 ≤48/72/100 MB，JS 堆 ≤100/140/180 MB。
- 包体预算确定：主包 ≤4 MB、总分包 ≤20 MB、单章 ≤4 MB。
- 取消 M0 技术验证阶段；阶段一直接落地并做真机性能/视觉验收。
- 明确配置校验、Vitest 纯逻辑单测为内部工程实践，不需要产品决策；CI 可选，不阻塞 V1。
- 新增决策 D-029；同步 `TASKS`、`VERSION`、`ROADMAP`、`PROJECT_OVERVIEW`、`GAME_DESIGN_PLAN`。

边界：未创建 Cocos 工程、未安装依赖、未接入广告 SDK、未制作资产、未编写业务代码。

### 0.15.1 — 2026-12-08

**按用户反馈修订 D7 技术架构（D-028）**

- 场景改为 `Map.scene`（推城图/兵营）+ `Battle.scene`（战斗/结算）双场景，启动逻辑并入 Map，不设第三个 `Boot` 场景；跨场景服务放常驻 `AppRoot`。
- 明确 V1 不使用物理引擎，沿关卡配置路线手动移动。
- 队伍模型改为“一队一个逻辑实体 + 单兵独立生命”：单兵死亡隐藏模型，全队死亡销毁实体；伤害由前排单兵承接并溢出传递。
- 战斗与 UI-01 视觉严格对齐 `Battle_Main_UI_Reference_v01.jpg`；设计分辨率改为 756×1344，补充视觉回归与首批验证要求。
- 性能改为“低端优先、分档降级、动态分辨率”，补充 draw call/三角面/内存等预算表。
- 广告改为 `MockAdService` + `IAdService` 接口，真实供应商与 SDK 后续再定；不再绑定微信激励视频实现。
- 补充“美术资源是主要风险与关键路径”，首批制作对象增加刀盾兵/第 1 关·郑/UI-01 全链路验证。
- 新增决策 D-028；同步 `TASKS`、`VERSION`、`ROADMAP` 状态。

边界：未创建 Cocos 工程、未安装依赖、未接入广告 SDK、未制作资产、未编写业务代码。

### 0.15.0 — 2026-12-08

**D7 技术架构草案（Cocos Creator）**

- 新增 [TECHNICAL_ARCHITECTURE.md](../01_Game_Design/TECHNICAL_ARCHITECTURE.md)：Cocos Creator 3.8 LTS + TypeScript 的分层架构、工程目录、Boot/Main 场景、运行时服务、纯 TS 固定步长战斗模拟、配置与存档、UI 架构、渲染/动画/音频、微信平台适配、资源分包、性能预算、测试、构建与四阶段实施映射。
- 明确战斗逻辑与表现层解耦、30 Hz 确定性模拟、一队一逻辑实体、JSON 配置校验、本地存档、激励视频适配器与编辑器 Mock、按章节 Bundle 加载。
- 文档状态为 `DRAFT`，待用户评审；技术架构中的场景策略、队伍模型、性能档位、测试/构建方案等列为待确认决策。
- 同步 `TASKS`、`VERSION`、`ROADMAP`、`PROJECT_OVERVIEW`、`README`、`CLAUDE`、`DIRECTORY_STRUCTURE` 的 D7 状态与入口。

边界：未创建 Cocos 工程、未安装依赖、未接入广告 SDK、未制作资产、未编写业务代码。

### 0.14.0 — 2026-12-08

**V1 设计基线定稿（D-027）**

- 新增 [DESIGN_BASELINE_V1.md](DESIGN_BASELINE_V1.md)：固化 V1 范围（单人 PvE、12 关 4 章、5 界面、四兵种/8 守将、单一金币、IAA；不做 PvP/内购/每日任务/云存档）、D1 规则决定、D2–D6 基线、D7 待办与调优边界。
- D1–D6 专项文档与世界观/美术细分规范共 25 份，文档状态统一为 `CONFIRMED（V1 基础）`；清除“设计提案 / 待用户评审 / 提案值”等过期表述。
- [GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md) 第 7/8/11 节同步：D1–D6 为 V1 定稿，D7 暂缓，8.2 改为调优边界。
- 同步 [TASKS.md](TASKS.md)、[ROADMAP.md](ROADMAP.md)、[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)、[README.md](../README.md)、[CLAUDE.md](../CLAUDE.md)、[DIRECTORY_STRUCTURE.md](../DIRECTORY_STRUCTURE.md)、[VERSION.md](VERSION.md) 与 [DESIGN_AUDIT.md](DESIGN_AUDIT.md)。
- [PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md) 仅同步状态表述（D-027 修订说明），不改变美术方向与原文原则。
- 全项目 Markdown 链接检查 **0 缺失**；未发现长矛兵/旧守城/粮草等旧内容残留。

边界：未创建工程、未安装依赖、未制作资产、未接入广告 SDK；D7 与实施仍未启动。

### 0.13.2 — 2026-12-08

**D1–D6 设计完整性与一致性审计**

- 新增 [DESIGN_AUDIT.md](DESIGN_AUDIT.md)：记录审计范围、方法、一致性核对表、修正项、待评审与 D7 内容。
- 修正 GAME_DESIGN_PLAN 的陈旧 PENDING 状态、UI 状态与 12 关提案链接。
- 全项目统一 `min(3, N)` 选点、相对弱点“少于 3 个标出全部”、兵种卡“库存/冷却”术语。
- 统一章节难度系数、每关守将类别池、牵制小兵游击号令例外。
- 补充库存为 0 的软锁提示、战斗底栏补金币入口、8 名守将示例编制。
- 新增 D-026，更新并简化基准文档与 02_World_And_Art，删除旧玩法内容。
- 全项目链接检查 0 缺失；无旧角色/旧章节/长矛残留。

### 0.13.1 — 2026-12-08

**更新并简化基准文档与 02_World_And_Art（D-026）**

- [PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)：玩法背景改为纯攻城、国家扩展改为 12 关 4 章、首批兵种与首个角色同步四兵种、场景类型与生产/首套 UI 方向同步；删除守城、粮草、旧第一章关卡表、长矛与旧 UI 生产清单。
- [WORLD_SETTING.md](../02_World_And_Art/WORLD_SETTING.md)、[COUNTRY_SETTING.md](../02_World_And_Art/COUNTRY_SETTING.md)：同步 12 关 4 章与 13 国视觉提案。
- [ART_DIRECTION.md](../02_World_And_Art/ART_DIRECTION.md)、[CHARACTER_STYLE.md](../02_World_And_Art/CHARACTER_STYLE.md)、[ENVIRONMENT_STYLE.md](../02_World_And_Art/ENVIRONMENT_STYLE.md)：移除过时内容，首批四兵种、4 章环境主题与 5 界面生产方向。
- [COLOR_PALETTE.md](../02_World_And_Art/COLOR_PALETTE.md)：补充郑、卫、宋、鲁、越色彩提案。
- 新增决策 D-026。

边界：保留核心美术原则；未创建工程、未制作资产、未进入实施。

### 0.13.0 — 2026-12-08

**完成 D1–D6 设计稿，D7 暂缓（D-025）**

新增/完善：

- **D1 玩法规则闭环**：[GAME_RULES.md](../01_Game_Design/GAME_RULES.md)、[BATTLE_SYSTEM.md](../01_Game_Design/BATTLE_SYSTEM.md)、[CASTLE_SYSTEM.md](../01_Game_Design/CASTLE_SYSTEM.md)、[RANDOM_SYSTEM.md](../01_Game_Design/RANDOM_SYSTEM.md)、[CORE_GAMEPLAY.md](../01_Game_Design/CORE_GAMEPLAY.md)：选点数量、战斗状态机、出兵/补兵、守将与牵制小兵、伤害/克制、胜负与失败判定。
- **D2 关卡与推图**：[LEVEL_DESIGN.md](../01_Game_Design/LEVEL_DESIGN.md)、[LEVEL_GUIDELINES.md](../08_Levels/LEVEL_GUIDELINES.md)：12 关 4 章、点位 1～8、守将配置、难度系数、首关教学。
- **D3 兵种与守将**：[UNIT_SYSTEM.md](../01_Game_Design/UNIT_SYSTEM.md)、[UNIT_STATS.md](../01_Game_Design/BALANCE/UNIT_STATS.md)：四兵种、四类守将、克制矩阵、牵制小兵、升级/库存、数值提案。
- **D4 金币经济与 IAA**：[MONETIZATION.md](../01_Game_Design/MONETIZATION.md)、[PROGRESSION.md](../01_Game_Design/PROGRESSION.md)、[BATTLE_BALANCE.md](../01_Game_Design/BALANCE/BATTLE_BALANCE.md)：金币收支、首通/重复奖励、广告奖励与频次、保底军饷、平衡目标。
- **D5 五个核心界面**：[UI_GUIDELINES.md](../05_UI_UX/UI_GUIDELINES.md)：UI-01～UI-05 布局、导航流程、状态、组件、文案与适配。
- **D6 美术需求**：[ART_REQUIREMENTS.md](../02_World_And_Art/ART_REQUIREMENTS.md)：四兵种、八守将、小兵、城池/场景、UI、VFX、音频清单与规格。
- 新增决策 D-025；更新 ROADMAP、TASKS、PROJECT_OVERVIEW、DECISIONS 与 GAME_DESIGN_PLAN 的 D1–D6 状态。

边界：

- 所有设计稿为 `DRAFT`，等待用户评审；数值/概率/广告频次为设计提案，不是最终批准。
- D7 技术实施方案与排期暂缓，D1–D6 评审通过后再讨论。
- 未创建工程、未安装依赖、未制作资产、未进入实施。

### 0.12.0 — 2026-12-08

**重置为纯设计工作区（D-024）**

按用户指令“清理掉除 GAME_DESIGN_PLAN.md 以外的无关文件与文件夹；先把设计完成，再动手实施”：

- 保留 `00_Project_Management/`、`01_Game_Design/`、`02_World_And_Art/`、`05_UI_UX/`、`08_Levels/` 的设计、管理与基准文档。
- 删除 `03_Characters/`、`04_Environments/`、`06_Assets/`、`07_Development/`、`09_Testing/`、`10_Releases/`、`11_References/`、`99_Archive/`。
- 删除 `.claude/skills/` 与 `02_World_And_Art/VISUAL_SAMPLES/`。
- 删除 Demo A 工程、Cocos 构建/缓存、Blender 工具、测试报告、角色/场景资产、发布与参考素材。
- 更新项目概览、路线图、任务、决策与目录说明：当前阶段为设计定稿，实施暂停；设计交付按 D1–D7 推进。
- 不保留实施内容归档。

验证：工作区仅保留设计、管理与基准文档；无工程、构建产物、角色/场景资产或测试报告。

### 0.11.2 — 2026-12-08

**移除与当前设计无关的旧角色资产与文档描述（D-023）**

移除：

- 删除旧角色资产目录（概念图、模型、绑定、动作、预览与角色级文档）。
- 删除 Demo A 中的旧角色 GLB 资源副本与 `.meta`。
- 删除旧角色专用 Blender 脚本、构建规格与 Tripo 配置。
- 删除旧角色的测试证据、截图目录与测试报告。
- 删除旧角色生产工作流、骨骼标准与相关调研报告。
- 清理所有文档、索引、任务、决策与变更记录中的旧角色描述、链接与历史章节。
- 不保留归档副本。

更新：

- Demo A 配置切换为程序化占位角色；占位角色移除专用武器与相关攻击动画，保留通用 Idle/Walk/Run/Attack/Hit/Death 测试。
- `blender_cli.py` 移除旧角色构建命令，仅保留 `build-test-character`、`inspect-glb`、`preview-glb`。
- 本地服务器与使用说明改为默认占位角色、TestDummy GLB 覆盖。
- 决策记录新增 D-023。

验证：

- 全局搜索确认无旧角色文件、目录、描述或断链残留。
- `03_Characters` 约 16 KB；`07_Development` 约 3.2 MB；`09_Testing` 约 19 MB。
- 当前首批四兵种、5 个核心界面、定稿方案与 UI 参考未受影响。

### 0.11.1 — 2026-12-08

**攻城战斗主界面参考确认（D-022）与本地无用文件清理**

新增：

- 归档用户 2026-12-08 提供的攻城主界面参考图：`05_UI_UX/Battle_UI/Battle_Main_UI_Reference_v01.jpg`（756×1344，9:16）。
- 新增 [BATTLE_UI_REFERENCE_v01.md](../05_UI_UX/Battle_UI/BATTLE_UI_REFERENCE_v01.md)：记录顶部信息栏、预选攻城点 3/3、城防与守将区、三条进军路线、底部四兵种卡槽与“出兵”按钮，以及与 R-012/R-015/R-017/R-018/R-020/R-022/R-023 的对应关系。
- 追加决策 D-022：UI-01 以该参考图的布局与视觉方向为准；参考图中的金币 2,500、兵种消耗 50/75/100/120、守将盾牌数值仅为 UI 示例，不是已批准平衡数值。

更新：

- [UI_GUIDELINES.md](../05_UI_UX/UI_GUIDELINES.md)：UI-01 与 Battle_UI 资源表增加参考图入口；7.1 节标注参考图与示例数值边界。
- [GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)：3.1 节增加参考图说明链接。

清理：

- 删除本地生成缓存、构建产物、临时文件、系统缓存与测试日志。
- 删除无引用的旧版中间文件。
- 上述实施内容已在后续 0.12.0 中随纯设计工作区重置一并移除。

边界：

- 参考图是布局与视觉参考，不是正式 UI 资源；正式视觉稿、Prefab 与交互仍未制作。
- 未创建/扩展工程、未安装依赖、未接入广告 SDK、未制作正式美术或关卡资源。
- 所有数值、概率、关卡配置与广告参数仍为 `PENDING`。

### 0.11.0 — 2026-12-08

**纳入《战国破城》定稿产品方案（D-020/D-021）**

新增：

- 新增 [GAME_DESIGN_PLAN.md](../01_Game_Design/GAME_DESIGN_PLAN.md)：记录用户 2026-12-08 定稿的产品定位、5 个核心界面、核心机制、IAA 与相对弱点、四兵种与 8 守将/4 类克制、四阶段推进路线；状态 `CONFIRMED`，数值/概率/广告参数保持 `PENDING`。
- 新增决策 D-020（定稿方案）与 D-021（与基准文档及既有草案的取代关系）：D-006 细化为 1～8 点；D-009 的随机守将落位/随机牵制小兵确认为正式规则、随机步数不采用；商业化方向确认为 IAA；屏幕方向确认为竖屏 9:16。

更新：

- [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)：新增 R-010～R-027 已确认规则；重写随机机制、待确认规则与商业化边界。
- [CORE_GAMEPLAY.md](../01_Game_Design/CORE_GAMEPLAY.md)：写入“推图选关 → 选 3 点 → 出兵/补兵 → 破 1 点胜负 → 结算”的核心循环。
- [BATTLE_SYSTEM.md](../01_Game_Design/BATTLE_SYSTEM.md)、[CASTLE_SYSTEM.md](../01_Game_Design/CASTLE_SYSTEM.md)：状态由 PENDING 调整为 DRAFT，写入守将随机落位、非选中点互不交战、守将血条清空即破点、牵制小兵等规则；数值仍 PENDING。
- [UNIT_SYSTEM.md](../01_Game_Design/UNIT_SYSTEM.md)：写入首批四兵种（刀盾兵、弓箭手、骑兵、战国冲车）与 8 守将/4 类克制。
- [LEVEL_DESIGN.md](../01_Game_Design/LEVEL_DESIGN.md)、[LEVEL_GUIDELINES.md](../08_Levels/LEVEL_GUIDELINES.md)：写入“由小国到大国”推进、1～3 / 4～6 / 7～8 点位梯度与纯攻城方向；旧第一章关卡表已在 D-026 更新中替换为 12 关 4 章视觉方向。
- [MONETIZATION.md](../01_Game_Design/MONETIZATION.md)：商业化方向由 PENDING 调整为 IAA 为主导；广告参数、SDK 与合规实现仍 PENDING。
- [PROGRESSION.md](../01_Game_Design/PROGRESSION.md)、[RANDOM_SYSTEM.md](../01_Game_Design/RANDOM_SYSTEM.md)、[GAME_CONCEPT.md](../01_Game_Design/GAME_CONCEPT.md)：同步单一金币、兵营整备、随机守将/牵制小兵与“相对弱点”边界。
- [UI_GUIDELINES.md](../05_UI_UX/UI_GUIDELINES.md)：写入 5 个核心界面、竖屏 9:16、单一金币顶栏与战斗界面四大分区方向。
- [CAMERA_AND_VIEW.md](../02_World_And_Art/CAMERA_AND_VIEW.md)：确认竖屏 9:16 与 3/4 俯视取景，45° 等距建模基准不变。
- [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)、[ROADMAP.md](ROADMAP.md)、[README.md](../README.md)、[CLAUDE.md](../CLAUDE.md)：同步产品定位、四阶段执行路线与当前阶段说明；原八阶段转为质量门禁参考。
- [TASKS.md](TASKS.md)：登记 D1–D6 设计交付与后续评审阶段。

边界：

- 未创建或扩展引擎工程、未安装依赖、未接入广告/支付 SDK、未制作正式美术或关卡资源。
- 基准文档 `PROJECT_WORLD_AND_ART_BIBLE.md` 原文未修改；D-020/D-021 只记录游戏玩法层的取代关系。
- 所有兵种/守将/建筑数值、克制倍率、金币曲线、关卡配置、广告频次与奖励、相对弱点公式仍为 `PENDING`。

### 历史版本（0.1.0–0.11.0）

早期版本记录项目目录、文档体系、世界观与美术基准、技术选型、定稿方案与 UI 参考的建立。与当前设计无关的实施验证记录已按 D-024 移除，不再保留详细变更。

## 4. 版本号规则

当前建议采用语义化版本思路：

- 主版本号：出现不兼容的重大项目或范围变化时递增。
- 次版本号：完成具有明确范围的新阶段或新功能集合时递增。
- 修订号：完成常规修正、文档校准或小范围优化时递增。

该规则目前为 **DRAFT**，尚未作为强制制度确认。

## 5. 关联文档

- [VERSION.md](VERSION.md)
- [DECISIONS.md](DECISIONS.md)
- [TASKS.md](TASKS.md)
- [ROADMAP.md](ROADMAP.md)

## 6. 文档状态

**CONFIRMED**：本文件记录实际发生的项目变更；历史摘要不替代详细技术报告。
