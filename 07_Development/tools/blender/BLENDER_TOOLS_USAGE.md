# BLENDER TOOLS USAGE — 3.6.22 自动化工具命令参考

> 文档状态：**DRAFT**
> 最后更新：2026-12-05
> 适用环境：Blender 3.6.22（`/Applications/Blender.app/Contents/MacOS/Blender`）
> 架构说明：[BLENDER_AUTOMATION_WORKFLOW.md](../../architecture/BLENDER_AUTOMATION_WORKFLOW.md)
> 环境报告：[BLENDER_ENV_CHECK_20261205_200349.md](../../../09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md)
> 工具状态：Phase 2–6 已实现；测试人物流程已验证；Cocos web-mobile baked 动画视觉复测通过（BUG-002 FIXED）；编辑器/真机回归待 T-117。

## 1. 通用调用方式

所有命令由 Blender 后台执行；必须使用 `--` 分隔 Blender 参数与工具参数：

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_cli.py -- <command> [options]
```

- 不使用系统 Python 运行这些脚本（系统 Python 没有 bpy）。
- 不使用 Blender 4.x / 5.x；工具只验证 3.6.22 API。
- 不安装第三方 Blender 插件；只用 bpy/bmesh/mathutils 与标准库。
- 命令会写日志到 `07_Development/tools/blender/runs/`，结果 JSON 在输出目录。

## 2. 环境检测

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_env_check.py -- \
  --expected-version 3.6.22
```

输出：`09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_<时间戳>.md/json` 与证据目录。开始任何 3D 工作前先运行；必需检查失败时停止。

## 3. 构建测试人物

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_cli.py -- \
  build-test-character --stage all --force
```

阶段：

| `--stage` | 产物 |
| --- | --- |
| `blockout` | `TestDummy_Blockout_v01.blend`、blockout 多视角预览 |
| `model` | `TestDummy_Model_v01.blend`、材质/细节模型与预览 |
| `rig` | 模型 + 骨架/蒙皮、`TestDummy_Rig_v01.blend` |
| `animations` | 模型 + 骨架 + 六种 Action、`TestDummy_Character_v01.blend`、动画关键帧预览、GLB、manifest |
| `all` | 以上全部（默认） |

常用参数：

| 参数 | 作用 |
| --- | --- |
| `--spec PATH` | 构建规格；默认 `specs/TEST_DUMMY_SPEC.json` |
| `--out-dir PATH` | 输出目录；默认 `tests/output/TestDummy/v01` |
| `--version v01` | 版本号 |
| `--force` | 覆盖已有输出；不使用时遇到已有文件会拒绝 |
| `--result-json PATH` | 指定机器结果 JSON |
| `--log-dir PATH` | 指定日志目录 |

默认输出：

```text
07_Development/tools/blender/tests/output/TestDummy/v01/
├── TestDummy_Blockout_v01.blend
├── TestDummy_Model_v01.blend
├── TestDummy_Rig_v01.blend
├── TestDummy_Character_v01.blend
├── TestDummy_Game_v01.glb
├── TestDummy_Manifest_v01.json
├── TestDummy_BuildResult_v01.json
└── previews/
    ├── TestDummy_Front_v01.png 等四视角与 Iso45
    ├── TestDummy_GameView_v01.png
    ├── TestDummy_Attack_f001/f008/f015/f022_v01.png
    └── TestDummy_Death_f001/f016/f028/f045_v01.png
```

**注意**：`tests/output/` 是工具测试输出（`.gitignore` 忽略），不是正式角色资源；不得直接当作 `export/` 资产。

## 4. 检查 GLB

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_cli.py -- \
  inspect-glb --glb 07_Development/tools/blender/tests/output/TestDummy/v01/TestDummy_Game_v01.glb \
  --result-json /tmp/TestDummy_inspect.json
```

检查 asset 版本、nodes、meshes、materials、skins、skin joints、attributes（POSITION/NORMAL/TEXCOORD/JOINTS/WEIGHTS）、动画名称/通道、bounds 和结构 issue。

## 5. 工具自测

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/tests/run_smoke_tests.py -- \
  /tmp/ws_smoke
```

覆盖：rounded box/sphere/join/UV、材质、自动权重、Action 循环、GLB 导出/检查、EEVEE 四视角。输出 `SMOKE_RESULT.json`。

## 6. Cocos Creator 3.8.6 导入

测试 GLB 复制到 Demo A 测试资源目录（Demo-only）：

```bash
cp 07_Development/tools/blender/tests/output/TestDummy/v01/TestDummy_Game_v01.glb \
  07_Development/GameClient/assets/resources/Characters/TestDummy/

