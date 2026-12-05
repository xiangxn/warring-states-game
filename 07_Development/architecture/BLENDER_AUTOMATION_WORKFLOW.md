# BLENDER AUTOMATION WORKFLOW — Blender 3.6.22 自动化开发工作流

> 文档状态：**DRAFT**（Phase 1–4 已实现并通过测试；Phase 5 结构导入与 web-mobile baked 视觉复测通过，编辑器/真机回归待 T-117；Phase 6 Skill 已建立）
> 最后更新：2026-12-05
> 上位文档：[CLAUDE.md](../../CLAUDE.md)、[PROJECT_WORLD_AND_ART_BIBLE.md](../../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)（V1.0）
> 技术依据：[TECH_STACK.md](TECH_STACK.md)、[DECISIONS.md](../../00_Project_Management/DECISIONS.md) 中的 D-011 与本轮追加的 D-012
> 环境证据：[BLENDER_ENV_CHECK_20261205_200349.md](../../09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md)
> 本文性质：工具层与资产生产流程设计。不是正式角色设计、不是正式美术规范、不授权跳过审核直接进入 `export/`。

## 1. 文档用途与效力

### 1.1 文档用途

定义在 **Blender 3.6.22** 上通过 **bpy Python API** 建立角色、场景、材质、骨骼、动画、预览渲染与 GLB 导出的自动化工作流，包括：

- 工具层目录、模块职责、命令接口与数据契约。
- 从角色规格到 `.blend` 源文件、预览图、GLB 和 Cocos Creator 验证的分阶段流程。
- 幂等性、文件安全、日志、质量门禁与 MCP 预留方式。
- 各阶段的验收条件与已知风险。

### 1.2 效力边界

- 本文描述的是**工具与制作流程**，不构成任何角色、场景、数值或美术设计的正式确认。
- 工具可以生成测试用占位角色；正式角色资产（如 CHAR-001 中山国长矛兵）仍必须满足 `CHARACTER_SPEC.md`、角色验收清单和项目美术审核流程。
- 工具输出默认是 **DRAFT / 未审核资产**。只有完成对应评审并获用户批准后，才允许进入 `export/`。
- 本文中的比例、面数、骨骼数量、动画帧数、导出参数等数值，除明确标注“已验证”的环境事实外，均为**工具默认值或待验证提案**，不是正式设计数值。
- 本文不改变 `TECH_STACK.md` 的技术栈效力，不授权创建新的引擎工程或引入第三方 SDK。

## 2. 已确认前提与环境事实

### 2.1 用户本轮明确指令

1. 项目 3D 制作使用 **Blender 3.6.22**，不得依赖 Blender 4.x / 5.x API。
2. 通过命令行调用 Blender 的 Python API，在后台模式执行建模、材质、骨骼、动画、渲染和导出。
3. 不一次性生成完整角色；必须分阶段开发、检查、预览、修正。
4. 第一阶段只完成环境检测与自动化工具架构设计；后续阶段逐项验证。
5. 优先使用 Blender 原生 Python API，不依赖未经验证的第三方插件。

### 2.2 环境检测结果（2026-12-05 实测）

| 项目 | 实测结果 | 状态 |
| --- | --- | --- |
| Blender 可执行文件 | `/Applications/Blender.app/Contents/MacOS/Blender` | 可用 |
| Blender 版本 | 3.6.22（build 2025-04-15，hash `30b431ea75f7`） | 精确匹配 |
| Python | 3.10.13 | 可用 |
| bpy / bmesh / mathutils / bpy_extras | 可用 | 可用 |
| numpy | 1.23.5 | 可用 |
| glTF 插件 | `io_scene_gltf2` 3.6.28，导入/导出 operator 存在 | 可用 |
| GLB 导出/回导 | 材质、UV、JOINTS/WEIGHTS、skin、Action 动画均通过 | 可用 |
| 自动权重 | `ARMATURE_AUTO` 后台可用，0 个未加权顶点（测试体） | 可用 |
| Eevee 后台渲染 | 128×128 RGBA 通过，首帧约 3.5–4 s（着色器编译），后续约 0.1 s/帧 | 可用 |
| Workbench / Cycles CPU | 备选渲染通过 | 可用 |
| `.blend` 存取 | 保存与重新打开通过 | 可用 |
| GPU 后端 | OpenGL，Intel Iris Pro；Metal 能力有限并输出兼容性警告 | 可用但受限 |
| 骨骼集合（Bone Collections） | **3.6.22 不存在**；使用 3.6 的 Bone Layers API | 版本差异 |
| Draco 压缩 | 库存在且可导出，但**未决定采用** | 仅验证可用性 |

完整证据与逐项日志见环境检测报告及 `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/`。

### 2.3 现有角色与 3D 资源状态（2026-12-05 核对）

- `03_Characters/Infantry/Spearman/` 已有 `CHARACTER_SPEC.md`（DESIGN DRAFT）、`ACCEPTANCE.md`（PENDING）、`design/DESIGN_NOTES.md` 和 `concept/spearman_concept_reference.png`（视觉参考，不是正交生产图）。
- `model/`、`animations/idle|run|attack|hit|death/`、`effects/`、`export/` 均为空；项目中未发现 `.blend`、`.glb` 或 `.gltf` 正式资产。
- Demo A 的角色是 Cocos 运行时程序化占位角色，不是 Blender 资产，也不能作为正式角色基础。
- Blender 自动化工具层已在 `07_Development/tools/blender/` 建立；正式角色目录仍为空。
- 测试人物已用于 Phase 2–5 的工具链验证；CHAR-001 正式制作仍需设计批准和用户启动。

### 2.4 当前实施状态（2026-12-05）

