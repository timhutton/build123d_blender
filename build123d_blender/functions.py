import bpy
import build123d


def part_to_blender(part, tolerance=0.1, angular_tolerance=0.1):
    """Convert a build123d Part to a Blender object."""
    raw_verts, triangles = part.tessellate(tolerance=tolerance, angular_tolerance=angular_tolerance)
    verts = [(v.X, v.Y, v.Z) for v in raw_verts]
    part_name = part.label or "part"
    mesh_data = bpy.data.meshes.new(part_name + "_mesh")
    mesh_data.from_pydata(verts, [], triangles)
    mesh_data.update()
    obj = bpy.data.objects.new(part_name, mesh_data)
    if part.color:
        new_material = bpy.data.materials.new(part_name + "_material")
        new_material.diffuse_color = list(part.color)
        obj.data.materials.append(new_material)
        obj.active_material_index = len(obj.data.materials) - 1
    return obj


def add_blender_object_to_scene(obj):
    bpy.context.collection.objects.link(obj)


def add_part_to_scene(part, tolerance=0.1, angular_tolerance=0.1):
    obj = part_to_blender(part, tolerance, angular_tolerance)
    add_blender_object_to_scene(obj)