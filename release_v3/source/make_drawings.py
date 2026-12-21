from pathlib import Path
import json,io,re,math,csv
import numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.colors import HexColor,black,white
from reportlab.graphics import renderPDF
from svglib.svglib import svg2rlg
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'drawings';MM=72/25.4
P=json.load(open(ROOT/'source/design_parameters.json'))
C=canvas.Canvas(str(D/'Townace_CR26_Engineering_Drawings_A4.pdf'),pagesize=landscape(A4))
C.setTitle('Toyota Townace CR26 - Two-side trim cover - Revision 3 engineering drawings')
C.setAuthor('CAD reconstruction from supplied scan')
INK=HexColor('#18222d');BLUE=HexColor('#1c5c80');GREY=HexColor('#66717b');PALE=HexColor('#e8eef2');RED=HexColor('#a1412c')
def line(x1,y1,x2,y2,color=INK,width=.25):
 C.setStrokeColor(color);C.setLineWidth(width*MM);C.line(x1*MM,y1*MM,x2*MM,y2*MM)
def text(x,y,s,size=8,color=INK,bold=False,align='left'):
 C.setFillColor(color);C.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
 getattr(C,{'left':'drawString','right':'drawRightString','center':'drawCentredString'}[align])(x*MM,y*MM,str(s))
def box(x,y,w,h,fill=None):
 C.setStrokeColor(INK);C.setLineWidth(.2*MM)
 if fill:C.setFillColor(fill)
 C.rect(x*MM,y*MM,w*MM,h*MM,stroke=1,fill=int(fill is not None))
def arrow(x,y,dx,dy):
 n=math.hypot(dx,dy);dx/=n;dy/=n
 p=C.beginPath();p.moveTo(x*MM,y*MM);p.lineTo((x+2.0*dx+.5*dy)*MM,(y+2*dy-.5*dx)*MM);p.lineTo((x+2*dx-.5*dy)*MM,(y+2*dy+.5*dx)*MM);p.close();C.setFillColor(INK);C.drawPath(p,fill=1,stroke=0)
def dimh(a,b,y,ya,yb,label):
 line(a,ya,a,y+2,GREY,.15);line(b,yb,b,y+2,GREY,.15);line(a,y,b,y,INK,.15);arrow(a,y,1,0);arrow(b,y,-1,0);text((a+b)/2,y+1.4,label,8,align='center')
def dimv(x,a,b,xa,xb,label):
 line(xa,a,x+2,a,GREY,.15);line(xb,b,x+2,b,GREY,.15);line(x,a,x,b,INK,.15);arrow(x,a,0,1);arrow(x,b,0,-1)
 C.saveState();C.translate((x-1.3)*MM,(a+b)/2*MM);C.rotate(90);text(0,0,label,8,align='center');C.restoreState()
def leader(pts,label,x,y):
 for a,b in zip(pts[:-1],pts[1:]):line(*a,*b,INK,.18)
 arrow(*pts[0],pts[1][0]-pts[0][0],pts[1][1]-pts[0][1]);text(x,y,label,7.5)
def para(x,y,lines,size=8,leading=4.4,color=INK):
 for t in lines:text(x,y,t,size,color);y-=leading
 return y
def table(x,y,widths,rows,rowh=6,size=7.6,headers=True):
 total=sum(widths)
 for i,row in enumerate(rows):
  yy=y-(i+1)*rowh
  if i==0 and headers:box(x,yy,total,rowh,PALE)
  else:box(x,yy,total,rowh)
  xx=x
  for j,(w,val) in enumerate(zip(widths,row)):
   if j:line(xx,yy,xx,yy+rowh,GREY,.12)
   text(xx+1.5,yy+1.7,val,size,bold=i==0 and headers);xx+=w
 return y-len(rows)*rowh

