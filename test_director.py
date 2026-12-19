"""Run in a fresh Blender factory session with the default cube."""
import bpy
import runpy
from pathlib import Path
from mathutils import Vector

def test():
    api = runpy.run_path(str(Path(__file__).with_name("director.py")))
    s = bpy.context.scene
    assert bpy.app.background and not bpy.data.filepath
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    s.render.fps, s.render.fps_base = 60, 1.
    s.frame_set(8, subframe=.25)
    assert api['cues']({'impact':1.5}, origin=10, source_in=.5, speed=2, mark=True)['impact']==40
    row = api['audit'](['Cube'], [1, 3])[1]
    assert row['center']=='Cube' and s.frame_current==8 and s.frame_subframe==.25
    z, x, y = api['fit'](row['box'])
    c = s.camera.data
    c.lens *= z
    c.shift_x -= x*1080/1920
    c.shift_y -= y
    box = api['audit'](['Cube'], [1])[1]['box']
    assert abs(box[3]-.855)<.001 and box[0]>.1 and box[2]<.88
    path = list(api['arc']((0,0,0),(2,0,0),5,15,1))
    assert path[5][1]==Vector((1,0,1))
    api['grow'](s.objects['Cube'],1,10,15,20)
    s.frame_set(10)
    assert s.objects['Cube'].scale.x==1
    s.frame_set(20)
    assert s.objects['Cube'].scale.x==0
    names = api['sparks'](s.collection,bpy.data.materials.new('Test'),(0,0,0),10,count=3)
    assert len(names)==3
    s.frame_set(60)
    assert all(s.objects[n].scale.x==0 for n in names)
    print('VO Director tests passed')

if __name__ == '__main__':
    test()
