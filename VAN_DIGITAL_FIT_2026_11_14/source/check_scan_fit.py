from pathlib import Path
import trimesh,numpy as np,json,hashlib
R=Path(__file__).resolve().parents[1];W=R.parent
scan=trimesh.load(W/'analysis/scan_aligned_mm.stl',process=True)
# Clip the measured surface to the full cover region; keep open scan boundaries open.
for origin,normal in [([-24,0,0],[1,0,0]),([367,0,0],[-1,0,0]),([0,-38,0],[0,1,0]),([0,70,0],[0,-1,0]),([0,0,-50],[0,0,1]),([0,0,100],[0,0,-1])]:scan=scan.slice_plane(origin,normal,cap=False)
scan.remove_unreferenced_vertices();scan.export(R/'models/Original_Mounting_Scan_A.stl')
mir=np.eye(4);mir[0,0]=-1;mir[0,3]=343
Bscan=scan.copy();Bscan.apply_transform(mir);Bscan.export(R/'models/Estimated_Mounting_Surface_B_MIRRORED.stl')
report={'scan_source':'Van.objcap/models/Van.usdz via saved metric registration','scan_frame':'analysis/registration.json','source_scan_closed':bool(scan.is_watertight),'scan_triangles':len(scan.faces),'scan_frame_unit':'mm','B_surface':'reflected source scan; NOT an independent opposite-side scan','current_photos':'17 HEIC images dated user-supplied; visual reference only; no scale or camera poses','photos_used_for_geometric_rescaling':False,'assumed_mount_pitch_mm':339.3656,'new_photo_registration':'unmeasured; no calibrated photo-to-3D alignment performed','parts':{}}
np.savez(R/'source/scan_crop.npz',v=scan.vertices,f=scan.faces)
for end in ['Wheel','Bumper']:
 B=trimesh.load(W/'COVER_B_REV3_LIGHTER/assembly'/('Cover_B_'+end+'_Grained.stl'));B.export(R/'models'/('Cover_B_'+end+'_Assembly.stl'))
 # Work in the measured scan frame, reflecting B back to A.
 A=B.copy();A.apply_transform(mir)
 lo=A.bounds[0]-2;hi=A.bounds[1]+2
 verts=scan.vertices;cent=scan.triangles_center
 pts=np.vstack((verts,cent));select=((pts>=lo)&(pts<=hi)).all(axis=1);pts=pts[select]
 inside=np.concatenate([A.contains(pts[i:i+64]) for i in range(0,len(pts),64)]);insidepts=pts[inside]
 print(end,'point checks finished',flush=True)
 # Test every cropped scan triangle edge against the printed-solid surface.
 ed=scan.vertices[scan.edges_unique];a=ed[:,0];b=ed[:,1];L=np.linalg.norm(b-a,axis=1)
 mask=(np.minimum(a,b)<=hi).all(axis=1)&(np.maximum(a,b)>=lo).all(axis=1)&(L>1e-8)
 a=a[mask];b=b[mask];L=L[mask];dirs=(b-a)/L[:,None]
 hits=[]
 tree=A.triangles_tree;triangles=A.triangles
 for j,(p0,p1,ln) in enumerate(zip(a,b,L)):
  loedge=np.minimum(p0,p1)-1e-6;hiedge=np.maximum(p0,p1)+1e-6
  ids=list(tree.intersection(np.r_[loedge,hiedge]))
  if not ids:continue
  t=triangles[ids];e1=t[:,1]-t[:,0];e2=t[:,2]-t[:,0];dr=(p1-p0)/ln
  h=np.cross(np.broadcast_to(dr,e2.shape),e2);det=np.einsum('ij,ij->i',e1,h);good=np.abs(det)>1e-10
  t=t[good];e1=e1[good];e2=e2[good];h=h[good];det=det[good]
  if not len(det):continue
  inv=1/det;sv=p0-t[:,0];u=inv*np.einsum('ij,ij->i',sv,h);q=np.cross(sv,e1);v=inv*(q@dr);along=inv*np.einsum('ij,ij->i',e2,q)
  good=(u>=-1e-7)&(v>=-1e-7)&(u+v<=1+1e-7)&(along>1e-5)&(along<ln-1e-5)
  hits.extend((p0+along[good,None]*dr).tolist())
 print(end,'edge checks finished',flush=True)
 hit=np.unique(np.round(hits,5),axis=0) if hits else np.empty((0,3))
 # Distances are to the open surveyed surface, not a complete vehicle solid.
 # Nearest distances use a bounded representative set to avoid interpreting an open scan as a solid.
 dist=[];distancepts=pts[::max(1,len(pts)//500)]
 for start in range(0,len(distancepts),16):
  _,dd,_=trimesh.proximity.closest_point(A,distancepts[start:start+16]);dist.extend(dd.tolist())
 info={'scan_vertices_and_centroids_tested':len(pts),'scan_samples_inside_cover':int(inside.sum()),'scan_edges_tested':len(a),'unique_scan_edge_cover_surface_crossings':len(hit),'distance_points_tested':len(distancepts),'sampled_surface_distance_min_mm':float(min(dist)) if dist else None,'sampled_surface_distance_percentiles_mm':np.percentile(dist,[1,5,50]).tolist() if dist else None,'inside_points_A':insidepts.tolist(),'crossing_points_A':hit.tolist()}
 report['parts'][end]=info
 if len(hit):
  hb=hit.copy();hb[:,0]=343-hb[:,0];np.save(R/'source'/(end+'_crossings_B.npy'),hb)
 print(end,{k:v for k,v in info.items() if not k.endswith('_A')},flush=True)
report['result']='NO DETECTED SCAN INTERSECTION IN TESTS' if all(not p['scan_samples_inside_cover'] and not p['unique_scan_edge_cover_surface_crossings'] for p in report['parts'].values()) else 'INTERSECTIONS DETECTED - REVIEW BEFORE PRINTING'
report['limits']='Surface/mesh checks only. Scan is partial, B survey is mirrored, bolt centres estimated, real material scale/shrinkage and photo placement are not calibrated. No perfect-fit certification.'
(R/'Fit_Analysis.json').write_text(json.dumps(report,indent=2));print(report['result'])
