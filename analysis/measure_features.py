from pxr import Usd,UsdGeom
import numpy as np,json,zipfile,io
from PIL import Image
s=Usd.Stage.Open('/Users/angelowickramasinghe/Downloads/Van.objcap/models/Van.usdz');m=next(UsdGeom.Mesh(p) for p in s.Traverse() if p.IsA(UsdGeom.Mesh));uv=np.array(UsdGeom.PrimvarsAPI(m).GetPrimvar('st').ComputeFlattened()).reshape(-1,3,2);n=np.load('analysis/aligned.npz');v=n['v'];f=n['f'];cent=v[f].mean(1)
z=zipfile.ZipFile('/Users/angelowickramasinghe/Downloads/Van.objcap/models/Van.usdz');tex=np.array(Image.open(io.BytesIO(z.read(next(n for n in z.namelist() if '_tex' in n)))))/255;uv=uv.mean(1);colors=tex[((1-uv[:,1])*(tex.shape[0]-1)).astype(int),(uv[:,0]*(tex.shape[1]-1)).astype(int)];dark=colors[:,:3].mean(1)<.22
for a,b in [(145,165),(277,296)]:
 mask=(cent[:,0]>a)&(cent[:,0]<b)&(cent[:,1]>2)&(cent[:,1]<12)&(cent[:,2]>-16)&(cent[:,2]<8)&dark
 print('notch dark faces',cent[mask].round(2).tolist())
