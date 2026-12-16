"""Builds the add-on zip."""

import glob
from pathlib import Path
import shutil
import subprocess
import sys

try:
    import bpy
except:
    exec_message = f"""This script must be run using Blender's python.

If Blender is on the path then use:

blender --background --python {Path(__file__).name}

Otherwise use the full path to blender, e.g.

"C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe" --background --python {Path(__file__).name}

Or run this script from inside Blender.
"""
    print(exec_message)
    exit()

dependencies = ["build123d", "py_gearworks"]

if bpy.context.space_data:  # running this script from inside Blender UI
    root = Path(bpy.context.space_data.text.filepath).parent
else:
    root = Path(__file__).parent

# clear any existing .wheels folder
extension_folder = root / "build123d_blender"
wheels_folder = extension_folder / ".wheels"
print(f"Clearing folder {wheels_folder}")
shutil.rmtree(wheels_folder, ignore_errors=True)

# download the wheels we need
wheels_command = [sys.executable, "-m", "pip", "wheel", *dependencies, "-w", str(wheels_folder)]
print(f"Collecting dependencies using command: {' '.join(wheels_command)}")
subprocess.run(wheels_command)

# update the .toml with the wheel filenames
toml_path = extension_folder / "blender_manifest.toml"
print(f"Overwriting {toml_path}")
wheels_filenames = glob.glob(str(wheels_folder / "*.whl"))
toml = toml_path.read_text()
wheels_toml_marker = "wheels = ["
assert wheels_toml_marker in toml, f"Expected '{wheels_toml_marker}' in {toml_path}"
new_toml = toml.split(wheels_toml_marker)[0] + wheels_toml_marker
for filename in wheels_filenames:
    new_toml += f'\n    ".wheels/{Path(filename).name}",'
new_toml += "\n]\n"
toml_path.write_text(new_toml)

# build the add-on zip
build_command = [bpy.app.binary_path, "--command", "extension", "build"]
print(f"Building add-on zip using command: {' '.join(build_command)}")
subprocess.run(build_command, cwd=str(extension_folder))