def view(name,x,y,w,h,scale=None):
 raw=(D/name).read_text()
 if '<svg' not in raw:raw='<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000">'+raw+'</svg>'
 # Keep vector curves and suppress unexpectedly broad default SVG strokes.
 raw=re.sub(r'stroke-width="[^"]+"','stroke-width="0.3"',raw)
 drawing=svg2rlg(io.BytesIO(raw.encode()))
 if scale is not None:
  # Undo SVG CSS px conversion; retain actual CAD millimetres.
  drawing.contents[0].transform = ((0,-1,-1,0,0,0) if 'underside' in name else (1,0,0,1,0,0) if '_end' in name else (1,0,0,-1,0,0))
 bounds=drawing.getBounds();x0,y0,x1,y1=bounds
 sf=min(w/(x1-x0),h/(y1-y0)) if scale is None else scale
 # SVG numeric units are source mm. Convert directly into PDF points.
 C.saveState();C.translate(x*MM,y*MM);C.scale(sf*MM,sf*MM);C.translate(-x0,-y0);renderPDF.draw(drawing,C,0,0);C.restoreState()
 return (x,y,(x1-x0)*sf,(y1-y0)*sf)
def page(n,title,subtitle,part='TC-CR26-TRIM',scale='AS SHOWN'):
 box(8,8,281,194)
 text(13,195,title,14,bold=True);text(13,189,subtitle,8,color=GREY)
 text(284,195,'REV 3',11,color=BLUE,bold=True,align='right');text(284,189,'PROTOTYPE / FIT CHECK REQUIRED',7.5,color=RED,align='right')
 line(8,185,289,185,INK,.25)
 box(8,8,281,19);line(8,17,289,17)
 for x in [105,177,222,260]:line(x,8,x,27)
 text(11,22,'TOYOTA TOWNACE CR26',9,bold=True);text(11,12,'LOWER EXTERIOR TRIM COVER',7.5)
 text(108,22,part,8,bold=True);text(108,12,'DATE 2026-10-11',7.5)
 text(180,22,'UNITS: mm',8,bold=True);text(180,12,'DO NOT SCALE',7.5)
 text(225,22,'SCALE',7.5);text(225,12,scale,8,bold=True)
 text(263,22,'A4',9,bold=True);text(263,12,f'{n} / 6',8)
def finish():C.showPage()

# 1 / 2. Actual CAD-projected orthographic and isometric views.
for side,num in [('A',1),('B',2)]:
 page(num,'SIDE '+side+' - GENERAL ARRANGEMENT',('Scanned side. Wheel end appears at left in front view.' if side=='A' else 'Mirrored counterpart. Wheel end appears at right in front view.'),'TC-CR26-'+side,'1:2 / ISO NTS')
 x0,y0=19,137
 front=view(side+'_front.svg',x0,y0,186,35,scale=.5)
 fw,fh=front[2:];text(x0,173,'FRONT - LOOKING TOWARD -Z',8,bold=True)
 dimh(x0,x0+fw,180,y0+fh,y0+fh,'371.0')
 dimv(211,y0,y0+fh,x0+fw,x0+fw,'58.4 envelope')
 # Hole centres expressed from the left end of each handed part.
 ca,cb=([14,353.3656] if side=='A' else [17.6344,357])
 hy=y0+18.4364*.5
 for xx in [x0+ca*.5,x0+cb*.5]:
  C.setDash(3,2);line(xx,hy-6,xx,hy+6,BLUE,.13);line(xx-6,hy,xx+6,hy,BLUE,.13);C.setDash()
 dimh(x0+ca*.5,x0+cb*.5,124,hy,hy,'339.4 REF - verify on vehicle')
 text(x0,119,f'Left end to fastener axis: {ca:.2f}; right fastener to right end: {371-cb:.2f}',7.5)
 text(222,175,'3D ISOMETRIC',8,bold=True);view(side+'_iso.svg',221,133,62,36)
 text(221,128,'Smooth shape shown;',7);text(221,124,'grain: 0.25 max outward.',7)
 text(19,108,'UNDERSIDE - LOOKING TOWARD +Y',8,bold=True)
 v=view(side+'_underside.svg',19,57,186,48,scale=.5)
 dimv(211,v[1],v[1]+v[3],19+v[2],19+v[2],'91.8 max with grain')
 text(224,105,'END - LOOKING TOWARD -X',7.5,bold=True);view(side+'_end.svg',228,65,50,32,scale=.5)
 para(14,47,[
 '1. Nominal shell wall 3.0; raised pebble grain added only to the exterior face. Matching surfaces remain smooth.',
 '2. Two 18.0 tool-access openings cover two 7.0 x 12.0 mounting slots. Slots and hardware are shown on sheet 4.',
 '3. Side B uses xB = 343.0 - xA, yB = yA, zB = zA. Do not assume opposite-side vehicle mounts are identical.'
 ],7.5,4.3)
 finish()

