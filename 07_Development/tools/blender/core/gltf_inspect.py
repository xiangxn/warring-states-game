"""Inspect GLB structure without external dependencies."""

from __future__ import annotations

import json
import struct
from pathlib import Path

from .result import sha256_file


def read_glb_json(path: str | Path) -> dict:
    target = Path(path)
    data = target.read_bytes()
    if len(data) < 20:
        raise ValueError("File too small to be a GLB")
    magic, version, declared_length = struct.unpack("<III", data[:12])
    if magic != 0x46546C67:
        raise ValueError("Invalid GLB magic")
    chunk_length, chunk_type = struct.unpack("<II", data[12:20])
    if chunk_type != 0x4E4F534A:
        raise ValueError("First GLB chunk is not JSON")
    doc = json.loads(data[20 : 20 + chunk_length].decode("utf-8"))
    return {
        "asset_version": doc.get("asset", {}).get("version"),
        "generator": doc.get("asset", {}).get("generator"),
        "container_version": version,
        "declared_length": declared_length,
        "actual_length": len(data),
        "document": doc,
        "sha256": sha256_file(target),
    }


def summarize_glb(path: str | Path) -> dict:
    parsed = read_glb_json(path)
    doc = parsed["document"]
    meshes = doc.get("meshes", [])
    nodes = doc.get("nodes", [])
    skins = doc.get("skins", [])
    animations = doc.get("animations", [])
    materials = doc.get("materials", [])
    accessors = doc.get("accessors", [])

    primitives = [primitive for mesh in meshes for primitive in mesh.get("primitives", [])]
    attributes = sorted(
        {
            key
            for primitive in primitives
            for key in primitive.get("attributes", {}).keys()
        }
    )

    bounds_min = [float("inf"), float("inf"), float("inf")]
    bounds_max = [float("-inf"), float("-inf"), float("-inf")]
    for primitive in primitives:
        position_index = primitive.get("attributes", {}).get("POSITION")
        if position_index is None or position_index >= len(accessors):
            continue
        accessor = accessors[position_index]
        minimum = accessor.get("min")
        maximum = accessor.get("max")
        if minimum and maximum:
            for axis in range(3):
                bounds_min[axis] = min(bounds_min[axis], minimum[axis])
                bounds_max[axis] = max(bounds_max[axis], maximum[axis])

    animation_summary = []
    for animation in animations:
        targets = []
        for channel in animation.get("channels", []):
            node_index = channel.get("target", {}).get("node")
            if node_index is not None and node_index < len(nodes):
                targets.append(nodes[node_index].get("name"))
        animation_summary.append(
            {
                "name": animation.get("name"),
                "channels": len(animation.get("channels", [])),
                "targets": sorted(set(targets)),
            }
        )

    joints = []
    for skin in skins:
        joints.extend(skin.get("joints", []))

    issues = []
    if parsed["asset_version"] != "2.0":
        issues.append(f"asset.version is {parsed['asset_version']}, expected 2.0")
    if not skins:
        issues.append("no skin in GLB")
    if not animations:
        issues.append("no animations in GLB")
    if not materials:
        issues.append("no materials in GLB")
    if "JOINTS_0" not in attributes or "WEIGHTS_0" not in attributes:
        issues.append("missing JOINTS_0/WEIGHTS_0")
    if "TEXCOORD_0" not in attributes:
        issues.append("missing TEXCOORD_0")

    return {
        "path": str(path),
        "bytes": parsed["actual_length"],
        "sha256": parsed["sha256"],
        "asset_version": parsed["asset_version"],
        "generator": parsed["generator"],
        "nodes": len(nodes),
        "node_names": [node.get("name") for node in nodes],
        "meshes": len(meshes),
        "primitives": len(primitives),
        "materials": [material.get("name") for material in materials],
        "skins": len(skins),
        "skin_joints": len(set(joints)),
        "animations": animation_summary,
        "animation_names": [entry["name"] for entry in animation_summary],
        "attributes": attributes,
        "bounds_min": bounds_min if bounds_min[0] != float("inf") else None,
        "bounds_max": bounds_max if bounds_max[0] != float("-inf") else None,
        "extensions_used": doc.get("extensionsUsed", []),
        "issues": issues,
    }
