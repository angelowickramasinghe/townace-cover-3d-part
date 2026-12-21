from pathlib import Path
import zipfile,xml.etree.ElementTree as E,numpy as np,trimesh,json
R=Path(__file__).resolve().parents[1];W=R.parent
with zipfile.ZipFile(R/'Bumper_REV9_Black_PLA_5pct_2wall.3mf') as z:files={n:z.read(n) for n in z.namelist()}
m=trimesh.load(W/'COVER_B_BUMPER_REV8_PURPLE_CURVE/assembly/Cover_B_Bumper_REV8_RIGHT_SCAN_FRAME.stl');flat=trimesh.creation.box([500,200,300]);flat.apply_translation([100,82,50]);m=trimesh.boolean.intersection([m,flat],engine='manifold');T=np.array(json.load(open(R/'Geometry_Check.json'))['scan_to_print_transform']);m.apply_transform(T);center=np.array([110,110,m.bounds[1,2]/2]);m.apply_translation(-center)
ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02';E.register_namespace('',ns);q=lambda n:'{'+ns+'}'+n
p='3D/Objects/Bumper_REV9_LIGHT.model';root=E.fromstring(files[p]);obj=root.find(q('resources')).find(q('object'));mesh=obj.find(q('mesh'));obj.remove(mesh);mesh=E.SubElement(obj,q('mesh'));vs=E.SubElement(mesh,q('vertices'));ts=E.SubElement(mesh,q('triangles'))
for v in m.vertices:E.SubElement(vs,q('vertex'),dict(zip(['x','y','z'],map(lambda t:format(t,'.8g'),v))))
for f in m.faces:E.SubElement(ts,q('triangle'),dict(zip(['v1','v2','v3'],map(str,f))))
files[p]=E.tostring(root,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(R/'source/BASELINE_no_extra_cutouts.3mf','w',zipfile.ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
print('Prepared baseline with same 5%/2-wall settings and local reinforcements.')
