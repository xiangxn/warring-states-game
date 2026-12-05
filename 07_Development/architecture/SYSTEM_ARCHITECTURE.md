# SYSTEM ARCHITECTURE — 系统架构

> 文档状态：**PENDING**
> 最后更新：2026-12-05

## 1. 文档用途

预留系统架构设计位置，记录架构约束与待决策内容。当前没有已批准的生产架构；已建立一个 Demo A 技术验证工程，用于验证引擎和 3D 运行环境，不能作为正式系统架构。

## 2. 当前状态

- 技术栈已确认，详见 [TECH_STACK.md](TECH_STACK.md)；具体技术参数仍有待验证项。
- 已创建 Demo A 技术验证工程 `07_Development/GameClient/`：Cocos Creator 3.8.6 + TypeScript，包含程序化场景、45° 正交摄像机、占位角色和测试 HUD；实施记录见 [DEMO_A_IMPLEMENTATION.md](DEMO_A_IMPLEMENTATION.md)。
- Demo A 没有战斗、关卡、存档、网络、正式资源加载或微信平台适配逻辑，其启动方式、程序化场景和调参结构**不是已批准的生产架构**。
- `src/` 下的目录仍为未来话题分区预留，不是已批准的模块边界；`GameClient/assets/Scripts` 中的 Demo 脚本也不构成正式公共 API。
- 没有已定义的数据结构、正式接口、战斗状态机或通信协议。
- 没有已确认的服务端架构。
- 没有任何性能预算或平台适配参数。

## 3. 目录的当前意义

`src/` 下预留的 `core/`、`battle/`、`characters/`、`buildings/`、`maps/`、`levels/`、`ui/`、`audio/`、`effects/`、`data/`、`utils/` 只表示未来可能的工作领域。技术栈已确认，不改变这一事实。

它们不应被解释为：

- 已确定的代码模块。
- 已确定的依赖方向。
- 已确定的公共接口。
- 已确定的数据层或状态管理设计。

## 4. 待需求确认后再设计的架构内容

- 客户端启动、场景加载和生命周期管理。
- 战斗循环、单位行为、寻路与碰撞。
- 城防设施与攻击点表示。
- 关卡数据、数值配置和资源加载。
- 角色动画状态与表现层。
- UI 状态和战斗信息同步。
- 音频与特效触发机制。
- 存档、进度和账号能力。
- 网络、服务端和云能力（如需要）。
- 调试、日志、自动化测试与发布构建。

## 5. 未来的架构成交物

在玩法核心规则确认、技术栈已确认且完成第一阶段技术验证后，至少应补充：

- 系统上下文与模块职责。
- 数据流和状态所有权。
- 战斗系统关键流程图。
- 配置数据规范和版本策略。
- 资源加载与分包策略。
- 错误处理、日志和调试机制。
- 微信小游戏平台限制与适配说明。
- 性能预算与验证方法。
- 测试策略和部署流程。

## 6. 当前禁止事项

- 在 Demo A 之外新增引擎工程、扩展现有工程为正式游戏业务，或把 Demo 代码直接固化为生产模块，均需用户明确批准。
- 用目录名称或 Demo A 的临时结构推断并固化模块接口。
- 为尚未确认的玩法编写“临时架构”。
- 自行选择网络方案、数据存储或第三方 SDK。
- 把本文档的待办清单当作已批准设计。
- 把 Demo A 的相机、屏幕方向、UI 或角色接口当作正式规格。

## 7. 关联文档

- [TECH_STACK.md](TECH_STACK.md)
- [DEMO_A_IMPLEMENTATION.md](DEMO_A_IMPLEMENTATION.md)
- [DEMO_A_TEST_REPORT.md](../../09_Testing/Reports/DEMO_A_TEST_REPORT.md)
- [CLAUDE.md](../../CLAUDE.md)
- [WORKFLOW.md](../../00_Project_Management/WORKFLOW.md)
- [BATTLE_SYSTEM.md](../../01_Game_Design/BATTLE_SYSTEM.md)
- [GAME_RULES.md](../../01_Game_Design/GAME_RULES.md)
- [TEST_PLAN.md](../../09_Testing/TEST_PLAN.md)

## 8. 文档状态

**PENDING**：正式架构尚未设计。Demo A 只验证了引擎和基础 3D 运行环境；任何未来架构方案都必须建立在已确认玩法、已确认技术栈（见 [TECH_STACK.md](TECH_STACK.md)）和用户批准之上。
