# DEV SERVER USAGE — Demo A 本地静态服务器

> 文档状态：**DRAFT**
> 最后更新：2026-12-05
> 适用对象：`07_Development/GameClient/build/web-mobile/` 本地技术验证构建
> 脚本位置：[serve_web_mobile.sh](serve_web_mobile.sh)
> 上级说明：[DEMO_A_IMPLEMENTATION.md](../architecture/DEMO_A_IMPLEMENTATION.md) 2.1 节

## 1. 用途

用一条命令启动 Demo A 的本地静态服务器，避免每次都手写 `cd build/web-mobile && python3 -m http.server`。脚本同时打印占位角色和测试人物 GLB 的访问 URL，并在构建缺失时给出构建命令。

该脚本只服务已经构建好的静态文件：

- 不会构建 Cocos 工程。
- 没有热重载。
- 不是微信小游戏或正式发布服务器。
- 不是游戏运行时依赖。

## 2. 前置条件

1. 已用 Cocos Creator 3.8.6 完成 `web-mobile` 构建：

```bash
cd 07_Development/GameClient
node "/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/Resources/app.asar.unpacked/node_modules/typescript/bin/tsc" \
  --noEmit -p tsconfig.json
"/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/MacOS/CocosCreator" \
  --project "$PWD" --build "platform=web-mobile;debug=true"
```

2. 已安装 `python3`。
3. 构建目录存在：`07_Development/GameClient/build/web-mobile/index.html`。

## 3. 快速开始

在项目根目录：

```bash
07_Development/tools/serve_web_mobile.sh
```

脚本会打印类似：

```text
Serving: .../07_Development/GameClient/build/web-mobile
Bind:    127.0.0.1:8123

Placeholder view:
  http://127.0.0.1:8123/
GLB test character view:
  http://127.0.0.1:8123/?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01
```

浏览器打开对应 URL；按 `Ctrl+C` 停止服务器。

脚本会解析自己的位置，因此从其他目录调用也可以：

```bash
/Users/necklace/work/projects/Mini-games/warring-states-game/07_Development/tools/serve_web_mobile.sh
```

## 4. 参数与环境变量

| 参数/变量 | 默认值 | 说明 |
| --- | --- | --- |
| `-p, --port <port>` | `8123` | 监听端口，范围 1–65535 |
| `-H, --host <host>` | `127.0.0.1` | 绑定地址；`0.0.0.0` 可让局域网设备访问 |
| `DEMO_A_PORT` | `8123` | 默认端口（命令行参数优先） |
| `DEMO_A_HOST` | `127.0.0.1` | 默认绑定地址（命令行参数优先） |
| `DEMO_A_WEB_ROOT` | `07_Development/GameClient/build/web-mobile` | 覆盖要服务的构建目录（用于其他构建产物） |
| `-h, --help` | — | 显示用法 |

示例：

```bash
# 换端口
07_Development/tools/serve_web_mobile.sh --port 8124

# 仅让本机访问（默认）
07_Development/tools/serve_web_mobile.sh --host 127.0.0.1

# 让同一局域网内的手机/其他电脑访问（仅在可信网络使用）
07_Development/tools/serve_web_mobile.sh --host 0.0.0.0
```

## 5. 查看测试人物 GLB

默认配置使用程序化占位角色。查看 Blender 测试人物 GLB，必须使用完整查询参数：

```text
http://127.0.0.1:8123/?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01
```

只写 `?demoView=glb` 不会切换 GLB，页面会继续使用占位角色。

HUD 底栏提供 `Idle / Walk / Run / Attack / Hit / Death` 六个默认参数按钮；控制台仍可使用精确时间采样：

```js
__DEMO_A__.pressCharacter('death')
__DEMO_A__.sampleCharacterClip('Death', 0.75)
__DEMO_A__.sampleCharacterClip('Death', 1.5)
__DEMO_A__.resumeCharacter()
__DEMO_A__.snapshot().character.viewDebug.bakedModel
```

调试接口只在 Demo A 中暴露，不是正式游戏 API。

## 6. 常见问题

| 现象 | 处理 |
| --- | --- |
| `web-mobile build not found` | 先执行第 2 节的构建命令，确认 `build/web-mobile/index.html` 存在 |
| `Address already in use` / 端口被占用 | 用 `lsof -nP -iTCP:8123 -sTCP:LISTEN` 查看占用进程；停止旧服务器或改用 `--port 8124` |
| 页面仍然是旧的 HUD / 旧资源 | 浏览器强制刷新（macOS Chrome：`Cmd + Shift + R`）；确认没有打开另一个端口上的旧服务器 |
| 看不到 GLB 角色 | 确认 URL 同时包含 `demoView=glb` 和 `demoGlbPath`；控制台检查 `[DemoA] Using GLB character prefab` 与 `__DEMO_A__.snapshot().character.viewKind === 'glb'` |
| 角色有姿态但动画不动 | 确认 URL 没有 `demoBaked=0`；当前只支持默认 baked 路径 |
| 局域网设备打不开 | 使用 `--host 0.0.0.0`，确认 macOS 防火墙允许该端口，并使用 Mac 的局域网 IP；不要暴露到不可信网络 |
| `python3 not found` | 安装 Python 3，或改用其他静态文件服务器 |

## 7. 关联文档

- [DEMO_A_IMPLEMENTATION.md](../architecture/DEMO_A_IMPLEMENTATION.md)
- [BLENDER_IMPORT_TEST_REPORT.md](../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)
- [BUG002_RETEST_EVIDENCE.md](../../09_Testing/Reports/BlenderBakedDiag/BUG002_RETEST_EVIDENCE.md)
- [DemoASmokeTest.mjs](DemoASmokeTest.mjs)
- [BlenderAnimationDiagnostics.mjs](BlenderAnimationDiagnostics.mjs)
- [BLENDER_TOOLS_USAGE.md](blender/BLENDER_TOOLS_USAGE.md)

## 8. 文档状态

**DRAFT**：脚本与说明已按当前 8123 端口、web-mobile 构建和 Demo A 调试接口编写并实际启动验证；正式发布服务器、微信开发者工具和真机访问流程不在本文范围内。
