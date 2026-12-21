import sys,os,json,math
import FreeCAD as App,Part,Sketcher,Mesh,MeshPart
from FreeCAD import Vector as V
ROOT=os.path.dirname(os.path.abspath(__file__))
p=json.load(open(os.path.join(ROOT,'design_parameters.json')))
doc=App.newDocument('TownaceCover')
doc.Label='Townace CR26 — scan-fitted cover prototype'
sections=doc.addObject('App::DocumentObjectGroup','Sections');sections.Label='01 • Editable shell cross sections (mm)'
construction=doc.addObject('App::DocumentObjectGroup','Construction');construction.Label='02 • Mounts and construction'
refs=doc.addObject('App::DocumentObjectGroup','References');refs.Label='03 • Scan reference and mounting datums'
meta=doc.addObject('App::FeaturePython','DesignInfo');meta.addProperty('App::PropertyString','Status').Status=p['status'];meta.addProperty('App::PropertyLength','ScanBoltSpan').ScanBoltSpan=p['bolt_span'];meta.addProperty('App::PropertyLength','NominalWall').NominalWall=p['wall'];meta.addProperty('App::PropertyString','Provenance').Provenance=p['notes']
# Local axes: X along the two end fasteners, Y up, Z out of vehicle.
# Each closed C section is a 3 mm shell, open at top and behind the rail.
wires=[];outlines=[]
for i,(x,top,front,bottom) in enumerate(p['stations']):
 t=p['wall'];back=p['back_return_Z']
 # coordinates in the section plane: (outward Z, vertical Y)
 points=[(front,top),(front+5,top-6),(front+5,bottom+10),(front+3,bottom+5),(front-2,bottom+1),(front-8,bottom),(back,bottom),(back,bottom+t),(front-8,bottom+t),(front-3,bottom+t+1),(front,bottom+t+4),(front+2,bottom+t+9),(front+2,top-7),(front-t,top)]
 sk=doc.addObject('Sketcher::SketchObject','Section%02d'%i);sections.addObject(sk);sk.Label='Section X = %.1f mm'%x
 # local sketch u=Z,v=Y,n=-X
 sk.Placement=App.Placement(V(x,0,0),App.Rotation(V(0,1,0),-90))
 # rotation maps local X to +Z, local Y to +Y
 for j,a in enumerate(points):
  b=points[(j+1)%len(points)];idx=sk.addGeometry(Part.LineSegment(V(a[0],a[1],0),V(b[0],b[1],0)),False);sk.addConstraint(Sketcher.Constraint('Block',idx))
 wires.append(sk);outlines.append(points)
shell=doc.addObject('Part::Loft','ShellLoft');shell.Sections=wires;shell.Solid=True;shell.Ruled=False;shell.Closed=False;construction.addObject(shell)
doc.recompute()
if not shell.Shape.isValid():raise RuntimeError('Shell loft is invalid')
# Mounting ears reuse end-fastener locations, with longitudinal tolerance slots.
additions=[]
def box(name,l,w,h,base):
 o=doc.addObject('Part::Box',name);o.Length=l;o.Width=w;o.Height=h;o.Placement.Base=V(*base);construction.addObject(o);additions.append(o);return o
for i,(x,y,z) in enumerate(p['mounts']):
 box('EndMount%d'%i,22,29,4,(x-11,-18,z))
 # horizontal foot joins the rear mounting ear to the outer skin.
 box('MountFoot%d'%i,22,4,(49 if i==0 else 53)-z,(x-11,-16,z))
 # two vertical gussets beneath each screw axis, leaving tool access.
 for j,dx in enumerate([-10,8]):box('Gusset%d%d'%(i,j),2,12,(51 if i==0 else 55)-(z+2),(x+dx,-12,z+2))
# Underside support ribs; kept away from the scanned flange.
for i,x in enumerate([74,154,224,285]):
 front=next(s[2] for s in p['stations'] if s[0]>=x)
 box('UndersideRib%d'%i,2.4,4,front+12,(x-1.2,-16,-12))
