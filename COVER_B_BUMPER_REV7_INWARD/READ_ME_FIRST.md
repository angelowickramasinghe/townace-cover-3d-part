# REV7 — requested centre area pulled inward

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
