### 1. [🟢 SLICER MODE: ON — Ender 3 V3 SE | Black PLA] & Structural Diagnosis

Final Orca estimate: **47.93 g total**, including supports and brim, **3h40m2s**, 16.07 m of PLA. This is 2.07 g below the requested limit and 8.39 g (14.90%) below the previous REV9 slice. Mass assumes the saved generic PLA density of 1.24 g/cm3; actual mass depends on filament and flow calibration.

The exact REV9 geometry, curved grain surface, bottom cutouts, mounting dimensions and seam are retained. Main-body settings remain **two walls and 5% rectilinear infill**. All reinforcement modifiers now also use rectilinear infill. The bolt-bearing tab stays five-wall/100%; individual ribs and pin bosses use four-wall/35%, and joining-bolt pads use four-wall/100%. Eight focused modifiers replace the previous broad reinforcement boxes.

The reduced weight comes from focused reinforcement, three top/two bottom layers, a four-millimetre brim and a lighter normal-snug support layout. Support/interface use is about 1.22 g; brim use about 0.45 g. A 30-degree support threshold permits more moderately sloping surfaces to print without supports; supports remain at the generated bridge/roof locations. The lighter skin and support settings may give a rougher underside than REV9. Physical seating, clamping strength and heat resistance remain unverified.

### 2. Best Slicer Actions to Take (Step-by-Step)

1. **Face on bed:** retain the supplied flat bottom face down, 100% scale. No rotation or scaling changes are required. Exact size remains 84.516 x 177.950 x 56.049 mm.
2. **Bed rotation:** long axis along Y, mounting tab toward the front fan. The supplied placement is retained from REV9; do not apply another 180-degree rotation.
3. **Modifiers:** already applied as eight setting boxes, not extra printed parts. Their exact bed coordinates and dimensions are in Modifiers.json. The mount-bearing tab is solid locally; the pair of thin side ribs and pin bosses have four walls/35% rectilinear, and the three joining-bolt pad regions have four walls/100% rectilinear. All local load regions retain full vertical-shell enforcement and narrow internal solid infill.
4. **Supports:** normal snug, 30-degree threshold, 5 mm spacing, two concentric interface layers and 0.20 mm top separation. No blanket blockers were added. The actual toolpaths and 47.93 g estimate were viewed in OrcaSlicer. Retain these supports when using this G-code.

### 3. Complete Ender 3 V3 SE + Black PLA Settings (All Slicer Tabs)

#### A. Quality Tab (Precision + Line Width Optimization)

| Parameter | Applied value | Why for this model |
| :--- | :--- | :--- |
| Layer / first layer height | 0.16 / 0.20 mm | Grain detail and reliable first layer |
| Variable/adaptive layer height | OFF | Consistent shell layers; independent support layers remain enabled |
| Default / inner wall width | 0.42 / 0.42 mm | Retain grain and joint detail |
| Outer wall width | 0.42 mm | Fine curved surface |
| Top surface width | 0.35 mm | Fine finish |
| Sparse infill width | 0.50 mm | Efficient internal paths |
| Initial layer width | 0.45 mm | Bed contact |
| Wall generator | Arachne | Thin ribs and varying shell width |
| Seam / scarf | Aligned back / OFF | Confine seam marks |
| Elephant foot / XY hole compensation | 0.15 / 0 mm | Keep calibrated hole sizes; avoid first-layer flare |
| Arc fitting | OFF | Stock Marlin straight-segment output |

#### B. Strength Tab (Shells, Infill & Wastage Reduction)

| Parameter | Applied value | Why for this model |
| :--- | :--- | :--- |
| Wall loops | 2 globally | Requested material reduction |
| Wall order | Inner/Outer | Support the sloped outer contour |
| Top/bottom layers | 3 / 2 | 0.48 / 0.32 mm at nominal height; first layer is 0.20 mm |
| Top/bottom patterns | Monotonic line | Consistent surfaces |
| Ironing | OFF | Preserve grain; save time |
| Global sparse infill | 5% Rectilinear | Requested light body |
| Mount-bearing tab | 5 walls / 100% rectilinear | Retain solid bearing material |
| Individual mount ribs | 4 walls / 35% rectilinear | Focus reinforcement at ribs |
| Local joint | 4 walls / 35% Rectilinear | Reinforce bolt holes and locating pins |
| Detect narrow internal solid infill | OFF globally; ON in all eight modifiers | Limit cosmetic-shell fill; retain local load material |
| Ensure vertical shell thickness | None globally; All in all eight modifiers | Reduce body fill while retaining mount/joint shells |