# Cocos 首次导入生成 .meta 后，应用必需设置（可重复运行）
python3 07_Development/tools/blender/apply_cocos_import_settings.py \
  --meta 07_Development/GameClient/assets/resources/Characters/TestDummy/TestDummy_Game_v01.glb.meta
```

**必须的导入设置**：

1. **Promote Single Root Node = 开启**（`userData.promoteSingleRootNode: true`）。
   - Blender 会在模型根与骨骼/网格之间生成 Armature 节点；Cocos 3.8.6 若不提升单根节点，动画时间轴会播放但不驱动蒙皮。
2. **Idle / Walk / Run = Loop；Attack / Hit / Death = Normal**（一次性动作不要循环）。
3. 重新导入后确认预制体根下直接是 `Root` 与各网格节点，没有 `TestDummy_Rig` 包装层；动画路径以 `Root/...` 开始。

构建与测试：

```bash
"/Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/MacOS/CocosCreator" \
  --project "$PWD/07_Development/GameClient" --build "platform=web-mobile;debug=true"

# 本地服务器脚本；会打印占位/GLB 访问 URL
07_Development/tools/serve_web_mobile.sh
# 参数、URL 与故障排查见 DEV_SERVER_USAGE.md

# 另开终端
node 07_Development/tools/BlenderImportSmokeTest.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/BlenderImport
```

测试 URL 参数：

```text
?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01
```

可选 `&demoBaked=0` 关闭 Cocos baked 骨骼动画。**注意**：本 glTF 导入资产在非 baked（实时计算）路径下不驱动蒙皮；该参数只用于对照诊断，不作为生产或验收路径。

### 6.1 动画诊断

精确时间采样（推荐，姿态可复现）：

```bash
DEMO_CLIPS='{"Death":{"duration":1.5,"fractions":[0,0.25,0.5,0.75,1.0]},"Attack":{"duration":1.0,"fractions":[0.5]}}' \
DEMO_A_OUT=09_Testing/Reports/BlenderBakedDiag \
node 07_Development/tools/BlenderAnimationDiagnostics.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/BlenderBakedDiag
```

正常速度播放（辅助验证真实播放路径）：

```bash
DEMO_PLAYBACK=1 DEMO_CLIPS='{"Death":{"duration":1.5,"fractions":[0.2,0.5,0.75,1.0]}}' \
node 07_Development/tools/BlenderAnimationDiagnostics.mjs \
  http://127.0.0.1:8123/ 09_Testing/Reports/BlenderBakedDiag
```

- `diagnostics_*.json` 的 `bakedModel` 字段包含 Cocos 实际使用的逐关节 `curveData`、当前帧号、bounds 帧数；可直接判断是数据、帧号还是渲染问题。
- headless SwiftShader 下截图耗时可能拖慢实际墙钟时间，`DEMO_PLAYBACK` 的时间点只作辅助；精确姿态以时间采样和关节矩阵直读为准。
- 测试脚本的 `DEMO_A_GPU=1`、`DEMO_A_HEADLESS=none`、`DEMO_GLB_PATH` 环境变量可用于硬件/可见浏览器对照。

**已知限制**：非 baked 路径不驱动蒙皮；当前只支持并验收默认 baked 路径。BUG-002 已在 web-mobile baked 构建中标记 FIXED；Cocos 编辑器/真机回归待 T-117。不得以 14/14 结构断言宣称正式动画验收通过。

## 7. 文件与质量约束

- 只写测试输出目录或明确指定的输出路径；不覆盖未知文件；`--force` 是显式覆盖。
- 正式角色目录（`03_Characters/...`）和 `export/` 只接收审核通过资源；工具默认不写这些目录。
- 不修改 `PROJECT_WORLD_AND_ART_BIBLE.md`、设计文档或已确认数值。
- 每次导出保留 manifest、BuildResult、预览；失败保留日志。
- 工具不替代视觉/动画/Cocos 集成审核。

## 8. 关联文档

- [BLENDER_AUTOMATION_WORKFLOW.md](../../architecture/BLENDER_AUTOMATION_WORKFLOW.md)
- [BLENDER_IMPORT_TEST_REPORT.md](../../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)
- [DEV_SERVER_USAGE.md](../DEV_SERVER_USAGE.md)
- [BUGS.md](../../../09_Testing/BUGS.md) BUG-002
- [TECH_STACK.md](../../architecture/TECH_STACK.md)
- [ANIMATION_GUIDELINES.md](../../../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [VISUAL_GUIDELINES.md](../../../02_World_And_Art/VISUAL_GUIDELINES.md)

## 9. 文档状态

**DRAFT**：Phase 2–6 工具与测试人物流程已实现并实际运行；Cocos web-mobile baked 动画视觉复测通过；Cocos 编辑器/真机回归（T-117）和正式角色制作仍未完成。命令与默认值可能随工具迭代调整。
