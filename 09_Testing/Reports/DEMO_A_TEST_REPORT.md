# DEMO A — 运行与交互测试报告

> 文档状态：**DRAFT**（测试已实际执行，待用户验收）
> 测试日期：2026-12-05
> 对应版本：项目 `0.2.1`（Demo A 工程内容与 `0.2.0` 相同，仅移除 Blender 技能）
> 测试对象：`07_Development/GameClient/` — Demo A 基础场景
> 实施记录：[DEMO_A_IMPLEMENTATION.md](../../07_Development/architecture/DEMO_A_IMPLEMENTATION.md)
> 后续更新（2026-12-05）：Blender 测试人物 GLB 的 Cocos 导入测试已单独执行，结构 14/14 通过；web-mobile baked 路径 Attack/Death 视觉复测通过（BUG-002 FIXED，编辑器/真机回归待 T-117），见 [BLENDER_IMPORT_TEST_REPORT.md](BLENDER_IMPORT_TEST_REPORT.md)。本报告仍只记录原始 Demo A 的 21 项断言。
>
> 更新（2026-12-05，测试 HUD）：底部工具栏增加 `Hit`、`Death` 两个默认参数按钮，原控制台精确时间采样接口保留。`DemoASmokeTest.mjs` 的第 17/19 项断言改为直接点击新按钮，21/21 PASS；新增证据 [DemoA_HitDeathButtons_v01.png](DemoA/DemoA_HitDeathButtons_v01.png)、[DemoA_DeathButton_v01.png](DemoA/DemoA_DeathButton_v01.png)。下方断言表仍保留初次运行时的名称与摘要。

## 1. 结论

Demo A 的 Cocos Creator 3.8.6 工程可以导入、编译、构建并在真实 WebGL 上下文中运行。45° 正交场景、地面、灯光、占位角色、四类摄像机操作、四类角色动作按钮和 Hit/Death 状态均通过自动化交互断言（Hit/Death 后续已暴露为 HUD 按钮）。

本结论只覆盖**技术运行环境**。它不代表玩法、战斗、正式角色动画、微信小游戏平台适配、真机性能或最终 UI 已通过验证。

## 2. 测试环境

| 项目 | 内容 |
| --- | --- |
| 操作系统 | macOS，Darwin 21.6.0 |
| 引擎 | Cocos Creator 3.8.6（CLI 导入与构建） |
| 语言 | TypeScript（strict，`skipLibCheck: true`） |
| 构建目标 | `web-mobile`，debug 模式 |
| 构建命令 | `CocosCreator --project <GameClient> --build "platform=web-mobile;debug=true"` |
| 构建结果 | 成功；日志 `build success`，最终构建约 11.8 s |
| 构建产物 | `GameClient/build/web-mobile/` |
| 静态服务 | [serve_web_mobile.sh](../../07_Development/tools/serve_web_mobile.sh)（底层为 `python3 -m http.server 8123`） |
| 浏览器 | Playwright Chromium headless shell 1217（Chrome for Testing 1217），SwiftShader WebGL |
| 自动化方式 | Node.js 22.13.1 + Chrome DevTools Protocol；见 `07_Development/tools/DemoASmokeTest.mjs` |
| 设计分辨率 | 1280 × 720 横屏（Demo-only） |

## 3. 测试范围

覆盖：

- 工程导入、脚本类型检查、web-mobile 构建。
- 场景加载与 3D 渲染（非静态图片）。
- 正交摄像机默认位置、45° 俯角、45° 水平角。
- 放大/缩小、水平旋转、重置、旋转边界限制。
- 地面、网格、装饰、占位角色、HUD 的实际渲染。
- 测试 UI 按钮的真实鼠标/触摸等价事件点击。
- Idle / Walk / Run / Attack 状态切换与移动速度差异；Hit / Death 按钮与自动回 Idle。
- Hit / Death 状态（HUD 按钮与调试接口）及自动回到 Idle。
- 控制台错误与运行时异常捕获。

不覆盖：

- 战斗、敌人、关卡、数值、经济系统。
- 正式角色模型、骨骼、真实动画、GLB/FBX 实际导入。
- 微信开发者工具构建、微信真机、触摸屏、安全区和音频。
- 目标设备帧率、内存、包体和 DrawCall 基线。
- 正式美术、UI 与镜头规格验收。

## 4. 自动化结果

共执行 **21** 项断言，全部 **PASS**。

