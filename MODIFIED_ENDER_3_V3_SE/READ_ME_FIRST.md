# Toyota Townace CR26 — Creality Ender 3 V3 SE version

Prepared 28 October 2026. Full size; no scaling. ORIGINAL contains the preserved unsplit files. This modified design introduces a joint and new joint-fastener holes; the previous original engineering drawings do not describe these additions.

## What changed
Each 371 mm cover is split into a wheel-end section and bumper-end section. With the designed 0.30 mm seam, the assembled length remains 371 mm. Graining and the original end mounting interfaces are retained. Two separate conforming backing plates bridge the seam: one behind the front face and one on the inner floor. Each plate has four 3.4 mm M3 clearance holes, two on each half. Four new bolt heads will be visible on the front, and four underneath each cover. This is a mechanical assembly, not a seamless one-piece cover.

A is the scanned side; B is mirrored. Match each half, plate and cap by its A/B and Wheel/Bumper filename. Do not mix sides. The construction FreeCAD file uses actual assembly coordinates. The grained FreeCAD preview shifts B by 100 mm for display only.

## Printer and material
Use the STOCK Ender 3 V3 SE profile in Creality Print or Cura, with 220 x 220 x 250 mm build volume, a 0.4 mm nozzle and 1.75 mm filament. Import print/ files in millimetres at 100%. Print ONE cover section at a time. Files are already oriented and centred. Do not use the assembly/ files as pre-positioned printer jobs.

Covers, plates, joint tests, end tests, gauge and grain sample: black PETG. Caps: TPU 95A, printed separately with the correct material profile. ASA was the original large enclosed-printer choice; it is not the default for this stock open Ender. PETG is selected for printer compatibility, not as certification of long-term automotive heat/UV durability. Check the actual filament datasheet and the temperature at this location on the van before relying on it in service; creep and heat can loosen bolted plastic joints.

Starting PETG settings (calibrate to your filament):
- 0.16 mm layer height; 0.45 mm line width; 6 walls; 6 top/bottom layers.
- Covers: 35% gyroid infill. Joining plates: 100% infill.
- 8 mm brim. One object per bed, unless you explicitly arrange small parts and inspect the slice.
- Outer walls 30 mm/s; other extrusion about 45 mm/s; first layer 20 mm/s.
- Start around 240 C nozzle / 85 C bed if allowed by your filament profile; remain within the printer's 260 C nozzle / 100 C bed limits.
- Follow the filament profile for cooling, flow, drying and retraction. Keep the grain sample's settings the same as the full cover.
- Generate supports for mounting-ear bridges, unsupported floor returns and any overhangs identified in the slicer. Keep support contact off the cosmetic grained face where possible. Inspect every layer around holes, plates and mount ears.
- The narrow front joining plate is supplied upright on its lower edge; use its brim. Check the small horizontal holes in the slicer and clear them to 3.4 mm if necessary.
- The gauge's lap and contoured cap heads can require support. Clear support fully before trial assembly.

Largest cover section: about 198.85 x 81.17 x 58.44 mm. With an 8 mm brim its XY envelope is about 214.85 x 97.17 mm, within 220 x 220. The bumper section is about 171.85 x 91.77 x 56.34 mm. Purge lines, skirts, supports, clips and machine bed exclusions must also fit; check the final slicer preview. No slicer profile, G-code or physical print is supplied.

## Print order
1. Grain_Sample_40x25mm.stl in PETG. Approve the finish.
2. Joint_Test_A_Wheel_PETG and Joint_Test_A_Bumper_PETG, plus Join_A_Front_PETG and Join_A_Floor_PETG. These joint tests are exact local subsets of the new cover halves. Assemble and check the 0.30 mm seam. The B joint tests and plates are also supplied.
3. Fit_A_Wheel, Fit_A_Bumper, Fit_B_Wheel and Fit_B_Bumper in PETG. Test all four end mounting regions on the actual van. Print the four matching TPU caps and test retention in the end pieces.
4. Gauge_Wheel_PETG and Gauge_Bumper_PETG. Join their 20 mm lap with two M3 screws, washers and nuts. The lap has 0.15 mm vertical clearance; tighten only enough to hold alignment. Starting screws: M3 x 8, verify the printed stack. Check the assembled gauge hole-centre spacing is 339.3656 mm with a reliable measuring tool before using it on either side of the van. Do not scale either half.
5. After the tests pass, print the FOUR Cover_*.stl sections. Reuse the checked joining plates if undamaged, or print new ones. Print the four named TPU caps separately.

## Joint assembly
For EACH complete side: two cover halves, one matching Front plate, one matching Floor plate, and two matching caps.

Joint hardware per side: 8 x M3 machine screws, 16 suitable small washers and 8 M3 nuts. M3 x 16 is a starting length for the nominal 3 mm skin + 0.25 mm plate gap + 4 mm plate + washers/nut. Confirm length, washer seating and protrusion on the joint test; use the shortest length that gives full nut engagement and adequate clearance. Locking nuts may be used if they fit the verified space. Vehicle end-mount screws are separate and still require measurement of the actual thread and spacer stack.

Place the Front plate behind the front skin and the Floor plate above the underside floor, matching the curved surfaces and four holes. Insert screws from the visible exterior/front or underside, with washers under the screw heads and nuts. Keep the 0.30 mm seam using a feeler gauge or temporary shim while aligning the halves. Fit all eight screws loosely, check the exterior alignment and overall length, then tighten gently and evenly. Do not distort the shell or force the nominal 0.25 mm clearance closed. Inspect washers, printed layers and bolt protrusion. Confirm nuts/bolts and both plates clear the body and moving parts before installing. The joint has not been structurally load-tested; check retention and recheck for loosening or creep after exposure to operating heat.

## New joint dimensions (design coordinates, mm)
- Side A seam centre X=185; left cut X=184.85, right cut X=185.15.
- Side B seam centre X=158; reflection is xB=343-xA, yB=yA, zB=zA.
- Both plates span Side A X=165..205 (B X=138..178); nominal thickness 4.
- Floor plate spans Z=-12..12; holes at (X,Z)=(173,-6),(173,6),(197,-6),(197,6).
- Front plate spans Y=1..29; holes at (X,Y)=(173,8),(173,22),(197,8),(197,22).
- B hole X coordinates are 170 and 146. Y/Z coordinates are unchanged.
- Joint holes 3.4 diameter; nominal plate-to-cover clearance 0.25.
- Native STEP and FreeCAD smooth references are in assembly/. Fine grain is in the STL meshes.

## Checks and limits
All 23 printer STLs were reloaded after export and passed: watertight, consistent winding, single component, positive volume and no zero-area triangles. Each fits the 220 x 220 x 250 envelope with an 8 mm XY brim. New CAD plates are valid solids with no overlap volume with the original cover. None of 1,979 nearby scan samples was inside either Side A plate. Sampling is not a full collision check and does not include added screw/nut volumes. Side B has not been independently scanned. Physical fit, shrinkage, hardware clearances and joint strength remain unverified.

## Official references
- Ender 3 V3 SE specifications: https://www.creality.com/support/creality-ender-3-v3-se
- Official manual: https://cdn.creality.com/ow/official/283c1cdf-77de-4b47-84ec-125f394bf543.pdf
- PETG printing reference: https://help.prusa3d.com/article/petg_2059
