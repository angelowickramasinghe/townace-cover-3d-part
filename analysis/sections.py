import trimesh,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
n=np.load('analysis/van.npz');v=n['v']*1000;f=n['f'];m=trimesh.Trimesh(v,f,process=False);m.export('analysis/van_scan_mm.stl')
xs=[-178,-165,-130,-90,-16,40,90,114,150,168,185,193]
fig,axs=plt.subplots(3,4,figsize=(16,12))
for ax,x in zip(axs.flat,xs):
 lines=trimesh.intersections.mesh_plane(m,[1,0,0],[x,0,0]);
 for l in lines:ax.plot(l[:,2],l[:,1],color='gray',lw=1)
 ax.set_title(f'X={x} mm');ax.set_xlim(-40,85);ax.set_ylim(0,125);ax.set_aspect('equal');ax.grid();ax.set_xlabel('Z outward');ax.set_ylabel('Y up')
fig.tight_layout();fig.savefig('analysis/sections.png',dpi=120)
