from pathlib import Path
from PIL import Image,ImageChops
import numpy as np,json,trimesh,zipfile,hashlib
from scipy.interpolate import BSpline,PchipInterpolator
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];W=R.parent
im=Image.open(R/'views/03_REV7_After_Oblique.png').convert('RGB');mask=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>25 else 0);b=mask.getbbox();im.crop((b[0]-20,b[1]-20,b[2]+20,b[3]+20)).save(R/'views/Preview_REV7.png')
data=np.load(R/'source/fair_curve.npz');C=BSpline(data['knots'],data['coeff'],int(data['degree']));st=np.array(json.load(open(W/'COVER_B_BUMPER_REV4_RIGHT/source/lip_profiles.json'))['stations']);body=PchipInterpolator(st[:,0],st[:,3]);F=PchipInterpolator(st[:,0],st[:,2]);Y=PchipInterpolator(st[:,0],st[:,1])
x=np.linspace(35,133.5,3000);t=(x-35)/98.5;delta=4*64*t**3*(1-t)**3;z=C(x)-delta
fig,ax=plt.subplots(figsize=(9,4));ax.plot(x,C(x),color='#607e9e',lw=2,label='Previous REV6');ax.plot(x,z,color='#ed720a',lw=2.5,label='New REV7 — farther inward');ax.plot(x,body(x),color='#999999',lw=1.2,label='Scanned body reference');peak=84.25;top=float(C(peak));ax.annotate('',xy=(peak,top-4),xytext=(peak,top),arrowprops={'arrowstyle':'<->','color':'#222222'});ax.text(peak+2,top-2,'4 mm inward',va='center');ax.set(xlabel='Along bumper (mm)',ylabel='Outward distance (mm)',title='Requested area pulled inward; joint stays in place');ax.grid(alpha=.15);ax.legend();fig.tight_layout();fig.savefig(R/'views/Inward_Change.png',dpi=170)
r=json.load(open(R/'Validation.json'));r['requested_inward_correction']={'maximum_mm':4.,'peak_X_mm':84.25,'zero_at_X_mm':[35.,133.5],'continuity':'position, slope and curvature continuous (C2)','minimum_outer_profile_body_separation_in_changed_band_mm':float(np.min(z-body(x))),'reduction_vs_REV6_percent':100*(57402.009284044885-r['geometry']['new_volume_mm3'])/57402.009284044885}
# The depth map must remain monotone and leave protected mounting material fixed.
d=F(x)-z;minscale=float(np.min(1-d/np.maximum(F(x)-32.5,1)));assert minscale>0;r['requested_inward_correction']['minimum_depth_map_scale']=minscale
(R/'Validation.json').write_text(json.dumps(r,indent=2))
mesh=trimesh.load(R/'assembly/Cover_B_Bumper_REV7_RIGHT_SCAN_FRAME.stl')
for station in (50.,84.25,100.):
 top=float(Y(station));box=trimesh.creation.box(extents=[12,10,120]);box.apply_translation([station,top-3,65]);q=trimesh.boolean.intersection([mesh,box],engine='manifold');assert q.is_watertight and len(q.split())==1
 T=np.eye(4);T[:3,:3]=[[0,0,1],[0,-1,0],[1,0,0]];q.apply_transform(T);q.apply_translation(-q.bounds[0]);q.export(R/'print'/('TEST_REV7_Contour_X'+str(station).replace('.','_')+'.stl'))
