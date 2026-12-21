import FreeCAD as A,Part,json
from pathlib import Path
r=Path(__file__).resolve().parents[1]
d=A.openDocument(str(r/'models/Townace_CR26_Pair_Construction.FCStd'))
s=d.getObject('Cover').Shape
out={}
for x in [0,155,340]:
 wires=s.slice(A.Vector(1,0,0),x)
 out[str(x)]=[[[p.z,p.y] for p in e.discretize(Deflection=.08)] for w in wires for e in w.Edges]
 print(x,len(out[str(x)]))
json.dump(out,open(r/'drawings/sections.json','w'))