- **Phase 2 已完成**：`blender_cli.py`、`core/`、`commands/`、`specs/`、`tests/` 已建立；smoke test 通过。
- **Phase 3 已完成**：`TOOL_TEST_DUMMY` blockout 与精修模型生成；四视角/45° 预览生成。
- **Phase 4 已完成**：8 材质、23 骨骼、自动/刚性蒙皮、6 个 Action（Idle/Walk/Run/Attack/Hit/Death）；Blender 结构检查 20 项全部通过。
- **Phase 5 已验证（web-mobile baked）**：GLB 602,712 字节，10,898 三角面，7 网格，8 材质，23 关节，6 动画；Cocos 3.8.6 导入与 14/14 结构断言通过。必须先启用 **`promoteSingleRootNode`** 才能让骨骼动画驱动蒙皮；2026-12-05 直读烘焙关节矩阵并对照截图，确认 Attack/Death 与 Blender 数据一致（BUG-002 FIXED）。Cocos 编辑器预览、桌面 GPU 与微信真机回归待 T-117。
- **Phase 6 已完成**：项目级 Skill [blender-automation](../../.claude/skills/blender-automation/SKILL.md) 已建立，调用现有工具，不重复实现。
- 测试报告：[BLENDER_IMPORT_TEST_REPORT.md](../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)；使用说明：[BLENDER_TOOLS_USAGE.md](../tools/blender/BLENDER_TOOLS_USAGE.md)。

### 2.5 因版本差异必须遵守的限制

- 不复制面向 Blender 4.x / 5.x 的示例、技能或 API 说明。
- 不使用 `bone.collections`、4.x 新增的操作符参数、几何节点新接口或 5.x 专属 Python API。
- 每个新增 API 用法必须先在 3.6.22 后台模式中通过 smoke test，才能进入工具层。
- 不依据 Blender 4.x 的 glTF 导出参数名称或默认值推测 3.6.22 行为。
- 不因为某个功能“新版本有”就假设 3.6.22 支持；以 `blender_env_check.py` 的实际测试为准。

## 3. 目标与非目标

### 3.1 目标

1. 用一条可重复的命令完成环境检查，输出机器可读与人工可读报告。
2. 提供程序化的网格、材质、骨骼、蒙皮、Action、灯光、相机、预览渲染与 GLB 导出能力。
3. 以数据驱动方式描述角色构建参数，避免把比例、颜色、动作时长散落在代码里。
4. 分阶段产出可检查的 `.blend`、预览图、GLB 和校验报告。
5. 为 Cocos Creator 3.8 LTS 的导入验证提供稳定、可追溯的输入。
6. 为未来 Blender MCP 接口预留无状态、JSON 化的命令边界。
7. 所有工具在 Blender 3.6.22 上可运行，不依赖第三方 Blender 插件。

### 3.2 非目标（本工作流不负责）

- 不替代角色设计、原画、历史考据或美术总监审核。
- 不自动判定“造型是否可爱”“动作是否有表演性”等主观质量；这些必须人工评审。
- 不实现游戏战斗、关卡、经济、AI 或 UI 逻辑。
- 不创建新的 Cocos Creator 工程，不改变 Demo A 的正式边界。
- 不引入纹理绘制、雕刻、布料模拟、第三方渲染器或商业插件。
- 不在第一阶段开发 MCP 服务器；只保证接口可被 MCP 包装。

## 4. 架构原则

1. **3.6.22 原生优先**：只用 bpy、bmesh、mathutils、bpy_extras 和 Python 标准库；numpy 作为 Blender 自带依赖使用。
2. **后台 CLI 优先**：所有正式操作通过 `blender -b --factory-startup --disable-autoexec --python ... -- <args>` 执行；不依赖 GUI 手工点击。
3. **确定性重建**：相同输入与版本应产生相同结构；重复运行不得累积重复对象。
4. **数据与代码分离**：角色比例、部件、颜色、骨骼、动作时序与导出选项放入 JSON 规格；代码只负责解释与构建。
5. **分阶段门禁**：Blockout → 模型 → 材质 → 骨骼/蒙皮 → 动画 → 预览 → GLB → Cocos 验证，每阶段独立产物与检查。
6. **文件可追溯**：每次运行记录输入、参数、输出、版本、哈希与检查结果；不静默覆盖。
7. **未审核不导出**：`export/` 只接收通过视觉与动画审核、且完成技术检查的资源。
8. **无交互依赖**：命令不弹窗、不等待用户输入；适合自动化和未来 MCP 包装。
9. **失败可诊断**：异常必须包含阶段、对象/骨骼/Action、参数和 traceback 摘要；以非零退出码结束。
10. **不越过项目规则**：目录、命名、文档状态、资产状态与审核流程继续遵守 `CLAUDE.md` 和 `VISUAL_GUIDELINES.md`。

## 5. 工具层目录结构