(R/'READ_ME_FIRST.md').write_text('''# REV7 — requested centre area pulled inward

Use `print/Cover_B_Bumper_REV7_INWARD.stl` as the current bumper. The previous revisions are preserved separately.

The broad outer-curve section is moved inward by up to 4 mm relative to REV6. The change peaks at scan X=84.25 mm and fades smoothly to zero at X=35 and 133.5 mm, with continuous position, slope and curvature at both ends. No added top lip. The floor and webs follow the shortened depth. Mount-bearing material at scan Z<=24.5 mm and the seam, joining plates and pins at X>=133.5 mm remain fixed before 0.005 mm mesh simplification. Printed wheel-half geometry is unchanged. Existing graining is retained.

The actual design-profile clearance is checked against the original RIGHT scan. The top outer edge stays at least 5.49 mm outside the sampled body profile over the changed band; the nominal 3 mm wall leaves about 2.49 mm of design depth clearance there. This is a directional profile check in the candidate pose, not a complete closest-distance or physical-fit guarantee.

## Files
- `Van_RIGHT_REV7_INWARD_Fit.FCStd`: FreeCAD review assembly; orange=new bumper, blue=unchanged wheel reference, grey=actual unmirrored RIGHT scan. Previous REV6 and exact new mesh are hidden. Toggle exact new mesh on instead of the display mesh for full resolution.
- `print/Cover_B_Bumper_REV7_INWARD.stl`: new bumper in print coordinates.
- `print/Cap_B_Bumper_REV7_TPU95A.stl`: matching flexible cap.
- `print/TEST_REV7_Contour_X84_25.stl`: small upper-wall contour coupon at the maximum inward change. X50 and X100 coupons also included. These are contour samples, not full mounting tests.
- `assembly/`: full-resolution scan-coordinate meshes; not print-bed orientations.
- `views/Inward_Change.png`: old/new profile comparison.

## Verification
One watertight bumper component, consistent winding, no zero-area faces. Size in print orientation: 85.136 x 177.950 x 56.339 mm; fits the Ender 3 V3 SE with 6 mm brim. Zero detected intersections in 3,876 scan point and 3,852 scan-edge checks. Zero solid overlap with the wheel-half reference, both joining plates and cap. Sampled fixed-joint export deviation below 0.0042 mm.

Solid-model volume is 57,243 mm3: about 0.28% below REV6 and 11.38% below REV3. Slicer filament use depends on shells, infill and supports.

The same candidate alignment is retained (X translation -3.6344 mm in the actual RIGHT scan). The scan is partial/open. The seated position and earlier possible interference of the already printed wheel half remain unresolved. Digital checks do not certify perfect vehicle fit, print shrinkage, heat resistance or bolt-clamping strength. Check the peak contour coupon against the seated assembly before a full print.

## Printing
Keep the supplied STL at 100% in mm, X/Y/Z rotation 0/0/0. Its long axis is already along printer Y and locating pins point toward Y-. No extra quarter turn. Use the existing black PLA trial profile: 0.16 mm layers, 0.20 mm first, Arachne, 0.42 mm wall widths, 0.35 mm top width, three walls, 8% Gyroid globally, five top/four bottom layers, six-millimetre brim. Use local five-wall/100% reinforcement at the vehicle mounting tab and five-wall/40% at the seam. Keep loaded mounting shells intact. Keep 0.8 mm retraction at 40 mm/s, Z-hop off, 205 C nozzle/210 C first layer and 60 C bed, maximum 13 mm3/s. Rebuild modifiers/supports on the current geometry and inspect every supported bridge and pin in preview. TPU95A is intended for the flexible cap. No new Orca project or G-code has been generated; old projects do not automatically update to this STL. The detailed starting profile from REV6 remains available in its separate folder.
''')
(R/'SHA256SUMS.txt').write_text('\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(R)) for p in sorted(R.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.txt' and p.suffix!='.log' and p.name!='show.done')+'\n')
with zipfile.ZipFile(W/'COVER_B_BUMPER_REV7_INWARD.zip','w',zipfile.ZIP_DEFLATED) as archive:
 for p in sorted(R.rglob('*')):
  if p.is_file() and p.suffix!='.log' and p.name!='show.done':archive.write(p,p.relative_to(W))
with zipfile.ZipFile(W/'COVER_B_BUMPER_REV7_INWARD.zip') as archive:assert archive.testzip() is None
assert (R/'source/show.done').exists()
print('Package verified; peak inward change 4 mm; minimum positive depth map scale:',minscale)
