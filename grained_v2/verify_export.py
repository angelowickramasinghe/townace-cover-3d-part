import trimesh,json,numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
m=trimesh.load(root/'Townace_CR26_Grained_PROTOTYPE.stl',process=True)
r={'export_reloaded':True,'watertight':bool(m.is_watertight),'winding_consistent':bool(m.is_winding_consistent),'components':len(m.split()),'vertices':len(m.vertices),'faces':len(m.faces),'zero_area_faces':int((m.area_faces<1e-12).sum()),'volume_mm3':float(m.volume),'bounds_mm':m.extents.tolist()}
json.dump(r,open(root/'export_validation.json','w'),indent=2);print(r)