#### C. Speed & Acceleration Tab

| Parameter | Applied value | Why for this model |
| :--- | :--- | :--- |
| First layer wall/infill | 25 / 35 mm/s | Flat plate adhesion |
| Outer wall | 50 mm/s | Steady black finish |
| Inner wall | 120 mm/s | Balanced motion on bed slinger |
| Sparse / solid infill | 150 / 100 mm/s | Sparse paths fast; solid tab controlled |
| Top surface | 40 mm/s | Fine 0.35 mm lines |
| Overhang speeds 25/50/75/100% | 50 / 35 / 20 / 15 mm/s | Curved returns and local overhangs |
| Bridge speed | 25 mm/s | Small roofs and openings |
| Support / interface | 50 / 80 mm/s | Removable supporting paths |
| Travel | 200 mm/s | Efficient movement |
| Normal acceleration | 2500 mm/s2 | Printer profile limit |
| Outer / top acceleration | 600 / 600 mm/s2 | Reduce ringing |
| First layer acceleration | 500 mm/s2 | Bed contact |

#### D. Support Tab (Minimum Waste Configuration)

| Parameter | Applied value | Why for this model |
| :--- | :--- | :--- |
| Support / style | ON, Normal automatic / Snug | Mount bridge and curved returns |
| Threshold / build plate only | 30 degrees / OFF | Allow supports on the plate where required |
| Small-overhang removal | ON | Avoid tiny support islands |
| Top Z gap / interface | 0.20 mm / 2 layers, concentric | Separation for PLA support removal |
| XY separation | 0.35 mm | Keep supports away from grain |
| Base pattern spacing | 5 mm | Lighter short support structure |
| Independent support layer height | ON | Efficient support heights |
| Support blockers | None | Retain needed bridge/hole support |

#### E. Adhesion & Travel Tab

| Parameter | Applied value | Why for this model |
| :--- | :--- | :--- |
| Adhesion | 4 mm outer brim; 0.10 mm gap | Interrupted plate footprint and sharp frame ends |
| Skirt | 0 loops | Avoid extra filament |
| Avoid crossing walls | ON; 250 mm max detour | Limit surface travels |
| Print sequence | By layer | One bumper; protect clearance |

#### F. Filament, Cooling & Extruder (Black PLA + Sprite Direct Drive)

| Parameter | Applied value | Why for this model |
| :--- | :--- | :--- |
| Nozzle | 210 C first / 205 C subsequent | Requested PLA baseline |
| Bed | 60 C | PC sheet PLA baseline |
| Diameter / nozzle | 1.75 / 0.4 mm brass | Ender 3 V3 SE hardware |
| Max volumetric speed | 13 mm3/s | Stock hotend ceiling; parsed path requests peak about 13.04 from G-code rounding |
| Part fan | OFF first 2 layers, 100% from layer 3 | Adhesion followed by bridge cooling |
| Don't slow down outer walls | ON | Reduce sheen changes; overhang and motion limits still apply |
| Retraction / deretraction | 0.8 mm at 40 / 30 mm/s | Sprite direct-drive starting values |
| Z-hop | OFF | Shorter travel; fewer strings |
| Auxiliary fan | 0% | No auxiliary fan configured |

Orca's generic imported PLA profile records a bed-temperature advisory at the requested 60 C bed temperature. The saved generic vitrification value is also 60 C. This notice is retained in the sliced project. No thermal or physical print test has been performed.

### 4. Quick 10-Second Slicer Verification Checklist

- [✅ ON] Correct Ender 3 V3 SE, 0.4 mm, black PLA; one bumper only.
- [✅ ON] 5% Rectilinear, two walls globally; local mount/joint exceptions applied.
- [✅ ON] Avoid crossing walls, 250 mm detour.
- [❌ OFF] Z-hop; ironing; scarf seam.
- [❌ OFF] Narrow solid infill / vertical-shell enforcement globally; [✅ ON] both locally in reinforced boxes.
- [❌ OFF] 0.50+ mm wall-width shortcut; grain and fit detail use 0.42 mm walls.
- [✅ ON] 0.35 mm top line width.
- [✅ ON] Inner/Outer wall order; [❌ OFF] Outer/Inner for this sloped shell.
- [✅ ON] Don't slow down outer walls.
- [✅ ON] Mount and joint modifiers.
- [✅ ON] Snug supports and 4 mm brim.
- [✅ ON] Sliced G-code and build-envelope check completed; physical fit and clamping strength remain unverified.

Orca wall-setting reference: https://github.com/OrcaSlicer/OrcaSlicer/wiki/strength_settings_walls
