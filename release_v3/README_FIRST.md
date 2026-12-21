# Toyota Townace CR26 lower trim — revision 3

Two handed, grained replacement-cover prototypes, prepared from the supplied scan and photograph. Units are millimetres. Physical fit has NOT been verified. Side B is a reflection, not an independently measured opposite-side reconstruction. No physical printing or G-code has been produced.

## Open the models
- models/Townace_Side_A.FCStd — scanned-side design with grained mesh and two fitted caps.
- models/Townace_Side_B.FCStd — mirrored design with matching caps.
- models/Townace_CR26_Pair_Construction.FCStd — original sketch/loft construction plus both handed solids and caps.
- models/Townace_Both_Sides_Preview.FCStd — both models together; B is offset for display only.
- models/Cover_A_Grained.stl and Cover_B_Grained.stl — final textured geometry in design coordinates.
- Smooth STEP references are provided for CAD interchange. They intentionally omit the fine mesh graining; print the grained STL versions.

## Printing setup selected
Use an enclosed Creality K2 Plus or equivalent with 350 × 350 × 350 mm usable volume, standard 0.4 mm nozzle and 1.75 mm filament. Covers, test pieces and gauge: black ASA. Caps: black TPU 95A via direct feed, using its own calibrated material profile.

Starting cover settings: 0.16 mm layers, 0.45 mm line width, 6 perimeters, 6 top/bottom layers, 30% gyroid and 8 mm brim. Inspect the sliced result and add supports under unsupported returns, mounting-ear bridges and other overhangs. Keep cosmetic faces away from support contact where possible. Cap heads are contoured: their head-down orientation may require support; verify the small retaining beads and slots in the slicer. These are starting settings, not a tested machine profile.

The print/ folder contains the files to give the print operator. Full covers are already rotated 45 degrees and centred on a 350 mm bed, one cover per build. Their footprint is about 312 × 312 mm (about 328 × 328 with 8 mm brim), height 58.4 mm. All files use mm; import at 100% scale. Do not resize to fit a smaller bed. Supports, purge/skirt and bed exclusions must also fit.

ASA material example: Prusament reference 260 C nozzle, 105 C first-layer bed / 110 C thereafter. TPU 95A reference 220–240 C nozzle, 55–75 C bed. Use the actual filament supplier's profile, drying and ventilation guidance. Local stock is not verified.

## Print the tests first
1. Print Grain_Sample_40x25mm.stl in the intended ASA settings and approve the texture.
2. Print Fit_A_Wheel and Fit_A_Bumper; these are the two mounting tests for the scanned side. Also print Fit_B_Wheel and Fit_B_Bumper for the opposite side.
3. Print the four named TPU caps. Check insertion, removal and pull-out retention in their matching ASA mounting tests. The caps are handed and end-specific.
4. Print Fastener_Span_Gauge_45deg.stl. Its two 7 mm holes have a 339.3656 mm design centre distance. Check the printed distance with a ruler/caliper and check BOTH sides of the actual van.
5. Fit the end tests and verify screw threads, usable screw engagement, spacer thickness, washers, shell clearance and clearance throughout tyre/steering/suspension movement. Existing screw-head locations came from the scan; thread and spacer stack are not recoverable reliably from that scan. No screw specification is invented here.
6. Only after the checks pass, print one full cover per side and its two matching caps. Inspect full-part fit and retention before vehicle use. Do not force the cover or drill new vehicle holes to compensate for a mismatch.

## Principal dimensions
Both covers: 371.0 long × approximately 58.44 high × 91.77 deep including grain. Nominal shell wall 3.0. Raised pebble grain up to 0.25, approximate pitch 1.5; fit surfaces remain smooth.
Fastener-axis span 339.3656 (339.4 REF from scan); mounting slots 12.0 × 7.0; mounting ears 22 × 29 × 4; tool-access openings diameter 18.0. Cap head diameter 22.0, thickness along Z 2.0; stem OD/ID 17.4/12.4, retaining-bead OD 18.6. Only the two upper legs carry beads to clear the lower gussets.
Side B transform: xB=343−xA, yB=yA, zB=zA. A wheel end is at the left in the front drawing; B wheel end is at the right. LH/RH is not assigned from an ambiguous photo orientation.

## Drawings and verification
The six-page A4 landscape Engineering_Drawings PDF contains general arrangements for A/B, orthographic and 3D views, loft-control sections, mounting details, cap dimensions, grain sample and printing notes. Print at actual size for stated view scales; use written dimensions. Feature_Dimensions.csv and design_parameters.json give construction feature dimensions and coordinates. The FreeCAD/mesh files define the continuous freeform surface.

Digital checks: all 12 supplied print STLs are watertight, consistently wound, single-component meshes with positive volume and no zero-area triangles. Cap CAD solids are valid and have zero installed overlap volume with the smooth cover. Mirrored vertex deviation is below 0.00002 mm from STL floating-point rounding. Earlier scan-clearance sampling found no sampled intersections; sampling is not a complete collision proof. These checks do not establish physical fit, material shrinkage or retention strength. Scale is based on the USDZ metre metadata, without a real-world calibration measurement. The control envelope and fastening details are reconstructed design choices, not OEM-certified dimensions.

## References
- ASA: https://help.prusa3d.com/article/asa_1809
- TPU 95A: https://help.prusa3d.com/article/prusament-tpu-95a-material-guide_899653
- Printer: https://www.creality.com/campaigns/k2-series-buying-guide
