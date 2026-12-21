from pathlib import Path
import re,json,math,numpy as np
R=Path(__file__).resolve().parents[1];path=R/'sliced/plate_1.gcode';by={};xy=[];zvals=[];features=[];pos={'X':0.,'Y':0.,'Z':0.,'E':0.,'F':0.};relative_xyz=False;relative_e=False;role='Custom';flows=[];segs=[]
area=math.pi*(1.75/2)**2;density=1.24
for line in path.read_text().splitlines():
 if line.startswith(';TYPE:'):role=line.split(':',1)[1].strip()
 cmd=line.split(';',1)[0].strip()
 if not cmd:continue
 code=cmd.split()[0]
 fields={a:float(b) for a,b in re.findall(r'([XYZEFIJR])(-?(?:\d+(?:\.\d*)?|\.\d+))',cmd)}
 if code=='G90':relative_xyz=False
 elif code=='G91':relative_xyz=True
 elif code=='M83':relative_e=True
 elif code=='M82':relative_e=False
 elif code=='G92':pos.update(fields)
 elif code in ('G0','G1','G2','G3'):
  old=pos.copy()
  for k in ('X','Y','Z'):
   if k in fields:pos[k]=(old[k] if relative_xyz else 0)+fields[k]
  if 'F' in fields:pos['F']=fields['F']
  de=0.
  if 'E' in fields:
   de=fields['E'] if relative_e else fields['E']-old['E'];pos['E']=old['E']+de
  dist=math.hypot(pos['X']-old['X'],pos['Y']-old['Y'])
  points=[[old['X'],old['Y']],[pos['X'],pos['Y']]]
  if code in ('G2','G3') and ('I' in fields or 'J' in fields):
   cx=old['X']+fields.get('I',0);cy=old['Y']+fields.get('J',0);radius=math.hypot(old['X']-cx,old['Y']-cy)
   a0=math.atan2(old['Y']-cy,old['X']-cx);a1=math.atan2(pos['Y']-cy,pos['X']-cx)
   sweep=((a0-a1) if code=='G2' else (a1-a0))%(2*math.pi)
   dist=radius*sweep
   angles=np.linspace(a0,a0+(-1 if code=='G2' else 1)*sweep,max(2,int(dist)+1));points=np.c_[cx+radius*np.cos(angles),cy+radius*np.sin(angles)].tolist()
  if de>0 and dist>1e-5 and role!='Custom':
   by[role]=by.get(role,0)+de*area*density/1000;xy.extend(points);zvals.append(pos['Z'])
   if dist>.1:flows.append(de*area/(dist/(pos['F']/60)))
   for p0,p1 in zip(points[:-1],points[1:]):segs.append([p0[0],p0[1],p1[0],p1[1],pos['Z'],role])
text=path.read_text();mass=float(re.search(r'; total filament used \[g\] = ([\d.]+)',text)[1]);time=re.search(r'; estimated printing time \(normal mode\) = (.*)',text)[1]
bounds=[np.min(xy,axis=0).tolist(),np.max(xy,axis=0).tolist()];assert np.min(bounds)>=0 and np.max(bounds)<=220,bounds
assert 'sparse_infill_density = 5%' in text and '; wall_loops = 2' in text
assert max(zvals)<=250
report={'engine':'OrcaSlicer 2.4.2','time_estimate':time,'filament_g':mass,'filament_mm':float(re.search(r'; filament used \[mm\] = ([\d.]+)',text)[1]),'print_extrusion_XY_bounds_mm':bounds,'max_print_Z_mm':max(zvals),'role_extrusion_grams_approx':by,'max_nominal_flow_mm3_s':float(max(flows)),'requested_global_settings_verified':{'sparse_infill_density':'5%','wall_loops':2},'local_settings':'Focused mount bearing 5 walls/100%; side webs, joint bolt pads and pins 4 walls with rectilinear infill; see Modifiers.json'}
(R/'Slice_Report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
# Actual sliced top-view toolpaths at three selected levels, for support and wall review.
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
zs=sorted(set(v[4] for v in segs));fig,axes=plt.subplots(1,3,figsize=(12,8));colors={'Outer wall':'#27394c','Inner wall':'#377eb8','Sparse infill':'#65a468','Internal solid infill':'#8bad56','Top surface':'#d19534','Support':'#aa88b7','Support interface':'#d4559b','Bottom surface':'#ac6c34','Bridge':'#e64e44'}
for ax,target in zip(axes,[.2,19.72,35.72]):
 z=min(zs,key=lambda t:abs(t-target));rows=[s for s in segs if s[4]==z]
 for role in set(s[5] for s in rows):
  lines=[[[s[0],s[1]],[s[2],s[3]]] for s in rows if s[5]==role];ax.add_collection(LineCollection(lines,colors=colors.get(role,'#777777'),linewidths=.4))
 ax.set(xlim=(55,170),ylim=(8,212),aspect='equal',title=f'Actual toolpaths at Z={z:.2f} mm');ax.grid(alpha=.1)
fig.tight_layout();fig.savefig(R/'views/Sliced_Layers.png',dpi=160)
