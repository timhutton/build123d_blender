A Blender add-on that packages [build123d](https://build123d.readthedocs.io/en/latest/) and renders your design as you iterate on it. Parameters can be animated and animations appear on Blender's inbuilt timeline, allowing high-quality renders to be made.

## Install:

- Download [build123d_blender-0.0.4.zip](https://github.com/timhutton/build123d_blender/releases/download/0.0.4/build123d_blender-0.0.4.zip)
- Install it in Blender: <b>Edit > Preferences > Add-ons > Install from Disk...</b>

<p align="center"><img width="50%" src="https://github.com/user-attachments/assets/52fdf7bd-826e-4f51-b80f-97332efc3451" /></p>

- (If there are version conflicts then use `build.py` to build the add-on zip for your version of Blender. Also [let me know](https://github.com/timhutton/build123d_blender/issues).)

## Examples:

With the add-on installed, call `add_part_to_scene()` to add build123d parts to the Blender scene:

```python
from bl_ext.user_default.build123d_blender import *
import bpy
from build123d import *

# make a build123d part
box = Box(2, 2, 2) - Sphere(1.2)
box.label = "box"  # (Parts with labels will overwrite their named Blender objects each time.)
box.color = (1, 0.5, 0)

# add it to the Blender scene
delete_all_generated_objects()
add_part_to_scene(box)
```

Then iterate on your design:

<img width="70%" alt="A screenshot of using build123d in Blender" src="https://github.com/user-attachments/assets/c82fdecf-cc76-481f-bbaa-932b8a3c829d" />

### Animating movement:

To animate objects moving, call `move_part_in_scene()`:

```python
from bl_ext.user_default.build123d_blender import *
import bpy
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
    assert gear.distance(rack) > 0, f"Gear and rack have no clearance in frame {frame}"
    move_part_in_scene(gear, frame=frame)
    move_part_in_scene(rack, frame=frame)
set_frame_range(0, num_frames-1)

```

https://github.com/user-attachments/assets/5f8e2dd7-9be4-4002-acab-8c1edd01fc16

### Animating shape parameters:

By calling `add_part_to_scene()` with a `frame` parameter, the shape of an object can be animated:

```python
from bl_ext.user_default.build123d_blender import *
import bpy
from build123d import *
from py_gearworks import *

def get_part(radius):
    part = Box(2 + radius, 2 + radius * 1.5, 2) - Sphere(1.2 + radius)
    part.label = "box"
    part.color = (1, 0, 0)
    return part

delete_all_generated_objects()
start_radius = 1.2
end_radius = 2
num_frames = 30
for frame in range(num_frames):
    radius = frame * (end_radius - start_radius) / (num_frames - 1)
    box = get_part(radius)
    add_part_to_scene(box, frame=frame)
set_frame_range(0, num_frames-1)
```

https://github.com/user-attachments/assets/e619bf36-4aa8-481c-8ae7-a66d9046ebaa

See the examples in the [examples/](https://github.com/timhutton/build123d_blender/tree/e3cf5fbfefc0c1b3c9ccce4b0b3947397745f169/examples) folder.

# API:

```python
def add_part_to_scene(part, tolerance=0.1, angular_tolerance=0.1, frame=None):
    """Converts a build123d part to a Blender object and adds it to the scene.

    Parameters
    ----------
    part : build123d.Part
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

    Returns
    -------
    bpy.types.Object
        A Blender object representing the part.
    """


def move_part_in_scene(part, frame):
    """Sets a keyframe on the transform for an existing part.

    This function sets a keyframe in the specified frame. If some frames do not
    have keyframes then Blender will interpolate between them.

    Parameters
    ----------
    part : build123d.Part
        The part to be moved.
    frame : int
        The frame in which the object is to be moved.
    """


def delete_all_generated_objects():
    """Delete all Blender objects that were generated by build123d_blender."""


def set_frame_range(start_frame, end_frame):
    """Set Blender's timeline range.

    Parameters
    ----------
    start_frame : int
        The index of the first frame.
    end_frame : int
        The index of the last frame.
    """
```

## Motivations:

Alternatives exist:
- Use Visual Studio Code with [OCP CAD Viewer](https://marketplace.visualstudio.com/items?itemName=bernhard-42.ocp-cad-viewer).
- Use [blendquery](https://github.com/uki-dev/blendquery) with Blender. (no longer active?)
- Animation using [bd_animation](https://github.com/bernhard-42/bd_animation)

But there are some limitations:
- Animation is not very pythonic: it requires extracting all the transforms into flat arrays, instead of moving the objects in nested functions or whatever code structure is suited to your application.
- Animation isn't very parametric: it doesn't let you animate any of the shape parameters, only the transforms of the output parts.
- Animation doesn't move the build123d objects, so doesn't naturally support things like testing for collisions during movement of a mechanism
- Animation adds an unnecessary Assembly structure that needs to know about every part being animated or just shown.
- There's no easy way to export the animation for nice rendering.

build123d_blender addresses all these limitations.