| # | 断言 | 结果 | 实测摘要 |
| --- | --- | --- | --- |
| 1 | Demo 就绪 | PASS | `__DEMO_A__.ready = true`，场景 `DemoA` |
| 2 | 初始相机参数 | PASS | YAW 45°，PITCH 45°，orthoHeight 8.2 |
| 3 | Zoom In 降低 orthoHeight | PASS | 8.2 → 7.30 |
| 4 | Zoom Out 恢复 orthoHeight | PASS | 7.30 → 8.20 |
| 5 | Rotate Right 增大水平角 | PASS | 45° → 60° |
| 6 | Rotate Left 恢复水平角 | PASS | 60° → 45° |
| 7 | Reset Camera 恢复默认 | PASS | YAW 45°，orthoHeight 8.20 |
| 8 | 旋转上限限制 | PASS | 连续右转后停在约 75° |
| 9 | 旋转下限限制 | PASS | 连续左转后停在约 15° |
| 10 | Walk 激活 | PASS | state=walk，activeClip=procedural:walk |
| 11 | Walk 产生位移 | PASS | 约 0.84 单位（点击后约 0.7 s） |
| 12 | Run 激活 | PASS | state=run，activeClip=procedural:run |
| 13 | Run 快于 Walk | PASS | 同一时间窗约 1.86 vs 0.84 |
| 14 | Attack 激活 | PASS | state=attack，activeClip=procedural:attack |
| 15 | Attack 自动回 Idle | PASS | 约 1.2 s 后 state=idle |
| 16 | Idle 激活 | PASS | state=idle |
| 17 | Hit 预留状态激活 | PASS | state=hit，activeClip=procedural:hit |
| 18 | Hit 自动回 Idle | PASS | 超时后 state=idle |
| 19 | Death 预留状态激活 | PASS | state=death，activeClip=procedural:death |
| 20 | Death 自动回 Idle | PASS | 超时后 state=idle |
| 21 | 无运行时错误 | PASS | 无 `console.error` / `exception` |

旋转上限/下限断言读到 74.9° 和 15.1° 是平滑插值在采样瞬间尚未完全收敛；状态值已处于允许范围边缘，校验容差为 ±0.5°，判定通过。

## 5. 构建与代码质量检查

| 检查 | 结果 |
| --- | --- |
| `tsc --noEmit -p tsconfig.json`（Cocos 自带 TypeScript） | 退出码 0，无项目类型错误 |
| Cocos CLI 构建 | 成功生成 `build/web-mobile/` |
| Cocos skill `cocos_doctor.py --project GameClient` | 0 errors，0 warnings；`assets/resources` 2.8 KB |
| 运行时控制台 | 无 Demo 运行时错误；仅有 headless WebGL 性能提示 |

## 6. 截图证据

以下为 headless Chromium 实际渲染画面，位于 `09_Testing/Reports/DemoA/`：

| 截图 | 内容 |
| --- | --- |
| [DemoA_Initial_v01.png](DemoA/DemoA_Initial_v01.png) | 默认 45° 等距场景、地面、装饰、占位角色、HUD |
| [DemoA_Walk_v01.png](DemoA/DemoA_Walk_v01.png) | Walk 状态、角色沿 X 轴巡逻、HUD 状态更新 |
| [DemoA_Run_v01.png](DemoA/DemoA_Run_v01.png) | Run 状态、更快位移 |
| [DemoA_Attack_v01.png](DemoA/DemoA_Attack_v01.png) | Attack 状态、程序化攻击姿态 |
| [DemoA_Camera_ZoomRotate_v01.png](DemoA/DemoA_Camera_ZoomRotate_v01.png) | 点击 Zoom In 与 Rotate Right 后的相机变化（YAW 60°，ORTHO 7.30） |
| [DemoA_Final_v01.png](DemoA/DemoA_Final_v01.png) | 测试结束回到 Idle 的最终画面 |
| [DemoA_HitDeathButtons_v01.png](DemoA/DemoA_HitDeathButtons_v01.png) | GLB 视图，底栏新增 Hit/Death 按钮 |
| [DemoA_DeathButton_v01.png](DemoA/DemoA_DeathButton_v01.png) | 点击 Death 按钮后的状态与按钮高亮 |

截图中的角色、环境、HUD 全部是 Demo 占位内容，不是正式美术资产。

## 7. 已知问题与未验证项

