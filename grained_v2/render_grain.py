import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np,trimesh
m=trimesh.load('grained_v2/Grain_Sample_40x25mm.stl');n=m.face_normals;light=np.array([.35,.3,.89]);c=np.clip(.26+.52*np.sum(n*light,axis=1),.12,.85);col=np.column_stack([c*.7,c*.73,c*.77,np.ones(len(c))])
fig=plt.figure(figsize=(10,5),facecolor='#eceef0');ax=fig.add_subplot(111,projection='3d');ax.add_collection3d(Poly3DCollection(m.triangles[n[:,2]>.2],facecolors=col[n[:,2]>.2],edgecolors='none',antialiaseds=False));ax.set_xlim(-20,20);ax.set_ylim(-12.5,12.5);ax.set_zlim(0,5);ax.set_box_aspect([40,25,5],zoom=1.4);ax.view_init(40,-65);ax.set_axis_off();ax.set_facecolor('#eceef0');fig.suptitle('Fine pebble grain • 0.25 mm maximum relief',fontsize=16);fig.savefig('grained_v2/Grain_Preview.png',dpi=180,bbox_inches='tight')
