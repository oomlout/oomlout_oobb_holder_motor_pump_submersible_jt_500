"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_holder_motor_pump_submersible_jt_500"


def arrange(**kwargs):
    from mathutils import Matrix
    def installed(file, factor, transform=Matrix.Identity(4), subset=None):
        with bpy.data.libraries.load(str(file),link=False) as (src,dst):
            dst.scenes = [subset or src.scenes[0]]
        origin=dst.scenes[0]
        bpy.context.window.scene=origin
        bpy.context.view_layer.update()
        poses = [(item,item.matrix_world.copy()) for item in origin.objects]
        bpy.context.window.scene=scene
        for item,pose in poses:
            if item.type!="MESH" or item.hide_render or "floor" in item.name.lower():
                continue
            clone=item.copy()
            clone.parent=None
            scene.collection.objects.link(clone)
            clone.matrix_world=transform @ Matrix.Scale(factor,4) @ pose
        bpy.data.scenes.remove(origin)
    installed(ROOT/"presentation/scenes/jt500_holder.blend",100,subset="holder_with_pump")
    bench(282,-1,pad=False)
    cable("Outlet hose","blue",[(0,24,108.9),(0,24,126),(17,24,145),(58,24,145),(133,24,118),(230,24,76)],6.1)
    disc("Hose collar","steel",(0,24,111),7.4,7,bevel=.65)
    cable("Pump lead","black",[(0,6,105),(-3,6,128),(-29,-5,133),(-54,-5,98),(-74,22,12),(-99,32,4),(-135,36,4),(-245,40,4)],2.4)
    camera(303,(0,8,72),(.73,-1.55,.65))