# End cheeks below the rail; upper relief lets the scanned flange pass.
for i,(x,top,front,bottom) in enumerate([p['stations'][0],p['stations'][-1]]):
 bx=x if i==0 else x-2.5
 box('EndCheek%d'%i,2.5,4,front+16,(bx,bottom,-16))
fused=doc.addObject('Part::MultiFuse','ReinforcedShell');fused.Shapes=[shell]+additions;construction.addObject(fused);doc.recompute()
# Trim reinforcement to the styled exterior envelope; no ribs protrude outside.
envsecs=[]
for i,((x,top,front,bottom),pts) in enumerate(zip(p['stations'],outlines)):
 poly=pts[:7]+[(p['back_return_Z'],top)]
 vs=[V(x,b,a) for a,b in poly];vs.append(vs[0])
 o=doc.addObject('PartDesign::Feature','EnvelopeSection%02d'%i);o.Shape=Part.makePolygon(vs);construction.addObject(o);envsecs.append(o)
env=doc.addObject('Part::Loft','ExteriorEnvelope');env.Sections=envsecs;env.Solid=True;env.Ruled=False;construction.addObject(env)
doc.recompute()
trimmed=[]
for i,obj in enumerate(additions):
 piece=doc.addObject('PartDesign::Feature','TrimmedRib%02d'%i);piece.Shape=obj.Shape.common(env.Shape);construction.addObject(piece);trimmed.append(piece)
trim=doc.addObject('Part::MultiFuse','TrimmedReinforcement');trim.Shapes=[shell]+trimmed;trim.Refine=True;construction.addObject(trim);doc.recompute()
# Capsule slots through rear ears; circular access windows through the cosmetic face.
cutters=[]
for i,(x,y,z) in enumerate(p['mounts']):
 r=p['mount_slot_width']/2;delta=(p['mount_slot_length']-2*r)/2
 a=Part.makeCylinder(r,8,V(x-delta,y,z-2),V(0,0,1));b=Part.makeCylinder(r,8,V(x+delta,y,z-2),V(0,0,1));c=Part.makeBox(2*delta,2*r,8,V(x-delta,y-r,z-2));cutters.append(a.fuse(b).fuse(c))
 cutters.append(Part.makeCylinder(p['access_diameter']/2,80,V(x,y,20),V(0,0,1)))
# Drain slots in the floor.
for x in [48,108,188,258,314]:cutters.append(Part.makeBox(8,15,4,V(x,-24,12)))
ct=doc.addObject('PartDesign::Feature','ToolingCuts');ct.Shape=Part.makeCompound(cutters);construction.addObject(ct)
cover=doc.addObject('Part::Cut','Cover');cover.Label='Cover — 3 mm shell, mounting ears and access holes';cover.Base=trim;cover.Tool=ct;cover.Refine=True
doc.recompute()
# Separate friction-cap concepts for the two access windows, kept separate from the cover export.
caps=[]
for i,(x,y,z) in enumerate(p['mounts']):
 # Find local exterior surface along screw/tool axis.
 line=Part.makeLine(V(x,0,15),V(x,0,110));hits=cover.Shape.section(line).Vertexes
 depths=[v.Point.z for v in hits];front=max(depths) if depths else (54 if i==0 else 59)
 # Access cut erases axis surface: interpolate front profile at neighbouring X.
 ss=p['stations'];j=next(j for j in range(len(ss)-1) if ss[j][0]<=x<=ss[j+1][0]);q=(x-ss[j][0])/(ss[j+1][0]-ss[j][0]);front=ss[j][2]*(1-q)+ss[j+1][2]*q+5
 stem=Part.makeCylinder(8.7,3.0,V(x,0,front-3),V(0,0,1));head=Part.makeCylinder(11,1.5,V(x,0,front),V(0,0,1));o=doc.addObject('PartDesign::Feature','AccessCap%d'%i);o.Label='Removable access cap %d — fit prototype'%(i+1);o.Shape=stem.fuse(head);caps.append(o)
