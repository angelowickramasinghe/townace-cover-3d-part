import trimesh,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
m=trimesh.load('output/Townace_CR26_Cover.stl');s=trimesh.load('analysis/scan_aligned_mm.stl')
fig=plt.figure(figsize=(16,9),facecolor='#eef0f3')
for i,(el,az) in enumerate([(22,65),(-35,-65)]):
 ax=fig.add_subplot(2,1,i+1,projection='3d');ax.set_facecolor('#eef0f3')
 tri=m.triangles[:,:, [0,2,1]]
 normals=m.face_normals[:,[0,2,1]];light=np.array([.2,.4,.8]);c=np.clip(.28+.32*np.abs(normals@light),0,1);colors=np.column_stack([c*.55,c*.6,c*.7,np.ones(len(c))])
 ax.add_collection3d(Poly3DCollection(tri,facecolors=colors,edgecolors='none',shade=False));ax.set_xlim(-20,365);ax.set_ylim(-20,80);ax.set_zlim(-30,50);ax.set_box_aspect((385,100,80));ax.view_init(el,az);ax.set_axis_off()
 ax.set_title('Exterior' if i==0 else 'Interior / mounting ears',fontsize=14)
fig.suptitle('TOYOTA TOWNACE CR26  |  Scan-fitted cover prototype',fontsize=19);fig.tight_layout();fig.savefig('output/Cover_Preview.png',dpi=160)
print('Mesh',m.is_watertight,len(m.split()),'bounds',m.extents)
