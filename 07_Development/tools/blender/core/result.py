"""Uniform JSON result / check reporting for Blender automation commands."""

from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Any


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _jsonable(value: Any) -> Any:
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, (set, frozenset)):
        return sorted(_jsonable(item) for item in value)
    if isinstance(value, tuple):
        return [_jsonable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_jsonable(item) for item in value]
    return value


class BuildResult:
    """Accumulates checks, outputs and metrics for one command run."""

    def __init__(self, command: str, inputs: dict | None = None) -> None:
        self.command = command
        self.started_at = datetime.now().astimezone()
        self._start = time.perf_counter()
        self.checks: list[dict] = []
        self.outputs: list[dict] = []
        self.metrics: dict = {}
        self.inputs: dict = inputs or {}
        self.warnings: list[str] = []
        self.errors: list[str] = []

    def check(
        self,
        check_id: str,
        status: str,
        detail: str,
        required: bool = True,
        evidence: dict | None = None,
    ) -> None:
        entry = {
            "id": check_id,
            "status": status,
            "required": bool(required),
            "detail": detail,
            "evidence": evidence or {},
        }
        self.checks.append(entry)
        print(f"[{status}] {check_id}: {detail}", flush=True)
        if status == "WARN":
            self.warnings.append(check_id)
        elif status == "FAIL":
            self.errors.append(check_id)

    def output(self, path: str | Path, kind: str = "file") -> None:
        target = Path(path)
        entry = {"kind": kind, "path": str(target)}
        if target.is_file():
            entry["bytes"] = target.stat().st_size
            entry["sha256"] = sha256_file(target)
        self.outputs.append(entry)

    def metric(self, key: str, value: Any) -> None:
        self.metrics[key] = value

    @property
    def status(self) -> str:
        if any(c["required"] and c["status"] == "FAIL" for c in self.checks):
            return "FAIL"
        if self.warnings:
            return "PASS_WITH_WARNINGS"
        return "PASS"

    def to_dict(self) -> dict:
        return {
            "schema_version": 1,
            "command": self.command,
            "status": self.status,
            "started_at": self.started_at.isoformat(timespec="seconds"),
            "duration_seconds": round(time.perf_counter() - self._start, 3),
            "inputs": _jsonable(self.inputs),
            "outputs": _jsonable(self.outputs),
            "metrics": _jsonable(self.metrics),
            "checks": _jsonable(self.checks),
            "warnings": _jsonable(self.warnings),
            "errors": _jsonable(self.errors),
        }

    def write(self, path: str | Path) -> Path:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            json.dumps(self.to_dict(), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return target
