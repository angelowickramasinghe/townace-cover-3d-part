# REV10 — below 50 g, rectilinear infill

Open `sliced/Bumper_REV10_Rectilinear_UNDER50g.3mf` in OrcaSlicer.
Print file: `print/REV10_RECT_48g.gcode`.

**Orca total estimate: 47.93 g / 16.07 m / 3h40m2s, including supports and brim.** This is an estimate using 1.24 g/cm3 generic PLA density; actual filament/flow calibration can change physical weight. The final preview was opened in Orca and its estimate checked.

- Main body: 5% RECTILINEAR, 2 walls.
- Solid vehicle bolt-bearing region: 5 walls / 100% rectilinear.
- Two mounting ribs and two pin-boss regions: 4 walls / 35% rectilinear.
- Three joining-bolt-pad regions: 4 walls / 100% rectilinear.
- Top/bottom layers: 3 / 2, at 0.16 mm nominal layer height; first layer 0.20 mm.
- Supports: normal snug, 30-degree threshold, 5 mm spacing, 0.20 mm top gap, two interface layers.
- Brim: 4 mm outer brim.

Geometry is the same lightened REV9 bumper with the existing enlarged bottom cutouts and purple-guide curve. The included STL has the same checksum as REV9. Only slicing settings and the placement of local reinforcement have changed. No additional holes, shell thinning or scaling were applied. Keep the supplied flat-face-down, long-axis-Y orientation and 100% scale. The eight yellow boxes visible in Prepare are setting modifiers, not extra printed parts.

Complete tab-by-tab settings: `Complete_Orca_Settings.md`. Exact box coordinates: `Modifiers.json`. Full effective settings: `Applied_Settings.json`. Actual G-code analysis: `Slice_Report.json`.

Printed extrusion paths were checked within X64.589..152.326 and Y19.25..200.75 mm, maximum printing Z56.04 mm. The stock Ender-3 V3 SE start/end commands are retained, including its purge line just outside the X=0 bed edge. No print-start command was sent. The printer's actual bed level, Z offset and filament calibration still need to be correct.

This is a lighter fit-test profile with thinner bottom skin and fewer supports than REV9; underside finish may be rougher. Physical vehicle seating, bolt tightening strength and exterior heat resistance have not been validated. Orca retains its generic PLA bed-temperature notice at the requested 60 C bed setting (saved generic vitrification value 60 C). The TPU cap is not included on this PLA plate. Earlier projects and G-code remain separately available in the REV9 folder.
