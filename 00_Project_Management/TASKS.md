# TASKS — 任务清单

> 文档状态：**DRAFT**
> 最后更新：2026-12-05

## 1. 文档用途

记录当前与后续任务的编号、范围、状态和关联文档。任务状态与阶段进度分开管理；路线图阶段未完成时，不因若干准备任务完成而将阶段标记为完成。

## 2. 任务状态约定

| 状态 | 含义 |
| --- | --- |
| `TODO` | 已识别，尚未开始 |
| `IN_PROGRESS` | 正在执行 |
| `BLOCKED` | 等待用户决策、上游交付或外部条件 |
| `DONE` | 已完成并经过实际验证 |

## 3. 已完成任务

| 编号 | 任务 | 范围 | 完成日期 | 验证结果 |
| --- | --- | --- | --- | --- |
| T-000 | 建立项目目录和文档框架 | 创建指定目录；创建管理、设计、美术和测试 Markdown 文档；建立 `.gitignore`；不创建游戏代码、工程、依赖或美术资源 | 2026-12-05 | 已通过文件系统和文档完整性检查，结果见本次交付报告 |
| T-001 | 纳入正式世界观与美术基准并同步细分文档 | 确认 `PROJECT_WORLD_AND_ART_BIBLE.md` 完整保留；按基准更新世界设定、美术方向、角色风格、国家/色彩/环境/镜头/动画/视觉审核/UI/关卡与角色索引等细分文档；在 `CLAUDE.md` 中确立基准文档最高优先级；不修改基准原文 | 2026-12-05 | 已检查基准文档校验和未变化、细分文档与基准章节对应关系、引用链接和文档状态 |
| T-002 | 生成根目录项目目录结构说明文档 | 按实际文件系统核对全部目录与主要文件，创建 `DIRECTORY_STRUCTURE.md`，说明各目录职责、文件状态与命名约定；同步 README 导航、CHANGELOG 与 VERSION；不修改任何设计内容 | 2026-12-05 | 已通过 `find` 文件清单与实际目录逐项核对，确认文档树、文件状态表与现状一致 |
| T-105 | 确认并记录正式技术栈 | 按用户确认的技术选型编写 `07_Development/architecture/TECH_STACK.md`，记录七项已确认技术、技术边界、待确定/待验证项与第一阶段验证计划；同步 `DECISIONS.md`（D-011）、`DIRECTORY_STRUCTURE.md`、`README.md`、`PROJECT_OVERVIEW.md`、`ROADMAP.md`、`SYSTEM_ARCHITECTURE.md`、`CHANGELOG.md`、`VERSION.md`，以及相关设计、美术与角色文档中的技术状态表述；不创建工程、不安装依赖、不生成游戏代码、不修改目录结构 | 2026-12-05 | 已核对目标路径与目录规划；`TECH_STACK.md` 位于 `07_Development/architecture/` 且七项技术完整记录；未创建工程、未安装依赖、未修改目录结构 |
| T-106 | Demo A — 基础场景与运行环境验证 | 在 `07_Development/GameClient/` 建立 Cocos Creator 3.8.6 + TypeScript 工程；创建 12×12 测试场地、装饰、方向光/环境光、45° 正交摄像机、程序化占位角色和运行时 HUD；实现摄像机放大/缩小/水平旋转/重置及旋转边界；实现 Idle/Walk/Run/Attack 状态和 Hit/Death 预留接口；预留 GLB/FBX 视图接入与配置回退；完成 web-mobile 构建、类型检查、工程体检和浏览器交互测试；不制作正式美术、战斗、关卡或经济系统 | 2026-12-05 | `tsc --noEmit` 0 错误；Cocos 3.8.6 CLI 构建成功；`cocos_doctor.py` 0 错误/0 警告；浏览器 CDP 21/21 断言通过；证据见 `09_Testing/Reports/DEMO_A_TEST_REPORT.md`。实时阴影、微信构建、真机和真实 GLB 接入仍未验证 |
| T-107 | 决定 Blender 版本与角色资产管线范围 | 确认 Blender 3.6.22、bpy 命令行自动化工具层、分阶段资产制作流程与 GLB/Cocos 验证方向；记录 D-012；不制作正式角色 | 2026-12-05 | 决策见 `DECISIONS.md` D-012；管线方案见 `07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md`；未制作正式角色或动画 |
| T-110 | Blender 3.6.22 自动化工具层 Phase 1：环境检测与架构设计 | 建立并实际运行 `blender_env_check.py`；验证 Blender/Python/bpy、glTF 导出回导、EEVEE 多视角、自动权重、Action、.blend 存取；生成 JSON/Markdown 报告与证据；编写自动化工具层架构文档；同步决策、任务、变更、版本、目录与测试文档；不生成完整角色 | 2026-12-05 | 脚本退出码 0；22 项 PASS、4 项 INFO、0 FAIL/WARN；GLB 含材质/UV/蒙皮/动画并成功回导；EEVEE 四视角、Workbench、Cycles、`.blend` 往返均通过；见 `09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md`。Phase 2–6 随后推进，见下 |
| T-111 | Blender 自动化 Phase 2：Python API 自动化基础设施 | 建立 `blender_cli.py`、`core/`（路径/日志/结果/场景/网格/材质/骨骼/动画/预览/GLB/校验）、`commands/` 与 `tests/run_smoke_tests.py`；实现测试人物构建入口；不生成正式角色 | 2026-12-05 | smoke test 退出码 0：网格/UV、自动权重 0 未加权、Action 循环、GLB 导出检查、EEVEE 五视角全部通过 |
| T-112 | Blender 自动化 Phase 3：简单卡通测试人物模型 | 以 `TOOL_TEST_DUMMY` 构建 blockout 与精修模型；四视角/45°/game view 预览；多材质与武器；输出到测试目录 | 2026-12-05 | blockout/model `.blend` 与预览生成；模型 10,898 三角面、7 网格、8 材质；正/侧/背/45° 可读；产物明确标记 TOOL_TEST_DUMMY |
| T-113 | Blender 自动化 Phase 4：测试人物材质、骨骼与六种动画 | 8 材质、23 骨骼、自动 + 刚性蒙皮、Idle/Walk/Run/Attack/Hit/Death；循环闭合/权重/Death 接地检查 | 2026-12-05 | 20 项结构检查全部 PASS；权重 0 未加权、最大 4 影响；Action 帧范围/循环/根位移/NaN/缩放检查通过；Death 全帧最低 z=-0.0487（软上限 -0.08）；GLB 6 片段 |
| T-115 | Blender 自动化 Phase 6：项目专属 Skill | 建立 `.claude/skills/blender-automation/SKILL.md` 与使用说明；Skill 只调用现有工具、限定 3.6.22、包含 Cocos 导入与 QA 规范；更新 SKILL_SOURCES | 2026-12-05 | Skill 已建立并被会话识别；内容引用实际工具与报告；未重复实现底层工具；3.6.22-only |
| T-118 | Demo A 测试 HUD 增加 Hit/Death 按钮 | 底栏增加 `Hit`、`Death` 默认参数按钮（正常速度播放）；调整 6 状态按钮布局；保留 console 精确时间采样接口；同步 `DemoASmokeTest.mjs` 坐标与断言 | 2026-12-05 | `tsc --noEmit` 0 错误；web-mobile 构建成功；Demo A 冒烟测试 21/21 PASS；GLB 视图点击 Death/Hit 后 `state`/`activeClip` 正确；证据见 `09_Testing/Reports/DemoA/DemoA_HitDeathButtons_v01.png`、`DemoA_DeathButton_v01.png` |
| T-119 | 新增 Demo A 本地服务器脚本与说明 | 新增 `07_Development/tools/serve_web_mobile.sh`：构建缺失提示、端口/绑定地址/构建目录参数、打印占位与 GLB URL；新增 `DEV_SERVER_USAGE.md`；更新 README、DIRECTORY_STRUCTURE、DEMO_A_IMPLEMENTATION、CHANGELOG | 2026-12-05 | `--help`、非法端口、缺失构建错误路径通过；默认端口启动后 `index.html` 返回 200；停止后端口释放 |
| T-120 | 修复测试脚本无头 Chrome 残留 | `BlenderImportSmokeTest.mjs`、`DemoASmokeTest.mjs`、`BlenderAnimationDiagnostics.mjs` 改为 detached 进程组启动，退出时对整组发送 `SIGTERM` + `SIGKILL`；避免 GPU/renderer 进程残留占用 CPU | 2026-12-05 | DemoASmokeTest 21/21 PASS；测试退出后 `ps` 无 Playwright 进程残留；已清理本次发现的两个遗留进程树 |

