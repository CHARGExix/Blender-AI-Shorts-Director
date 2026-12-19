"""Run with Blender factory startup in background mode only."""
import bpy
import json
import runpy
import tempfile
import wave
from pathlib import Path

def test():
    s = bpy.context.scene
    assert bpy.app.background and not bpy.data.filepath
    folder = Path(__file__).resolve().parent
    api = runpy.run_path(str(folder/"production.py"))
    examples = folder.parent/"examples"
    read, brief = api["plans"]["read"], api["plans"]["brief"]
    assert "Running broad jump" in brief(read(examples/"jump.json"))
    plan = read(examples/"zipper.json")
    assert "## Bring these\nNone." in brief(plan)
    assert "Cube" in api["inventory"]()["objects"]
    with tempfile.TemporaryDirectory() as td:
        path = Path(td)/"plan.json"
        wav = Path(td)/"sound.wav"
        with wave.open(str(wav),"wb") as out:
            out.setparams((1,2,16000,0,"NONE","NONE"))
            out.writeframes(bytes(6*16000*2))
        s.render.fps, s.render.fps_base = 30,1.
        plan["timing"] = "verified"
        path.write_text(json.dumps(plan))
        for _ in range(2):
            result = api["setup"](path,wav,vertical=True)
            assert result["starts"]==[1,61,151] and s.frame_end==180
        assert len(s.timeline_markers)==3 and len(s.sequence_editor.strips_all)==1
        cam = api["camera"]([(1,(0,-8,1),(0,0,0),40),(180,(3,-6,2),(0,0,0),50)],True)
        assert s.camera == cam
        audit = runpy.run_path(str(folder/"director.py"))["audit"]
        assert all(r["center"]=="Cube" for r in audit(["Cube"],[1,90,180]).values())
        for strip in list(s.sequence_editor.strips):
            s.sequence_editor.strips.remove(strip)
    print("VO production tests passed")

if __name__=="__main__":
    test()
