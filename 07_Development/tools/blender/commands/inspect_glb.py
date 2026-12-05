"""Standalone GLB inspection command."""

from __future__ import annotations

import json
from pathlib import Path

from core.gltf_inspect import summarize_glb


def inspect(glb_path: str, result_json: str | None = None) -> int:
    summary = summarize_glb(glb_path)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if result_json:
        target = Path(result_json)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0 if not summary["issues"] else 1
