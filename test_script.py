import bpy

from bl_ext.user_default.build123d_blender import *
from build123d import *


base = Box(1, 2, 3)
base.label = "base"
base.color = (1, 0.5, 0)
part_to_blender(base)
