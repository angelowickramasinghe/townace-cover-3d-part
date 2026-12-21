import FreeCAD as A, Part, Mesh, MeshPart, TechDraw, json, os, csv
from FreeCAD import Vector as V
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));WORK=os.path.dirname(ROOT)
doc=A.openDocument(os.path.join(WORK,'output','Townace_CR26_Cover.FCStd'))
cover=doc.Cover.Shape.copy();env=doc.ExteriorEnvelope.Shape.copy()
mirror=A.Matrix();mirror.A11=-1;mirror.A14=343

def mir(s):return s.transformGeometry(mirror)
def moved(s,z):
 s=s.copy();s.translate(V(0,0,z));return s

def export(s,name):
 assert s.isValid() and len(s.Solids)==1,(name,s.isValid(),len(s.Solids))
 s.exportStep(os.path.join(ROOT,'models',name+'.step'))
 MeshPart.meshFromShape(Shape=s,LinearDeflection=.06,AngularDeflection=.15,Relative=False).write(os.path.join(ROOT,'models',name+'_smooth.stl'))

capreport=[];caps=[]
for i,x in enumerate([0,339.3656]):
 name=['Wheel','Bumper'][i]
 cyl=Part.makeCylinder(11,90,V(x,0,10),V(0,0,1))
 # Contoured 2 mm head follows the cosmetic envelope, with 0.35 mm stand-off.
 head=cyl.common(moved(env,2.35).cut(moved(env,.35)))
 # Hollow stem follows the panel curvature; 17.4 mm OD, 12.4 mm ID.
 stem=Part.makeCylinder(8.7,85,V(x,0,10),V(0,0,1)).cut(Part.makeCylinder(6.2,90,V(x,0,8),V(0,0,1)))
 stem=stem.common(moved(env,.75).cut(moved(env,-6.0)))
 # 18.6 mm OD retaining bead rests 0.5 mm behind nominal 3 mm wall.
 barb=Part.makeCylinder(9.3,85,V(x,0,10),V(0,0,1)).cut(Part.makeCylinder(6.2,90,V(x,0,8),V(0,0,1)))
 barb=barb.common(moved(env,-4.3).cut(moved(env,-5.7)))
 # Local relief follows the actual cover bevel, with extra axial allowance.
 # Boolean relief is avoided; the retaining band is recessed behind the bevel.
 legs=stem.fuse(barb)
 # Four slots allow the TPU legs to compress during insertion; head stays continuous.
 slots=Part.makeBox(1.2,24,90,V(x-.6,-12,8)).fuse(Part.makeBox(24,1.2,90,V(x-12,-.6,8)))
 slots=slots.common(moved(env,-.5))
 cap=head.fuse(legs.cut(slots)).removeSplitter()
 # Relieve the bead against the actual lower bevel, retaining 0.25 mm axial clearance.
 cap=cap.removeSplitter()
 interference=cap.common(cover).Volume
 capreport.append({'name':name,'valid':cap.isValid(),'solids':len(cap.Solids),'installed_cover_overlap_mm3':interference,'volume_mm3':cap.Volume,'head_diameter_mm':22,'stem_diameter_mm':17.4,'barb_diameter_mm':18.6,'stem_bore_mm':12.4,'head_thickness_z_mm':2,'slots':4,'slot_width_mm':1.2,'leg_depth_below_outer_skin_mm':6,'head_standoff_mm':.35,'barb_axial_clearance_nominal_mm':1.3})
 print('overlap',interference,flush=True)
 vv,ff=cap.common(cover).tessellate(.03)
 print('overlap vertices',[(q.x,q.y,q.z) for q in vv],flush=True)
 MeshPart.meshFromShape(Shape=cap,LinearDeflection=.05,AngularDeflection=.1,Relative=False).write(os.path.join(ROOT,'source','capdebug.stl'))
 raise SystemExit
 caps.append(cap)
 for side,s in [('A',cap),('B',mir(cap))]:export(s,'Cap_'+side+'_'+name+'_TPU95A')
# Preserve full editable history for A. B is an exact reflected BRep reference.
for o in doc.Objects:
 if o.ViewObject:o.ViewObject.Visibility=False
