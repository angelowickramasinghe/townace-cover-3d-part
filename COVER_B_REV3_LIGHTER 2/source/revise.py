import FreeCAD as A,Part,MeshPart,json
from FreeCAD import Vector as V
from pathlib import Path
R=Path(__file__).resolve().parents[1];W=R.parent
src=A.openDocument(str(W/'release_v3/models/Townace_CR26_Pair_Construction.FCStd'));old=src.SideA.Shape.copy();env=src.ExteriorEnvelope.Shape.copy()
def mesh(s,n):MeshPart.meshFromShape(Shape=s,LinearDeflection=.04,AngularDeflection=.1,Relative=False).write(str(R/'source'/(n+'.stl')))
def slot(x,z):return Part.makeCylinder(3.5,14,V(x-2.5,0,z-1)).fuse(Part.makeCylinder(3.5,14,V(x+2.5,0,z-1))).fuse(Part.makeBox(5,7,14,V(x-2.5,-3.5,z-1)))
mounts=[]
for i,(x,z,front) in enumerate([(0,12,51),(339.3656,16,55)]):
 p=Part.makeBox(28,29,8,V(x-14,-18,z)).fuse(Part.makeBox(28,6,front-z,V(x-14,-16,z)))
 for dx in [-14,11]:
  # Full-height side webs carry the bolt load to the skin, outside the tool/washer path.
  p=p.fuse(Part.makeBox(3,23,front-z-2,V(x+dx,-12,z+2)))
 p=p.common(env).cut(slot(x,z)).removeSplitter();mounts.append(p)
reinforcement=Part.makeCompound(mounts);mesh(reinforcement,'Mount_Additions')
def window(x0,x1,z0,z1,r=4):
 p=Part.makeBox(x1-x0-2*r,30,z1-z0,V(x0+r,-30,z0)).fuse(Part.makeBox(x1-x0,30,z1-z0-2*r,V(x0,-30,z0+r)))
 for x in [x0+r,x1-r]:
  for z in [z0+r,z1-r]:p=p.fuse(Part.makeCylinder(r,30,V(x,-30,z),V(0,1,0)))
 return p
oldwindows=[window(a,b,-8,c) for a,b,c in [(20,69,39),(79,149,42),(209,219,43),(229,280,48),(290,319,40)]]
newwindows=[window(a,b,z0,z1,r=3) for a,b,z0,z1 in [(18,70,-11,40),(78,150,-11,43),(158,170,18,45),(200,220,18,48),(228,281,-11,54),(289,322,-11,43),(-8,12,-11,6),(325,349,-11,8)]]
windows=oldwindows[0].multiFuse(oldwindows[1:]+newwindows).removeSplitter()
mesh(windows,'Floor_Windows')
# Two self-locating dowels extend from bumper half into blind wheel-half sockets.
wheel=[];bumper=[];pins=[];sockets=[]
for z in [28,40]:
 wheel.append(Part.makeBox(10.85,11,10,V(174,-16,z-5)))
 bumper.append(Part.makeBox(10.85,11,10,V(185.15,-16,z-5)))
 pin=Part.makeCylinder(1.95,5.1,V(185.65,-10,z),V(-1,0,0)).fuse(Part.makeCone(1.95,1.55,1.5,V(180.55,-10,z),V(-1,0,0)))
 pins.append(pin)
 socket=Part.makeCylinder(2.3,7.5,V(185.35,-10,z),V(-1,0,0)).fuse(Part.makeCone(2.8,2.3,.8,V(185.05,-10,z),V(-1,0,0)))
 sockets.append(socket)
wa=Part.makeCompound(wheel);ba=bumper[0].multiFuse(bumper[1:]+pins).removeSplitter();sc=Part.makeCompound(sockets)
for name,s in [('Wheel_Additions',wa),('Bumper_Additions',ba),('Sockets',sc)]:mesh(s,name)
# Preserve feature tools as native CAD for future editing; final grained shells use mesh booleans.
d=A.newDocument('CoverB_Revision3_Feature_Tools')
for name,shape in [('MountReinforcement',reinforcement),('FloorWindowCuts',windows),('WheelSocketBosses',wa),('BumperPinsAndBosses',ba),('SocketCuts',sc)]:
 o=d.addObject('Part::Feature',name);o.Shape=shape.mirror(V(171.5,0,0),V(1,0,0))
d.recompute();d.saveAs(str(R/'source/Feature_Tools.FCStd'))
print('Saved native feature tools; generate final grained parts with meshes.py.')
