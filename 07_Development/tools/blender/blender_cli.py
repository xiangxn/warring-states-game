#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blender 3.6.22 automation CLI entry point.

Run with Blender, not the system Python:

  /Applications/Blender.app/Contents/MacOS/Blender \
    -b --factory-startup --disable-autoexec --python-exit-code 1 \
    --python 07_Development/tools/blender/blender_cli.py -- <command> [options]

Commands
--------
build-test-character  Build TOOL_TEST_DUMMY snapshots and optionally export GLB
inspect-glb           Inspect a GLB and print a JSON summary
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))


def _argv_after_double_dash() -> list[str]:
    argv = sys.argv
    if "--" in argv:
        return argv[argv.index("--") + 1 :]
    return []


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Blender 3.6.22 automation CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    build = subparsers.add_parser("build-test-character", help="Build the procedural test dummy")
    build.add_argument(
        "--spec",
        default=str(TOOL_DIR / "specs" / "TEST_DUMMY_SPEC.json"),
        help="Path to the machine-readable build spec",
    )
    build.add_argument(
        "--stage",
        choices=["blockout", "model", "rig", "animations", "all"],
        default="all",
    )
    build.add_argument("--out-dir", default=None)
    build.add_argument("--version", default=None)
    build.add_argument("--force", action="store_true")
    build.add_argument("--result-json", default=None)
    build.add_argument("--log-dir", default=None)

    inspect = subparsers.add_parser("inspect-glb", help="Inspect a GLB")
    inspect.add_argument("--glb", required=True)
    inspect.add_argument("--result-json", default=None)

    return parser


def main() -> int:
    args = build_parser().parse_args(_argv_after_double_dash())
    if args.command == "build-test-character":
        from commands.build_test_character import run

        return run(
            spec_path=args.spec,
            stage=args.stage,
            out_dir=args.out_dir,
            version=args.version,
            force=args.force,
            result_json=args.result_json,
            log_dir=args.log_dir,
        )
    if args.command == "inspect-glb":
        from commands.inspect_glb import inspect

        return inspect(args.glb, args.result_json)
    return 1


if __name__ == "__main__":
    sys.exit(main())
