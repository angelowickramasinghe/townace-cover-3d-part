from pathlib import Path
from PIL import Image,ImageChops
import numpy as np,json,trimesh,zipfile,hashlib
from scipy.interpolate import PchipInterpolator
R=Path(__file__).resolve().parents[1];W=R.parent
for name,out in [('03_REV8_After_Oblique.png','Preview_REV8.png'),('05_REV8_Closeup.png','Closeup_REV8.png')]:
 p=R/'views'/name
 if not p.exists():continue
 im=Image.open(p).convert('RGB');mask=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>25 else 0);b=mask.getbbox();b=(max(0,b[0]-20),max(0,b[1]-20),min(im.width,b[2]+20),min(im.height,b[3]+20));im.crop(b).save(R/'views'/out)
r=json.load(open(R/'Validation.json'));r['curve']=json.load(open(R/'source/Curve_Report.json'));r['geometry']['reduction_vs_REV7_percent']=100*(57242.88070738996-r['geometry']['new_volume_mm3'])/57242.88070738996
(R/'Validation.json').write_text(json.dumps(r,indent=2))
# Upper wall coupons at the largest change and transition into the fixed joining bay.
m=trimesh.load(R/'assembly/Cover_B_Bumper_REV8_RIGHT_SCAN_FRAME.stl');st=np.array(json.load(open(W/'COVER_B_BUMPER_REV4_RIGHT/source/lip_profiles.json'))['stations']);Y=PchipInterpolator(st[:,0],st[:,1])
for x in [105.,130.]:
 top=float(Y(x));box=trimesh.creation.box(extents=[12,10,120]);box.apply_translation([x,top-3,65]);q=trimesh.boolean.intersection([m,box],engine='manifold');assert q.is_watertight and len(q.split())==1
 T=np.eye(4);T[:3,:3]=[[0,0,1],[0,-1,0],[1,0,0]];q.apply_transform(T);q.apply_translation(-q.bounds[0]);q.export(R/'print'/f'TEST_REV8_Upper_Contour_X{int(x)}.stl')
(R/'READ_ME_FIRST.md').write_text('''# REV8 — curve reshaped toward your purple guide

Current printable bumper: `print/Cover_B_Bumper_REV8_PURPLE_CURVE.stl`.
Current FreeCAD review: `Van_RIGHT_REV8_PURPLE_CURVE_Fit.FCStd`.

## What changed
The upper outer curve follows a smooth interpretation of the purple line in your annotated screenshot. The middle moves inward by up to 8.98 mm relative to REV7. The change extends from scan X=35 to 153.5 mm and matches position, tangent and curvature at both ends. This reshapes the existing wall; no added top lip. Existing graining is retained.

The screenshot is an approximate design guide, not a dimensioned physical measurement. Its projection was estimated from six unchanged joining-hole landmarks, with a 1.5 mm directional allowance from the marked edge to the designed outer-wall profile. The final degree-5 curve is constrained by the scan and unchanged joint. It smooths the hand-drawn wiggles instead of reproducing them as bumps.

## Mounts and joint protection
The original mounting-bearing material at Z<=24.5 mm is fixed. Up to X=110 the floor and webs follow the changed depth. Across X=110..133.5 the deformation fades out of the lower joining bay. At X>=133.5, all material at Y<=30 mm remains unchanged; only the free upper wall moves. This protects the existing joining plate and bolt contact region. At X>=153.5 the complete joint rim is unchanged. The already printed wheel-half reference is not modified. Before export the protected geometry is exact; the subsequent mesh simplification tolerance is 0.005 mm.

## Files
- `print/Cover_B_Bumper_REV8_PURPLE_CURVE.stl`: full bumper already oriented for the Ender 3 V3 SE; millimetres, 100%.
- `print/Cap_B_Bumper_REV8_TPU95A.stl`: matching flexible cap.
- `print/TEST_REV8_Upper_Contour_X105.stl` and X130: 12 mm upper-wall coupons near the maximum change and protected joint transition. These are contour samples, not structural mounting tests.
- `assembly/`: full-resolution scan-coordinate meshes for digital review, not print-bed orientation.
- `Van_RIGHT_REV8_PURPLE_CURVE_Fit.FCStd`: mesh-based FreeCAD assembly. Orange=REV8, blue=unchanged wheel-half reference, grey=actual original unmirrored RIGHT scan. Previous REV7 and full-resolution new mesh are embedded but hidden. Display mesh tolerance is 0.04 mm; print mesh tolerance is 0.005 mm.
- `views/Profile_Comparison.png`: previous curve, new curve, approximate purple trace and scanned body reference.

## Results and limits
The full bumper is one watertight component, consistently wound, with no zero-area faces, and fits the Ender 220 x 220 x 250 mm build envelope including a 6 mm brim. Zero intersections were detected in 3,876 scan-point and 3,852 scan-edge checks. Solid overlap with the wheel-half reference, both joining plates and cap is zero. See Validation.json for exact dimensions and recorded deviations.

The solid model is approximately 56,885 mm3, 0.62% less than REV7 and 11.93% less than REV3. Actual filament use depends on slicing.

This retains the earlier candidate pose (X translation -3.6344 mm) in the actual right-side scan. The scan is partial and open. The printed wheel half's fully seated pose and earlier potential interference remain unverified. Digital checks do not certify perfect vehicle fit, print shrinkage, bolt-tightening strength or heat resistance. Check the contour samples and the seated joint before a complete print.

## Printing
Keep the supplied orientation and 100% scale; long axis is already along printer Y and locating pins face Y-. No extra 90-degree rotation. The existing black PLA trial profile remains a starting point: 0.16/0.20 mm layers, Arachne, 0.42 mm walls, 0.35 mm top lines, 3 walls, 8% Gyroid, 5 top/4 bottom layers, 6 mm brim. Add local five-wall/100% reinforcement at the vehicle mounting tab, five-wall/40% at the joining bay. Preserve loaded solid shells. This revision changes the free upper wall near the seam, so regenerate supports and inspect the bridge, pin and wall-transition layers. No new Orca project, sliced preview, G-code, print time or filament mass has been produced. Earlier engineering drawings have not been revised for this new contour. The detailed starting profile remains in the separate REV6 folder; previous projects do not automatically load REV8. The flexible cap is intended for TPU95A. PLA's heat limits still matter for vehicle exterior use.
''')
assert (R/'source/native_verified.txt').exists(),'Native review must match current STL before packaging'
assert not (R/'source/show.error').exists(),'Resolve native review error first'
(R/'SHA256SUMS.txt').write_text('\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(R)) for p in sorted(R.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.txt' and p.suffix not in ('.log','.FCStd1','.FCBak') and p.name!='show.done')+'\n')
with zipfile.ZipFile(W/'COVER_B_BUMPER_REV8_PURPLE_CURVE.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file() and p.suffix not in ('.log','.FCStd1','.FCBak') and p.name!='show.done':z.write(p,p.relative_to(W))
with zipfile.ZipFile(W/'COVER_B_BUMPER_REV8_PURPLE_CURVE.zip') as z:assert z.testzip() is None
print('Complete; digital checks and package verified.')