```text
07_Development/tools/blender/              # 开发工具区，不存放游戏运行时资产
├── blender_env_check.py                   # 已实现：环境检测与报告
├── blender_cli.py                         # 第二阶段：统一入口、子命令调度、JSON 结果
├── BLENDER_TOOLS_USAGE.md                 # 第二阶段：命令速查与示例
├── core/                                  # 纯工具能力，不含具体角色业务
│   ├── __init__.py
│   ├── paths.py                           # 项目根、版本化文件名、目录校验
│   ├── log.py                             # 控制台/文件日志与运行 ID
│   ├── result.py                          # 统一 JSON 结果结构、退出码
│   ├── scene.py                           # 清场、集合、幂等对象注册、选择辅助
│   ├── mesh_builder.py                    # 圆角盒、圆柱、球、车削、倒角、镜面对称、合并
│   ├── materials.py                       # 材质库、色板读取、节点参数校验
│   ├── rigging.py                         # 骨骼规格解析、创建、刚性/自动权重、权重检查
│   ├── animation.py                       # Action/关键帧/插值/循环闭合/时长检查
│   ├── preview.py                         # 正交/45° 相机、灯光、多视角渲染
│   ├── gltf_export.py                     # 3.6.22 验证过的 GLB 导出封装与 manifest
│   ├── gltf_inspect.py                    # 解析 GLB JSON chunk、结构统计
│   └── validate.py                        # 结构、蒙皮、动画、命名、尺寸门禁
├── commands/                              # 面向资产阶段的命令
│   ├── __init__.py
│   ├── build_blockout.py                  # 灰模/体块
│   ├── build_model.py                     # 精修模型与部件
│   ├── build_materials.py                 # 材质与颜色
│   ├── build_rig.py                       # 骨骼与蒙皮
│   ├── build_animations.py                # Idle/Run/Attack/Hit/Death
│   ├── render_previews.py                 # 多视角与 45° 预览
│   ├── export_glb.py                      # 正式导出封装（仍需审核门禁）
│   ├── inspect_glb.py                     # GLB 结构检查
│   └── validate_asset.py                  # 综合质量门禁
├── specs/                                 # 数据驱动规格
│   ├── SPEARMAN_BUILD_SPEC.json           # 长矛兵构建规格（DRAFT，非正式设计）
│   └── SCHEMA_NOTES.md                    # 规格字段说明与状态标记
├── tests/                                 # 工具自测与测试用占位资产
│   ├── run_smoke_tests.py
│   ├── fixtures/                          # 测试 dummy 的规格与脚本
│   └── output/                            # 生成物；不纳入版本管理
└── runs/                                  # 运行日志；不纳入版本管理
```

说明：

- 当前实际存在：`blender_env_check.py`、`blender_cli.py`、`BLENDER_TOOLS_USAGE.md`、`core/`、`commands/`、`specs/TEST_DUMMY_SPEC.json`、`tests/run_smoke_tests.py`、`tests/output/`、`runs/`。本架构文档中的其他文件名是设计示例，若未在磁盘上出现即为未实现。
- `blender/`、`core/`、`commands/`、`specs/` 等使用小写 snake_case，是**开发工具区的 Python 包命名例外**；游戏资源目录仍遵守既有命名规则。
- `tests/output/` 与 `runs/` 只保存可再生输出，加入 `.gitignore`；需要作为证据的内容复制到 `09_Testing/Reports/`。
- 工具层不把任何 GLB 直接写入角色 `export/`；`export_glb.py` 只负责技术导出，是否移动到 `export/` 由审核流程决定。

### 5.1 模块依赖方向

```text
commands/*  ──►  core/*  ──►  bpy / bmesh / mathutils
     │              │
     └──► specs/*   └──► 项目路径与日志（只读设计文档，不回写）
```

- `core/` 不依赖 `commands/`，不包含具体角色名称分支。
- `commands/` 只组合 `core/` 能力，不重复实现底层函数。
- `specs/` 是数据，不是可执行代码；工具必须校验字段与状态。
- 任何模块不得直接修改设计文档或正式资源目录。

## 6. 命令接口契约

### 6.1 调用方式

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_cli.py -- \
  <command> [options] --result-json <path>
```

第一阶段实际可用：

```bash
/Applications/Blender.app/Contents/MacOS/Blender \
  -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python 07_Development/tools/blender/blender_env_check.py -- \
  --expected-version 3.6.22
```

### 6.2 命令清单（当前实现）

实际实现：

- `build-test-character --stage blockout|model|rig|animations|all`：生成测试人物快照、预览、GLB、manifest 与结构检查。
- `inspect-glb --glb PATH`：独立解析 GLB 结构。
- `tests/run_smoke_tests.py`：核心工具自测。

下表保留为完整资产管线的目标命令设计；未实现的命令不能作为“已完成能力”引用。

### 6.3 目标命令清单（规划）

| 命令 | 作用 | 主要输入 | 主要输出 |
| --- | --- | --- | --- |
| `env-check` | 环境与 API 检测 | `--expected-version` | JSON/Markdown 报告、证据 |
| `build-blockout` | 生成体块/灰模 | spec、版本、输出目录 | `.blend`、四视角预览 |
| `build-model` | 精修模型与装配部件 | spec、上游 `.blend` | `.blend`、预览 |
| `build-materials` | 创建与分配材质 | spec、上游 `.blend` | `.blend`、材质清单 |
| `build-rig` | 骨骼、蒙皮、权重检查 | spec、上游 `.blend` | `.blend`、骨骼/权重报告 |
| `build-animations` | 生成五种 Action | spec、上游 `.blend` | 含 Action 的 `.blend`、时长/循环报告 |
| `render-previews` | 多视角与 45° 预览 | `.blend`、角度/分辨率 | PNG、渲染报告 |
| `export-glb` | 导出 GLB + manifest | `.blend`、导出配置 | `.glb`、manifest、GLB 检查 |
| `inspect-glb` | 独立解析 GLB | `.glb` | 结构报告 |
| `validate-asset` | 综合门禁 | `.blend`、`.glb`、spec | PASS/FAIL 报告 |

### 6.3 参数与结果约定

- 所有命令必须支持 `--result-json <path>`；命令结束前写出统一 JSON。
- 所有命令支持 `--force` 覆盖策略；默认拒绝覆盖已有交付文件。
- 所有命令支持 `--log-dir`（默认 `tools/blender/runs/`）。
- 所有路径参数使用绝对路径或相对项目根目录的路径；工具内部统一解析为绝对路径。
- 退出码：`0` 成功；`1` 必需检查失败或执行异常；`2` 仅警告且 `--strict`。
- 人读日志输出到控制台与日志文件；机器结果只写入 JSON 文件，避免与 Blender 自身 stdout 混杂。

统一 JSON 结果结构（草案）：

```json
{
  "schema_version": 1,
  "command": "build-rig",
  "status": "PASS",
  "started_at": "2026-12-05T20:00:00+08:00",
  "duration_seconds": 12.4,
  "blender_version": "3.6.22",
  "inputs": {"spec": "...", "source_blend": "..."},
  "outputs": [{"path": "...", "bytes": 123, "sha256": "..."}],
  "metrics": {"objects": 12, "triangles": 4210, "bones": 24, "actions": 5},
  "checks": [{"id": "rig.weights", "status": "PASS", "detail": "..."}],
  "warnings": [],
  "errors": []
}
```

## 7. 资产数据流

```text
设计文档 / CHARACTER_SPEC（人读）
        │ 人工整理，保留来源与状态
        ▼
