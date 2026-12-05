# PROJECT OVERVIEW — 项目概览

> 文档状态：**DRAFT**
> 最后更新：2026-12-05

## 1. 文档用途

记录项目的定位、目标平台、游戏类型、核心玩法、美术方向、当前阶段与项目目标。本文件为项目级总览；具体规则与数值以各专项设计文档为准。

## 2. 已确认内容

### 2.1 项目定位

- 项目名称：`warring-states-game`。
- 题材：中国战国时期。
- 世界观基础：真实战国历史国家。
- 玩家起点：中山国。
- 后续范围：游戏会逐步涉及其他战国国家。
- 历史处理：作为游戏背景，不追求严肃历史模拟。

### 2.2 目标平台

- 微信小游戏。

### 2.3 游戏类型

- 轻策略攻城游戏。
- 核心围绕城池进攻、防御和兵种组合。
- 操作简单，策略有一定深度，不采用过度复杂的操作体系。

### 2.4 核心玩法概要

- 一座城池可以拥有超过三个攻击点。
- 玩家每关只能选择三个攻击点进行进攻。
- 城池可以配置不同的防御设施和布防组合。
- 关卡可以引入随机布防、随机步数等机制；具体规则、概率与数值均未确认。

### 2.5 美术方向

- 清爽、明亮、可爱、精致的卡通 3D，采用 Q 版表现。
- 参考《皇室战争》的整体视觉清晰度与表现方向，但不复制其角色、场景、UI 或其他受版权保护的资产。
- 使用战国时期服装、头盔、盔甲、长矛、盾牌、弩等历史元素。
- 统一采用 45° 等距视角，地图与建筑模块化。
- 人物造型与动作动画质量是核心品质要求。
- 完整基准见 [PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)；所有细分美术与人物设计必须优先参考该文档。

### 2.6 技术栈（2026-12-05 确认）

- 游戏引擎：Cocos Creator 3.8 LTS。
- 程序语言：TypeScript。
- 3D 建模与动画：Blender 3.6.22（D-012）；自动化工具层 Phase 2–6 已完成，测试人物与 GLB 结构导入通过；web-mobile baked 动画视觉复测通过（BUG-002 FIXED），编辑器/真机回归待 T-117；正式角色未制作。
- 3D 资源格式：GLB / glTF 2.0。
- 微信平台调试与发布：微信开发者工具。
- 版本管理：Git。
- 第一阶段数据管理：本地 JSON + 微信本地存储。
- 完整边界、待确定项与待验证项见 [TECH_STACK.md](../07_Development/architecture/TECH_STACK.md) 与 [DECISIONS.md](DECISIONS.md) 中的 D-011。

### 2.7 当前开发阶段

当前处于**项目基础设施阶段**，并已完成 Demo A 技术验证：

- 目录结构与文档体系已经建立。
- 正式世界观与美术基准文档 V1.0 已纳入，细分文档已同步。
- 正式技术栈已确认并记录。
- 已按用户授权在 `07_Development/GameClient/` 建立 Cocos Creator 3.8.6 技术验证工程，包含基础 3D 场景、45° 正交摄像机、灯光、程序化占位角色和测试 HUD；实施记录见 [DEMO_A_IMPLEMENTATION.md](../07_Development/architecture/DEMO_A_IMPLEMENTATION.md)。
- Demo A 已通过 web-mobile 构建和 21 项浏览器交互断言；详见 [DEMO_A_TEST_REPORT.md](../09_Testing/Reports/DEMO_A_TEST_REPORT.md)。
- 路线图阶段一至阶段八仍均未开始正式推进；Demo A 不构成阶段一完成。
- 尚未完成视觉规范验证，尚未制作正式角色、场景、UI、动画或音频资源。
- 尚未实现战斗、关卡、经济或正式数值；微信小游戏构建、真机和实时阴影验证仍未完成。

## 3. 待补充内容

以下内容尚未确认，不得视为项目已定事实：

- 目标用户画像、年龄层、地区与市场规模。
- 单局时长、核心循环细节、胜负条件与操作方式。
- PvE、PvP 或混合模式的选择。
- 首发国家范围、内容体量与更新节奏。
- 商业化模式。
- 微信小游戏基础库版本、目标设备范围与性能基线。
- 可量化项目目标、里程碑日期与验收指标。
- 团队分工、生产规模与预算。

## 4. 项目目标（当前可确认范围）

建立一个可持续迭代的战国题材微信小游戏项目，按阶段完成：

1. 视觉规范和统一美术基础。
2. 高质量人物原型及动画能力验证。
3. 城池与地图原型。
4. UI 视觉原型。
5. 核心战斗原型。
6. 完整关卡系统。
7. 微信小游戏适配。
8. 测试与正式发布。

当前只应把上述目标理解为方向。各阶段的时间、范围、验收指标仍待补充。

## 5. 关联文档

- [PROJECT_WORLD_AND_ART_BIBLE.md](../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [CLAUDE.md](../CLAUDE.md)
- [ROADMAP.md](ROADMAP.md)
- [GAME_CONCEPT.md](../01_Game_Design/GAME_CONCEPT.md)
- [CORE_GAMEPLAY.md](../01_Game_Design/CORE_GAMEPLAY.md)
- [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)
- [ART_DIRECTION.md](../02_World_And_Art/ART_DIRECTION.md)
- [DECISIONS.md](DECISIONS.md)
- [TECH_STACK.md](../07_Development/architecture/TECH_STACK.md)
- [DEMO_A_IMPLEMENTATION.md](../07_Development/architecture/DEMO_A_IMPLEMENTATION.md)
- [DEMO_A_TEST_REPORT.md](../09_Testing/Reports/DEMO_A_TEST_REPORT.md)
- [VERSION.md](VERSION.md)

## 6. 文档状态

**DRAFT**：项目总体定位与已确认方向可据此执行；目标用户、内容规模、技术与量化目标等仍待补充。任何未在“已确认内容”中列出的设计不得当作既定事实。
