A Blender add-on that packages [build123d](https://build123d.readthedocs.io/en/latest/) and renders your design as you iterate on it.

## Install:

- Download [build123d_blender-0.0.2.zip](https://github.com/timhutton/build123d_blender/releases/download/0.0.2/build123d_blender-0.0.2.zip)
- Install it in Blender: <b>Edit > Preferences > Add-ons > Install from Disk...</b>

<p align="center"><img width="50%" src="https://github.com/user-attachments/assets/52fdf7bd-826e-4f51-b80f-97332efc3451" /></p>


## Usage:

With the add-on installed in your Blender, you can directly add build123d parts to the Blender scene:

```python
from bl_ext.user_default.build123d_blender import *
import bpy
from build123d import *

# make a build123d part
box = Box(2, 2, 2) - Sphere(1.2)
box.label = "box"  # (Parts with labels will overwrite their named Blender objects each time.)
box.color = (1, 0.5, 0)

# add it to the Blender scene
add_part_to_scene(box)
```

Then iterate on your design:

<img width="70%" alt="A screenshot of using build123d in Blender" src="https://github.com/user-attachments/assets/c82fdecf-cc76-481f-bbaa-932b8a3c829d" />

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

