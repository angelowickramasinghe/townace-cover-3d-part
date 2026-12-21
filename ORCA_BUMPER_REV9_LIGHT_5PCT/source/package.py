from pathlib import Path
import json,re,zipfile,hashlib,shutil,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];W=R.parent
report=json.load(open(R/'Slice_Report.json'));g=json.load(open(R/'Geometry_Check.json'))
base=(R/'source/baseline/plate_1.gcode').read_text();base_mass=float(re.search(r'; total filament used \[g\] = ([\d.]+)',base)[1]);base_time=re.search(r'; estimated printing time \(normal mode\) = (.*)',base)[1]
report['same_settings_cutout_comparison']={'baseline_REV8_flat_bed_no_extra_cutouts_g':base_mass,'baseline_time':base_time,'REV9_g':report['filament_g'],'filament_saved_g':round(base_mass-report['filament_g'],2),'filament_saved_percent':100*(base_mass-report['filament_g'])/base_mass,'time_saved':'2m 54s'}
report['GUI_verified']='OrcaSlicer main window opened in Preview; total estimate 56.32 g / 3h59m and actual toolpaths observed.'
report['slicer_notice']='Sliced 3MF records generic bed_temperature_too_high_than_filament advisory at the requested 60 C bed temperature; imported generic PLA vitrification value is 60 C.'
report['verified']=True
(R/'Slice_Report.json').write_text(json.dumps(report,indent=2))
shutil.copy2(R/'sliced/plate_1.gcode',R/'print/REV9B_PLA5_2W.gcode')
# Validate the exported project contains the exact G-code being delivered and the requested settings.
p=R/'sliced/Bumper_REV9_Black_PLA_5pct_2wall_SLICED.3mf'
with zipfile.ZipFile(p) as z:
 assert z.testzip() is None
 assert z.read('Metadata/plate_1.gcode')==(R/'print/REV9B_PLA5_2W.gcode').read_bytes()
 s=json.loads(z.read('Metadata/project_settings.config'));assert s['wall_loops']=='2' and s['sparse_infill_density']=='5%'
 cfg=E.fromstring(z.read('Metadata/model_settings.config'));parts=cfg.findall('object/part');assert len(parts)==3
 settings=[]
 for part in parts:settings.append({m.get('key'):m.get('value') for m in part.findall('metadata')})
 assert any(v.get('wall_loops')=='5' and v.get('sparse_infill_density')=='100%' for v in settings)
 assert any(v.get('wall_loops')=='4' and v.get('sparse_infill_density')=='35%' for v in settings)
