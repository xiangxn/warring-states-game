"""Principled BSDF material helpers and the test-dummy color palette."""

from __future__ import annotations

import bpy


def srgb_to_linear(channel: float) -> float:
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def hex_to_linear_rgba(hex_color: str, alpha: float = 1.0) -> tuple[float, float, float, float]:
    value = hex_color.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    if len(value) != 6:
        raise ValueError(f"Invalid hex color: {hex_color}")
    rgb = tuple(int(value[i : i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (*tuple(srgb_to_linear(c) for c in rgb), alpha)


def create_material(
    name: str,
    hex_color: str,
    roughness: float = 0.6,
    metallic: float = 0.0,
    specular: float = 0.5,
):
    existing = bpy.data.materials.get(name)
    if existing is not None:
        bpy.data.materials.remove(existing)
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    rgba = hex_to_linear_rgba(hex_color)
    material.diffuse_color = rgba
    nodes = material.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    if bsdf is not None:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
        if "Specular" in bsdf.inputs:
            bsdf.inputs["Specular"].default_value = specular
    return material


def assign_material(obj, material) -> None:
    if obj.type != "MESH":
        return
    obj.data.materials.clear()
    obj.data.materials.append(material)


def build_test_dummy_materials(spec: dict) -> dict:
    """Create the six test-dummy materials from the spec palette."""
    palette = spec["materials"]
    result = {}
    for key, entry in palette.items():
        result[key] = create_material(
            entry["name"],
            entry["hex"],
            roughness=entry.get("roughness", 0.6),
            metallic=entry.get("metallic", 0.0),
            specular=entry.get("specular", 0.5),
        )
    return result
