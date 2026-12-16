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
import math

user_warned_about_overwrite = False  # has the user been told that objects in the Blender scene will get overwritten?


def remove_object_if_exists(name):
    """Remove a Blender object if one exists with that name."""
    old_object = bpy.data.objects.get(name)
    if not old_object:
        return
    bpy.data.objects.remove(old_object, do_unlink = True)


def part_to_blender_obj(part, part_name, tolerance=0.1, angular_tolerance=0.1):
    raw_verts, triangles = part.tessellate(tolerance=tolerance, angular_tolerance=angular_tolerance)
    verts = [(v.X, v.Y, v.Z) for v in raw_verts]
    mesh_data = bpy.data.meshes.new(part_name + "_mesh")
    mesh_data.from_pydata(verts, [], triangles)
    mesh_data.update()
    obj = bpy.data.objects.new(part_name, mesh_data)
    if part.color:
        new_material = bpy.data.materials.new(part_name + "_material")
        new_material.diffuse_color = list(part.color)
        new_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = list(part.color)
        obj.data.materials.append(new_material)
        obj.active_material_index = len(obj.data.materials) - 1
    return obj


def part_to_blender(part, tolerance=0.1, angular_tolerance=0.1):
    """Convert a build123d Part to a Blender object, overwriting any existing ones with that name."""
    if part.label:
        # parts that have a label are intended to get overwritten each time in Blender (user is told)
        part_name = part.label
        remove_object_if_exists(part_name)
    else:
        # unlabelled parts will appear in Blender as part, part.001, part.002 etc.
        # and will be duplicates if the user runs the script several times
        # to avoid this, they can label each part
        part_name = "part"
    obj = part_to_blender_obj(part, part_name, tolerance, angular_tolerance)
    return obj


def add_blender_object_to_scene(obj):
    """Adds a Blender object to the current scene."""
    bpy.context.collection.objects.link(obj)


def add_part_to_scene(part, tolerance=0.1, angular_tolerance=0.1, frame=None):
    """Converts a build123d part to a Blender object and adds it to the scene.

    Parameters
    ----------
    part: build123d.Part
        The part to be added to the scene. The part's .label and .color are
        used.
    tolerance : float, optional
        Controls the numbers of faces in the resulting part.
        See build123d.Part.tessellate().
    angular_tolerance : float, optional
        Controls the number of faces in curving parts.
        See build123d.Part.tessellate().
    frame : int, optional
        If provided, the part is keyframed to only appear in the specified
        frame, and the part is given the label as eg. box_frame001.
        If not provided, any existing object in the scene with the same label
        is overwritten.

    Returns
    -------
    bpy.types.Object
        A Blender object representing the part.
    """

    if frame is None:
        # overwrite any existing if part has a label
        global user_warned_about_overwrite
        obj = part_to_blender(part, tolerance, angular_tolerance)
        add_blender_object_to_scene(obj)
        if not user_warned_about_overwrite:
            bpy.ops.object.warn_about_overwrite("INVOKE_DEFAULT")
            user_warned_about_overwrite = True
    else:
        # keyframe visibility to only this frame
        assert part.label, "Part must have a label."
        part_label = f"{part.label}_frame{frame:03d}"
        remove_object_if_exists(part_label)
        obj = part_to_blender_obj(part, part_label, tolerance, angular_tolerance)
        add_blender_object_to_scene(obj)
        obj.hide_viewport = True
        obj.hide_render = True
        obj.keyframe_insert(data_path="hide_viewport", frame=frame-1)
        obj.keyframe_insert(data_path="hide_render", frame=frame-1)
        obj.keyframe_insert(data_path="hide_viewport", frame=frame+1)
        obj.keyframe_insert(data_path="hide_render", frame=frame+1)
        obj.hide_viewport = False
        obj.hide_render = False
        obj.keyframe_insert(data_path="hide_viewport", frame=frame)
        obj.keyframe_insert(data_path="hide_render", frame=frame)
    return obj


def move_part_in_scene(part, frame):
    """Sets a keyframe on the transform for an existing part.

    Parameters
    ----------
    part : build123d.Part
        The part to be moved.
    frame : int
        The frame in which the object is to be moved.

    Notes
    -----
    This function sets a keyframe in the specified frame. If some frames do not
    have keyframes then Blender will interpolate between them.
    """

    assert part.label, "Part must have a label."
    obj = bpy.data.objects.get(part.label)
    assert obj, f"Part {part.label} not found in scene."
    obj.location[0] = part.location.position.X
    obj.location[1] = part.location.position.Y
    obj.location[2] = part.location.position.Z
    obj.keyframe_insert(data_path="location", frame=frame, index=0)
    obj.keyframe_insert(data_path="location", frame=frame, index=1)
    obj.keyframe_insert(data_path="location", frame=frame, index=2)
    obj.rotation_euler.x = math.radians(part.orientation.X)
    obj.rotation_euler.y = math.radians(part.orientation.Y)
    obj.rotation_euler.z = math.radians(part.orientation.Z)
    obj.keyframe_insert(data_path="rotation_euler", frame=frame)


def set_frame_range(start_frame, end_frame):
    """Set Blender's timeline range.

    Parameters
    ----------
    start_frame : int
        The index of the first frame.
    end_frame : int
        The index of the last frame.
    """

    bpy.context.scene.frame_start = start_frame
    bpy.context.scene.frame_end = end_frame
    bpy.context.scene.frame_set(start_frame)
