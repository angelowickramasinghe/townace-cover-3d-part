from pxr import Usd,UsdGeom
import numpy as np, json, pathlib, subprocess
from PIL import Image,ImageOps,ImageDraw
root=pathlib.Path('/Users/angelowickramasinghe/Downloads/Van.objcap')
files=sorted((root/'images').glob('*'))
thumbs=[]
for i,p in enumerate(files):
 out=pathlib.Path('analysis')/f'capture_{i:02}.jpg'
 subprocess.run(['sips','-s','format','jpeg',str(p),'--out',str(out)],stdout=subprocess.DEVNULL)
 im=Image.open(out); im.thumbnail((240,180)); thumbs.append((i,p.name,im.copy()))
sheet=Image.new('RGB',(1200,220*((len(thumbs)+4)//5)), 'white');d=ImageDraw.Draw(sheet)
for i,name,im in thumbs:
 x=i%5*240;y=i//5*220;sheet.paste(im,(x,y));d.text((x+3,y+182),f'{i}: {name[:16]}',fill='black')
sheet.save('analysis/captures.jpg')
for name,path in [('van',str(root/'models/Van.usdz')),('other','/Users/angelowickramasinghe/Library/Messages/Attachments/33/03/19DFD21A-D77F-4052-B481-911B398AC798/Untitled Object 6.usdz')]:
 s=Usd.Stage.Open(path); print(name,'meters/unit',UsdGeom.GetStageMetersPerUnit(s),'up',UsdGeom.GetStageUpAxis(s))
 s.GetRootLayer().Export(f'analysis/{name}.usda')
 for p in s.Traverse():
  if p.IsA(UsdGeom.Mesh):
   m=UsdGeom.Mesh(p);v=np.array(m.GetPointsAttr().Get());f=np.array(m.GetFaceVertexIndicesAttr().Get());counts=np.array(m.GetFaceVertexCountsAttr().Get());print(p.GetPath(),v.shape,'bounds',v.min(0),v.max(0),'counts',np.unique(counts))
   np.savez(f'analysis/{name}.npz',v=v,f=f.reshape(-1,3));print('transform',UsdGeom.Xformable(p).ComputeLocalToWorldTransform(Usd.TimeCode.Default()))
