# TEST PLAN — 测试计划

> 文档状态：**DRAFT**
> 最后更新：2026-12-05

## 1. 文档用途

定义未来测试范围、测试类型、准入条件、缺陷流程和报告要求。当前存在 Demo A 的本地 web-mobile 技术验证构建，但没有可玩战斗版本；已执行 Demo A 场景/相机/占位角色交互测试，尚未执行游戏玩法、正式动画、性能或微信设备兼容性测试。

## 2. 当前测试状态

| 项目 | 状态 |
| --- | --- |
| 可运行构建 | Demo A：本地 `web-mobile` debug 构建，仅用于技术验证；不是可玩版本 |
| 技术栈 | 已确认，详见 [TECH_STACK.md](../07_Development/architecture/TECH_STACK.md)；Demo A 工程位于 `07_Development/GameClient/` |
| 已确认战斗规则 | 无 |
| 已批准兵种数值 | 无 |
| 已完成正式角色动画 | 无；Demo A 仅有程序化占位动作 |
| 已完成关卡 | 无 |
| 已执行测试 | Demo A 浏览器自动化 21/21 通过，详见 [DEMO_A_TEST_REPORT.md](Reports/DEMO_A_TEST_REPORT.md)；Blender 3.6.22 环境检测通过；测试人物 GLB 的 Cocos 结构导入 14/14 通过，详见 [BLENDER_IMPORT_TEST_REPORT.md](Reports/BLENDER_IMPORT_TEST_REPORT.md) |
| 已登记缺陷 | 1 个已知未关闭技术问题（实时阴影不可见）；BUG-002（Cocos 中 Attack/Death 视觉动画）已在 web-mobile baked 构建中修复并回归，编辑器/真机回归待 T-117，见 [BUGS.md](BUGS.md) |
| 微信/真机/性能测试 | 未执行 |
| 正式角色/动画测试 | 未执行；测试人物只用于工具链验证，web-mobile baked 视觉复测通过，但动画视觉质量未作为正式验收 |

Demo A 测试只覆盖技术运行环境和交互控制，不属于玩法、正式动画或微信发布质量测试。Blender 环境检测只覆盖 Blender 3.6.22 的 bpy、GLB、EEVEE、自动权重和 `.blend` 存取能力，不覆盖正式角色、动画、Cocos GLB 导入或真机表现。实时阴影、微信小游戏构建、触摸、安全区、真实 GLB/FBX 接入和目标设备性能仍未验证。

## 3. 测试范围

### 3.1 玩法测试

- 每关只能选择三个攻击点。
- 拥有超过三个攻击点的城池可被正确表达。
- 城防设施与布防组合按已确认规则运行。
- 已批准的兵种定位、部署和战斗行为正确。
- 关卡胜负、重试、结算和进度符合设计。
- 随机机制仅在正式批准后进入测试范围，并需验证边界和可复现性。

### 3.2 动画测试

- 人物比例、造型和装备在游戏视角中保持一致。
- 待机、跑动、攻击、受击和死亡动作连贯、自然。
- 动作过渡、循环、方向变化和接地表现正确。
- 45° 场景中无穿模、漂浮或不可读动作。
- 动画在实际设备尺寸与性能条件下正常播放。

### 3.3 性能测试

性能目标与设备基线目前均为 `PENDING`。未来需验证：

- 启动时间、场景加载和首次进入体验。
- 帧率、卡顿、内存、CPU、GPU 和包体。
- 角色、建筑、特效和 UI 的资源加载与释放。
- 长时间运行、前后台切换和弱设备表现。
- 微信小游戏平台相关限制。

### 3.4 3D 工具链与资产管线测试

Blender 3.6.22 自动化工具层的测试范围（Phase 2–6 已实现；Phase 5 web-mobile baked 视觉复测已通过，编辑器/真机回归待 T-117）：

- 环境检测：Blender/Python 版本、bpy API、glTF 插件与导出参数、GLB 导出/回导、EEVEE/Workbench/Cycles 渲染、自动权重、Action/NLA、`.blend` 存取。
- 工具层 Phase 2+：命令幂等性、重复运行不产生重复对象、JSON 结果与退出码、覆盖保护、日志可定位。
- 测试人物：比例、轮廓、多视角、材质、骨骼、蒙皮、五种动画、循环闭合、武器穿插。
- GLB：结构、材质、UV、蒙皮、动画名称/通道、文件大小与 manifest。
- Cocos Creator 3.8：导入、比例/朝向、材质、骨骼、动画片段、45° 镜头可读性、性能初检。
- 未确认项：面数、材质数、骨骼数、动画时长、纹理方案等仍为待验证，不作为正式质量门槛。

