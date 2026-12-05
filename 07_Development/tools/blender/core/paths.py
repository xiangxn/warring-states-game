"""Project path helpers for the Blender automation layer.

All tool output stays inside the project root. Test characters use the
git-ignored tools/blender/tests/output directory; formal character directories
are only written through an explicit command and still require human review.
"""

from __future__ import annotations

from pathlib import Path


def project_root() -> Path:
    """Locate the project root by markers, independent of the current CWD."""
    start = Path(__file__).resolve()
    for candidate in (start, *start.parents):
        if (candidate / "CLAUDE.md").is_file() and (candidate / "07_Development").is_dir():
            return candidate
    raise RuntimeError("Could not locate project root (CLAUDE.md + 07_Development)")


def tool_dir() -> Path:
    """Directory containing blender_cli.py and the core/commands packages."""
    return Path(__file__).resolve().parents[1]


def tool_output_root() -> Path:
    return tool_dir() / "tests" / "output"


def tool_run_root() -> Path:
    return tool_dir() / "runs"


def resolve(value: str | Path, base: Path | None = None) -> Path:
    path = Path(value).expanduser()
    if path.is_absolute():
        return path
    return ((base or project_root()) / path).resolve()


def ensure_dir(path: str | Path) -> Path:
    target = Path(path)
    target.mkdir(parents=True, exist_ok=True)
    return target


def versioned(stem: str, version: str, suffix: str) -> str:
    """Return e.g. TestDummy_Model_v01.blend."""
    version = version.strip()
    if not version:
        raise ValueError("version must not be empty")
    return f"{stem}_{version}.{suffix.lstrip('.')}"


def require_writable_path(path: Path, force: bool) -> None:
    """Refuse silent overwrites; --force is an explicit user decision."""
    if path.exists() and not force:
        raise FileExistsError(f"Refusing to overwrite existing file: {path} (use --force)")


def relative_display(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(project_root()))
    except ValueError:
        return str(path)
