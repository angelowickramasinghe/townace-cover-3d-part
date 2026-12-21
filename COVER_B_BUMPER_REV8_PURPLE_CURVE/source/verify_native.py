from pathlib import Path
import FreeCAD as A,Mesh,json,hashlib
R=Path(__file__).resolve().parents[1]
d=A.openDocument(str(R/'Van_RIGHT_REV8_PURPLE_CURVE_Fit.FCStd'))
o=d.getObject('Exact_REV8_Mesh_HIDDEN');assert o
reference=Mesh.Mesh(str(R/'assembly/Cover_B_Bumper_REV8_RIGHT_SCAN_FRAME.stl'))
# FreeCAD serialises triangle meshes in a stable binary representation.
# Compare the full mesh topology in both native document and current exact STL.
assert o.Mesh.CountFacets==reference.CountFacets
assert o.Mesh.CountPoints==reference.CountPoints
v1,f1=o.Mesh.Topology;v2,f2=reference.Topology
# Native serialisation can reorder vertices. Stable per-facet coordinate hashing removes that order.
def digest(v,f):
 import struct
 rows=[]
 for face in f:
  pts=sorted(tuple(round(c,5) for c in v[i]) for i in face)
  rows.append(b''.join(struct.pack('<3f',*p) for p in pts))
 return hashlib.sha256(b''.join(sorted(rows))).hexdigest()
assert digest(v1,f1)==digest(v2,f2),'Native full mesh differs from current STL'
(R/'source/native_verified.txt').write_text('Exact native mesh and current assembly STL match at 0.00001 mm coordinate precision.\n')
print('Native mesh matches current STL, full topology checked.')
A.closeDocument(d.Name)
