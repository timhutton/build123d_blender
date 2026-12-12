""" Copyright 2026 Tim Hutton

    This file is part of build123d_blender.

    build123d_blender is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    build123d_blender is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with build123d_blender. If not, see <http://www.gnu.org/licenses/>."""

import bpy
import build123d


def part_to_blender(part, tolerance=0.1):
    """Convert a build123d Part to a Blender object and add it to the scene."""
    raw_verts, triangles = part.tessellate(tolerance=tolerance)
    verts = [(v.X, v.Y, v.Z) for v in raw_verts]
    part_name = part.label or "part"
    mesh_data = bpy.data.meshes.new(part_name + "_mesh")
    mesh_data.from_pydata(verts, [], triangles)
    mesh_data.update()
    obj = bpy.data.objects.new(part_name, mesh_data)
    bpy.context.collection.objects.link(obj)
    if part.color:
        new_material = bpy.data.materials.new(part_name + "_material")
        new_material.diffuse_color = list(part.color)
        obj.data.materials.append(new_material)
        obj.active_material_index = len(obj.data.materials) - 1
    return obj


def register():
    pass


def unregister():
    pass