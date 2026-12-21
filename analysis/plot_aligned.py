from pxr import Usd,UsdGeom
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from PIL import Image
import zipfile,io
paths={'van':'/Users/angelowickramasinghe/Downloads/Van.objcap/models/Van.usdz','other':'/Users/angelowickramasinghe/Library/Messages/Attachments/33/03/19DFD21A-D77F-4052-B481-911B398AC798/Untitled Object 6.usdz'}
for name,path in [('van',paths['van'])]:
 s=Usd.Stage.Open(path);m=next(UsdGeom.Mesh(p) for p in s.Traverse() if p.IsA(UsdGeom.Mesh));v=np.array(m.GetPointsAttr().Get())*1000;f=np.array(m.GetFaceVertexIndicesAttr().Get()).reshape(-1,3)
 reg=__import__('json').load(open('analysis/registration.json'));v=(v-np.array(reg['origin_mm']))@np.array(reg['axes_columns'])
 uv=np.array(UsdGeom.PrimvarsAPI(m).GetPrimvar('st').ComputeFlattened());print(name,'uv',uv.shape)
 z=zipfile.ZipFile(path);tex=np.array(Image.open(io.BytesIO(z.read(next(n for n in z.namelist() if '_tex' in n)))))/255
 if len(uv)==len(v):uv=uv[f]
 else:uv=uv.reshape(-1,3,2)
 uv=uv.mean(1);col=tex[np.clip(((1-uv[:,1])*tex.shape[0]).astype(int),0,tex.shape[0]-1),np.clip((uv[:,0]*tex.shape[1]).astype(int),0,tex.shape[1]-1)]
 fig,axs=plt.subplots(3,1,figsize=(15,10))
 for ax,(a,b,c) in zip(axs,[(0,1,2),(0,2,1),(2,1,0)]):
  ix=np.argsort(v[f,c].mean(1));ax.add_collection(PolyCollection(v[f[ix]][:,:,[a,b]],facecolors=col[ix],edgecolors='none'));ax.autoscale();ax.set_aspect('equal');ax.set_xlabel('XYZ'[a]+' mm');ax.set_ylabel('XYZ'[b]+' mm');ax.grid(alpha=.2)
 fig.tight_layout();fig.savefig('analysis/aligned_views.png',dpi=160)
