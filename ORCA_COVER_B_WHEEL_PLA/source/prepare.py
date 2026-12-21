from pathlib import Path
import zipfile,json,xml.etree.ElementTree as E,uuid,trimesh,numpy as np
R=Path(__file__).resolve().parents[1];W=R.parent
base=W/'COVER_B_REV3_LIGHTER/print/Wheel_Base_Orca.3mf'
with zipfile.ZipFile(base) as z:files={n:z.read(n) for n in z.namelist()}
s=json.loads(files['Metadata/project_settings.config'])
overrides={'layer_height':'0.16','initial_layer_print_height':'0.2','line_width':'0.42','inner_wall_line_width':'0.42','outer_wall_line_width':'0.42','top_surface_line_width':'0.35','sparse_infill_line_width':'0.5','initial_layer_line_width':'0.45','wall_loops':'3','wall_sequence':'inner wall/outer wall','top_shell_layers':'5','top_shell_thickness':'0.8','bottom_shell_layers':'4','bottom_shell_thickness':'0','top_surface_pattern':'monotonicline','bottom_surface_pattern':'monotonicline','ironing_type':'no ironing','sparse_infill_density':'8%','sparse_infill_pattern':'gyroid','detect_narrow_internal_solid_infill':'0','ensure_vertical_shell_thickness':'none','elefant_foot_compensation':'0.15','xy_hole_compensation':'0','xy_contour_compensation':'0','seam_position':'rear','seam_slope_type':'none','has_scarf_joint_seam':'0','initial_layer_speed':'25','initial_layer_infill_speed':'35','outer_wall_speed':'50','inner_wall_speed':'130','sparse_infill_speed':'160','internal_solid_infill_speed':'100','top_surface_speed':'40','small_perimeter_speed':'30','overhang_1_4_speed':'50','overhang_2_4_speed':'35','overhang_3_4_speed':'20','overhang_4_4_speed':'15','bridge_speed':'25','internal_bridge_speed':'100%','travel_speed':'200','default_acceleration':'2500','outer_wall_acceleration':'600','top_surface_acceleration':'600','initial_layer_acceleration':'500','enable_support':'1','support_type':'normal(auto)','support_style':'snug','support_threshold_angle':'45','support_on_build_plate_only':'0','support_top_z_distance':'0.2','support_interface_top_layers':'2','support_interface_pattern':'rectilinear','support_object_xy_distance':'0.35','support_base_pattern_spacing':'3','independent_support_layer_height':'1','brim_type':'outer_only','brim_width':'6','brim_object_gap':'0.1','reduce_crossing_wall':'1','max_travel_detour_distance':'200','print_sequence':'by layer','skirt_loops':'0','filament_colour':['#171717'],'filament_max_volumetric_speed':['13'],'nozzle_temperature':['205'],'nozzle_temperature_initial_layer':['210'],'hot_plate_temp':['60'],'hot_plate_temp_initial_layer':['60'],'textured_plate_temp':['60'],'textured_plate_temp_initial_layer':['60'],'close_fan_the_first_x_layers':['2'],'full_fan_speed_layer':['3'],'fan_min_speed':['100'],'fan_max_speed':['100'],'overhang_fan_speed':['100'],'dont_slow_down_outer_wall':['1'],'slow_down_layer_time':['8'],'slow_down_min_speed':['20'],'retraction_length':['0.8'],'retraction_speed':['40'],'deretraction_speed':['30'],'z_hop':['0'],'filament_retraction_length':['0.8'],'filament_retraction_speed':['40'],'filament_deretraction_speed':['30'],'filament_z_hop':['0'],'additional_cooling_fan_speed':['0']}
unknown=set(overrides)-set(s);print('Keys absent in saved full preset:',unknown)
assert not unknown,unknown
s.update(overrides);s['print_settings_id']='Cover B Wheel - Black PLA 0.16 - 8pct local reinforced';s['filament_settings_id']=['Cover B Black PLA trial 205C 13mm3s']
files['Metadata/project_settings.config']=json.dumps(s,indent=2).encode();(R/'Applied_Settings.json').write_text(json.dumps(overrides,indent=2))
ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02';pns='http://schemas.microsoft.com/3dmanufacturing/production/2015/06';bns='http://schemas.bambulab.com/package/2021'
E.register_namespace('',ns);E.register_namespace('p',pns);E.register_namespace('BambuStudio',bns)
q=lambda n:'{'+ns+'}'+n
root=E.fromstring(files['3D/3dmodel.model']);item=root.find(q('build')).find(q('item'));item.set('transform','0 -1 0 1 0 0 0 0 1 110 110 29.2182007');item.set('printable','1')
comp=root.find(q('resources')).find(q('object')).find(q('components'));path=comp[0].get('{'+pns+'}path');objpath=path.lstrip('/')
objroot=E.fromstring(files[objpath]);res=objroot.find(q('resources'))
settings=E.fromstring(files['Metadata/model_settings.config']);o=settings.find('object');o.find("metadata[@key='name']").set('value','Cover B Wheel - PLA low infill')
mods=[(3,'MOUNT - 5 walls 100 percent',[102.0854378,25.575,16.4364014],[45,30,34],'modifier_part',{'wall_loops':'5','sparse_infill_density':'100%','sparse_infill_pattern':'rectilinear'}),(4,'SEAM - 5 walls 40 percent',[105.5854378,199.5,24.7182007],[86,19.85,49.4364014],'modifier_part',{'wall_loops':'5','sparse_infill_density':'40%','sparse_infill_pattern':'gyroid'}),(5,'BLOCKER - small mounting slot',[118.5854378,24.575,18.4364014],[10,13,6.5],'support_blocker',{}),(6,'BLOCKER - socket bore region',[100.5854378,205.875,8.4364014],[18,8,4],'support_blocker',{})]
for id,name,center,size,sub,opts in mods:
 # Convert requested bed-space boxes back into the object's unrotated local coordinates.
 cx,cy,cz=center;local=[110-cy,cx-110,cz-29.2182007];dx,dy,dz=size
 mesh=trimesh.creation.box([dy,dx,dz]);mesh.apply_translation(local)
 ob=E.SubElement(res,q('object'),{'id':str(id),'type':'model','{'+pns+'}UUID':str(uuid.uuid4())});me=E.SubElement(ob,q('mesh'));vs=E.SubElement(me,q('vertices'));ts=E.SubElement(me,q('triangles'))
 for v in mesh.vertices:E.SubElement(vs,q('vertex'),dict(zip(['x','y','z'],map(str,v))))
 for f in mesh.faces:E.SubElement(ts,q('triangle'),dict(zip(['v1','v2','v3'],map(str,f))))
 E.SubElement(comp,q('component'),{'{'+pns+'}path':path,'objectid':str(id),'{'+pns+'}UUID':str(uuid.uuid4()),'transform':'1 0 0 0 1 0 0 0 1 0 0 0'})
 part=E.SubElement(o,'part',{'id':str(id),'subtype':sub})
 for k,v in {'name':name,'matrix':'1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1',**opts}.items():E.SubElement(part,'metadata',{'key':k,'value':v})
for el in settings.findall('assemble/assemble_item'):el.set('transform','0 -1 0 1 0 0 0 0 1 0 0 29.21820068359375')
files['3D/3dmodel.model']=E.tostring(root,encoding='utf-8',xml_declaration=True);files[objpath]=E.tostring(objroot,encoding='utf-8',xml_declaration=True);files['Metadata/model_settings.config']=E.tostring(settings,encoding='utf-8',xml_declaration=True)
# Old images describe the unconfigured import. Orca regenerates them when saving the project.
with zipfile.ZipFile(R/'Cover_B_Wheel_Black_PLA_8pct.3mf','w',zipfile.ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
(R/'Modifiers.json').write_text(json.dumps(mods,indent=2));print('Created configured project.')
