import FreeCAD as A,Part,MeshPart,json
from FreeCAD import Vector as V
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=json.load(open(R/'source/lip_profiles.json'));w=[]
d=A.newDocument('BumperBodyLineReturn')
for i,(x,y,f,b) in enumerate(p['stations']):
 # Inward top return, 2.4 mm thick. Body-facing edge is 1.5 mm outside the measured control envelope.
 inner=b+1.5;outer=f+.02
 assert outer-inner>1,(x,inner,outer)
 pts=[V(x,y,inner),V(x,y,outer),V(x,y-2.4,outer),V(x,y-2.4,inner),V(x,y,inner)]
 q=Part.makePolygon(pts);w.append(q)
 o=d.addObject('Part::Feature','Station'+str(i));o.Shape=q
lip=Part.makeLoft(w,True,True);assert lip.isValid() and len(lip.Solids)==1
ob=d.addObject('Part::Feature','ScanFollowingReturn');ob.Shape=lip;d.recompute();d.saveAs(str(R/'source/Return_Construction.FCStd'));lip.exportStep(str(R/'assembly/Body_Line_Return.step'));MeshPart.meshFromShape(Shape=lip,LinearDeflection=.03,AngularDeflection=.1,Relative=False).write(str(R/'source/Return.stl'))
print('Return:',lip.Volume,'mm3')
