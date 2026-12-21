# REV9 bumper — sliced for Ender 3 V3 SE / 0.4 mm / 1.75 mm black PLA

Open `sliced/Bumper_REV9_Black_PLA_5pct_2wall_SLICED.3mf` in OrcaSlicer. It includes the actual G-code, 5% Gyroid and two global walls, plus local mount and joint reinforcement. The finished preview was opened and checked in the main Orca window.

Print file: `print/REV9B_PLA5_2W.gcode`.
Updated geometry: `print/Cover_B_Bumper_REV9_LIGHT.stl`.
Full tab-by-tab setup: `Complete_Orca_Settings.md`.

Estimated total: 3h59m18s, 56.32 g PLA (18.88 m), including supports and brim. The two enlarged bottom openings save 0.69 g and 2m54s relative to the previous outline with the same 5% / two-wall settings, reinforcements and flat-bed trim. Supports/interfaces account for about 4.71 g. Mass assumes PLA density 1.24 g/cm3.

The curved/grained exterior and purple-guide upper profile are retained. Two existing floor openings were extended toward the front rim, retaining 7 mm of rim in the plate section. Mount and joint areas are retained. Only small texture protrusions below the existing flat plate were trimmed for bed contact. One watertight body, consistent winding, no zero-area faces. Final size: 84.516 x 177.950 x 56.049 mm.

The supplied STL and project already have the bottom face down, long axis along Y and vehicle mount toward the front fan. No additional 180-degree turn is needed. Keep 100% scale. The project has TWO setting modifiers, not two additional printed parts: five walls/100% at the mount, four walls/35% at the joint. Main-body settings are two walls and 5% Gyroid.

The delivered G-code uses the installed OrcaSlicer stock Ender-3 V3 SE Marlin startup/end commands. Its stock purge line runs just outside the nominal X=0 bed edge; the printed part/support/brim paths were checked inside the 220 mm bed. The printer's actual bed level, Z offset, filament calibration and hardware state must already be correct. No command was sent to start printing.

Orca records its generic PLA bed-temperature advisory at 60 C; the saved generic vitrification value is 60 C. The 60 C bed setting is retained. The model remains an unverified physical-fit prototype: the partial scan and candidate alignment cannot certify vehicle seating, bolt clamping or PLA heat resistance. The matching cap remains the REV8 TPU95A cap; the cap is not included on this PLA plate.

The other previously unsaved Orca project was preserved separately in the adjacent `ORCA_PREVIOUS_PROJECT_BACKUP` folder, with its three-wall setting embedded. It is not included in this bumper package.