## 4. 当前任务

| 编号 | 任务 | 状态 | 说明 |
| --- | --- | --- | --- |
| T-114 | Blender 自动化 Phase 5：GLB 导出与 Cocos Creator 3.8 导入验证 | **IN_PROGRESS** | GLB 结构、材质、骨骼、6 片段导入与 14/14 断言通过；`promoteSingleRootNode` 已确认必需；web-mobile baked 路径 Attack/Death 视觉复测通过（BUG-002 FIXED）；仍需 T-117 编辑器/真机回归 |
| T-117 | 验证 Cocos GLB 骨骼动画视觉表现与 Death 落地 | TODO | 在 Cocos 编辑器预览、桌面 GPU、微信真机回归 baked 路径；核对 Death 在 45° 镜头下的轮廓可读性；通过后关闭 T-114 与 BUG-002 |

## 5. 后续候选任务

以下任务只表示后续可能需要开展的工作，具体范围、次序和验收标准尚未确认：

| 编号 | 任务 | 状态 | 前置条件 |
| --- | --- | --- | --- |
| T-101 | 确认阶段一的启动范围与验收标准 | TODO | 用户批准进入阶段一 |
| T-102 | 建立并验证视觉规范基线 | TODO | T-101 完成 |
| T-103 | 确定第一个人物原型的对象与制作要求（基准文档建议：中山国长矛兵） | TODO | 视觉规范获得批准 |
| T-104 | 确定首个城池与地图原型的对象（基准文档建议：中山国城池攻防地图） | TODO | 场景规范获得批准 |
| T-108 | 验证实时阴影方案并确定 Demo/正式场景采用方案 | TODO | T-106 完成；当前实时阴影未观察到 |
| T-109 | 微信小游戏构建、开发者工具导入与真机初测 | TODO | 安装微信开发者工具；确认屏幕方向与设备矩阵 |
| T-116 | CHAR-001 中山国长矛兵正式资产制作 | TODO | T-114/T-117 通过；CHARACTER_SPEC 获批准；用户明确启动 |

