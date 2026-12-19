import bpy

# Install the Blender add-on from https://github.com/timhutton/build123d_blender before running this script.
from bl_ext.user_default.build123d_blender import *
from build123d import *
from py_gearworks import *


num_gear_teeth = 12
num_rack_teeth = 8
module = 0.2
height = 0.5
rack_pitch = module * PI
gear_data = SpurGear(number_of_teeth=num_gear_teeth, module=module, height=height, profile_shift=0.25)
rack_data = InvoluteRack(number_of_teeth=num_rack_teeth, module=module, height=height)

rack_data.mesh_to(gear_data, target_dir=LEFT, offset=2, backlash=0.01)

gear = gear_data.build_part()
gear.label = "gear"
gear.color = (1, 0.8, 0)

rack = rack_data.build_part()
rack.label = "rack"
rack.color = (0.2, 1, 0.5)

delete_all_generated_objects()
add_part_to_scene(gear)
add_part_to_scene(rack)
num_frames = 100
for frame in range(num_frames):
    rack_movement = -0.03 * frame
    gear_rotation_degrees = (360 / num_gear_teeth) * (rack_movement / rack_pitch)
    rack.position = (0, rack_movement, 0)
    gear.orientation = (0, 0, -gear_rotation_degrees)
    # assert gear.distance(rack) > 0, f"Gear and rack have no clearance in frame {frame}"  # useful check but a bit slow
    move_part_in_scene(gear, frame=frame)
    move_part_in_scene(rack, frame=frame)
set_frame_range(0, num_frames-1)
