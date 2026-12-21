import FreeCAD as A,Part,MeshPart,json
from FreeCAD import Vector as V
from pathlib import Path
R=Path(__file__).resolve().parents[1];W=R.parent
src=A.openDocument(str(W/'release_v3/models/Townace_CR26_Pair_Construction.FCStd'))
d=A.newDocument('Townace_Ender3_V3_SE');cover=src.SideA.Shape.copy();env=src.ExteriorEnvelope.Shape.copy()
seam=185.;gap=.3

def move(s,axis,delta):
 q=s.copy();q.translate(V(*(delta if i==axis else 0 for i in range(3))));return q

def mesh(s,p):MeshPart.meshFromShape(Shape=s,LinearDeflection=.04,AngularDeflection=.1,Relative=False).write(str(p))
def obj(name,s,material='PETG'):
 assert s.isValid() and len(s.Solids)==1,(name,s.isValid(),len(s.Solids))
 o=d.addObject('Part::Feature',name);o.Shape=s;o.addProperty('App::PropertyString','Material').Material=material;return o
holes=[]
for x in [173,197]:
 for z in [-6,6]:holes.append(Part.makeCylinder(1.7,35,V(x,-30,z),V(0,1,0)))
 for y in [8,22]:holes.append(Part.makeCylinder(1.7,65,V(x,y,25),V(0,0,1)))
cutters=Part.makeCompound(holes);mesh(cutters,R/'source/Joint_Cutters.stl')
# Conformal backing plates, 0.25 mm nominal clearance behind the original inner skin.
floor=move(env,1,3.25).cut(move(env,1,7.25)).common(Part.makeBox(40,20,24,V(165,-22,-12)))
front=move(env,2,-3.25).cut(move(env,2,-7.25)).common(Part.makeBox(40,28,50,V(165,1,30)))
plates={'Floor':floor.cut(cutters).removeSplitter(),'Front':front.cut(cutters).removeSplitter()}
report={'seam_x_A':185.,'seam_x_B':158.,'seam_gap_mm':.3,'join_holes_diameter_mm':3.4,'plate_nominal_thickness_mm':4.,'plate_clearance_mm':.25,'join_bolt_positions_A':{'floor':[[x,z] for x in [173,197] for z in [-6,6]],'front':[[x,y] for x in [173,197] for y in [8,22]]},'plates':{}}
for name,p in plates.items():
 overlap=p.common(cover).Volume;report['plates'][name]={'cover_overlap_mm3':overlap,'valid':p.isValid(),'volume_mm3':p.Volume};assert overlap<.01,(name,overlap)
 for side,q in [('A',p),('B',p.mirror(V(171.5,0,0),V(1,0,0)))]:
  obj(side+'_Join_'+name,q);mesh(q,R/'assembly'/('Join_'+side+'_'+name+'.stl'));q.exportStep(str(R/'assembly'/('Join_'+side+'_'+name+'.step')))
modified=cover.cut(cutters)
parts={'Wheel':modified.common(Part.makeBox(seam-gap/2+20,200,200,V(-20,-70,-60))), 'Bumper':modified.common(Part.makeBox(300,200,200,V(seam+gap/2,-70,-60)))}
for end,p in parts.items():
 for side,q in [('A',p),('B',p.mirror(V(171.5,0,0),V(1,0,0)))]:
  obj('Cover_'+side+'_'+end,q);q.exportStep(str(R/'assembly'/('Cover_'+side+'_'+end+'_Smooth.step')))
for side in ['A','B']:
 for i,end in enumerate(['Wheel','Bumper']):obj('Cap_'+side+'_'+end,src.getObject('Cap'+side+str(i)).Shape.copy(),'TPU 95A')
# Split fastener gauge: overlapping half-thickness lap with two locating fasteners.
g=Part.read(str(W/'release_v3/tests/Fastener_Span_Gauge.step'));mid=339.3656/2
bolt=Part.makeCompound([Part.makeCylinder(1.7,5,V(x,0,-1)) for x in [mid-5,mid+5]])
gl=g.common(Part.makeBox(mid+10+10,30,5,V(-10,-15,-1))).cut(Part.makeBox(20,30,3,V(mid-10,-15,1.5))).cut(bolt)
gr=g.common(Part.makeBox(200,30,5,V(mid-10,-15,-1))).cut(Part.makeBox(20,30,2.65,V(mid-10,-15,-1))).cut(bolt)
for name,p in [('Wheel',gl),('Bumper',gr)]:obj('Gauge_'+name,p);mesh(p,R/'assembly'/('Gauge_'+name+'.stl'))
d.recompute();d.saveAs(str(R/'assembly/Townace_Ender3_Split_Construction.FCStd'))
(R/'source/cad_checks.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
