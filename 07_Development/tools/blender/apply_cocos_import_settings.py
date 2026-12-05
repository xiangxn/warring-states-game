#!/usr/bin/env python3
"""Apply required Cocos Creator 3.8.6 import settings to a Blender GLB meta.

Run with the system Python after Cocos has generated the .glb.meta:

  python3 07_Development/tools/blender/apply_cocos_import_settings.py \
    --meta 07_Development/GameClient/assets/resources/Characters/TestDummy/TestDummy_Game_v01.glb.meta

Settings:
- userData.promoteSingleRootNode = true
  Blender's Armature wrapper otherwise prevents skeletal animation from
  driving the skinned mesh in Cocos 3.8.6.
- Idle/Walk/Run animation splits -> wrapMode 2 (Loop)
- Attack/Hit/Death animation splits -> wrapMode 1 (Normal)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

LOOP_CLIPS = {"Idle", "Walk", "Run"}
ONE_SHOT_CLIPS = {"Attack", "Hit", "Death"}


def apply_settings(meta_path: Path) -> dict:
    data = json.loads(meta_path.read_text(encoding="utf-8"))
    user_data = data.setdefault("userData", {})
    user_data["promoteSingleRootNode"] = True

    summary = {}
    for entry in user_data.get("animationImportSettings", []):
        name = entry.get("name", "")
        if name in LOOP_CLIPS:
            wrap_mode = 2
        elif name in ONE_SHOT_CLIPS:
            wrap_mode = 1
        else:
            continue
        for split in entry.get("splits", []):
            split["wrapMode"] = wrap_mode
        summary[name] = wrap_mode

    meta_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "meta": str(meta_path),
        "promoteSingleRootNode": True,
        "animation_wrap_modes": summary,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply Cocos GLB import settings")
    parser.add_argument("--meta", required=True, help="Path to the Cocos .glb.meta file")
    args = parser.parse_args()
    meta_path = Path(args.meta).resolve()
    if not meta_path.is_file():
        raise SystemExit(f"Meta file not found: {meta_path}")
    result = apply_settings(meta_path)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