### 3.5 设备兼容性测试

设备矩阵、微信版本和基础库版本均未确认。未来需覆盖：

- 主流 iOS 与 Android 设备。
- 不同屏幕比例、分辨率与安全区。
- 触摸输入和音频可用性。
- 微信冷启动、热启动、切后台与网络异常情况。

不得在没有实测的情况下宣称兼容性通过。

## 4. 测试准入条件

开始某一阶段测试前应具备：

- 有明确版本号和可运行构建。
- 相关玩法规则已确认。
- 测试范围、环境和验收标准已明确。
- 美术资产已通过相应审核。
- 已知限制和临时内容已标明。
- 测试数据可追溯，不使用未批准数值作为基准。

具体准入清单待开发流程建立后细化。

## 5. 缺陷管理

- 缺陷统一记录在 [BUGS.md](BUGS.md)。
- 每条缺陷应包含可复现步骤、实际结果、预期结果、环境和影响范围。
- 未确认规则引起的问题应先转为设计问题，不应直接让开发“按直觉修复”。
- 修复后必须回归验证，不能只根据代码修改宣称解决。
- 视觉与动画缺陷同样纳入正式缺陷流程，不作为纯装饰问题忽略。

## 6. 测试记录与报告

- 各分类测试材料放入 `Gameplay/`、`Animation/`、`Performance/`、`Device_Compatibility/`。
- 测试报告放入 `Reports/`，必须注明版本、日期、测试环境、范围和结论。
- Blender 工具层与环境测试证据放入 `Reports/BlenderEnv/`；测试人物最终证据副本放入 `Reports/BlenderTestDummy/`；Cocos GLB 导入截图与证据放入 `Reports/BlenderImport/`；正式角色动画评审记录后续放入 `Animation/`。
- 不记录虚构测试结果。
- 未覆盖的测试项必须明确列为“未测试”或“待补充”。

## 7. 待补充内容

- 测试环境与设备矩阵。
- 功能验收标准。
- 动画质量量化标准。
- 性能指标与最低设备基线。
- 兼容性支持范围。
- 自动化测试范围与工具。
- 回归测试策略。
- 发布前质量门槛和缺陷收敛标准。

## 8. 关联文档

- [BUGS.md](BUGS.md)
- [WORKFLOW.md](../00_Project_Management/WORKFLOW.md)
- [GAME_RULES.md](../01_Game_Design/GAME_RULES.md)
- [ANIMATION_GUIDELINES.md](../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [LEVEL_GUIDELINES.md](../08_Levels/LEVEL_GUIDELINES.md)
- [TECH_STACK.md](../07_Development/architecture/TECH_STACK.md)
- [BLENDER_AUTOMATION_WORKFLOW.md](../07_Development/architecture/BLENDER_AUTOMATION_WORKFLOW.md)
- [BLENDER_IMPORT_TEST_REPORT.md](Reports/BLENDER_IMPORT_TEST_REPORT.md)
- [Blender 环境检测报告](Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md)
- [BLENDER_TOOLS_USAGE.md](../07_Development/tools/blender/BLENDER_TOOLS_USAGE.md)

## 9. 文档状态

**DRAFT**：测试框架与范围已建立；Demo A 技术场景、Blender 3.6.22 环境检测、测试人物 GLB 的 Cocos 结构导入与 web-mobile baked 视觉复测已分别执行并通过（见 [DEMO_A_TEST_REPORT.md](Reports/DEMO_A_TEST_REPORT.md)、[Blender 环境检测报告](Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md) 与 [BLENDER_IMPORT_TEST_REPORT.md](Reports/BLENDER_IMPORT_TEST_REPORT.md)），但玩法、正式角色/动画、Cocos 编辑器/真机动画回归、微信平台、真机性能与设备兼容性均尚未通过。BUG-001 仍开放；上述结果不能作为游戏质量结论。
