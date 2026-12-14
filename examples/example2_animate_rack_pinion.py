import bpy

# Install the Blender add-on from https://github.com/timhutton/build123d_blender before running this script.
from bl_ext.user_default.build123d_blender import *
from build123d import *
from py_gearworks import *

n_gear = 12
n_rack = 20
module = 0.2
height = 0.5
gear = SpurGear(number_of_teeth=n_gear, module=module, height=height, profile_shift=0.25)
rack = InvoluteRack(number_of_teeth=n_rack, module=module, height=height)
rack.mesh_to(gear, target_dir=LEFT, offset=8)
gear_part = gear.build_part()
gear_part.label = "gear"
gear_part.color = (1, 0.8, 0)
rack_part = rack.build_part()
rack_part.label = "rack"
rack_part.color = (1, 0.8, 0)

add_part_to_scene(gear_part)
add_part_to_scene(rack_part)