(R/'Complete_Orca_Settings.md').write_text('''### 1. [🟢 SLICER MODE: ON — Ender 3 V3 SE | Black PLA] & Structural Diagnosis

The REV9 bumper has a curved, grained cosmetic wall, a thin horizontal bottom plate, a slotted vehicle bolt mount, ribs and a bolted/pinned joint. The load path is from the vehicle bolt through the reinforced tab and webs into the shell, with the joining plates and pins locating the already printed wheel half. Those concentrated mounting loads justify local reinforcement even though the general shell uses two walls and 5% infill. Clamp strength and vehicle seating remain physically unverified.

Two existing bottom openings were extended toward the curved front rim. The cut tools retain a 7 mm rim in the Y=-16.5 mm plate section and avoid the mount and joining bay. Small texture protrusions below the existing Y=-18 mm plate face were trimmed so that face rests flat on the bed. The purple-guide curve is retained. The STL is one watertight body. These cutouts save 0.69 g and 2m54s against the previous geometry with the same print settings and flat-bed trim. Total estimate: 56.32 g and 3h59m18s, including supports and brim. The cutouts and underside trim remove 1.91% of solid-model volume; that is different from sliced filament savings.

### 2. Best Slicer Actions to Take (Step-by-Step)

1. **Face on bed:** flat underside of bottom plate on the bed. Use the supplied REV9 orientation at 100%, X/Y/Z rotation 0/0/0. Model size is 84.516 x 177.950 x 56.049 mm. Do not use the earlier REV8 rotation instructions.
2. **Bed rotation:** REV9 is already turned 180 degrees about Z relative to the supplied REV8 print mesh. The long axis runs along Y. The vehicle mounting tab is near Y=38.66 mm, toward the front cooling fan; the joint/pins are at the rear.
3. **Modifiers:** already included. MOUNT box centre X115.242, Y38.659, Z16.5 mm; size X37, Y34, Z33 mm: five walls and 100% rectilinear infill. JOINT box centre X111.742, Y185.909, Z23 mm; size X88, Y27.5, Z46 mm: four walls and 35% Gyroid. Both retain full vertical-shell enforcement and narrow solid infill locally. Outside these boxes, two walls and 5% Gyroid apply. These coordinates are for the supplied bed placement; move model and modifiers together.
4. **Support control:** normal snug supports, including supports starting on the model where needed, protect the mounting bridge, horizontal holes/pins and lower curved returns. No blanket support blockers were added. Actual support extrusion is about 4.71 g, including interfaces. The bottom cutouts remain open. Preview was inspected in OrcaSlicer. Do not disable all supports for this orientation.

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
| Top/bottom layers | 5 / 4 | 0.80 / 0.64 mm at nominal height |
| Top/bottom patterns | Monotonic line | Consistent surfaces |
| Ironing | OFF | Preserve grain; save time |
| Global sparse infill | 5% Gyroid | Requested light body |
| Local mount | 5 walls / 100% rectilinear | Reinforce tab and load transfer |
| Local joint | 4 walls / 35% Gyroid | Reinforce bolt holes and locating pins |
| Detect narrow internal solid infill | OFF globally; ON in both modifiers | Limit cosmetic-shell fill; retain local load material |
| Ensure vertical shell thickness | None globally; All in both modifiers | Reduce body fill while retaining mount/joint shells |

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
| Threshold / build plate only | 45 degrees / OFF | Allow supports on the plate where required |
| Small-overhang removal | ON | Avoid tiny support islands |
| Top Z gap / interface | 0.20 mm / 2 layers, concentric | Separation for PLA support removal |
| XY separation | 0.35 mm | Keep supports away from grain |
| Base pattern spacing | 3 mm | Light support structure |
| Independent support layer height | ON | Efficient support heights |
| Support blockers | None | Retain needed bridge/hole support |

#### E. Adhesion & Travel Tab

| Parameter | Applied value | Why for this model |
| :--- | :--- | :--- |
| Adhesion | 6 mm outer brim; 0.10 mm gap | Interrupted plate footprint and sharp frame ends |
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
- [✅ ON] 5% Gyroid, two walls globally; local mount/joint exceptions applied.
- [✅ ON] Avoid crossing walls, 250 mm detour.
- [❌ OFF] Z-hop; ironing; scarf seam.
- [❌ OFF] Narrow solid infill / vertical-shell enforcement globally; [✅ ON] both locally in reinforced boxes.
- [❌ OFF] 0.50+ mm wall-width shortcut; grain and fit detail use 0.42 mm walls.
- [✅ ON] 0.35 mm top line width.
- [✅ ON] Inner/Outer wall order; [❌ OFF] Outer/Inner for this sloped shell.
- [✅ ON] Don't slow down outer walls.
- [✅ ON] Mount and joint modifiers.
- [✅ ON] Snug supports and 6 mm brim.
- [✅ ON] Sliced G-code and build-envelope check completed; physical fit and clamping strength remain unverified.

Orca wall-setting reference: https://github.com/OrcaSlicer/OrcaSlicer/wiki/strength_settings_walls
''')
(R/'READ_ME_FIRST.md').write_text('''# REV9 bumper — sliced for Ender 3 V3 SE / 0.4 mm / 1.75 mm black PLA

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
''')
files=[R/'READ_ME_FIRST.md',R/'Complete_Orca_Settings.md',R/'Geometry_Check.json',R/'Slice_Report.json',R/'Applied_Settings.json',R/'Modifiers.json',p,*sorted((R/'print').glob('*')),*sorted((R/'assembly').glob('*')),*sorted((R/'views').glob('*.png'))]
(R/'SHA256SUMS.txt').write_text('\n'.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(R)) for f in files)+'\n');files.append(R/'SHA256SUMS.txt')
with zipfile.ZipFile(W/'ORCA_BUMPER_REV9_LIGHT_5PCT.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in files:z.write(f,f.relative_to(W))
with zipfile.ZipFile(W/'ORCA_BUMPER_REV9_LIGHT_5PCT.zip') as z:assert z.testzip() is None
print('Packaged',len(files),'verified files. Estimated:',report['filament_g'],'g;',report['time_estimate'],'; savings:',report['same_settings_cutout_comparison'])
