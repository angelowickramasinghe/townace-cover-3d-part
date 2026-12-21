from pathlib import Path
import zipfile,json,xml.etree.ElementTree as E,uuid,trimesh,numpy as np
from PIL import Image
R=Path(__file__).resolve().parents[1];W=R.parent
with zipfile.ZipFile(W/'ORCA_COVER_B_WHEEL_PLA/Cover_B_Wheel_Black_PLA_8pct.3mf') as z:files={n:z.read(n) for n in z.namelist()}
s=json.loads(files['Metadata/project_settings.config']);overrides=json.load(open(W/'ORCA_COVER_B_WHEEL_PLA/Applied_Settings.json'))
overrides.update({'wall_loops':'2','sparse_infill_density':'5%','seam_position':'aligned_back','max_travel_detour_distance':'250','inner_wall_speed':'120','sparse_infill_speed':'150','support_interface_pattern':'concentric','print_settings_id':'REV9 Bumper - Black PLA 0.16 - 5pct 2 walls local reinforcement','filament_settings_id':['Black PLA 205C - 13mm3s - Ender3V3SE'],'support_on_build_plate_only':'0'})
assert not (set(overrides)-set(s)),set(overrides)-set(s)
s.update(overrides);files['Metadata/project_settings.config']=json.dumps(s,indent=2).encode();(R/'Applied_Settings.json').write_text(json.dumps(overrides,indent=2))
ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02';pns='http://schemas.microsoft.com/3dmanufacturing/production/2015/06'
E.register_namespace('',ns);E.register_namespace('p',pns);q=lambda n:'{'+ns+'}'+n
root=E.fromstring(files['3D/3dmodel.model']);res=root.find(q('resources'));parent=res.find(q('object'));comp=parent.find(q('components'));oldpath=comp[0].get('{'+pns+'}path').lstrip('/');newpath='3D/Objects/Bumper_REV9_LIGHT.model';sub=E.Element(q('model'),{'unit':'millimeter'});subres=E.SubElement(sub,q('resources'))
geom=json.load(open(R/'Geometry_Check.json'));T=np.array(geom['scan_to_print_transform']);m=trimesh.load(R/'print/Cover_B_Bumper_REV9_LIGHT.stl');center=np.array([110.,110.,m.bounds[1,2]/2]);m.apply_translation(-center)
for c in list(comp):comp.remove(c)
settings=E.fromstring(files['Metadata/model_settings.config']);o=settings.find('object')
for p in list(o.findall('part')):o.remove(p)
o.find("metadata[@key='name']").set('value','Bumper REV9 - 5pct 2wall reinforced')
mods=[]
def add(id,name,mesh,subtype,opts):
 ob=E.SubElement(subres,q('object'),{'id':str(id),'type':'model','{'+pns+'}UUID':str(uuid.uuid4())});me=E.SubElement(ob,q('mesh'));vs=E.SubElement(me,q('vertices'));ts=E.SubElement(me,q('triangles'))
 for v in mesh.vertices:E.SubElement(vs,q('vertex'),dict(zip(['x','y','z'],map(lambda t:format(t,'.8g'),v))))
 for f in mesh.faces:E.SubElement(ts,q('triangle'),dict(zip(['v1','v2','v3'],map(str,f))))
 E.SubElement(comp,q('component'),{'{'+pns+'}path':'/'+newpath,'objectid':str(id),'{'+pns+'}UUID':str(uuid.uuid4()),'transform':'1 0 0 0 1 0 0 0 1 0 0 0'})
 p=E.SubElement(o,'part',{'id':str(id),'subtype':subtype})
 meta={'name':name,'matrix':'1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1',**opts}
 if subtype=='normal_part':meta.update({'source_file':name,'source_object_id':'0','source_volume_id':'0','source_offset_x':str(center[0]),'source_offset_y':str(center[1]),'source_offset_z':str(center[2])})
 for k,v in meta.items():E.SubElement(p,'metadata',{'key':k,'value':v})
add(1,'Cover_B_Bumper_REV9_LIGHT.stl',m,'normal_part',{})
for id,name,lower,upper,opts in [(3,'MOUNT - 5 walls 100pct',[-17,-18,13],[17,15,50],{'wall_loops':'5','sparse_infill_density':'100%','sparse_infill_pattern':'rectilinear','ensure_vertical_shell_thickness':'ensure_all','detect_narrow_internal_solid_infill':'1'}),(4,'JOINT - 4 walls 35pct',[133.5,-18,-16],[161,28,72],{'wall_loops':'4','sparse_infill_density':'35%','sparse_infill_pattern':'gyroid','ensure_vertical_shell_thickness':'ensure_all','detect_narrow_internal_solid_infill':'1'})]:
 lower=np.array(lower,float);upper=np.array(upper,float);box=trimesh.creation.box(upper-lower);box.apply_translation((upper+lower)/2);box.apply_transform(T);bedcenter=box.bounds.mean(0);bedsize=box.extents;box.apply_translation(-center);add(id,name,box,'modifier_part',opts);mods.append({'name':name,'scan_bounds_mm':[lower.tolist(),upper.tolist()],'bed_center_mm':bedcenter.tolist(),'bed_size_mm':bedsize.tolist(),'settings':opts})
item=root.find(q('build')).find(q('item'));item.set('transform','1 0 0 0 1 0 0 0 1 '+' '.join(map(str,center)));item.set('printable','1')
for e in settings.findall('assemble/assemble_item'):e.set('transform','1 0 0 0 1 0 0 0 1 0 0 '+str(center[2]))
files['3D/_rels/3dmodel.model.rels']=files['3D/_rels/3dmodel.model.rels'].replace(oldpath.encode(),newpath.encode());files.pop(oldpath,None);files[newpath]=E.tostring(sub,encoding='utf-8',xml_declaration=True);files['3D/3dmodel.model']=E.tostring(root,encoding='utf-8',xml_declaration=True);files['Metadata/model_settings.config']=E.tostring(settings,encoding='utf-8',xml_declaration=True)
# Replace old wheel screenshots with a preview of this exact bumper geometry.
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
mm=trimesh.load(R/'source/REV9_DISPLAY.stl');mm.apply_transform(T)
fig=plt.figure(figsize=(7,6));ax=fig.add_subplot(projection='3d',proj_type='ortho');ax.add_collection3d(Poly3DCollection(mm.triangles,facecolor='#343434',edgecolor='none',linewidth=0));ax.plot([0,220,220,0,0],[0,0,220,220,0],[0]*5,color='#8a8a8a',lw=.7);ax.set(xlim=(0,220),ylim=(0,220),zlim=(0,110));ax.set_box_aspect([220,220,110]);ax.view_init(30,-65);ax.set_axis_off();fig.tight_layout(pad=0);p=R/'views/Bed_Orientation.png';fig.savefig(p,dpi=130,facecolor='white');plt.close(fig)
for n in list(files):
 if n.startswith('Metadata/') and n.endswith('.png'):
  import io
  im=Image.open(p);im.thumbnail((512,512));buf=io.BytesIO();im.save(buf,format='PNG');files[n]=buf.getvalue()
with zipfile.ZipFile(R/'Bumper_REV9_Black_PLA_5pct_2wall.3mf','w',zipfile.ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
(R/'Modifiers.json').write_text(json.dumps(mods,indent=2));print('Orca project prepared, modifiers:',mods)
