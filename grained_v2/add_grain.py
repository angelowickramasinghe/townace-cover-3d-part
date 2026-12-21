from pathlib import Path
import numpy as np, trimesh, json
from scipy.spatial import cKDTree
ROOT=Path(__file__).resolve().parent
src=ROOT.parent/'output'
par=json.load(open(src/'design_parameters.json'));stations=np.array(par['stations'])

def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def weight(v,n):
 x,y,z=v.T;top=np.interp(x,stations[:,0],stations[:,1])-9
 w=smooth((x+10)/3)*smooth((353-x)/3)*smooth((y+7)/3)*smooth((top-y)/3)*smooth((n[:,2]-.65)/.2)*smooth((z-33)/6)
 for mx in [0,par['bolt_span']]:w*=smooth((np.hypot(x-mx,y)-12)/3)
 return w
m=trimesh.load(src/'Townace_CR26_Cover.stl',process=True)
# Shared edge refinement: all adjacent faces use the same edge midpoint.
# A centroid fan closes transition faces without T-junctions.
for iteration in range(12):
 v=m.vertices;f=m.faces;w=weight(v,m.vertex_normals)
 e=m.edges_unique;length=np.linalg.norm(v[e[:,1]]-v[e[:,0]],axis=1)
 ef=m.edges_unique_inverse.reshape(-1,3)
 face_ok=weight(m.triangles_center,m.face_normals)>.001
 eligible=np.zeros(len(e),dtype=bool);eligible[ef[face_ok].ravel()]=True
 chosen=(length>.45)&(eligible | (w[e].max(1)>.001))
 ids=np.where(chosen)[0]
 if not len(ids):break
 mids=(v[e[ids,0]]+v[e[ids,1]])/2
 edge_new=np.full(len(e),-1,dtype=int);edge_new[ids]=np.arange(len(v),len(v)+len(ids))
 fm=edge_new[m.edges_unique_inverse].reshape(-1,3)
 changed=np.any(fm>=0,axis=1);faces=f[~changed].tolist();vertices=np.concatenate([v,mids]).tolist()
 for tri,mid in zip(f[changed],fm[changed]):
  count=int((mid>=0).sum())
  if count==3:
   a,b,c=tri;ab,bc,ca=mid;faces.extend([[a,ab,ca],[ab,b,bc],[ca,bc,c],[ab,bc,ca]])
  elif count==1:
   j=int(np.where(mid>=0)[0][0]);a,b,c=np.roll(tri,-j);q=mid[j];faces.extend([[a,q,c],[q,b,c]])
  else:
   j=int(np.where(mid<0)[0][0]);a,b,c=np.roll(tri,-j);ab,bc,ca=np.roll(mid,-j);faces.extend([[a,b,ca],[b,bc,ca],[bc,c,ca]])
 m=trimesh.Trimesh(np.array(vertices),np.array(faces),process=False)
 print(iteration,len(m.vertices),len(m.faces),flush=True)
 assert m.is_watertight
v=m.vertices.copy();w=weight(v,m.vertex_normals);rng=np.random.default_rng(26010)
xx,yy=np.meshgrid(np.arange(-15,360,1.5),np.arange(-12,44,1.5));centres=np.column_stack([xx.ravel(),yy.ravel()])+rng.uniform(-.55,.55,(xx.size,2));tree=cKDTree(centres)
d,ix=tree.query(v[:,:2],k=4);amp=rng.uniform(.7,1.0,len(centres));width=rng.uniform(.35,.65,len(centres))
relief=.25*np.max(amp[ix]*np.exp(-.5*(d/width[ix])**2),axis=1)*w
m.vertices[:,2]+=relief
m.export(ROOT/'Townace_CR26_Grained_PROTOTYPE.stl')
np.savez_compressed(ROOT/'grain_audit.npz',base_vertices=v,displacement_z=relief,faces=m.faces)
report={'grain':'seeded irregular pebble relief, physical mesh geometry','maximum_relief_mm':float(relief.max()),'nominal_pitch_mm':1.5,'modified_vertices':int((relief>0).sum()),'vertices':len(m.vertices),'faces':len(m.faces),'watertight':bool(m.is_watertight),'winding_consistent':bool(m.is_winding_consistent),'components':len(m.split()),'volume_mm3':float(m.volume),'bounds_mm':m.extents.tolist(),'minimum_triangle_area_mm2':float(m.area_faces.min()),'fitting_surfaces_displaced':False,'max_edge_target_mm':.45,'status':'PROTOTYPE — physical fit and printer setup not verified'}
json.dump(report,open(ROOT/'grain_validation.json','w'),indent=2);print(json.dumps(report,indent=2))
# A small independent grain sample avoids committing to the full cover for finish approval.
g=trimesh.creation.box([40,25,3]);g.apply_translation([0,0,-1.5]);
# Use the same grain formula on a regularly tessellated top sheet, plus closed bottom/sides.
nx,ny=101,64;xs=np.linspace(-20,20,nx);ys=np.linspace(-12.5,12.5,ny);xx,yy=np.meshgrid(xs,ys);verts=np.column_stack([xx.ravel(),yy.ravel(),np.zeros(xx.size)]);d,ix=tree.query(verts[:,:2]+[180,10],k=4);h=.25*np.max(amp[ix]*np.exp(-.5*(d/width[ix])**2),axis=1);h*=smooth((20-np.abs(verts[:,0]))/2)*smooth((12.5-np.abs(verts[:,1]))/2);verts[:,2]=3+h
faces=[]
for j in range(ny-1):
 for i in range(nx-1):
  a=j*nx+i;b=a+1;c=a+nx;d=c+1;faces.extend([[a,b,d],[a,d,c]])
ring=list(range(nx))+[j*nx+nx-1 for j in range(1,ny)]+list(range((ny-1)*nx+nx-2,(ny-1)*nx-1,-1))+[j*nx for j in range(ny-2,0,-1)]
verts=verts.tolist();bottom=[]
for k in ring:bottom.append(len(verts));verts.append([verts[k][0],verts[k][1],0])
ci=len(verts);verts.append([0,0,0])
for j,a in enumerate(ring):
 b=ring[(j+1)%len(ring)];c=bottom[j];d=bottom[(j+1)%len(ring)];faces.extend([[a,c,d],[a,d,b],[ci,d,c]])
g=trimesh.Trimesh(verts,faces,process=True);assert g.is_watertight;g.export(ROOT/'Grain_Sample_40x25mm.stl')
