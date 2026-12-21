from pathlib import Path
from PIL import Image,ImageChops,ImageDraw,ImageFont
import trimesh,numpy as np,json,zipfile,hashlib
R=Path(__file__).resolve().parents[1];W=R.parent
im=Image.open(R/'views/03_REV6_After_Oblique.png').convert('RGB');m=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>25 else 0);b=m.getbbox();crop=im.crop((b[0]-20,b[1]-20,b[2]+20,b[3]+20));crop.save(R/'views/Preview_REV6.png')
# Exact upper-wall contour coupons, 12 mm long along scan X. These are fit samples, not mount tests.
mesh=trimesh.load(R/'assembly/Cover_B_Bumper_REV6_RIGHT_SCAN_FRAME.stl')
from scipy.interpolate import PchipInterpolator
st=np.array(json.load(open(W/'COVER_B_BUMPER_REV4_RIGHT/source/lip_profiles.json'))['stations']);Y=PchipInterpolator(st[:,0],st[:,1])
for x in (50,100):
 top=float(Y(x));box=trimesh.creation.box(extents=[12,10,120]);box.apply_translation([x,top-3,65]);q=trimesh.boolean.intersection([mesh,box],engine='manifold');assert q.is_watertight and len(q.split())==1
 # Put the flat section cut (scan X) on the build plate.
 T=np.eye(4);T[:3,:3]=[[0,0,1],[0,-1,0],[1,0,0]];q.apply_transform(T);q.apply_translation(-q.bounds[0]);q.export(R/'print'/f'TEST_REV6_Upper_Contour_X{x}.stl')
r=json.load(open(R/'Validation.json'));r['geometry']['increase_vs_REV5_percent']=100*(mesh.volume/56484.02784639573-1);r['curve']=json.load(open(R/'source/Fair_Curve_Report.json'));(R/'Validation.json').write_text(json.dumps(r,indent=2))
(R/'READ_ME_FIRST.md').write_text('''# REV6 — smooth right bumper curve

Use `print/Cover_B_Bumper_REV6_SMOOTH.stl` for the new bumper. Open `Van_RIGHT_REV6_SMOOTH_Fit.FCStd` to review it with the original RIGHT-side scan and unchanged wheel-half reference.

## Shape
A degree-5 fair B-spline replaces the short, pinched transition of REV5. Its position, tangent and curvature match the unchanged geometry at scan-frame X=133.5 mm. The existing wall, floor and webs are reshaped inward; no extra top lip or roof is added. The mounting-bearing region Z<=24.5 mm and the joint/pins X>=133.5 mm are preserved before 0.005 mm export simplification. Existing graining is retained. Mesh refinement is 2 mm before deformation and visible display simplification is 0.04 mm.

This broad transition uses 57,402 mm3 model volume: 1.63% above REV5 and 11.13% below REV3. This is a geometric-volume comparison, not measured slicer filament use. The printed wheel half sets the fixed joint depth, so the gap cannot be closed uniformly right to that joint while leaving the printed half unchanged.

## Files
- `print/Cover_B_Bumper_REV6_SMOOTH.stl`: full bumper in print orientation, millimetres, 100% scale.
- `print/Cap_B_Bumper_REV6_TPU95A.stl`: matching flexible cap; do not assume the old contour cap fits. TPU95A is intended for its flexible legs.
- `print/TEST_REV6_Upper_Contour_X50.stl` and X100: 12 mm contour coupons at the labelled scan positions. They are not complete mounting tests.
- `assembly/`: exact scan-coordinate meshes for review, not bed-positioned print jobs.
- `views/`: CAD views and old/new profile comparison.
- `Van_RIGHT_REV6_SMOOTH_Fit.FCStd`: mesh-based FreeCAD review; visible orange REV6, blue printed-wheel reference, grey original unmirrored RIGHT scan. Previous REV5 is hidden. The full-resolution REV6 mesh is also embedded and hidden; show it instead of the display mesh when inspecting exact geometry.

## Checks and limits
The full bumper STL is one watertight component with consistent winding and no zero-area faces. It measures 85.534 x 177.950 x 56.339 mm in its supplied print orientation and fits the Ender 3 V3 SE envelope with a 6 mm brim. There were zero detected intersections in 3,876 scan point and 3,852 scan-edge tests. Solid overlap with wheel reference, both joining plates and new cap was zero. Sampled fixed-joint export deviation was at most 0.0038 mm.

This uses the same candidate pose as REV5: X translation -3.6344 mm in the actual RIGHT scan. The scan is partial and open, and no measured seated-pose confirmation has been supplied. The earlier possible body interference at the already printed wheel half is unresolved. These digital checks do not certify perfect physical fit or bolt-clamping strength. Test the contour samples and seated joint before a complete print.

## Ender 3 V3 SE / black PLA starting setup
The STL already has its long axis along Y, with locating pins towards Y-. Keep its supplied X/Y/Z rotation: 0/0/0, auto-arrange/centre only. No additional quarter turn. Keep the mounting contact surfaces and joint dimensions at 100% scale. Rebuild modifiers and supports on the new geometry; the old Orca wheel project does not contain this bumper. No REV6 G-code or sliced project has been produced.

Use 0.16 mm layers / 0.20 mm first layer; Arachne; 0.42 mm wall widths (retain graining and fit detail), 0.35 mm top width, 0.50 mm sparse infill width. Three walls globally, five top/four bottom layers, monotonic surfaces, ironing off, inner/outer wall order. Eight percent Gyroid globally; five walls/100% local infill at the vehicle mounting tab and five walls/40% Gyroid around the joint. Place those modifiers over the actual tab/plate interfaces, not over the body-contact clearance. Keep necessary solid shells and vertical shell thickness enabled around the loaded tab; review any slicer solid-infill reduction on the cosmetic shell in preview.

Outer walls 50 mm/s at 600 mm/s2, inner walls 120 mm/s, sparse infill 150 mm/s, solid infill 100 mm/s, top 40 mm/s; first-layer wall/infill 25/35 mm/s, travel 200 mm/s, normal acceleration 2500 mm/s2. Overhang speeds 50/35/20 mm/s for 25/50/75 percent; bridge 25 mm/s. Volumetric cap 13 mm3/s takes precedence over requested speeds.

Nozzle 210 C first/205 C subsequent, bed 60 C; fan off for first two layers then 100%, retain bridge cooling. Retraction 0.8 mm at 40 mm/s, Z-hop off. Avoid crossing walls on, 250 mm maximum detour. Keep outer-wall slowdown disabled if available, but retain overhang protection. This is a starting profile, not a substitute for the filament's temperature/flow calibration.

Use a 6 mm outer brim and layer-by-layer print sequence. Paint supports only beneath unbridgeable mounting bridges/pins and downward returns, keeping the grain face and mating surfaces clear where possible. Start with snug supports, 0.20 mm top Z gap and two interface layers. Inspect layer preview before deciding which bridges can print without support; do not blanket-block the entire mounting hole. The part has not been sliced in this task, so support amounts, print time and mass are not verified. PLA heat resistance remains a limitation for vehicle exterior service.
''')
files=[p for p in R.rglob('*') if p.is_file() and p.suffix not in ('.log',) and p.name not in ('show.done',)]
(R/'SHA256SUMS.txt').write_text('\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(R)) for p in sorted(files))+'\n')
with zipfile.ZipFile(W/'COVER_B_BUMPER_REV6_SMOOTH.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in R.rglob('*'):
  if p.is_file() and p.suffix!='.log' and p.name!='show.done':z.write(p,p.relative_to(W))
print('Complete:',r['geometry']['increase_vs_REV5_percent'],'percent vs REV5')
