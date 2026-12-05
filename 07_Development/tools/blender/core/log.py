"""Run logging shared by Blender CLI commands."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .paths import ensure_dir, tool_run_root


class RunLogger:
    """Writes a human-readable log to console and to tools/blender/runs/."""

    def __init__(self, command: str, log_dir: str | Path | None = None) -> None:
        self.command = command
        self.started_at = datetime.now().astimezone()
        self.run_id = f"{self.started_at.strftime('%Y%m%d_%H%M%S')}_{command}"
        self.log_dir = ensure_dir(Path(log_dir) if log_dir else tool_run_root())
        self.log_path = self.log_dir / f"{self.run_id}.log"
        self._handle = self.log_path.open("w", encoding="utf-8")

    def _write(self, level: str, message: str) -> None:
        stamp = datetime.now().strftime("%H:%M:%S")
        line = f"[{stamp}][{level}] {message}"
        print(line, flush=True)
        self._handle.write(line + "\n")
        self._handle.flush()

    def info(self, message: str) -> None:
        self._write("INFO", message)

    def warn(self, message: str) -> None:
        self._write("WARN", message)

    def error(self, message: str) -> None:
        self._write("ERROR", message)

    def close(self) -> None:
        self._handle.close()
