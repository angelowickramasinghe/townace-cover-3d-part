from pathlib import Path
import trimesh,numpy as np,json,shutil
from scipy.spatial import ConvexHull
ROOT=Path(__file__).resolve().parents[1];(ROOT/'print').mkdir(exist_ok=True)
report={'parts':{},'bed_footprints':{},'mirror_check':{}}
for p in sorted((ROOT/'models').glob('*.stl')):
 m=trimesh.load(p,process=True)
 item={'watertight':bool(m.is_watertight),'winding_consistent':bool(m.is_winding_consistent),'components':len(m.split()),'zero_area_faces':int((m.area_faces<1e-12).sum()),'volume_mm3':float(m.volume),'size_mm':m.extents.tolist()}
 assert item['watertight'] and item['winding_consistent'] and item['components']==1 and item['zero_area_faces']==0,(p.name,item)
 report['parts'][p.name]=item
 if '350mm_Bed' in p.name:
  side=p.name.split('_')[1];h=ConvexHull(m.vertices[:,:2]);report['bed_footprints'][side]={'hull_xy':m.vertices[h.vertices,:2].tolist(),'bounds':m.bounds.tolist(),'size_with_8mm_brim_xy':(m.extents[:2]+16).tolist(),'fits_350_with_brim':bool((m.bounds[0,:2]-8>=0).all() and (m.bounds[1,:2]+8<=350).all())};shutil.copy2(p,ROOT/'print'/p.name)
 if p.name.startswith('Cap_'):
  # Rotate 180 degrees about X so the contoured head points downward and legs upward.
  t=np.diag([1.,-1.,-1.,1.]);m.apply_transform(t);m.apply_translation(-m.bounds[0]);out=ROOT/'print'/p.name.replace('_smooth.stl','_Print.stl');m.export(out)
  assert m.is_watertight
for p in sorted((ROOT/'tests').glob('*.stl')):
 m=trimesh.load(p);assert m.is_watertight and m.is_winding_consistent
 report['parts'][p.name]={'watertight':True,'winding_consistent':True,'components':len(m.split()),'size_mm':m.extents.tolist()}
 if p.name.startswith('Fit_'):
  # Same upward source Y orientation as full cover, normalized to the bed.
  t=np.eye(4);t[:3,:3]=[[1,0,0],[0,0,-1],[0,1,0]];m.apply_transform(t);m.apply_translation(-m.bounds[0]);m.export(ROOT/'print'/p.name)
A=trimesh.load(ROOT/'models/Cover_A_Grained.stl');B=trimesh.load(ROOT/'models/Cover_B_Grained.stl')
# Exported floats are checked geometrically via KD-tree, not vertex order.
from scipy.spatial import cKDTree
v=A.vertices.copy();v[:,0]=343-v[:,0];dist,_=cKDTree(B.vertices).query(v)
report['mirror_check']={'max_vertex_deviation_mm':float(dist.max()),'volume_difference_mm3':abs(A.volume-B.volume),'same_triangles':len(A.faces)==len(B.faces)}
json.dump(report,open(ROOT/'source/mesh_validation.json','w'),indent=2)
print('Validated',len(report['parts']),'STLs. Mirror max error',dist.max())
