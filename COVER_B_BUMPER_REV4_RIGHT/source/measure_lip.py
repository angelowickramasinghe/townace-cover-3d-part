from pathlib import Path
import trimesh,numpy as np,json
from scipy.interpolate import PchipInterpolator
R=Path(__file__).resolve().parents[1];W=R.parent
b=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/B_Bumper_RIGHT_CANDIDATE_UNVERIFIED.stl');scan=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/RIGHT_SIDE_Original_Scan.stl')
rows=[]
for x in np.r_[np.arange(-12,152,4),153.7]:
 sec=b.section([1,0,0],[x,0,0]);vs=sec.vertices;top=float(vs[:,1].max());F=float(vs[np.abs(vs[:,1]-top)<.025,2].max())
 ori=np.array([[xx,y,120] for xx in [x-.75,x,x+.75] for y in [top,top-1.2,top-2.4]])
 loc,ri,_=scan.ray.intersects_location(ori,np.tile([0,0,-1],(len(ori),1)),multiple_hits=True)
 hits=loc[(loc[:,2]>0)&(loc[:,2]<F)]
 body=float(hits[:,2].max()) if len(hits) else None
 rows.append([float(x),top,F,body])
print(rows)
# Use measured outer surface across the lip height. Preserve a conservative 1.5 mm minimum Z clearance at profile controls.
valid=[r for r in rows if r[3] is not None];assert len(valid)>35
interp=PchipInterpolator([r[0] for r in valid],[r[3] for r in valid],extrapolate=True)
for r in rows:r[3]=float(interp(r[0])) if r[3] is None else r[3]
json.dump({'coordinate_frame':'original RIGHT scan','lip_thickness_Y_mm':2.4,'design_body_Z_clearance_mm':1.5,'lip_end_to_seam_mm':154.2156-153.7,'columns':['X','top_Y','old_top_outer_Z','body_max_Z'],'stations':rows},open(R/'source/lip_profiles.json','w'),indent=2)