# 3. Section-driven freeform geometry.
page(3,'SHELL SECTIONS AND LOFT CONTROL DIMENSIONS','All coordinates below are Side A source coordinates; Side B uses the reflection on sheet 2.','TC-CR26-SECTIONS','SECTIONS 1:1')
sections=json.load(open(D/'sections.json'))
for x,ox in [(0,19),(155,113),(340,205)]:
 text(ox,181,f'SECTION X = {x}',9,bold=True)
 # Profile coordinates are Z horizontal, Y vertical, in mm.
 for edge in sections[str(x)]:
  for p,q in zip(edge[:-1],edge[1:]):line(ox+p[0]+16,137+p[1],ox+q[0]+16,137+q[1],INK,.2)
 text(ox,114,'Z outward ->     Y upward',7,color=GREY)
text(14,108,'CONTROL STATIONS (NOT MEASURED OEM DIMENSIONS)',9,bold=True)
rows=[['X','Top Y','Front Z','Bottom Y','Back Z']]
for x,t,f,b in P['stations']:rows.append([f'{x:.0f}',f'{t:.0f}',f'{f:.0f}',f'{b:.0f}','-16'])
table(14,103,[24,25,27,28,25],rows,rowh=5.1,size=7.5)
text(151,108,'CLOSED SECTION POLYGON - (Z,Y)',9,bold=True)
text(151,103,'F=Front Z, T=Top Y, B=Bottom Y, t=3.0',7.5)
pts=['1 (F,T)','2 (F+5,T-6)','3 (F+5,B+10)','4 (F+3,B+5)','5 (F-2,B+1)','6 (F-8,B)','7 (-16,B)','8 (-16,B+t)','9 (F-8,B+t)','10 (F-3,B+t+1)','11 (F,B+t+4)','12 (F+2,B+t+9)','13 (F+2,T-7)','14 (F-t,T)']
for j in range(7):
 text(151,96-j*5.1,pts[j],7.8);text(216,96-j*5.1,pts[j+7],7.8)
para(151,56,['Join 1-14 and close to 1. Smooth solid loft through',
 'the 12 stations in the supplied FreeCAD construction.',
 'Trim reinforcements to the exterior envelope.',
 'Use the CAD/STL for the freeform surface; table values',
 'define controls, not intermediate surface extrema.'],7.5,4.4)
finish()

