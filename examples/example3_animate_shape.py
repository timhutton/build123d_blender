import bpy

# Install the Blender add-on from https://github.com/timhutton/build123d_blender before running this script.
from bl_ext.user_default.build123d_blender import *
from build123d import *
from py_gearworks import *


def get_part(radius):
    part = Box(2 + radius, 2 + radius * 1.5, 2) - Sphere(1.2 + radius)
    part.label = "box"
    part.color = (1, 0, 0)
    return part


start_radius = 1.2
end_radius = 2

delete_all_generated_objects()
num_frames = 30
for frame in range(num_frames):
    radius = frame * (end_radius - start_radius) / (num_frames - 1)
    box = get_part(radius)
    add_part_to_scene(box, frame=frame)
set_frame_range(0, num_frames-1)
