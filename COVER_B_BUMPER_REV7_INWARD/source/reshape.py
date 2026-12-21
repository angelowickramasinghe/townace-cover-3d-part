from pathlib import Path
import trimesh,numpy as np,json,manifold3d as mf
from scipy.interpolate import PchipInterpolator
R=Path(__file__).resolve().parents[1];W=R.parent
p=json.load(open(W/'COVER_B_BUMPER_REV4_RIGHT/source/lip_profiles.json'));st=np.array(p['stations'])
F=PchipInterpolator(st[:,0],st[:,2],extrapolate=True);body=PchipInterpolator(st[:,0],st[:,3],extrapolate=True)
# Target top outer edge = surveyed top body envelope + 2 mm clearance + nominal 3 mm wall.
# B retains the candidate X=-3.6344 mm alignment in the original RIGHT scan frame.
data=np.load(R/'source/fair_curve.npz')
from scipy.interpolate import BSpline
base_fair=BSpline(data['knots'],data['coeff'],int(data['degree']))
def inward_bump(x):
 t=np.clip((np.asarray(x)-35.)/(133.5-35.),0,1)
 return 4.*64.*t**3*(1-t)**3
def fair(x):
 return base_fair(x)-inward_bump(x)
def displacement(x):
 x=np.asarray(x);return np.where(x<133.5,np.maximum(F(x)-fair(np.clip(x,-18,133.5)),0),0)

def warp(mesh):
 m=mesh.copy();v=m.vertices.copy();x=v[:,0];z=v[:,2];f=F(x);d=displacement(x)
 blend=np.clip((z-24.5)/np.maximum(f-8-24.5,1.),0,1)
 v[:,2]-=d*blend;m.vertices=v;return m
old=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/B_Bumper_RIGHT_CANDIDATE_UNVERIFIED.stl')
# Subdivide long faces only near the map's depth transition so geometry does not bridge across it.
# The full grain surface is already finely triangulated.
# Shared-edge subdivision retains a watertight mesh.
from trimesh.remesh import subdivide
m=old.copy()
for iteration in range(5):
 vs=m.vertices[m.faces];x=vs[:,:,0];z=vs[:,:,2];edge=np.linalg.norm(vs-np.roll(vs,1,axis=1),axis=2).max(axis=1)
 select=(edge>5)&(x.min(1)<134)&(z.max(1)>24)&(z.min(1)<F(x.mean(1))-6)
 if not select.any():break
 # Global selective subdivision can cause T-junctions; use manifold refinement before warp instead below.
 break
# Refine via Manifold shared-edge subdivision, then simplify within 0.02 mm after warp.
man=mf.Manifold(mf.Mesh(np.asarray(old.vertices,dtype=np.float32),np.asarray(old.faces,dtype=np.uint32)))
ref=man.refine_to_length(2.).to_mesh();old_ref=trimesh.Trimesh(ref.vert_properties[:,:3],ref.tri_verts)
new=warp(old_ref)
newman=mf.Manifold(mf.Mesh(np.asarray(new.vertices,dtype=np.float32),np.asarray(new.faces,dtype=np.uint32)));assert newman.status()==mf.Error.NoError,newman.status()
out=newman.simplify(.005).to_mesh();new=trimesh.Trimesh(out.vert_properties[:,:3],out.tri_verts)
new.export(R/'assembly/Cover_B_Bumper_REV7_RIGHT_SCAN_FRAME.stl')
rot=np.eye(4);rot[:3,:3]=[[0,0,-1],[-1,0,0],[0,1,0]]
report={}
def export(m,name):
 q=m.copy();q.apply_transform(rot);q.apply_translation([110-q.bounds[:,0].mean(),110-q.bounds[:,1].mean(),-q.bounds[0,2]]);path=R/'print'/(name+'.stl');q.export(path);q=trimesh.load(path)
 val={'size_mm':q.extents.tolist(),'watertight':bool(q.is_watertight),'consistent_winding':bool(q.is_winding_consistent),'components':len(q.split()),'zero_area_faces':int((q.area_faces<1e-12).sum()),'fits_Ender_with_6mm_brim':bool((q.bounds[0,:2]>=6).all() and (q.bounds[1,:2]<=214).all() and q.bounds[1,2]<=250)}
 assert val['watertight'] and val['consistent_winding'] and val['components']==1 and not val['zero_area_faces'] and val['fits_Ender_with_6mm_brim'],(name,val)
 report[name]=val
export(new,'Cover_B_Bumper_REV7_INWARD')
# Cap head must follow the changed face contour. Preserve its XY opening and flexure shape through the same map.
cap=trimesh.load(W/'release_v3/models/Cap_B_Bumper_TPU95A_smooth.stl');cap.apply_translation([-3.6344,0,0]);capnew=warp(cap);capnew.export(R/'assembly/Cap_B_Bumper_REV7_Assembly.stl')
# Cap print orientation: head down / legs up, source Z points down.
c=capnew.copy();c.apply_transform(np.diag([1.,-1.,-1.,1.]));c.apply_translation(-c.bounds[0]);c.export(R/'print/Cap_B_Bumper_REV7_TPU95A.stl')
# Display meshes retain the changed contour within 0.15 mm.
for label,q in [('NEW_REV7',new),('OLD_REV3',old)]:
 man=mf.Manifold(mf.Mesh(np.asarray(q.vertices,dtype=np.float32),np.asarray(q.faces,dtype=np.uint32))).simplify(.04).to_mesh();trimesh.Trimesh(man.vert_properties[:,:3],man.tri_verts).export(R/'source'/(label+'_DISPLAY.stl'))
report['geometry']={'change':'REV6 fair silhouette pulled inward by a smooth 4 mm C2 bump across X=35..133.5; no top addition','target_top_edge':'REV6 outer silhouette minus 4*64*t^3*(1-t)^3, t=(X-35)/98.5 clipped 0..1; fixed C2 joint','max_inward_change_mm':float(displacement(np.linspace(-17.6344,133.5,2000)).max()),'fair_profile_X_mm':[-18,133.5],'preserved_region':'Z<=24.5 mm (mount bearing surfaces); all X>=133.5 mm (seam, joining plate, pins)','original_volume_mm3':old.volume,'new_volume_mm3':new.volume,'reduction_percent':100*(old.volume-new.volume)/old.volume,'mesh_simplification_mm':.005,'frame':'original unmirrored right-side scan; prior B candidate translation retained','physical_fit':'not verified; existing printed wheel interference unchanged'}
rows=[]
for x in np.linspace(-12,153.7,100):rows.append([float(x),float(F(x)),float(body(x)),float(displacement(x)),float(F(x)-displacement(x))])
(R/'source/Profile_Change.json').write_text(json.dumps({'columns':['X','old_top_Z','scan_body_Z','inward_move','new_top_Z'],'stations':rows},indent=2));(R/'Validation.json').write_text(json.dumps(report,indent=2));print(report['geometry'])
