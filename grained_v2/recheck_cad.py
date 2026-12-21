import FreeCAD as A,Part,Mesh,json,os,math
from FreeCAD import Vector as V
root=os.path.dirname(os.path.abspath(__file__));d=A.openDocument(os.path.join(root,'..','output','Townace_CR26_Cover.FCStd'));s=d.Cover.Shape
report={'cad_valid':s.isValid(),'cad_solids':len(s.Solids),'cad_volume_mm3':s.Volume,'errors':[]}
# Exact intersection lengths through the broad outward skin, away from holes.
wall=[]
for x in range(25,321,15):
 for y in [0,5,10,15,20]:
  hits=s.section(Part.makeLine(V(x,y,30),V(x,y,100))).Vertexes
  zz=sorted(v.Point.z for v in hits)
  if len(zz)>=2:wall.append(zz[-1]-zz[-2])
report['front_wall_ray_samples']=len(wall);report['front_wall_thickness_range_mm']=[min(wall),max(wall)]
# Test triangle centroids in addition to original scan vertices.
inside=[];count=0
for f in d.VehicleScan.Mesh.Facets:
 pts=f.Points;q=V(sum(p[0] for p in pts)/3,sum(p[1] for p in pts)/3,sum(p[2] for p in pts)/3)
 if -15<q.x<358 and -25<q.y<45 and -20<q.z<90:
  count+=1
  if s.isInside(q,.01,True):inside.append([q.x,q.y,q.z])
report['scan_face_centroids_tested']=count;report['scan_face_centroids_inside']=len(inside);report['penetrating_centroids']=inside
report['cap_radial_clearance_mm']=.3;report['cap_retention']='NOT VERIFIED: smooth cylindrical stem has clearance, no positive latch; do not regard as a retained friction plug.'
report['mounting']='End fastener axes manually estimated; spacer thickness, screw length and thread engagement unverified.'
report['release_status']='HOLD for vehicle fit-test and printer/material details'
json.dump(report,open(os.path.join(root,'fit_recheck.json'),'w'),indent=2);print(json.dumps(report,indent=2))
