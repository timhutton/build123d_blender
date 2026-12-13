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


user_confirmed_overwrite = False  # has the user been told that objects in the Blender scene will get overwritten?


class OBJECT_OT_confirm_overwrite(bpy.types.Operator):
    """Informs the user that future operations will overwrite the Blender objects that have the same name."""
    bl_idname = "object.confirm_overwrite"
    bl_label = "Objects created"
    bl_options = {"REGISTER", "UNDO"}

    def invoke(self, context, event):
        return context.window_manager.invoke_confirm(
            self,
            event,
            title="Objects created",
            message=f"Parts with labels will overwrite their named Blender objects each time.",
            confirm_text="Confirm",
            icon="INFO",
        )

    def execute(self, context):
        global user_confirmed_overwrite
        user_confirmed_overwrite = True
        return {"FINISHED"}


def remove_object_if_exists(name):
    """Remove a Blender object if one exists with that name."""
    old_object = bpy.data.objects.get(name)
    if not old_object:
        return
    bpy.data.objects.remove(old_object, do_unlink = True)


def part_to_blender(part, tolerance=0.1, angular_tolerance=0.1):
    """Convert a build123d Part to a Blender object."""
    if part.label:
        # parts that have a label are intended to get overwritten each time in Blender (user is told)
        part_name = part.label
        remove_object_if_exists(part_name)
    else:
        # unlabelled parts will appear in Blender as part, part.001, part.002 etc.
        # and will be duplicates if the user runs the script several times
        # to avoid this, they can label each part
        part_name = "part"

    raw_verts, triangles = part.tessellate(tolerance=tolerance, angular_tolerance=angular_tolerance)
    verts = [(v.X, v.Y, v.Z) for v in raw_verts]
    mesh_data = bpy.data.meshes.new(part_name + "_mesh")
    mesh_data.from_pydata(verts, [], triangles)
    mesh_data.update()
    obj = bpy.data.objects.new(part_name, mesh_data)
    if part.color:
        new_material = bpy.data.materials.new(part_name + "_material")
        new_material.diffuse_color = list(part.color)
        obj.data.materials.append(new_material)
        obj.active_material_index = len(obj.data.materials) - 1
    return obj


def add_blender_object_to_scene(obj):
    bpy.context.collection.objects.link(obj)


def add_part_to_scene(part, tolerance=0.1, angular_tolerance=0.1):
    obj = part_to_blender(part, tolerance, angular_tolerance)
    add_blender_object_to_scene(obj)
    if not user_confirmed_overwrite:
        bpy.ops.object.confirm_overwrite("INVOKE_DEFAULT")
