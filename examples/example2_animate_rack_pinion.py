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

rack_data.mesh_to(gear_data, target_dir=LEFT, offset=2)

gear = gear_data.build_part()
gear.label = "gear"
gear.color = (1, 0.8, 0)

rack = rack_data.build_part()
rack.label = "rack"
rack.color = (0.2, 1, 0.5)

if False:  # animate using native Blender keyframing
    gear_obj = add_part_to_scene(gear)
    rack_obj = add_part_to_scene(rack)
    gear_obj.animation_data_clear()
    rack_obj.animation_data_clear()

    num_frames = 100
    for frame in range(num_frames):
        rack_movement = -0.03 * frame
        gear_rotation_radians = (2 * PI / num_gear_teeth) * (rack_movement / rack_pitch)
        rack_obj.location[1] = rack_movement 
        rack_obj.keyframe_insert(data_path="location", frame=frame, index=1)
        gear_obj.rotation_euler.z = -gear_rotation_radians
        gear_obj.keyframe_insert(data_path="rotation_euler", frame=frame)
    bpy.context.evaluated_depsgraph_get().update()  # (trigger matrix_world updates after moving objects)
    bpy.context.scene.frame_start = 0
    bpy.context.scene.frame_end = num_frames - 1
    bpy.context.scene.frame_set(0)
else:
    num_frames = 100
    for frame in range(num_frames):
        rack_movement = -0.03 * frame
        gear_rotation_degrees = (360 / num_gear_teeth) * (rack_movement / rack_pitch)
        rack.translate((0, rack_movement, 0))
        gear.rotate(Axis.Z, gear_rotation_degrees)
        gear_obj = add_part_to_scene(gear, frame=frame, transform_only=True)
        rack_obj = add_part_to_scene(rack, frame=frame, transform_only=True)
    bpy.context.scene.frame_start = 0
    bpy.context.scene.frame_end = num_frames - 1
    bpy.context.scene.frame_set(0)
