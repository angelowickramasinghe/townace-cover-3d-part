from pathlib import Path
import json,numpy as np,trimesh,manifold3d as mf
from shapely.geometry import Polygon,box
R=Path(__file__).resolve().parents[1];W=R.parent
old=trimesh.load(W/'COVER_B_BUMPER_REV8_PURPLE_CURVE/assembly/Cover_B_Bumper_REV8_RIGHT_SCAN_FRAME.stl')
sec=old.section([0,1,0],[0,-16.5,0]);polys=[Polygon(p[:,[0,2]]) for p in sec.discrete if len(p)>3];outer=max(polys,key=lambda p:p.area)
margin=outer.buffer(-7,join_style='round')
cut_polys=[];cut_mesh=[]
for x0,x1 in [(20.3656,47.3656),(61.3656,108.3656)]:
 poly=margin.intersection(box(x0,20,x1,100)).buffer(-1.5,join_style='round').buffer(1.5,join_style='round')
 assert poly.is_valid and poly.geom_type=='Polygon'
 cut_polys.append(poly)
 man=mf.CrossSection([np.array(poly.exterior.coords[:-1],dtype=float)],mf.FillRule.NonZero).extrude(10.)
 mm=man.to_mesh();q=trimesh.Trimesh(mm.vert_properties[:,:3],mm.tri_verts)
 T=np.eye(4);T[:3,:3]=[[1,0,0],[0,0,1],[0,1,0]];T[:3,3]=[0,-24.8,0];q.apply_transform(T);cut_mesh.append(q)
new=trimesh.boolean.difference([old,*cut_mesh],engine='manifold')
# Remove only texture projecting below the existing Y=-18 bottom face, for a flat first layer.
flat=trimesh.creation.box([500,200,300]);flat.apply_translation([100,82,50])
new=trimesh.boolean.intersection([new,flat],engine='manifold')
assert new.is_watertight and new.is_winding_consistent and len(new.split())==1 and not (new.area_faces<1e-12).any()
new.export(R/'assembly/Cover_B_Bumper_REV9_LIGHT_SCAN_FRAME.stl')
T=np.eye(4);T[:3,:3]=[[0,0,1],[1,0,0],[0,1,0]]
q=new.copy();q.apply_transform(T);shift=np.array([110-q.bounds[:,0].mean(),110-q.bounds[:,1].mean(),-q.bounds[0,2]]);T[:3,3]=shift;q=new.copy();q.apply_transform(T);q.export(R/'print/Cover_B_Bumper_REV9_LIGHT.stl')
assert (q.bounds[0,:2]>=6).all() and (q.bounds[1,:2]<=214).all() and q.bounds[1,2]<=250
report={'mesh':{'watertight':bool(new.is_watertight),'consistent_winding':bool(new.is_winding_consistent),'components':len(new.split()),'zero_area_triangles':int((new.area_faces<1e-12).sum()),'print_size_mm':q.extents.tolist(),'fits_with_6mm_brim':True},'floor_cutouts':{'count_enlarged':2,'7mm_border_at_section_Y_mm':-16.5,'corner_radius_mm':1.5,'cut_Y_mm':[-24.8,-14.8],'cut_X_ranges_mm':[[20.3656,47.3656],[61.3656,108.3656]],'previous_model_volume_mm3':float(old.volume),'new_model_volume_mm3':float(new.volume),'removed_model_volume_mm3':float(old.volume-new.volume),'solid_volume_reduction_percent':float(100*(old.volume-new.volume)/old.volume),'flat_bed_plane_scan_Y_mm':-18,'print_rotation_from_REV8_Z_deg':180,'protected':'Purple-profile curve and functional mount/joint features retained. Two opening tools avoid X<=16 and X>=133.5. Only texture below Y=-18 is shaved for flat bed contact.'},'scan_to_print_transform':T.tolist()}
(R/'Geometry_Check.json').write_text(json.dumps(report,indent=2));(R/'source/Cut_Polygons.json').write_text(json.dumps([list(p.exterior.coords) for p in cut_polys]))
# Display mesh, with exact STL retained separately.
man=mf.Manifold(mf.Mesh(np.asarray(new.vertices,dtype=np.float32),np.asarray(new.faces,dtype=np.uint32))).simplify(.04).to_mesh();trimesh.Trimesh(man.vert_properties[:,:3],man.tri_verts).export(R/'source/REV9_DISPLAY.stl')
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(11,5));
for path in sec.discrete:ax.plot(path[:,0],path[:,2],color='#888888',lw=1)
for p in cut_polys:
 a=np.array(p.exterior.coords);ax.fill(a[:,0],a[:,1],color='#d28d38',alpha=.5)
newsec=new.section([0,1,0],[0,-16.5,0])
for path in newsec.discrete:ax.plot(path[:,0],path[:,2],color='#ee710d',lw=1)
ax.set(aspect='equal',xlabel='Along bumper X (mm)',ylabel='Depth Z (mm)',title='Two enlarged bottom-plate openings — orange is revised outline');ax.grid(alpha=.15);fig.tight_layout();fig.savefig(R/'views/Bottom_Cutouts.png',dpi=150)
print(report)
