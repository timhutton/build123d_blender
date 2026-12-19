import bpy

# Install the Blender add-on from https://github.com/timhutton/build123d_blender before running this script.
from bl_ext.user_default.build123d_blender import *
from build123d import *


# make a build123d part
box = Box(2, 2, 2) - Sphere(1.2)
box.label = "box"  # (Parts with labels will overwrite their named Blender objects each time.)
box.color = (1, 0.5, 0)

# add it to the Blender scene
delete_all_generated_objects()
add_part_to_scene(box)