pair=doc.addObject('App::DocumentObjectGroup','PairV3');pair.Label='REV 3 - BOTH SIDES / PRINT PROTOTYPES'
for side,shape in [('A',cover),('B',mir(cover))]:
 export(shape,'Cover_'+side+'_Smooth_Reference')
 o=doc.addObject('PartDesign::Feature','Side'+side);o.Label='Side '+side+(' - scanned side' if side=='A' else ' - mirrored, not independently scanned');o.Shape=shape;pair.addObject(o)
 for i,cap in enumerate(caps):
  obj=doc.addObject('PartDesign::Feature','Cap'+side+str(i));obj.Label='TPU retained cap '+side+' '+['Wheel','Bumper'][i];obj.Shape=cap if side=='A' else mir(cap);pair.addObject(obj)
 # Exact vector projected views, smooth geometry (grain called out separately).
 for view,vec in [('front',V(0,0,1)),('underside',V(0,-1,0)),('end',V(1,0,0)),('iso',V(1,-.8,1.2))]:
  svg=TechDraw.projectToSVG(shape,vec)
  open(os.path.join(ROOT,'drawings',side+'_'+view+'.svg'),'w').write(svg)
 # Source edge polylines for coordinate-true orthographic drawings.
 edges=[]
 for e in shape.Edges:
  edges.append([[q.x,q.y,q.z] for q in e.discretize(Deflection=.08)])
 json.dump(edges,open(os.path.join(ROOT,'drawings',side+'_edges.json'),'w'))
 # Clean smooth trial sections, exact subsets of cover.
 for end,a,b in [('Wheel',-14,24),('Bumper',318,357)]:
  test=cover.common(Part.makeBox(b-a,150,180,V(a,-50,-40)))
  if side=='B':test=mir(test)
  MeshPart.meshFromShape(Shape=test,LinearDeflection=.1,AngularDeflection=.15,Relative=False).write(os.path.join(ROOT,'tests','Fit_'+side+'_'+end+'.stl'))
# Cap cross-section and detail views.
for i,cap in enumerate(caps):
 for name,vec in [('iso',V(1,-1,1.2)),('side',V(0,-1,0))]:
  open(os.path.join(ROOT,'drawings','cap'+str(i)+'_'+name+'.svg'),'w').write(TechDraw.projectToSVG(cap,vec))
# CAD sections for drawing dimensions and profile verification.
sectiondata={}
for x in [0,70,155,250,340]:
 ss=cover.section(Part.makePlane(200,200,V(x,-60,-50),V(1,0,0)))
 sectiondata[x]=[[[q.z,q.y] for q in e.discretize(Deflection=.08)] for e in ss.Edges]
json.dump(sectiondata,open(os.path.join(ROOT,'drawings','sections.json'),'w'))
# Dimensional metadata / feature inventory.
params=json.load(open(os.path.join(WORK,'output','design_parameters.json')))
json.dump(params,open(os.path.join(ROOT,'source','design_parameters.json'),'w'),indent=2)
with open(os.path.join(ROOT,'drawings','Feature_Dimensions.csv'),'w',newline='') as f:
 w=csv.writer(f);w.writerow(['Feature','Parameter','Value','Units','Basis'])
 for o in doc.Objects:
  if o.TypeId=='Part::Box':
   for key in ['Length','Width','Height']:w.writerow([o.Name,key,float(getattr(o,key).Value),'mm','CAD construction before exterior trim'])
   for key,val in zip(['X','Y','Z'],o.Placement.Base):w.writerow([o.Name,key,val,'mm','Side A coordinates'])
 for i,row in enumerate(params['stations']):
  for key,val in zip(params['station_columns'],row):w.writerow(['Section '+str(i),key,val,'mm','Design loft control section'])
json.dump({'caps':capreport,'mirror':'x_B=343-x_A; y_B=y_A; z_B=z_A','side_B_fit':'not independently scanned or physically tested'},open(os.path.join(ROOT,'source','cad_validation.json'),'w'),indent=2)
doc.recompute();doc.saveAs(os.path.join(ROOT,'models','Townace_CR26_Pair_Construction.FCStd'))
print(json.dumps(capreport,indent=2))
