A Blender add-on that packages [build123d](https://build123d.readthedocs.io/en/latest/) and renders your design as you iterate on it.

## Install:

- Download [build123d_blender-0.0.2.zip](https://github.com/timhutton/build123d_blender/releases/download/0.0.2/build123d_blender-0.0.2.zip)
- Install it in Blender: <b>Edit > Preferences > Add-ons > Install from Disk...</b>

<p align="center"><img width="50%" src="https://github.com/user-attachments/assets/52fdf7bd-826e-4f51-b80f-97332efc3451" /></p>


## Usage:

With the add-on installed in your Blender, you can now run build123d scripts:

```python
from build123d import *

base = Box(1, 2, 3)
export_stl(base, "base.stl")
```

You can also directly add build123d parts to the Blender scene:


```python
import bpy

from bl_ext.user_default.build123d_blender import *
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

## Alternatives:

- Use Visual Studio Code with [OCP CAD Viewer](https://marketplace.visualstudio.com/items?itemName=bernhard-42.ocp-cad-viewer).
- Use [blendquery](https://github.com/uki-dev/blendquery) with Blender. (no longer active?)
