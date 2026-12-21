import trimesh,numpy as np
from pathlib import Path
from matplotlib import pyplot as plt
W=Path.cwd();scan=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/RIGHT_SIDE_Original_Scan.stl');b=trimesh.load(W/'RIGHT_SIDE_SCAN_REVIEW/models/B_Bumper_RIGHT_CANDIDATE_UNVERIFIED.stl')
fig,axs=plt.subplots(2,3,figsize=(15,9))
for ax,x in zip(axs.flat,[10,30,60,90,120,145]):
 for m,col,label in [(scan,'#65717c','right scan'),(b,'#e18c20','bumper REV3')]:
  sec=m.section([1,0,0],[x,0,0])
  if sec:
   for e in sec.entities:
    p=e.discrete(sec.vertices);ax.plot(p[:,2],p[:,1],color=col,lw=1,label=label);label=None
 ax.set(xlim=(-30,100),ylim=(-30,65),title=f'X={x} mm',xlabel='Z outward (mm)',ylabel='Y up (mm)');ax.set_aspect('equal');ax.grid(alpha=.2)
fig.tight_layout();fig.savefig(W/'COVER_B_BUMPER_REV4_RIGHT/views/Before_Sections.png',dpi=130)
for x in [10,30,60,90,120,145]:
 orig=np.array([[x,y,100] for y in [0,10,20,25,30,35,40]])
 loc,ray,_=scan.ray.intersects_location(orig,np.tile([0,0,-1],(len(orig),1)),multiple_hits=True)
 print(x,[(int(y),np.round(loc[ray==i,2],2).tolist()) for i,y in enumerate([0,10,20,25,30,35,40])])