# Original scan is preserved in the cover's fitting coordinate system.
scan=doc.addObject('Mesh::Feature','VehicleScan');scan.Label='Van.usdz • metric scan • aligned reference';scan.Mesh=Mesh.Mesh(os.path.join(ROOT,'..','analysis','scan_aligned_mm.stl'));refs.addObject(scan)
for i,(x,y,z) in enumerate(p['mounts']+p['notch_reference_centres']):
 o=doc.addObject('PartDesign::Feature','MountDatum%d'%i);o.Label=('End fastener ' if i<2 else 'Observed notch ')+str(i+1);o.Shape=Part.makeSphere(1.5,V(x,y,0 if i<2 else z));refs.addObject(o)
for obj in doc.Objects:
 if hasattr(obj,'ViewObject') and obj.ViewObject:obj.ViewObject.Visibility=False
for obj in [cover]+caps:
 if obj.ViewObject:obj.ViewObject.Visibility=True;obj.ViewObject.ShapeColor=(0.065,0.068,0.075);obj.ViewObject.LineColor=(0.15,0.15,0.17)
if scan.ViewObject:scan.ViewObject.ShapeColor=(0.73,0.74,0.78);scan.ViewObject.Transparency=70
if cover.ViewObject:cover.ViewObject.DisplayMode='Flat Lines'
doc.recompute()
shape=cover.Shape
report={'valid':shape.isValid(),'solids':len(shape.Solids),'volume_mm3':shape.Volume,'bounds_mm':[shape.BoundBox.XLength,shape.BoundBox.YLength,shape.BoundBox.ZLength]}
if not shape.isValid() or len(shape.Solids)!=1 or shape.Volume<100000 or shape.BoundBox.XLength<370:raise RuntimeError(str(report))
shape.exportStep(os.path.join(ROOT,'Townace_CR26_Cover.step'))
mesh=MeshPart.meshFromShape(Shape=shape,LinearDeflection=0.15,AngularDeflection=0.15,Relative=False);mesh.write(os.path.join(ROOT,'Townace_CR26_Cover.stl'))
for i,cap in enumerate(caps):MeshPart.meshFromShape(Shape=cap.Shape,LinearDeflection=0.08,AngularDeflection=0.15,Relative=False).write(os.path.join(ROOT,'Access_Cap_%d.stl'%(i+1)))
# Short trial section containing wheel-side mount to check scan scale, clearance and hardware.
coupon=shape.common(Part.makeBox(38,150,160,V(-14,-50,-40)))
coupon.exportStep(os.path.join(ROOT,'Fit_Test_Wheel_End.step'));MeshPart.meshFromShape(Shape=coupon,LinearDeflection=0.15,AngularDeflection=0.15,Relative=False).write(os.path.join(ROOT,'Fit_Test_Wheel_End.stl'))
coupon2=shape.common(Part.makeBox(39,150,160,V(318,-50,-40)))
coupon2.exportStep(os.path.join(ROOT,'Fit_Test_Bumper_End.step'))
MeshPart.meshFromShape(Shape=coupon2,LinearDeflection=0.15,AngularDeflection=0.15,Relative=False).write(os.path.join(ROOT,'Fit_Test_Bumper_End.stl'))
# Mesh-vertex interference diagnostic. Scan is an open, noisy surface, not a watertight body.
inside=[]
for pt in scan.Mesh.Points:
 v=pt.Vector
 if -15<v.x<358 and -25<v.y<45 and -20<v.z<90 and shape.isInside(v,0.05,True):inside.append([v.x,v.y,v.z])
report['scan_vertices_inside_cover']=len(inside);report['interference_points']=inside;report['coupon_valid']=coupon.isValid();report['coupon_solids']=len(coupon.Solids)
json.dump(report,open(os.path.join(ROOT,'validation.json'),'w'),indent=2)
doc.recompute();doc.saveAs(os.path.join(ROOT,'Townace_CR26_Cover.FCStd'))
print(json.dumps(report,indent=2))
