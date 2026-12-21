# COVER B ONLY — revision 2, 7 November 2026

This revision changes BOTH Cover B halves. Cover A, ORIGINAL and the previous Ender package are untouched. Do not mix a revision-2 B half with an older B half: the new locating features require the matching revision-2 pair.

## Files to print
- print/Cover_B_Wheel_REV2_PETG.stl — socket half.
- print/Cover_B_Bumper_REV2_PETG.stl — tapered-pin half.
- First print TEST_Mount_B_Wheel, TEST_Mount_B_Bumper, TEST_Seam_B_Wheel and TEST_Seam_B_Bumper.
- Existing Join_B_Front, Join_B_Floor and the two B caps remain compatible geometrically. Copies are included; there is no need to reprint undamaged ones you already have. Do not take plates or caps out of your already assembled Cover A.

The assembly/ folder contains the full-size assembled-coordinate meshes and a FreeCAD document containing mesh objects. Native CAD feature tools are supplied in source/Feature_Tools.FCStd; the final grained shells are mesh-based, not fully parametric PartDesign solids.

## Mount improvement
Nominal tab thickness is doubled from 4 to 8 mm, added outward so the original vehicle-facing seating plane does not move. Tab width is increased from 22 to 28 mm; height stays 29 mm. The original 12 x 7 mm slot and mounting axes are unchanged. Wider 3 mm side webs and a 6 mm foot support the tab and connect it to the shell.

This addresses the thin tab and load path; it does not make the mount immune to fracture. Bolt diameter, washer size, vehicle support gap and tightening torque are still unknown. Do not tighten a bare bolt head directly against the plastic or use the bolt to draw a floating tab across an unsupported gap. Use a correctly sized metal load-spreading washer and a rigid support/spacer against the vehicle where needed. Verify that the washer bears flat around the slot, clears the side webs and that the bolt has proper engagement. A large washer may need to be inserted from above before mounting; do not assume it will pass through the 18 mm front tool-access opening. The 4 mm increase in tab thickness changes the required bolt stack; recheck screw length rather than forcing an old screw to reach. No tightening torque is prescribed without the actual hardware and a physical test.

Print the two mount tests and assemble them on the vehicle with the intended washer and bolt. Stop if the tab bends, cracks, whitens, the washer bridges a rib, or the seating is uneven. The printed Cover A is not reinforced by this revision: do not tighten its original mount through visible cracking or unsupported flexing.

## Material reduction
Five rounded windows remove material from the horizontal return while preserving the rear edge rail, shell-side strip, original transverse ribs, mount supports and central joining-plate land. These areas provide stiffness and a route for loads from the mounts; the whole return is not simply removed.

Total grained cover-shell solid volume: previous 154,816 mm3; revised 144,188 mm3. Net reduction 6.87%, INCLUDING the extra reinforcement and alignment bosses. This is geometry volume, not a guaranteed percentage reduction in sliced filament or print time. The windows also open the underside to more road spray/debris. The front exterior shape and grain remain unchanged apart from existing openings.

## Easy alignment
Two integral tapered pins on the B bumper half enter two blind sockets on the B wheel half. Pin diameter 3.9 mm, tapered tip 3.1 mm; socket diameter 4.6 mm with a lead-in. Nominal radial clearance 0.35 mm. These locate the halves; they are NOT snap latches and do not replace the existing joining plates/bolts.

Remove supports and strings from the pins and sockets first. Dry-fit the seam tests: slide straight along the length of the cover without twisting or forcing the pins. Keep the intended 0.30 mm seam. Fit both existing B joining plates and all their M3 screws loosely, check alignment, then secure gently using the previous verified hardware stack. Do not pull a poorly fitting pin into its socket by tightening the joint bolts. Print the seam tests first; if tight, check calibration and supports before adjusting the design. Do not scale the entire model to alter this fit.

## Ender 3 V3 SE printing
STLs in print/ are already oriented and centred for 220 x 220 x 250 mm. Import in mm at 100%, one full half per job. Wheel half: approximately 198.85 x 81.17 x 58.44 mm. Bumper half including locating pins: approximately 177.95 x 91.77 x 56.34 mm. Each fits with an 8 mm brim; inspect purge-line, support and bed-exclusion clearance in the slicer.

Use the same calibrated PETG used for your tested parts. Starting geometry settings: 0.4 nozzle, 0.16 layers, 0.45 width, 6 walls, 6 top/bottom layers, 35% gyroid. Add local 100% infill modifiers around the mounting tabs, their webs/feet, and locating-pin bosses; use 100% infill for joining plates. Keep the original plate hardware. Caps are TPU 95A, not PETG. Follow the actual filament's temperature and cooling profile.

Review supports under mounting bridges, the round horizontal pins and their lead-ins, the sockets and all unsupported overhangs. Remove support carefully so pins retain their diameter. Use the tests to check your print orientation, layer bonding and washer seating before committing to full halves. No G-code, sliced toolpaths or physical test is supplied.

## Verification and limits
All 10 supplied printer meshes are watertight, consistently wound, single-component solids without zero-area faces, and fit the Ender envelope with the stated brim. Assembly intersection volumes are zero for the two halves, caps and existing joining plates. Added material did not contain any sampled points from the available Side A scan; B is mirrored and has no independent scan, so this is not proof of vehicle clearance. No structural FEA, physical torque test, load test or road-use validation has been performed. Preserve the grain, mount and seam test results and check heat-related loosening/creep before relying on the installation.

The previous engineering drawings describe the earlier version. They do not include these new windows, mounts or locating pins.
