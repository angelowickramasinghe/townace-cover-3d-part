from pathlib import Path
import zipfile,json,xml.etree.ElementTree as E,numpy as np,trimesh,uuid
R=Path(__file__).resolve().parents[1];W=R.parent;BASE=W/'ORCA_BUMPER_REV9_LIGHT_5PCT'
with zipfile.ZipFile(BASE/'Bumper_REV9_Black_PLA_5pct_2wall.3mf') as z:files={n:z.read(n) for n in z.namelist()}
s=json.loads(files['Metadata/project_settings.config'])
overrides={'sparse_infill_pattern':'rectilinear','sparse_infill_density':'5%','wall_loops':'2','top_shell_layers':'3','top_shell_thickness':'0.48','bottom_shell_layers':'3','bottom_shell_thickness':'0','print_settings_id':'REV10 Black PLA - 5pct Rectilinear 2 walls - focused reinforcement'}
s.update(overrides);files['Metadata/project_settings.config']=json.dumps(s,indent=2).encode();(R/'Overrides.json').write_text(json.dumps(overrides,indent=2))
ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02';pn='http://schemas.microsoft.com/3dmanufacturing/production/2015/06';E.register_namespace('',ns);E.register_namespace('p',pn);q=lambda x:'{'+ns+'}'+x
root=E.fromstring(files['3D/3dmodel.model']);comp=root.find(q('resources')).find(q('object')).find(q('components'));meshpath=comp[0].get('{'+pn+'}path').lstrip('/');sub=E.fromstring(files[meshpath]);res=sub.find(q('resources'))
for ob in list(res):
 if ob.get('id')!='1':res.remove(ob)
for c in list(comp)[1:]:comp.remove(c)
cfg=E.fromstring(files['Metadata/model_settings.config']);ob=cfg.find('object');ob.find("metadata[@key='name']").set('value','Bumper REV10 - 5pct Rectilinear - focused reinforcement')
for part in list(ob.findall('part')):
 if part.get('id')!='1':ob.remove(part)
T=np.array(json.load(open(BASE/'Geometry_Check.json'))['scan_to_print_transform']);item=root.find(q('build')).find(q('item'));center=np.array(list(map(float,item.get('transform').split()))[9:]);mods=[]
# Concentrate high density at the bolt-bearing tab. Thin side webs receive additional walls separately.
specs=[('MOUNT bearing - 5walls solid',[-15,-18,14.5],[15,12,26],5,100),('MOUNT left rib - 4walls 35pct',[-14.8,-15,26],[-10.2,12,50],4,35),('MOUNT right rib - 4walls 35pct',[10.2,-15,26],[14.8,12,50],4,35),('JOINT floor bolt pads - 4walls solid',[135.5,-18,-12],[149.3,-11,12],4,100),('JOINT front lower bolt pad - 4walls solid',[135.5,2,57],[149.3,14,73],4,100),('JOINT front upper bolt pad - 4walls solid',[135.5,16,57],[149.3,28,73],4,100),('PIN lower boss - 4walls 35pct',[143,-16,23],[161,-4,33],4,35),('PIN upper boss - 4walls 35pct',[143,-16,35],[161,-4,45],4,35)]
for id,(name,lo,hi,walls,infill) in enumerate(specs,3):
 lo=np.array(lo,float);hi=np.array(hi,float);m=trimesh.creation.box(hi-lo);m.apply_translation((lo+hi)/2);m.apply_transform(T);bc=m.bounds.mean(0);bs=m.extents;m.apply_translation(-center)
 o=E.SubElement(res,q('object'),{'id':str(id),'type':'model','{'+pn+'}UUID':str(uuid.uuid4())});me=E.SubElement(o,q('mesh'));vs=E.SubElement(me,q('vertices'));ts=E.SubElement(me,q('triangles'))
 for v in m.vertices:E.SubElement(vs,q('vertex'),dict(zip(['x','y','z'],map(str,v))))
 for f in m.faces:E.SubElement(ts,q('triangle'),dict(zip(['v1','v2','v3'],map(str,f))))
 E.SubElement(comp,q('component'),{'{'+pn+'}path':'/'+meshpath,'objectid':str(id),'{'+pn+'}UUID':str(uuid.uuid4()),'transform':'1 0 0 0 1 0 0 0 1 0 0 0'})
 part=E.SubElement(ob,'part',{'id':str(id),'subtype':'modifier_part'});opts={'wall_loops':str(walls),'sparse_infill_density':str(infill)+'%','sparse_infill_pattern':'rectilinear','ensure_vertical_shell_thickness':'ensure_all','detect_narrow_internal_solid_infill':'1'}
 for k,v in {'name':name,'matrix':'1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1',**opts}.items():E.SubElement(part,'metadata',{'key':k,'value':v})
 mods.append({'name':name,'bed_center_mm':bc.tolist(),'bed_size_mm':bs.tolist(),'scan_bounds_mm':[lo.tolist(),hi.tolist()],'settings':opts})
files[meshpath]=E.tostring(sub,encoding='utf-8',xml_declaration=True);files['3D/3dmodel.model']=E.tostring(root,encoding='utf-8',xml_declaration=True);files['Metadata/model_settings.config']=E.tostring(cfg,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(R/'source/Test_C_Focused.3mf','w',zipfile.ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
(R/'Modifiers.json').write_text(json.dumps(mods,indent=2));print('Rectilinear variant prepared; mount bearing, side webs, bolt pads and pins have focused reinforcement.')
