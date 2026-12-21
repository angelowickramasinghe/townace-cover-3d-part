from pathlib import Path
import trimesh,numpy as np,json,shutil
R=Path(__file__).resolve().parents[1];W=R.parent
report={'printer_build_mm':[220,220,250],'brim_mm':8,'parts':{},'assembly':{}}
def box(lo,hi):
 lo=np.array(lo);hi=np.array(hi);b=trimesh.creation.box(hi-lo);b.apply_translation((lo+hi)/2);return b
def boolean(op,meshes):return getattr(trimesh.boolean,op)(meshes,engine='manifold')
def norm(m,mode='Y'):
 q=m.copy()
 if mode=='Y':
  t=np.eye(4);t[:3,:3]=[[1,0,0],[0,0,-1],[0,1,0]];q.apply_transform(t)
 q.apply_translation([110-q.bounds[:,0].mean(),110-q.bounds[:,1].mean(),-q.bounds[0,2]])
 return q

def output(m,name,mode='Y'):
 p=R/'print'/(name+'.stl');q=norm(m,mode);q.export(p);q=trimesh.load(p,process=True)
 rec={'size_mm':q.extents.tolist(),'bounds_mm':q.bounds.tolist(),'watertight':bool(q.is_watertight),'consistent_winding':bool(q.is_winding_consistent),'components':len(q.split()),'zero_area_faces':int((q.area_faces<1e-12).sum()),'volume_mm3':float(q.volume),'fits_with_8mm_brim':bool((q.bounds[0,:2]>=8-1e-4).all() and (q.bounds[1,:2]<=212+1e-4).all() and q.bounds[1,2]<=250)}
 assert rec['watertight'] and rec['consistent_winding'] and rec['components']==1 and rec['zero_area_faces']==0 and rec['volume_mm3']>0 and rec['fits_with_8mm_brim'],(name,rec)
 report['parts'][p.name]=rec
A=trimesh.load(W/'release_v3/models/Cover_A_Grained.stl');cut=trimesh.load(R/'source/Joint_Cutters.stl')
m=boolean('difference',[A,cut]);seam=185.;gap=.3
halves={'Wheel':boolean('intersection',[m,box([-20,-70,-60],[seam-gap/2,80,120])]),'Bumper':boolean('intersection',[m,box([seam+gap/2,-70,-60],[380,80,120])])}
reflection=np.eye(4);reflection[0,0]=-1;reflection[0,3]=343
for end,q in halves.items():
 for side in ['A','B']:
  h=q.copy()
  if side=='B':h.apply_transform(reflection)
  name='Cover_'+side+'_'+end+'_PETG';h.export(R/'assembly'/(name+'.stl'));output(h,name)
  test=boolean('intersection',[q,box([160,-70,-60],[210,80,120])])
  if side=='B':test.apply_transform(reflection)
  output(test,'Joint_Test_'+side+'_'+end+'_PETG')
for p in sorted((R/'assembly').glob('Join_*.stl')):output(trimesh.load(p),p.stem+'_PETG')
for p in sorted((R/'assembly').glob('Gauge_*.stl')):output(trimesh.load(p),p.stem+'_PETG','Z')
for p in sorted((W/'release_v3/print').glob('*.stl')):
 if p.name.startswith(('Cap_','Fit_','Grain_')):output(trimesh.load(p),p.stem,'Z')
# New plate-to-scan sampling, Side A only; the mesh is a partial scan, not a closed envelope.
scan=trimesh.load(W/'analysis/scan_aligned_mm.stl');pts=np.vstack((scan.vertices,scan.triangles_center));sel=pts[(pts[:,0]>160)&(pts[:,0]<210)]
report['scan_sample']={'points_near_joint':len(sel),'side':'A only','inside_new_plates':{}}
for p in sorted((R/'assembly').glob('Join_A_*.stl')):
 mm=trimesh.load(p);inside=mm.contains(sel);report['scan_sample']['inside_new_plates'][p.stem]=int(inside.sum())
report['assembly']={'original_length_mm':371.,'length_after_assembly_mm':371.,'seam_gap_mm':.3,'side_B':'mirrored, not independently scanned','joining_hardware_per_cover':'8 x M3 bolts, washers and nuts; initial bolt length 16 mm, verify clearances','physical_fit':'unverified','slicer_validation':'mesh and bed bounds checked; no G-code or physical print generated'}
(R/'source/print_validation.json').write_text(json.dumps(report,indent=2));print('Validated',len(report['parts']),'print STLs');print(report['scan_sample'])
