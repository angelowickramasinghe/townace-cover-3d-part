# Cover B bumper REV4 — right-side body-line return

14 November 2026. This changes the orange, unprinted bumper half only.

## What was changed
A 2.4 mm thick curved upper return now extends inward from the bumper's existing upper edge toward the original, UNMIRRORED RIGHT-side scan. Its body-facing edge follows the surveyed profile with a nominal 1.5 mm outward-Z allowance at the profile control stations. This bridges the open top gap without moving the seam or pulling the previously printed wheel half inward. It is an additive return; the existing grained outer face itself is not moved. The old floor material-saving openings, reinforced mounting tab, fastener slots, cap opening and locating pins are retained.

Moving the whole cosmetic wall inward would make the existing seam face and printed wheel half disagree. This revision therefore closes the opening with a body-following top lip rather than claiming both the original seam and an independently relocated face can remain identical.

The lip covers scan-frame X=-12..153.7 mm. It ends 0.516 mm short of the bumper's flat seam. The extreme end geometry is retained. The nominal clearance is along Z, not a guaranteed constant surface-normal clearance. Dense sampled checks returned 1.36..6.00 mm Z separation across the 2.4 mm lip height; clearance increases below the top as the vehicle surface curves inward. There were no detected intersections among 827 nearby scan points or 923 scan edges tested against the new return.

## Files
- print/Cover_B_Bumper_REV4_RIGHT_BODY_LINE.stl — full bumper, oriented for the Ender 3 V3 SE.
- print/TEST_Return_X20.stl, X80 and X130 — exact 12 mm-wide upper-wall/return sections at three positions. Use to check local body clearance; these do not prove global mounting length or full assembly fit.
- Cover_B_Bumper_REV4_RIGHT_Fit.FCStd — review assembly: original right scan, unchanged wheel reference, old bumper hidden and new bumper shown. Display cover meshes are simplified to 0.15 mm; use print STL for manufacturing geometry.
- assembly/Bumper_REV4_RIGHT_SCAN_FRAME.stl — full bumper in the original right-side scan coordinate frame; NOT pre-positioned for a printer.
- assembly/Body_Line_Return.step and source/Return_Construction.FCStd — the new native CAD return.
- views/Body_Line_Before_After.png — profile comparison explaining the correction.

## Digital reference and limits
The original right-side survey is used without reflection. The previous B candidate's X=-3.6344 mm translation is retained to keep its longitudinal fastener axes aligned with the survey. That translation is a working candidate pose, not a measured seated pose of the actual printed plastic. The new photos have no calibrated camera poses or scale and were used only as visual references.

The printed wheel half was not altered. Its previously detected right-side body interference remains unresolved. This bumper correction does not certify the complete assembly's physical fit. No washer/spacer dimensions, screw torque, print shrinkage or actual seated pose were supplied. Do not force this return against the vehicle or tighten the mount to bend it into place. Print the local return sections and verify the matching seam and actual mounting placement before the full bumper.

## Ender 3 V3 SE / Black PLA trial setup
Import the print STL in mm at 100%, one part per plate. It is ALREADY rotated with the long axis along Y and locating pins toward Y-. Do not apply another -90-degree rotation. Size remains about 91.77 X x 177.95 Y x 56.34 Z mm and fits a 220 x 220 x 250 bed with a 6 mm brim.

The new return is a horizontal overhang projecting about 15..27 mm inward. Generate and inspect support beneath it. The previous support arrangement is not sufficient to assume a clean print of this new lip. Use Normal Snug support at a 45-degree threshold, build-plate-only OFF, 0.20 mm top Z gap, two rectilinear interface layers and 0.35 mm XY gap. Support may start on the cover frame; keep its contact off the outer grain and out of the pin/socket fit where possible. The small trial sections may use support beneath the return as well.

Starting settings: 0.4 nozzle, 0.16 mm layers / 0.20 first; 0.42 wall width; 0.35 top-surface width; Arachne; 3 walls; 8% Gyroid globally; mount region 5 walls/100% infill; seam region 5 walls/40% Gyroid; 5 top and 4 bottom layers; Inner/Outer wall order. Use the calibrated PLA temperature profile (previous starting values 210 C first / 205 C later, 60 C bed) and a 13 mm3/s flow cap. Outer walls 50 mm/s, 600 mm/s2; inner walls 130, sparse infill 160, internal solid 100 and top 40 mm/s; 0.8 mm retraction at 40 mm/s; Z-hop OFF. Fan OFF for first two layers, 100% from layer 3. Do not rely on PLA for hot exterior automotive service without appropriate material assessment. No sliced job or G-code for REV4 has been generated.

## Material change and validation
The return adds approximately 7,997 mm3 net to the bumper: +12.38% solid-model volume versus the previous bumper. The extra material closes a previously open gap. No claim of unchanged print time or filament use is made.

The full STL is one watertight consistently wound component with no zero-area faces. Digital overlap volumes with the wheel, B joining plates and bumper cap are zero. A 0.001 mm mesh simplification removes microscopic boolean-export degeneracies; it is negligible relative to printing tolerances. The native review view uses a separate 0.15 mm simplification for display only. Validation.json gives the measured checks. Old engineering drawings and older Orca projects do not include this return.
