# Third-Party Skill Sources

> 本文记录项目内安装的第三方 Agent Skills 来源与许可证。技能文件本身按原仓库许可证使用。
> 安装日期：2026-12-05
> 安装方式：按用户指示手动复制到项目 `.claude/skills/`，未执行仓库自带安装器。
> 生效方式：Claude Code 在会话启动时读取可用技能列表；新安装后需重启/新建会话才能自动出现在技能列表中。

## cocos-creator

- 仓库：https://github.com/hsiaozzz/cocos-creator-skill
- 版本：2.0.0
- 安装提交：`759ed2b5c3d3fd476096c89a6d8340e61ce012f8`
- 许可证：MIT；原文见 [`LICENSES/cocos-creator-skill-MIT.txt`](LICENSES/cocos-creator-skill-MIT.txt)（Copyright (c) 2024 hsiaozzz）。
- 用途：Cocos Creator 3.8.x / COCOS 4 开发工作流、API 速查与工程体检。
- 说明：技能声明目标为 Cocos Creator 3.8.x；本项目实际使用 3.8.6。

## blender-automation

- 来源：本项目自建（`warring-states-game`），不是第三方仓库。
- 版本：1.0.0
- 创建日期：2026-12-05
- 许可证：项目内部使用。
- 用途：Blender 3.6.22 自动化资产工作流入口，调用 `07_Development/tools/blender/` 下的环境检测、构建、GLB 检查与 Cocos 导入验证工具。
- 说明：技能只覆盖 Blender 3.6.22，不包含 Blender 4.x/5.x API；不替代正式角色设计、动画评审或用户批准。已知 Cocos 动画视觉问题见 `09_Testing/BUGS.md` BUG-002。

## 已卸载：blender-* skills

- 来源仓库：https://github.com/EL4CTEO/blender-skills
- 曾安装提交：`9e2c3aa216bafc7561287b1dcd3a40a09e69f508`
- 安装与卸载日期：2026-12-05
- 卸载原因：该仓库技能面向 **Blender 5.2 LTS+**（在 5.3 验证），当前开发机安装的是 **Blender 3.6.22**，用户确认本机环境不适合安装对应 Blender 版本。为避免后续误用 5.x API 说明，已删除全部 28 个 `blender-*` 技能目录和对应许可证副本。
- 保留记录：此条目仅用于追溯，仓库中的 Blender 技能当前**未安装**。正式角色制作前仍需单独确认 Blender 版本与建模/导出流程。