# 4. Mounts and construction feature dimensions.
page(4,'MOUNTING INTERFACES AND REINFORCEMENT','Mounting concept uses existing end-fastener positions. Actual thread, length and spacer stack remain to be checked.','TC-CR26-MOUNTS','DETAIL 2:1')
text(17,175,'MOUNT EAR / SLOT DETAIL',9,bold=True)
# Native 22 x 29 tab rectangle at 2:1. Slot is 12 x 7, centred 18 above lower edge.
ox,oy,s=27,92,2
box(ox,oy,22*s,29*s)
C.setStrokeColor(INK);C.setLineWidth(.25*MM)
C.roundRect((ox+5*s)*MM,(oy+14.5*s)*MM,12*s*MM,7*s*MM,3.5*s*MM,stroke=1,fill=0)
dimh(ox,ox+44,158,150,150,'22.0');dimv(18,oy,oy+58,ox,ox,'29.0')
dimh(ox+10,ox+34,oy+22,oy+29,oy+29,'12.0');dimv(78,oy+29,oy+43,ox+34,ox+34,'7.0')
text(27,85,'Slot axis 18.0 above lower ear edge.',7.5);text(27,80,'Ear thickness: 4.0 along Z.',7.5)
text(103,176,'MOUNT / NOTCH COORDINATES',9,bold=True)
rows=[['Feature','Side A X','Side B X','Y','Rear Z'],['Wheel fastener','0.00','343.00','0','12'],['Bumper fastener','339.37','3.63','0','16'],['Observed notch 1','154.00','189.00','8','-6.5'],['Observed notch 2','285.50','57.50','8','1.5']]
table(102,171,[55,30,30,18,33],rows,6.6,7.5)
para(103,132,['Fastener pitch: 339.3656 design / 339.4 REF from scan.',
 'Notches are reference-only; no unmeasured OEM clips are modelled.',
 'The 7 mm slots are design choices, not a measured thread diameter.',
 'Select screw thread to match the vehicle. Determine screw length',
 'and rigid spacer thickness from the fitted coupon and actual gap.'],7.8,4.5)
text(103,104,'ADDITIVE FEATURES BEFORE EXTERIOR TRIM',9,bold=True)
rows=[['Feature','Count / location','Dimensions / extent'],['End ears','2, at fastener axes','22 X x 29 Y x 4 Z'],['Gussets','2 per ear; dx -10,+8','2 X x 12 Y; Y=-12..0'],['Underside ribs','X=74,154,224,285','2.4 X x 4 Y; Y=-16..-12'],['End cheeks','X=-14 and 354.5','2.5 X x 4 Y; trimmed'],['Drain slots','X=48,108,188,258,314','8 X x 4 Z; Z=12..16'],['Tool-access holes','2 per cover','18.0 diameter, axis +Z']]
table(102,99,[38,66,62],rows,6.7,7.4)
para(14,64,['Source origin: wheel-end fastener centre at X=0, Y=0.',
 'A is the scanned geometry; B is its reflection.',
 'Do not drill the van to compensate for an unverified fit.',
 'Full construction sizes and positions are supplied in',
 'Feature_Dimensions.csv alongside these drawings.'],7.5,4.6)
text(14,34,'Critical checks: both end coupons, physical fastener spacing, stand-off gap, and tyre/body movement clearance.',8,color=RED,bold=True)
finish()

# 5. New retaining cap details and sample.
page(5,'RETAINED ACCESS CAPS AND GRAIN SAMPLE','Four handed caps: A-Wheel, A-Bumper, B-Wheel and B-Bumper. Use the matching named file.','TC-CR26-CAPS','DETAIL NTS')
text(17,175,'WHEEL-END CAP - CONTOURED HEAD',9,bold=True)
view('cap0_iso.svg',24,126,69,42);view('cap0_side.svg',118,136,66,22)
text(112,124,'Head follows cover curvature.',8);text(112,119,'Two upper barbed legs retain the cap;',8);text(112,114,'lower legs clear the mounting gussets.',8)
text(211,175,'BUMPER-END CAP',9,bold=True);view('cap1_iso.svg',215,125,62,42)
rows=[['Cap feature','Nominal dimension'],['Head diameter','22.0'],['Head thickness along Z','2.0'],['Head clearance from outer skin','0.35'],['Stem outside / inside diameter','17.4 / 12.4'],['Retaining bead outside diameter','18.6'],['Panel aperture diameter','18.0'],['Radial bead interference at insertion','0.30'],['Four flexible-leg slot widths','1.20'],['Leg depth behind outer skin','6.0'],['Bead extent behind outer skin','3.5 to 4.9'],['Bead limited to upper region','Y >= +1.0'],['Nominal rear-wall / bead clearance','0.50']]
table(15,108,[81,74],rows,5.25,7.4)
text(181,106,'MATERIAL: BLACK TPU 95A',9,bold=True)
para(181,99,['Print caps separately from the ASA covers.',
 'The bead must flex through the 18 mm opening.',
 'Do not print the caps in rigid ASA.',
 'Trial-fit in the ASA end coupons, then confirm',
 'insertion, removal and pull-out retention.',
 'Retention is designed, not physically load-tested.'],7.7,4.6)
