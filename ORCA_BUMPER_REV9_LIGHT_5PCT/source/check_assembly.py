from pathlib import Path
import trimesh,numpy as np,json
R=Path(__file__).resolve().parents[1];W=R.parent
new=trimesh.load(R/'assembly/Cover_B_Bumper_REV9_LIGHT_SCAN_FRAME.stl');old=trimesh.load(W/'COVER_B_BUMPER_REV8_PURPLE_CURVE/assembly/Cover_B_Bumper_REV8_RIGHT_SCAN_FRAME.stl')
report=json.load(open(R/'Geometry_Check.json'))
# Boolean subtraction cannot introduce body or joint collisions. Audit subset explicitly.
added=trimesh.boolean.difference([new,old],engine='manifold');report['added_outside_previous_mm3']=float(added.volume) if len(added.faces) else 0.
# Protected bolt and joint material above the flattened contact plane stays the same.
checks={}
for name,center,size in [('mount',[0,-1.49,35],[32,33,80]),('joint',[148,10,30],[29,55,110])]:
 box=trimesh.creation.box(size);box.apply_translation(center)
 a=trimesh.boolean.intersection([old,box],engine='manifold');b=trimesh.boolean.intersection([new,box],engine='manifold');diff=trimesh.boolean.difference([a,b],engine='manifold');checks[name+'_removed_mm3']=float(diff.volume) if len(diff.faces) else 0.
report['protected_regions']=checks
assert report['added_outside_previous_mm3']<.02 and max(checks.values())<.02,report
(R/'Geometry_Check.json').write_text(json.dumps(report,indent=2));print(report['protected_regions'],report['added_outside_previous_mm3'])
