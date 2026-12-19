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

from .functions import add_part_to_scene, delete_all_generated_objects, move_part_in_scene, set_frame_range


# API:
# add_part_to_scene(part)            # adds a part to the scene (overwrites any existing with the same name)
# add_part_to_scene(part, frame)     # adds a part to the scene (keyframes visibility to only appear in one frame)
# delete_all_generated_objects       # deletes all the Blender objects that were added to the current scene
# move_part_in_scene(part, frame)    # sets a transform keyframe (must exist with the same name)
# set_frame_range(start_frame, end_frame)


class warn_about_overwrite(bpy.types.Operator):
    """Informs the user that future operations will overwrite the Blender objects that have the same name."""
    bl_idname = "object.warn_about_overwrite"
    bl_label = "Objects created"

    def execute(self, context):
        message = "Objects created. Parts with labels will overwrite their named Blender objects each time."
        self.report({'WARNING'}, message)
        # (This warning appears in the logs but not reliably in the status bar, not sure why.)
        return {"FINISHED"}


def register():
    bpy.utils.register_class(warn_about_overwrite)


def unregister():
    bpy.utils.unregister_class(warn_about_overwrite)
