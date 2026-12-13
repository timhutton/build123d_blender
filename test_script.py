import bpy

from bl_ext.user_default.build123d_blender import *
from build123d import *


# make a build123d Part
base = Box(1, 2, 3)
base.label = "base"  # (Parts with labels will overwrite their named Blender objects each time.)
base.color = (1, 0.5, 0)

# add it to the Blender scene
add_part_to_scene(base)
