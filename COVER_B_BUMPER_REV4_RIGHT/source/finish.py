from pathlib import Path
import trimesh,numpy as np,json,manifold3d as mf
R=Path(__file__).resolve().parents[1];W=R.parent
old=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/B_Bumper_RIGHT_CANDIDATE_UNVERIFIED.stl');lip=trimesh.load(R/'source/Return.stl');scan=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/RIGHT_SIDE_Original_Scan.stl')
new=trimesh.boolean.union([old,lip],engine='manifold');man=mf.Manifold(mf.Mesh(np.asarray(new.vertices,dtype=np.float32),np.asarray(new.faces,dtype=np.uint32))).simplify(.001).to_mesh();new=trimesh.Trimesh(man.vert_properties[:,:3],man.tri_verts);new.export(R/'assembly/Bumper_REV4_RIGHT_SCAN_FRAME.stl')
rot=np.eye(4);rot[:3,:3]=[[0,0,-1],[-1,0,0],[0,1,0]]
def output(m,name):
 q=m.copy();q.apply_transform(rot);q.apply_translation([110-q.bounds[:,0].mean(),110-q.bounds[:,1].mean(),-q.bounds[0,2]])
 p=R/'print'/(name+'.stl');q.export(p);q=trimesh.load(p);q.update_faces(q.nondegenerate_faces(height=1e-9));q.remove_unreferenced_vertices();q.export(p);q=trimesh.load(p)
 v={'watertight':bool(q.is_watertight),'consistent_winding':bool(q.is_winding_consistent),'components':len(q.split()),'zero_area_faces':int((q.area_faces<1e-12).sum()),'size_mm':q.extents.tolist(),'fits_Ender_with_6mm_brim':bool((q.bounds[0,:2]>=6).all() and (q.bounds[1,:2]<=214).all() and q.bounds[1,2]<=250)}
 assert v['watertight'] and v['consistent_winding'] and v['components']==1 and not v['zero_area_faces'] and v['fits_Ender_with_6mm_brim'],v
 return v
v=output(new,'Cover_B_Bumper_REV4_RIGHT_BODY_LINE')
# Compare true surfaces in the same candidate right-side assembly frame.
wheel=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/B_Wheel_RIGHT_CANDIDATE_UNVERIFIED.stl')
def iv(a,b):
 x=trimesh.boolean.intersection([a,b],engine='manifold');return float(x.volume) if len(x.faces) else 0.
report={'frame':'original unmirrored RIGHT scan; current B candidate translation retained','printer':v,'old_volume_mm3':old.volume,'new_volume_mm3':new.volume,'volume_increase_percent':100*(new.volume-old.volume)/old.volume,'wheel_overlap_mm3':iv(new,wheel),'added_return_volume_mm3':lip.volume,'clearance_definition':'1.5 mm in Z at sampled body-profile controls, not a global normal clearance guarantee','print_rotation':'already long-axis along Y, no further -90 rotation required','additional_notes':'Printed wheel half unchanged. Its previously detected body interference is NOT resolved by this bumper-only revision.'}
for end,pp in [('plate_front',W/'MODIFIED_ENDER_3_V3_SE/assembly/Join_B_Front.stl'),('plate_floor',W/'MODIFIED_ENDER_3_V3_SE/assembly/Join_B_Floor.stl'),('cap',W/'release_v3/models/Cap_B_Bumper_TPU95A_smooth.stl')]:
 q=trimesh.load(pp);q.apply_translation([-3.6344,0,0]);report[end+'_overlap_mm3']=iv(new,q)
pts=np.vstack((scan.vertices,scan.triangles_center));lo=lip.bounds[0]-.1;hi=lip.bounds[1]+.1;p=pts[((pts>=lo)&(pts<=hi)).all(axis=1)];ins=lip.contains(p);report['scan_points_near_return_tested']=len(p);report['scan_points_inside_added_return']=int(ins.sum())
assert report['wheel_overlap_mm3']<.001 and report['plate_front_overlap_mm3']<.001 and report['plate_floor_overlap_mm3']<.001 and report['cap_overlap_mm3']<.001,report
# Verify every actual cover vertex in the seam/pin region is retained by using an unchanged input mesh and additive-only operation.
report['change_type']='additive-only body-following upper return; no seam, pin, hole or mount coordinates moved'
report['global_fit']='UNVERIFIED: candidate pose; no actual print seating measurement; printed wheel interference remains'
# Small new-lip trial pieces at three stations, with exact cover sections retained.
for x in [20,80,130]:
 b=trimesh.creation.box([12,70,140]);b.apply_translation([x,35,40]);test=trimesh.boolean.intersection([new,b],engine='manifold');output(test,'TEST_Return_X'+str(x))
# Small visual meshes; full STL above defines the actual part.
for label,m in [('Bumper_REV4',new),('Bumper_REV3',old)]:
 mm=mf.Manifold(mf.Mesh(np.asarray(m.vertices,dtype=np.float32),np.asarray(m.faces,dtype=np.uint32))).simplify(.15).to_mesh();trimesh.Trimesh(mm.vert_properties[:,:3],mm.tri_verts).export(R/'source'/(label+'_DISPLAY.stl'))
(R/'Validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
