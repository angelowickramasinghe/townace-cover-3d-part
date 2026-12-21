from pathlib import Path
import trimesh,numpy as np,json,shutil
R=Path(__file__).resolve().parents[1];W=R.parent;report={}
def load(n):return trimesh.load(R/'source'/(n+'.stl'),process=True)
def boolean(op,ms):return getattr(trimesh.boolean,op)(ms,engine='manifold')
def box(lo,hi):
 lo=np.array(lo);hi=np.array(hi);m=trimesh.creation.box(hi-lo);m.apply_translation((lo+hi)/2);return m
mirror=np.eye(4);mirror[0,0]=-1;mirror[0,3]=343
rot=np.eye(4);rot[:3,:3]=[[1,0,0],[0,0,-1],[0,1,0]]
def export(m,n,orient=True):
 q=m.copy()
 if orient:q.apply_transform(rot)
 q.apply_translation([110-q.bounds[:,0].mean(),110-q.bounds[:,1].mean(),-q.bounds[0,2]])
 p=R/'print'/(n+'.stl');q.export(p);q=trimesh.load(p,process=True)
 q.merge_vertices(digits_vertex=5);q.update_faces(q.nondegenerate_faces(height=1e-6));q.update_faces(q.unique_faces());q.remove_unreferenced_vertices();q.export(p);q=trimesh.load(p,process=True)
 v={'size_mm':q.extents.tolist(),'volume_mm3':float(q.volume),'watertight':bool(q.is_watertight),'consistent_winding':bool(q.is_winding_consistent),'components':len(q.split()),'zero_area_faces':int((q.area_faces<1e-12).sum()),'fits_Ender_with_8mm_brim':bool((q.bounds[0,:2]>=8-.001).all() and (q.bounds[1,:2]<=212+.001).all() and q.extents[2]<250)}
 assert v['watertight'] and v['consistent_winding'] and v['components']==1 and v['zero_area_faces']==0 and v['fits_Ender_with_8mm_brim'],(n,v)
 report[n]=v
mount=load('Mount_Additions');windows=load('Floor_Windows');parts={};oldvol=0
for end in ['Wheel','Bumper']:
 old=trimesh.load(W/'MODIFIED_ENDER_3_V3_SE/assembly'/('Cover_A_'+end+'_PETG.stl'));oldvol+=old.volume
 lo,hi=([-20,-60,-40],[184.85,80,120]) if end=='Wheel' else ([185.15,-60,-40],[380,80,120])
 localmount=boolean('intersection',[mount,box(lo,hi)])
 m=boolean('difference',[boolean('union',[old,localmount]),windows])
 m=boolean('union',[m,load(end+'_Additions')])
 if end=='Wheel':m=boolean('difference',[m,load('Sockets')])
 m.apply_transform(mirror);parts[end]=m;m.export(R/'assembly'/('Cover_B_'+end+'_Grained.stl'));export(m,'Cover_B_'+end+'_REV3_PETG')
 # full cross-section samples, in actual side B coordinates
 test=boolean('intersection',[m,box([132,-60,-40],[186,80,120])]);export(test,'TEST_Seam_B_'+end)
 bounds=([319,-60,-40],[360,80,120]) if end=='Wheel' else ([-20,-60,-40],[26,80,120])
 test=boolean('intersection',[m,box(*bounds)]);export(test,'TEST_Mount_B_'+end)
for name in ['Join_B_Front_PETG','Join_B_Floor_PETG','Cap_B_Wheel_TPU95A_Print','Cap_B_Bumper_TPU95A_Print']:
 export(trimesh.load(W/'MODIFIED_ENDER_3_V3_SE/print'/(name+'.stl')),name,False)
report['comparison']={'old_cover_pair_volume_mm3':oldvol,'new_cover_pair_volume_mm3':sum(m.volume for m in parts.values()),'net_material_reduction_percent':100*(oldvol-sum(m.volume for m in parts.values()))/oldvol}
prev=json.load(open(W/'COVER_B_REV2/source/mesh_validation.json'))['comparison']['new_cover_pair_volume_mm3']
report['comparison']['reduction_vs_REV2_percent']=100*(prev-sum(m.volume for m in parts.values()))/prev
# Test only new geometry against Side A scan, since B scan is unavailable.
scan=trimesh.load(W/'analysis/scan_aligned_mm.stl');pts=np.vstack((scan.vertices,scan.triangles_center))
add=boolean('difference',[boolean('union',[mount,load('Wheel_Additions'),load('Bumper_Additions')]),trimesh.load(W/'release_v3/models/Cover_A_Grained.stl')])
inside=add.contains(pts);report['scan_sampling']={'new_material_contains_side_A_scan_points':int(inside.sum()),'note':'B is mirrored; sampled A comparison does not establish B clearance'}
(R/'source/mesh_validation.json').write_text(json.dumps(report,indent=2));print(report['comparison']);print(report['scan_sampling'])
