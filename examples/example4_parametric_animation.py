import bpy
from build123d import *
from functools import reduce
import importlib
from itertools import combinations
import math
from py_gearworks import *
import subprocess
import sys

# Install the Blender add-on from https://github.com/timhutton/build123d_blender before running this script.
from bl_ext.user_default.build123d_blender import *


def add_panel(panel_width=170, vent_lean=30, frame=None):
    """Tutorial example, from https://build123d.readthedocs.io/en/latest/tutorials/placing_features.html """
    panel_height, thickness = 100, 3
    corner_radius = 6
    inset, mount_hole_radius = 8, 2.25
    fan_spacing, fan_hole_spacing, fan_hole_radius = panel_width / 2, 50, 2.2
    vent_radius, vent_count = 19, 10
    vent_length, vent_width = 16, 4

    layout = RectangleRounded(panel_width, panel_height, radius=corner_radius)
    layout -= GridLocations(
        panel_width - 2 * inset, panel_height - 2 * inset, 2, 2
    ) * Circle(mount_hole_radius)

    fans = Locations((-fan_spacing / 2, 0), (fan_spacing / 2, 0))
    layout -= (
        fans
        * PolarLocations(vent_radius, vent_count)
        * SlotOverall(vent_length, vent_width, rotation=vent_lean)
    )
    layout -= (
        fans
        * GridLocations(fan_hole_spacing, fan_hole_spacing, 2, 2)
        * Circle(fan_hole_radius)
    )

    panel = extrude(layout, amount=thickness)
    panel.label = "panel"
    panel.color = (0.0, 1.0, 0.3)
    add_part_to_scene(panel, frame=frame)


delete_all_generated_objects()
num_frames = 30
panel_width_min = 170
panel_width_max = 220
vent_lean_min = -30
vent_lean_max = 30
for frame in range(num_frames):
    panel_width = panel_width_min + (panel_width_max - panel_width_min) * frame / (num_frames - 1)
    vent_lean = vent_lean_min + (vent_lean_max - vent_lean_min) * frame / (num_frames - 1)
    add_panel(panel_width=panel_width, vent_lean=vent_lean, frame=frame)
set_frame_range(0, num_frames - 1)