text(181,70,'GRAIN APPROVAL SAMPLE',9,bold=True)
box(190,40,40,25)
dimh(190,230,35,40,40,'40.0');dimv(236,40,65,230,230,'25.0')
text(181,31,'Base 3.0 + grain 0.25 max; pebble pitch ~1.5.',7.5)
finish()

# 6. Printer setup, bed placement and release checks.
page(6,'PRINT SETUP, PARTS LIST AND CHECKS','Prepared for prototype fabrication. Digital geometry checks do not certify vehicle fit or road-use retention.','TC-CR26-PRINT','BED NTS')
text(15,175,'SELECTED COMMON PRINTING SETUP',10,bold=True)
rows=[['Setting','Starting choice'],['Printer / chamber','K2 Plus or equivalent enclosed FDM'],['Usable build volume','350 x 350 x 350'],['Nozzle / filament','0.4 mm / 1.75 mm'],['Cover material','Black ASA, vendor-calibrated profile'],['Cap material','Black TPU 95A, separate direct feed'],['Layer height / extrusion width','0.16 / 0.45 mm'],['Perimeters / top-bottom layers','6 / 6'],['Infill / brim','30% gyroid / 8 mm'],['Scaling','100%; no arbitrary shrink compensation'],['Supports','Non-cosmetic underside and ear bridges']]
table(15,169,[58,98],rows,6.0,7.7)
text(190,175,'ONE COVER PER BUILD',9,bold=True)
bx,by,bw=190,86,80;box(bx,by,bw,bw)
# Actual model footprint points, transformed into the 350 mm build frame.
foot=json.load(open(ROOT/'source/mesh_validation.json'))['bed_footprints']['A']['hull_xy']
pp=C.beginPath();pp.moveTo((bx+foot[0][0]/350*bw)*MM,(by+foot[0][1]/350*bw)*MM)
for a,b in foot[1:]:pp.lineTo((bx+a/350*bw)*MM,(by+b/350*bw)*MM)
pp.close();C.setFillColor(PALE);C.setStrokeColor(BLUE);C.drawPath(pp,fill=1,stroke=1)
dimh(bx,bx+bw,by-6,by,by,'350 bed')
text(186,73,'45 degrees: ~312 x 312 footprint.',7.5);text(186,68,'With 8 mm brim: ~328 x 328.',7.5);text(186,63,'Height ~58.4; verify supports in slicer.',7.5)
text(15,94,'TRIAL PRINTS BEFORE THE FULL PAIR',9,bold=True)
para(15,87,['1. ASA grain sample; four ASA end coupons (A/B, wheel/bumper).',
 '2. TPU caps in their matching coupons; test that each bead holds.',
 '3. Fastener-span gauge, then measure the actual van on BOTH sides.',
 '4. Confirm correct threads, screw length, rigid spacers and washers.',
 '5. Inspect sliced paths, supports, bed fit and material calibration.',
 'Final quantity: 2 ASA covers + 4 matching TPU caps.'],7.8,4.6)
text(15,55,'MATERIAL REFERENCE SETTINGS - FOLLOW YOUR FILAMENT PROFILE',8.5,bold=True)
para(15,49,['Prusament ASA reference: nozzle 260 C; bed 105 C first / 110 C thereafter.',
 'Prusament TPU 95A reference: nozzle 220-240 C; bed 55-75 C.',
 'Sources: help.prusa3d.com/article/asa_1809 ; /article/prusament-tpu-95a-material-guide_899653',
 'Printer source: creality.com/campaigns/k2-series-buying-guide . No G-code or physical print was produced.'],7.0,4.5)
finish();C.save()
print(D/'Townace_CR26_Engineering_Drawings_A4.pdf')
