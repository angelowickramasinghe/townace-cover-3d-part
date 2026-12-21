from pathlib import Path
import trimesh,numpy as np,json
R=Path(__file__).resolve().parents[1];W=R.parent
new=trimesh.load(R/'assembly/Cover_B_Bumper_REV8_RIGHT_SCAN_FRAME.stl');old=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/B_Bumper_RIGHT_CANDIDATE_UNVERIFIED.stl');scan=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/RIGHT_SIDE_Original_Scan.stl')
report=json.load(open(R/'Validation.json'))
pts=np.vstack((scan.vertices,scan.triangles_center));mask=((pts>=new.bounds[0]-1)&(pts<=new.bounds[1]+1)).all(1);pts=pts[mask];inside=np.concatenate([new.contains(pts[i:i+32]) for i in range(0,len(pts),32)])
report['scan_points_tested']=len(pts);report['scan_points_inside']=int(inside.sum());print('Point checks',len(pts),int(inside.sum()),flush=True)
# Segment-bounded scan-edge / cover-triangle checks, not unbounded rays.
ed=scan.vertices[scan.edges_unique];a,b=ed[:,0],ed[:,1];L=np.linalg.norm(b-a,axis=1);mask=(np.minimum(a,b)<=new.bounds[1]).all(1)&(np.maximum(a,b)>=new.bounds[0]).all(1)&(L>1e-6);a,b,L=a[mask],b[mask],L[mask];tree=new.triangles_tree;triangles=new.triangles;hits=[]
for p0,p1,ln in zip(a,b,L):
 ids=list(tree.intersection(np.r_[np.minimum(p0,p1)-1e-6,np.maximum(p0,p1)+1e-6]));
 if not ids:continue
 t=triangles[ids];e1=t[:,1]-t[:,0];e2=t[:,2]-t[:,0];dr=(p1-p0)/ln;h=np.cross(np.broadcast_to(dr,e2.shape),e2);det=np.einsum('ij,ij->i',e1,h);g=np.abs(det)>1e-10;t,e1,e2,h,det=t[g],e1[g],e2[g],h[g],det[g]
 if not len(det):continue
 inv=1/det;sv=p0-t[:,0];u=inv*np.einsum('ij,ij->i',sv,h);q=np.cross(sv,e1);v=inv*(q@dr);along=inv*np.einsum('ij,ij->i',e2,q);g=(u>=-1e-7)&(v>=-1e-7)&(u+v<=1+1e-7)&(along>1e-5)&(along<ln-1e-5);hits.extend((p0+along[g,None]*dr).tolist())
report['scan_edges_tested']=len(a);report['scan_edge_surface_crossings']=len(hits);print('Edges',len(a),len(hits),flush=True)
def ov(a,b):
 m=trimesh.boolean.intersection([a,b],engine='manifold');return float(m.volume) if len(m.faces) else 0.
wheel=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/B_Wheel_RIGHT_CANDIDATE_UNVERIFIED.stl');report['wheel_overlap_mm3']=ov(new,wheel)
for k,path in [('front_plate',W/'MODIFIED_ENDER_3_V3_SE/assembly/Join_B_Front.stl'),('floor_plate',W/'MODIFIED_ENDER_3_V3_SE/assembly/Join_B_Floor.stl')]:
 q=trimesh.load(path);q.apply_translation([-3.6344,0,0]);report[k+'_overlap_mm3']=ov(new,q)
cap=trimesh.load(R/'assembly/Cap_B_Bumper_REV8_Assembly.stl');report['new_cap_overlap_mm3']=ov(new,cap)
report['new_cap_watertight']=bool(cap.is_watertight)
# The seam has not been deformed; nearest distances audit actual exported samples.
sel=old.vertices[(old.vertices[:,0]>=153.5)|((old.vertices[:,0]>=133.5)&(old.vertices[:,1]<=30))];_,dist,_=trimesh.proximity.closest_point(new,sel[::max(1,len(sel)//500)])
report['seam_export_sample_max_deviation_mm']=float(max(dist))
assert not inside.any() and not hits,report
assert report['wheel_overlap_mm3']<.01 and report['front_plate_overlap_mm3']<.01 and report['floor_plate_overlap_mm3']<.01 and report['new_cap_overlap_mm3']<.05,report
(R/'Validation.json').write_text(json.dumps(report,indent=2));print('Assembly passed.',flush=True)
