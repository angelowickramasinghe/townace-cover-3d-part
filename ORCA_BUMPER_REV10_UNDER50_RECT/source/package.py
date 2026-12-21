from pathlib import Path
import json,zipfile,re,hashlib,shutil,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];W=R.parent;B=W/'ORCA_BUMPER_REV9_LIGHT_5PCT'
report=json.load(open(R/'Slice_Report.json'));assert report['filament_g']<50
report['requested_global_settings_verified']['sparse_infill_pattern']='rectilinear';report['under_50g_including_support_and_brim']=True;report['margin_below_50g']=round(50-report['filament_g'],2);report['previous_REV9_total_g']=56.32;report['saving_from_REV9_g']=round(56.32-report['filament_g'],2);report['saving_percent']=100*(56.32-report['filament_g'])/56.32;report['GUI_verified']='OrcaSlicer Preview observed: 47.93 g total, 16.07 m filament, 3h40m, 46.72 g model including brim and 1.21 g supports/interfaces.';report['density_assumption_g_cm3']=1.24;report['geometry']='Exact REV9 lightened STL retained; only process settings and reinforcement modifiers changed.'
report['selected_process']={'top_layers':3,'bottom_layers':2,'normal_snug_support_threshold_deg':30,'support_spacing_mm':5,'brim_mm':4,'local_modifiers':8}
(R/'Slice_Report.json').write_text(json.dumps(report,indent=2))
project=R/'sliced/Bumper_REV10_Rectilinear_UNDER50g.3mf';gcode=R/'print/REV10_RECT_48g.gcode'
with zipfile.ZipFile(project) as z:
 assert z.testzip() is None
 assert z.read('Metadata/plate_1.gcode')==gcode.read_bytes()
 s=json.loads(z.read('Metadata/project_settings.config'));assert (s['wall_loops'],s['sparse_infill_density'],s['sparse_infill_pattern'])==('2','5%','rectilinear')
 assert (s['top_shell_layers'],s['bottom_shell_layers'],s['brim_width'],s['support_threshold_angle'])==('3','2','4','30')
 info=E.fromstring(z.read('Metadata/slice_info.config'));actual=float(info.find("plate/metadata[@key='weight']").get('value'));assert actual==47.93
 cfg=E.fromstring(z.read('Metadata/model_settings.config'));mods=[p for p in cfg.findall('object/part') if p.get('subtype')=='modifier_part'];assert len(mods)==8
 for part in mods:
  opts={m.get('key'):m.get('value') for m in part.findall('metadata')};assert opts['sparse_infill_pattern']=='rectilinear'
assert hashlib.sha256((R/'print/Cover_B_Bumper_REV9_LIGHT.stl').read_bytes()).digest()==hashlib.sha256((B/'print/Cover_B_Bumper_REV9_LIGHT.stl').read_bytes()).digest()
md=(B/'Complete_Orca_Settings.md').read_text();tables='### 3.'+md.split('### 3.',1)[1]
changes=[('5 / 4','3 / 2'),('0.80 / 0.64 mm at nominal height','0.48 / 0.32 mm at nominal height; first layer is 0.20 mm'),('5% Gyroid','5% Rectilinear'),('| Local mount | 5 walls / 100% rectilinear | Reinforce tab and load transfer |','| Mount-bearing tab | 5 walls / 100% rectilinear | Retain solid bearing material |\n| Individual mount ribs | 4 walls / 35% rectilinear | Focus reinforcement at ribs |'),('| Local joint | 4 walls / 35% Gyroid | Reinforce bolt holes and locating pins |','| Joint bolt pads | 4 walls / 100% rectilinear | Bearing around joining bolts |\n| Pin bosses | 4 walls / 35% rectilinear | Reinforce locating pins |'),('in both modifiers','in all eight modifiers'),('45 degrees / OFF','30 degrees / OFF'),('| Base pattern spacing | 3 mm | Light support structure |','| Base pattern spacing | 5 mm | Lighter short support structure |'),('6 mm outer brim','4 mm outer brim'),('Snug supports and 6 mm brim','Snug supports and 4 mm brim')]
for a,b in changes:tables=tables.replace(a,b)
intro='''### 1. [🟢 SLICER MODE: ON — Ender 3 V3 SE | Black PLA] & Structural Diagnosis

Final Orca estimate: **47.93 g total**, including supports and brim, **3h40m2s**, 16.07 m of PLA. This is 2.07 g below the requested limit and 8.39 g (14.90%) below the previous REV9 slice. Mass assumes the saved generic PLA density of 1.24 g/cm3; actual mass depends on filament and flow calibration.

The exact REV9 geometry, curved grain surface, bottom cutouts, mounting dimensions and seam are retained. Main-body settings remain **two walls and 5% rectilinear infill**. All reinforcement modifiers now also use rectilinear infill. The bolt-bearing tab stays five-wall/100%; individual ribs and pin bosses use four-wall/35%, and joining-bolt pads use four-wall/100%. Eight focused modifiers replace the previous broad reinforcement boxes.

The reduced weight comes from focused reinforcement, three top/two bottom layers, a four-millimetre brim and a lighter normal-snug support layout. Support/interface use is about 1.22 g; brim use about 0.45 g. A 30-degree support threshold permits more moderately sloping surfaces to print without supports; supports remain at the generated bridge/roof locations. The lighter skin and support settings may give a rougher underside than REV9. Physical seating, clamping strength and heat resistance remain unverified.

### 2. Best Slicer Actions to Take (Step-by-Step)

1. **Face on bed:** retain the supplied flat bottom face down, 100% scale. No rotation or scaling changes are required. Exact size remains 84.516 x 177.950 x 56.049 mm.
2. **Bed rotation:** long axis along Y, mounting tab toward the front fan. The supplied placement is retained from REV9; do not apply another 180-degree rotation.
3. **Modifiers:** already applied as eight setting boxes, not extra printed parts. Their exact bed coordinates and dimensions are in Modifiers.json. The mount-bearing tab is solid locally; the pair of thin side ribs and pin bosses have four walls/35% rectilinear, and the three joining-bolt pad regions have four walls/100% rectilinear. All local load regions retain full vertical-shell enforcement and narrow internal solid infill.
4. **Supports:** normal snug, 30-degree threshold, 5 mm spacing, two concentric interface layers and 0.20 mm top separation. No blanket blockers were added. The actual toolpaths and 47.93 g estimate were viewed in OrcaSlicer. Retain these supports when using this G-code.

'''
(R/'Complete_Orca_Settings.md').write_text(intro+tables)
(R/'READ_ME_FIRST.md').write_text('''# REV10 — below 50 g, rectilinear infill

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
''')
files=[R/'READ_ME_FIRST.md',R/'Complete_Orca_Settings.md',R/'Slice_Report.json',R/'Applied_Settings.json',R/'Modifiers.json',R/'Modifier_Settings_Verified.json',project,*sorted((R/'print').glob('*')),*sorted((R/'views').glob('*.png'))]
(R/'SHA256SUMS.txt').write_text('\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(R)) for p in files)+'\n');files.append(R/'SHA256SUMS.txt')
with zipfile.ZipFile(W/'ORCA_BUMPER_REV10_UNDER50_RECT.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.relative_to(W))
with zipfile.ZipFile(W/'ORCA_BUMPER_REV10_UNDER50_RECT.zip') as z:assert z.testzip() is None
print('Final package verified:',len(files),'files;',report['filament_g'],'g;',report['time_estimate'])
