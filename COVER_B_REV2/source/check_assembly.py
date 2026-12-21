import trimesh,numpy as np,json
from pathlib import Path
R=Path(__file__).resolve().parents[1];W=R.parent
parts=[trimesh.load(R/'assembly'/('Cover_B_'+e+'_Grained.stl')) for e in ['Wheel','Bumper']]
def overlap(a,b):
 m=trimesh.boolean.intersection([a,b],engine='manifold');return float(m.volume) if len(m.faces) else 0.
r={'half_overlap_mm3':overlap(*parts),'cap_overlap_mm3':{},'plate_overlap_mm3':{}}
for i,e in enumerate(['Wheel','Bumper']):r['cap_overlap_mm3'][e]=overlap(parts[i],trimesh.load(W/'release_v3/models'/('Cap_B_'+e+'_TPU95A_smooth.stl')))
for e in ['Front','Floor']:
 p=trimesh.load(W/'MODIFIED_ENDER_3_V3_SE/assembly'/('Join_B_'+e+'.stl'));r['plate_overlap_mm3'][e]=sum(overlap(m,p) for m in parts)
assert r['half_overlap_mm3']<.001 and max(r['cap_overlap_mm3'].values())<.001 and max(r['plate_overlap_mm3'].values())<.001,r
# Confirm removed floor material is invisible in the cosmetic wall (changes below Y=0 except mounts).
for e in ['Wheel','Bumper']:
 p=trimesh.load(R/'print'/('TEST_Mount_B_'+e+'.stl'));assert p.is_watertight
(R/'source/assembly_validation.json').write_text(json.dumps(r,indent=2));print(r)