specs/*.json（机器可读，标记 DRAFT / PROVISIONAL / PENDING）
        │ build-blockout → build-model → build-materials → build-rig → build-animations
        ▼
03_Characters/<Role>/model/*.blend（可编辑源文件，阶段版本）
        │ render-previews
        ▼
预览 PNG（四视角 / 45°）→ 人工视觉审查（不是自动通过）
        │ validate-asset + export-glb
        ▼
测试 GLB + manifest（未审核，不得进入 export/）
        │ Cocos Creator 3.8 导入验证
        ▼
集成测试报告 → 用户/设计负责人审核 → 批准后复制到 export/
```

关键规则：

- 每一步保留上游文件与版本，不把上一步覆盖成“最终版”。
- GLB 与 `.blend` 的对应关系写入 manifest（源文件哈希、导出参数、Blender 版本、检查结果）。
- 自动检查只能证明“结构存在”，不能证明“美术合格”；视觉与动画评审仍是必需门禁。
- 测试 GLB 存放在阶段性目录或测试输出目录，不直接放入 `export/`。

## 8. 角色制作分阶段流程

以下流程先用于**测试用卡通人物**（Phase 3–5），验证工具链后再用于 CHAR-001 中山国长矛兵。测试人物明确标记为 `TOOL_TEST_DUMMY`，不得冒充正式角色。

### 8.1 Stage 0：规格准备

- 输入：`CHARACTER_SPEC.md`、`DESIGN_NOTES.md`、`COLOR_PALETTE.md`、`ANIMATION_GUIDELINES.md`。
- 动作：把可执行参数整理为 JSON；每个字段记录来源章节与状态（`CONFIRMED` / `PROVISIONAL` / `PENDING`）。
- 禁止：把未确认的比例、颜色、骨骼或时长写成正式设计。
- 输出：`specs/SPEARMAN_BUILD_SPEC.json`（仅在设计准备阶段创建，DRAFT）。
- 检查：字段完整性、单位、坐标系、命名、来源可追溯。

### 8.2 Stage 1：Blockout（体块）

- 构建：头、躯干、髋部、上下臂、手、腿、脚、长矛的简化体块。
- 目的：先验证比例、轮廓、45° 可读性和武器长度，不追求细节。
- 输出：`Spearman_Blockout_v01.blend`、四视角预览、比例报告。
- 检查：总高、头身比、脚底接地、原点、朝向、部件是否缺失。
- 门禁：比例与轮廓经人工确认后进入精修。

### 8.3 Stage 2：模型精修

- 构建：头盔、护甲片、内层衣物、腰带/护裙、护臂、护胫、靴子、面部、手部、长矛头。
- 方法：以倒角/圆角、镜面对称、分区合并为主；避免明显穿插和细碎零件。
- 输出：`Spearman_Model_v01.blend`、正/侧/背/45° 预览。
- 检查：部件命名、面数、法线、重叠面、包围盒、武器可独立绑定。
- 门禁：造型、轮廓、历史元素与原创性经人工审核。

### 8.4 Stage 3：材质

- 构建：金属（头盔/矛头）、皮革/漆甲、布料、木材、面部；使用 Principled BSDF 的 Base Color / Roughness / Metallic。
- 初期不使用贴图；若后续需要纹理，先验证 UV、Cocos 导入与包体。
- 输出：材质清单、带材质的 `.blend`、材质预览。
- 检查：材质数量、命名、颜色来源、无丢失节点、无第三方纹理。
- 门禁：材质差异与卡通干净度经人工审核。

### 8.5 Stage 4：骨骼与蒙皮

- 构建：基础人形骨骼 + 武器挂点；硬表面部件采用刚性绑定，软体/布料采用自动权重后清理。
- 输出：`Spearman_Rig_v01.blend`、骨骼层级报告、权重统计。
- 检查：骨骼命名/层级、武器挂点、每个顶点最多 4 个影响、0 个未加权顶点、无异常缩放。
- 门禁：绑定姿态、关节弯曲与武器握持经人工检查。

### 8.6 Stage 5：动画

- 构建：Idle、Run、Attack、Hit、Death 五个 Action。
- 要求：预备、发力、命中、收势；重心变化；循环首尾闭合；原地动画；脚底不漂浮。
- 输出：含 Action 的 `.blend`、每动作预览图/序列、时长与循环报告。
- 检查：Action 名称、帧范围、循环闭合、根骨骼位移、骨骼缩放、关键帧数量、NaN。
- 门禁：动作可读性、重量感、45° 可读性与穿插检查经人工评审。

### 8.7 Stage 6：预览渲染

- Eevee，正交相机，45° 方位与俯角；正面、左侧、背面、右侧、45°；透明或中性背景。
- 每个视角输出 PNG；文件名遵循 `角色名_视角_版本号`。
- 预览是审查辅助，不是正式游戏镜头；实际 Cocos 镜头验证在 Stage 7 之后。

### 8.8 Stage 7：GLB 导出与结构检查

- 使用已验证的导出基线；输出 GLB + manifest + GLB 结构报告。
- 检查：asset 版本、节点、mesh、材质、UV、JOINTS/WEIGHTS、skin、动画名称与通道、文件大小、包围盒。
- 输出先进入阶段性目录，不进入 `export/`。

### 8.9 Stage 8：Cocos Creator 3.8 验证

- 将测试 GLB 复制到 Demo A 工程的测试目录（Demo-only，不占用正式资源目录）。
- 在 Cocos Creator 3.8.6 中导入，检查比例、朝向、材质、骨骼、动画片段、45° 可读性。
- 记录实际结果与截图；失败时回到对应阶段修正。
- 通过后由用户/设计负责人决定是否批准资产；批准后才允许进入 `export/`。

## 9. 技术规范提案

以下数值均为**工具默认值或待验证提案**，不是已确认设计。正式数值必须经角色原型与游戏镜头验证后记录。

### 9.1 单位、坐标与朝向

| 项目 | 提案 | 状态 |
| --- | --- | --- |
| 场景单位 | 1 Blender Unit = 1 米（工具约定） | 待验证 |
| 向上轴 | Blender +Z | 环境事实 |
| 角色朝向 | 建模时面向 Blender -Y | 待 Cocos 验证 |
| 脚底原点 | 角色根/脚底位于 (0,0,0) | 待验证 |
| 导出坐标 | glTF +Y up（`export_yup=True`） | 已验证参数存在 |
| 角色高度 | 测试人物约 1.6 m；正式值待定 | 待验证 |

### 9.2 对象与命名

- 网格对象使用 `CHR_<Role>_<Part>`，武器使用 `WPN_<Role>_<Part>`，骨骼使用语义名称。
- 每个逻辑部件可独立编辑；导出前按材质/绑定需要合并，但保留源文件分件。
- 不在对象名中使用“最终版”“改好的”等描述。
- 源文件、预览、GLB、manifest 各自带版本号；版本号递增，不覆盖历史。

### 9.3 骨骼命名提案

| 骨骼 | 说明 |
| --- | --- |
| `Root` | 根骨骼，位于脚底，原点 (0,0,0) |
| `Hips` | 髋部 |
| `Spine` / `Chest` | 脊柱/胸腔 |
| `Neck` / `Head` | 颈/头 |
| `Shoulder.L/R` | 肩 |
| `UpperArm.L/R` / `LowerArm.L/R` / `Hand.L/R` | 手臂链 |
| `UpperLeg.L/R` / `LowerLeg.L/R` / `Foot.L/R` / `Toe.L/R` | 腿部链 |
| `WeaponSocket` | 长矛挂点，父级为 `Hand.R` 或双手父级，待验证 |
| `Tassel.01/02` | 头缨次级骨骼，可选 |

说明：

- 3.6.22 使用 **Bone Layers** 组织骨骼，不使用 4.x 的 Bone Collections。
- 骨骼名称是导出契约；改名必须同步更新 spec、动画和 Cocos 验证记录。
- 骨架结构先以测试人物验证，再复用到 Spearman；不得在未验证前固化为全项目标准。

### 9.4 蒙皮提案

- 硬表面（头盔、护甲片、靴子、武器）优先刚性绑定到单一骨骼，避免卡通模型被软权重拉扯变形。
- 软体（躯干布料、四肢）使用自动权重后清理：限制 4 影响、归一化、消除未加权顶点。
- 每个顶点影响骨骼数 ≤ 4（glTF 通用移动端约束，待 Cocos 验证）。
- 权重检查必须输出统计，不只输出 PASS。

### 9.5 动画提案

| 动作 | 循环 | 工具默认帧范围（30 fps） | 状态 |
| --- | --- | --- | --- |
| `Idle` | 是 | 1–60 | 待验证 |
| `Run` | 是 | 1–24 | 待验证 |
| `Attack` | 否 | 1–30 | 待验证 |
| `Hit` | 否 | 1–15 | 待验证 |
| `Death` | 否 | 1–45 | 待验证 |

- Action 名称使用 `Idle`、`Run`、`Attack`、`Hit`、`Death`，与 Cocos 动画片段命名对应。
- 循环动作首尾姿势一致；工具应计算骨骼矩阵差异并报告。
- 默认原地动画，根骨骼无水平位移；若未来引入根运动，必须单独决策。
- 不在模型资产中写伤害判定、状态切换或死亡回收逻辑。

### 9.6 预览渲染提案

- 引擎：Eevee（已验证后台可用）。
- 相机：正交；45° 方位与俯角作为审查视角；实际游戏镜头参数仍以 `CAMERA_AND_VIEW.md` 的待验证项为准。
- 分辨率：512×512/视角（迭代可降至 256）；最终审查可提高。
- 灯光：固定方向主光 + 环境光；与后续场景光照方向统一前，预览灯光仅用于审查。
- 背景：透明 PNG 或中性灰；不使用复杂地面遮挡轮廓。
- 输出：正面、左侧、背面、右侧、45°；命名 `Spearman_Front_v01.png` 等。

### 9.7 GLB 导出基线（已在 3.6.22 验证参数存在并完成往返）

| 参数 | 基线值 | 说明 |
| --- | --- | --- |
| `export_format` | `GLB` | 单一二进制，便于 Cocos 导入 |
| `export_yup` | `True` | glTF 标准 +Y up |
| `export_apply` | `False` | 保留蒙皮；静态道具可另设 True |
| `export_animations` | `True` | 导出 Action |
| `export_animation_mode` | `ACTIONS` | 每个 Action 一个片段 |
| `export_nla_strips` | `False` | 不依赖 NLA 合并 |
| `export_anim_single_armature` | `True` | 单骨架 |
| `export_force_sampling` | `True` | 稳定采样，便于引擎播放 |
| `export_optimize_animation_size` | `True` | 初步精简；效果需验证 |
| `export_rest_position_armature` | `True` | 以 rest pose 导出 |
| `export_skins` | `True` | 蒙皮 |
| `export_all_influences` | `False` | 限制影响骨骼数 |
| `export_def_bones` | `False` | 导出全部骨骼（含挂点） |
| `export_texcoords` / `export_normals` | `True` | 保留 UV/法线 |
| `export_materials` | `EXPORT` | 导出材质 |
| `export_draco_mesh_compression_enable` | `False` | 初期不启用；Cocos 兼容性未验证 |

注意：

- 以上是 3.6.22 的导出封装基线，不代表 Cocos 3.8 已全部验证；Phase 5 必须逐项确认。
- 动画命名、材质颜色、比例、朝向、包围盒和坐标轴转换都必须在 Cocos 中复测。
- 每次导出生成 manifest：源 `.blend` 哈希、导出参数、GLB 哈希、Blender 版本、检查结果、Cocos 导入状态。

## 10. 质量门禁

### 10.1 结构检查（自动）

- 对象命名、集合归属、原点、朝向、包围盒、脚底接地。
- 三角面数、材质数量、UV 层、法线、非流形/重叠面（能自动检测的部分）。
- 骨骼命名/层级、武器挂点、未加权顶点、每顶点影响数、骨骼缩放。
- Action 名称、帧范围、循环闭合、根位移、NaN、关键帧数量。
- GLB JSON：asset 版本、mesh/skin/material/animation 是否存在，JOINTS/WEIGHTS/TEXCOORD 属性，动画通道，文件大小。

### 10.2 视觉检查（人工）

- Q 版比例、轮廓、面部辨识度、装备结构、战国元素与原创性。
- 正/侧/背/45° 结构完整，不是只做正面。
- 武器有体积、握持可信、不长期遮挡头部。
- 材质干净、色块明确、无过度细节。
- 45° 与小屏尺寸下的可读性。

### 10.3 动画检查（人工 + 自动）

- 预备、发力、命中、收势节奏；重心与全身协同。
- 循环动作首尾闭合；无脚滑、漂浮、明显穿插、骨骼跳变。
- 武器与手、身体、地面、镜头的关系。
- 受击方向明确但不血腥；死亡动作清楚且无穿插。
- 头缨/布料等次级运动自然。

### 10.4 集成检查（自动 + 人工）

- Cocos Creator 3.8 导入无报错；模型、材质、骨骼、动画片段齐全。
- 比例、朝向、原点、动画速度与游戏镜头匹配。
- 多单位同屏、包体、绘制调用与运行性能（后续性能测试）。
- 记录未验证项与已知问题，不以“能导入”代替“已验收”。

### 10.5 门禁与资产状态

| 阶段 | 产物状态 | 是否可进入 `export/` |
| --- | --- | --- |
| Blockout | `CONCEPT` / 内部评审 | 否 |
| 精修模型 | `REVIEW` | 否 |
| 绑定/动画 | `REVIEW` | 否 |
| GLB 技术测试 | `TEST`（非正式） | 否 |
| 视觉/动画/集成审核通过 | `APPROVED` | 是，按版本命名 |

## 11. 幂等性与文件安全

1. **集合隔离**：每个角色/测试对象使用独立集合（如 `CHAR_Spearman`）；重建时只清理该集合内由工具创建的对象。
2. **确定性构建**：命令从空场景或指定上游 `.blend` 开始，按 spec 重建；同一版本重复运行不累积对象。
3. **覆盖保护**：默认拒绝覆盖已有交付文件；`--force` 时必须先写备份（时间戳或 Blender `.blend1`），并在日志中记录。
4. **版本化输出**：正式交付使用递增版本号；不覆盖历史版本，不出现“最终版”命名。
5. **未知内容保护**：打开非工具生成的 `.blend` 时，若发现未知对象/集合，默认中止并要求明确参数，不擅自删除。
6. **只读设计文档**：工具读取角色规格与色板，不修改 Markdown 设计文档。
7. **证据留存**：每次导出保留 manifest、检查 JSON 和预览图；失败运行保留错误日志与（可选）临时场景。

## 12. 日志、错误与可诊断性

- 每次运行生成 `run_id`（时间戳 + 命令名），写入日志与 JSON。
- 日志包含：Blender 版本、命令行、输入路径与哈希、阶段、对象/骨骼/Action 名称、耗时、结果。
- 异常信息包含：阶段、操作、参数、异常类型、traceback（截断但足够定位）。
- 不捕获后静默忽略异常；不把失败包装成 PASS。
- 自动检查项区分 `PASS` / `FAIL` / `WARN` / `SKIP` / `INFO`；必需项失败即退出码 1。
- 渲染/导出等耗时操作记录耗时，便于在 Intel Mac 上评估迭代成本。

## 13. Cocos Creator 3.8 集成验证计划

第一阶段不修改 Demo A 的正式边界；Phase 5 已按以下流程执行（2026-12-05）：

1. 使用测试人物 GLB（非正式角色），复制到 `07_Development/GameClient/assets/` 下的明确测试目录。
2. 用 Cocos Creator 3.8.6 导入，检查：
   - 模型比例、原点、朝向与场景单位。
   - 材质 Base Color / Roughness / Metallic 是否符合预期，是否出现高光异常。
   - 骨骼层级、蒙皮变形、武器挂点。
   - 动画片段名称（Idle/Run/Attack/Hit/Death）、时长、循环与播放。
3. 在 Demo A 的 45° 正交相机下检查可读性与遮挡。
4. 记录截图、导入日志、动画片段列表和问题清单。
5. 如果 Cocos 读取异常，回到 Blender 导出参数或模型阶段修正；不得在 Cocos 中手工“修补”而不记录。
6. 只有全部通过并获批准，才讨论把正式 GLB 放入 `03_Characters/.../export/`。

已知待验证点：

- glTF 动画片段命名在 Cocos 中的实际显示方式。
- 材质在 Cocos 内置标准材质下的颜色/金属度表现。
- 坐标轴转换后的朝向与缩放。
- 蒙皮权重上限、骨骼数量对性能的影响。
- Demo A 实时阴影问题与 Blender 导出无关，但会影响最终视觉验收。

### 13.1 Phase 5 实测结果（2026-12-05）

已确认：

- 测试 GLB 可被 Cocos 3.8.6 导入；7 网格、8 材质、23 骨骼、6 动画片段齐全。
- Demo A 通过 URL 覆盖 `?demoView=glb&demoGlbPath=...` 加载 GLB 预制体；14/14 结构断言通过，无缺失片段/运行时错误。
- **`promoteSingleRootNode` 是必需导入设置**：Blender 的 Armature 包装节点会导致“动画时间轴推进但蒙皮不动”；启用后骨骼动画开始驱动蒙皮。
- 一次性动作应在 Cocos 导入设置中设为 Normal，循环动作设为 Loop。
- 测试脚本：[BlenderImportSmokeTest.mjs](../tools/BlenderImportSmokeTest.mjs)；报告：[BLENDER_IMPORT_TEST_REPORT.md](../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)。

2026-12-05 视觉复测（baked 路径）：

- 通过 `BlenderAnimationDiagnostics.mjs` 直读 `BakedSkinningModel._jointsMedium.animInfos[...].curveData`：Death 的 Spine 曲线 46 帧（frame 0 单位矩阵、frame 23 约 -70.4°、frame 45 约 -105°），Chest 曲线包含 Spine 传递的父级旋转；采样帧号与 `state.time` 一致。
- 精确时间截图：Death 0–50% 朝向镜头前倾、75–100% 折叠倒地；Attack 50% 弓步刺击，与 Blender 预览语义一致。此前“Death 全程直立”是只看前半段造成的误判。
- [BUG-002](../../09_Testing/BUGS.md) 已标记 FIXED（web-mobile debug）；证据见 `09_Testing/Reports/BlenderBakedDiag/`。
- 已知限制：运行时切换 `useBakedAnimation=false` 的实时计算路径在本 glTF 导入资产上不驱动蒙皮；当前只支持并验收默认 baked 路径。

未完成：

- 未在 Cocos Creator 编辑器预览、桌面 GPU 或微信真机人工回归（T-117）。
- Death 在 45° 镜头下的轮廓可读性仍属正式动画设计待改进项。
- 正式角色、动画质量和性能均未验证。

结论：GLB 结构导入、动画播放与 web-mobile baked 视觉复测均已通过；**正式动画验收仍未完成**，不得据此把任何资产放入 `export/`。

## 14. MCP 预留

第一阶段不实现 MCP，但工具层满足以下条件，便于未来增加 Blender MCP 接口：

- 命令注册表：命令名、参数 schema、说明集中定义。
- 所有命令无 GUI、无交互、无隐藏全局状态。
- 输入/输出均为文件或 JSON；结果包含状态、指标、检查与错误。
- 命令可重复执行；覆盖行为显式声明。
- 日志可定位到 run_id；失败返回非零退出码。
- MCP 包装层只负责传输与权限，不重复实现建模逻辑。

未来若建立 MCP，必须单独评估依赖、安全边界与用户授权，不因“预留”而提前引入服务器或第三方包。

## 15. 项目 Skill 建设（Phase 6）

在工具层通过 Phase 3–5 验证后，评估建立项目级 Skill：

- 位置：`.claude/skills/blender-automation/`（名称待定，安装前记录来源/许可证；本项目自建）。
- 内容：Blender 3.6.22 工作规范、命令速查、阶段流程、骨骼/动画规范、导出与 QA 清单、禁止事项。
- 原则：Skill 调用已建立的 Python 工具，不复制底层实现；不包含 4.x/5.x API 说明；不把未验证参数写成正式规范。
- 安装/卸载记录写入 `.claude/skills/SKILL_SOURCES.md`（如适用）。
- Skill 不能替代用户审批、视觉评审和 Cocos 集成验证。

## 16. 分阶段实施计划与验收

| 阶段 | 内容 | 当前状态 | 验收条件 |
| --- | --- | --- | --- |
| Phase 1 | Blender 3.6.22 环境检测 | **已完成** | 脚本退出码 0；报告与证据生成；所有必需检查 PASS |
| Phase 2 | Python API 自动化基础设施 | **已完成** | `blender_cli.py`、core 模块、smoke test；重复运行无重复对象；JSON 结果稳定 |
| Phase 3 | 简单卡通测试人物模型 | **已完成** | Blockout + 四视角；比例/轮廓可读；产物标记 TOOL_TEST_DUMMY |
| Phase 4 | 材质、骨骼与六种动画 | **已完成** | 8 材质、23 骨骼、自动/刚性蒙皮、Idle/Walk/Run/Attack/Hit/Death；20 项结构检查全部 PASS |
| Phase 5 | GLB 导出与 Cocos 3.8 导入 | **web-mobile 已验证** | GLB 结构检查通过；14/14 Cocos 结构断言通过；baked 路径 Attack/Death 关节数据与姿态对照通过（BUG-002 FIXED）；Cocos 编辑器/真机回归待 T-117 |
| Phase 6 | 项目专属 Skill | **已完成** | Skill 只调用现有工具；3.6.22-only；已建立 `.claude/skills/blender-automation/` |

Phase 1 交付：

- `07_Development/tools/blender/blender_env_check.py`
- `09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.json`
- `09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md`
- `09_Testing/Reports/BlenderEnv/evidence_20261205_200349/`
- 本文档

Phase 2–6 交付：

- 工具：`blender_cli.py`、`core/`、`commands/`、`specs/TEST_DUMMY_SPEC.json`、`tests/run_smoke_tests.py`、`BLENDER_TOOLS_USAGE.md`。
- 测试人物：`tests/output/TestDummy/v01/`（blockout/model/rig/character `.blend`、GLB、manifest、BuildResult、previews）。
- Cocos 导入测试：`07_Development/tools/BlenderImportSmokeTest.mjs`、`09_Testing/Reports/BlenderImport/`、[BLENDER_IMPORT_TEST_REPORT.md](../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)。
- Skill：`.claude/skills/blender-automation/SKILL.md`。
- 未完成：Cocos 编辑器/真机视觉回归（T-117）、Death 45° 轮廓可读性改进、正式角色制作。

## 17. 风险与待确认事项

| 风险/问题 | 影响 | 处理方式 |
| --- | --- | --- |
| 程序化建模难以达到手工雕刻质量 | 角色可能“结构正确但不可爱” | 分阶段预览；Blockout 先过比例与轮廓；必要时转人工精修 |
| Intel Mac / Intel Iris Pro 渲染较慢、Metal 能力有限 | 预览迭代等待时间长 | 迭代用 256/512 分辨率；必要时 Workbench 快速预览；正式审查用 Eevee |
| Blender 4.x/5.x 教程与技能混入 | API 不兼容、脚本失败 | 只用 3.6.22 实测 API；环境检测与 smoke test 拦截 |
| 自动权重在硬表面/细部件上产生变形 | 关节塌陷、护甲拉扯 | 硬表面刚性绑定；软体自动权重 + 清理；逐关节测试 |
| 部件穿插/比例问题难自动检测 | 返工 | 多视角预览 + 包围盒/距离检查 + 人工评审 |
| Cocos 对动画命名、材质、朝向的实际行为未知 | 导入返工 | Phase 5 专项验证；manifest 记录；不以 Blender 视口为验收 |
| Blender Armature 包装节点导致 Cocos 动画不驱动蒙皮 | 动画“在跑但不动” | GLB 导入设置必须启用 `promoteSingleRootNode`；验证预制体根下无 Armature 包装层 |
| 非 baked（实时计算）路径不驱动蒙皮 | 动画混合/实时编辑不可用 | 当前只使用默认 baked 路径；正式角色如需非 baked 必须单独验证 |
| Attack/Death 的 Cocos 视觉表现与 Blender 预览不一致 | 动画验收阻塞 | 已通过直读烘焙关节矩阵与精确时间截图排除（BUG-002 FIXED）；仍需 Cocos 编辑器/桌面 GPU/微信真机回归（T-117） |
| 未确认的角色比例/颜色/时长被误当正式值 | 设计冲突 | spec 字段全部标记状态；本文与工具输出明确 DRAFT |
| 文件覆盖/版本混乱 | 追溯困难 | 默认拒绝覆盖；`--force` 备份；版本号递增；manifest |
| Blender 3.6.22 为较旧版本 | 部分新特性不可用 | 以实测为准；升级需用户决策，不得自行迁移 |
| 测试 GLB 污染正式 `export/` | 违反项目规则 | 测试输出隔离；审核通过才移动 |

需要用户/设计负责人确认的事项：

1. 正式动画是否将 Death 改为侧向/后方倒地，以提升 45° 等距镜头下的轮廓可读性。
2. 正式角色阶段是否需要非 baked（实时计算/动画混合）路径；当前仅验收 baked。
3. Spearman 正式制作是否以 T-117 视觉回归通过 + CHARACTER_SPEC 批准为前置。
4. 测试人物与诊断 GLB 是否保留在 Demo A `assets/resources/Characters/`，还是后续清理。
5. `promoteSingleRootNode` 与 wrapMode 设置是否写入正式 Cocos 导入规范（建议写入）。

## 18. 关联文档

- [CLAUDE.md](../../CLAUDE.md)
- [DIRECTORY_STRUCTURE.md](../../DIRECTORY_STRUCTURE.md)
- [PROJECT_WORLD_AND_ART_BIBLE.md](../../02_World_And_Art/PROJECT_WORLD_AND_ART_BIBLE.md)
- [TECH_STACK.md](TECH_STACK.md)
- [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md)
- [CHARACTER_STYLE.md](../../02_World_And_Art/CHARACTER_STYLE.md)
- [COLOR_PALETTE.md](../../02_World_And_Art/COLOR_PALETTE.md)
- [CAMERA_AND_VIEW.md](../../02_World_And_Art/CAMERA_AND_VIEW.md)
- [ANIMATION_GUIDELINES.md](../../02_World_And_Art/ANIMATION_GUIDELINES.md)
- [VISUAL_GUIDELINES.md](../../02_World_And_Art/VISUAL_GUIDELINES.md)
- [Spearman CHARACTER_SPEC](../../03_Characters/Infantry/Spearman/CHARACTER_SPEC.md)
- [Spearman ACCEPTANCE](../../03_Characters/Infantry/Spearman/ACCEPTANCE.md)
- [Blender 环境检测报告](../../09_Testing/Reports/BlenderEnv/BLENDER_ENV_CHECK_20261205_200349.md)
- [BLENDER_TOOLS_USAGE.md](../tools/blender/BLENDER_TOOLS_USAGE.md)
- [BLENDER_IMPORT_TEST_REPORT.md](../../09_Testing/Reports/BLENDER_IMPORT_TEST_REPORT.md)
- [BUGS.md](../../09_Testing/BUGS.md) BUG-002
- [blender-automation Skill](../../.claude/skills/blender-automation/SKILL.md)
- [TASKS.md](../../00_Project_Management/TASKS.md)
- [CHANGELOG.md](../../00_Project_Management/CHANGELOG.md)
- [DECISIONS.md](../../00_Project_Management/DECISIONS.md)

## 19. 文档状态

**DRAFT**：Blender 3.6.22 环境事实已通过实际检测；Phase 2–4 工具链与测试人物已完成并通过 Blender 结构检查；Phase 5 GLB 导入、片段播放与 web-mobile baked 视觉复测已通过（BUG-002 FIXED）；Phase 6 Skill 已建立。Cocos 编辑器/真机回归（T-117）、正式角色、正式动画和 `export/` 交付均未完成。
