import numpy as np,json,trimesh
A=np.array([-166.,18.,20.]);B=np.array([168.,60.,-23.]);ex=(B-A)/np.linalg.norm(B-A);ez=np.array([0.,0.,1.]);ez-=ex*ez.dot(ex);ez/=np.linalg.norm(ez);ey=np.cross(ez,ex);R=np.stack([ex,ey,ez],axis=1)
n=np.load('analysis/van.npz');v=(n['v']*1000-A)@R;np.savez('analysis/aligned.npz',v=v,f=n['f']);trimesh.Trimesh(v,n['f'],process=False).export('analysis/scan_aligned_mm.stl')
json.dump({'origin_mm':A.tolist(),'axes_columns':R.tolist(),'bolt_span_mm':float(np.linalg.norm(B-A))},open('analysis/registration.json','w'),indent=2)
print('span',np.linalg.norm(B-A),'R',R)