原候选任务 T-105“完成技术栈评估与选型”已完成，记录见第 3 节；技术栈确认不代表已授权创建引擎工程。T-106 是用户本次明确授权的 Demo A 技术验证工程，不构成正式游戏架构或阶段一完成的证明。T-107 由用户本轮直接确认 Blender 版本与工具层范围，不表示 T-103 的视觉规范或 `CHARACTER_SPEC.md` 已获批准。T-111–T-113、T-115、T-118–T-120 已完成；T-114 已完成 GLB 结构导入验证与 web-mobile baked 视觉复测，BUG-002 已标记 FIXED，但正式动画验收仍必须由 T-117 在编辑器/真机复测后才能关闭；T-116 正式角色制作仍需等待设计批准与 T-114/T-117 通过。

## 6. 任务维护规则

- 开始任务前登记任务编号、范围和依赖。
- 完成任务必须实际检查交付物，不能只依据计划或口头描述。
- 完成任务后同步更新 `CHANGELOG.md`；涉及重要决策时更新 `DECISIONS.md`。
- 发现与已确认设计冲突时，将任务标记为 `BLOCKED` 并请求用户决策。
- 不得通过调整任务描述来掩盖未完成内容。

## 7. 关联文档

- [ROADMAP.md](ROADMAP.md)
- [WORKFLOW.md](WORKFLOW.md)
- [CHANGELOG.md](CHANGELOG.md)
- [DECISIONS.md](DECISIONS.md)

## 8. 文档状态

**DRAFT**：当前任务记录反映本次基础设施交付；后续候选任务和阶段验收标准待确认。