1. **实时阴影不可见**：运行时已确认 `light.shadowEnabled = true`、阴影类型为 ShadowMap、地面接收阴影标志为 ON，但 headless 渲染中未见可辨识投影。当前仅能确认 blob contact shadow 生效；实时阴影需要后续在编辑器/真机继续排查。不得据此宣称阴影方案已经验收。
2. **微信小游戏未构建**：本机未检测到微信开发者工具，未执行 `wechatgame` 构建、导入、预览或真机测试。
3. **屏幕方向与触控尺寸未确认**：1280×720 横屏是 Demo 设置；最终横竖屏、安全区、按钮物理尺寸未决定。
4. **真实 GLB/FBX**：`GlbCharacterView` 与工厂回退路径已实现；测试人物 GLB 已在 [BLENDER_IMPORT_TEST_REPORT.md](BLENDER_IMPORT_TEST_REPORT.md) 中完成结构导入与 web-mobile baked 视觉复测；正式 Spearman GLB/FBX 仍未接入。
5. **性能数据无效**：headless SwiftShader 的帧率（约 12 FPS）不代表目标设备性能；未记录真机帧率、内存、包体或 DrawCall 基线。
6. **编辑器 GUI 未人工验收**：工程通过 3.8.6 CLI 导入/构建和浏览器运行验证；未人工在编辑器中操作场景、Inspector 或预览面板。
7. **WeChat 平台 API 未验证**：音频、存储、生命周期、触摸、安全区、分包和本地 JSON 加载均尚未在微信环境测试。
8. **Blender 版本不匹配风险**：本机 Blender 为 3.6.22；此前安装的 Blender skills 面向 5.2+，已按用户指示全部卸载。正式角色制作前仍需先确认可用的 Blender 版本与资产管线。

## 8. 复现步骤

```bash
cd 07_Development/GameClient
node "/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/Resources/app.asar.unpacked/node_modules/typescript/bin/tsc" \
  --noEmit -p tsconfig.json
"/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/MacOS/CocosCreator" \
  --project "$PWD" --build "platform=web-mobile;debug=true"
../tools/serve_web_mobile.sh

# 另开终端，在项目根目录
DEMO_A_CHROME="$HOME/Library/Caches/ms-playwright/chromium_headless_shell-1217/chrome-headless-shell-mac-x64/chrome-headless-shell" \
  node 07_Development/tools/DemoASmokeTest.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/DemoA
```

`DemoASmokeTest.mjs` 需要 Node.js 22+（全局 WebSocket）和一个 Chromium/Chrome 可执行文件；按钮坐标为当前 1280×720 HUD 布局。它是本地开发工具，不是游戏运行时依赖。

## 9. 验收意见

| 验收项 | 结果 |
| --- | --- |
| 工程结构符合现有目录 | 通过 |
| Cocos 工程可导入/构建 | 通过（CLI 3.8.6） |
| 3D 场景正常渲染 | 通过（浏览器 WebGL 实测） |
| 45° 等距相机 | 通过（正交，pitch/yaw 45°） |
| 地面清晰可见 | 通过 |
| 灯光明亮、柔和 | 通过（方向光 + 环境光；实时阴影待验证） |
| 临时角色正常显示 | 通过 |
| 摄像机四项功能 | 通过（含旋转边界） |
| 角色四种状态切换 | 通过 |
| 正式模型接入预留 | 接口与回退路径通过；真实 GLB/FBX 待验证 |
| TypeScript | 类型检查通过 |
| 后续扩展 | 可进入角色原型阶段，但需先确认工具版本与资产管线 |

**总体结论**：Demo A 作为“基础场景与运行环境验证”通过。未覆盖的微信小游戏、真机、真实角色资源和实时阴影事项必须保留为待办，不能随本报告一起视为完成。

## 10. 关联文档

- [DEMO_A_IMPLEMENTATION.md](../../07_Development/architecture/DEMO_A_IMPLEMENTATION.md)
- [TECH_STACK.md](../../07_Development/architecture/TECH_STACK.md)
- [TEST_PLAN.md](../TEST_PLAN.md)
- [BUGS.md](../BUGS.md)
- [TASKS.md](../../00_Project_Management/TASKS.md)
- [CHANGELOG.md](../../00_Project_Management/CHANGELOG.md)

## 11. 文档状态

**DRAFT**：测试已由实际构建和自动化交互产生，但验收结论、实时阴影、微信构建、真机与真实 GLB 接入仍待用户确认和后续验证。
