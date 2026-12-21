from pathlib import Path
import json,numpy as np
from scipy.interpolate import PchipInterpolator,BSpline
from scipy.optimize import root
R=Path(__file__).resolve().parents[1];W=R.parent
st=np.array(json.load(open(W/'COVER_B_BUMPER_REV4_RIGHT/source/lip_profiles.json'))['stations']);Y=PchipInterpolator(st[:,0],st[:,1],extrapolate=True);F=PchipInterpolator(st[:,0],st[:,2],extrapolate=True);body=PchipInterpolator(st[:,0],st[:,3],extrapolate=True)
# Approximate orthographic registration from six unchanged joint-hole landmarks in the screenshot.
xyz=np.array([[142.3656,-15,-6],[142.3656,-15,6],[166.3656,-15,-6],[166.3656,-15,6],[142.3656,22,66.4],[142.3656,8,66.4]])
uv=np.array([[1173,610],[1135,674],[1342,670],[1305,736],[963,825],[944,889]])
P=np.linalg.lstsq(np.c_[xyz,np.ones(6)],uv,rcond=None)[0]
# Purple annotation traced in the displayed 2048 x 979 image coordinates.
trace=np.array([[525,477],[550,491],[577,504],[610,514],[641,528],[672,541],[712,549],[741,563],[775,583],[808,598],[834,606],[856,621],[878,644],[900,662],[920,678],[940,695],[970,708],[1006,713],[1035,721],[1063,731]],float)
rows=[]
for u,v in trace:
 result=root(lambda t:np.r_[t[0],Y(t[0]),t[1],1]@P-[u,v],[100,50]);assert result.success
 rows.append([float(result.x[0]),float(result.x[1])])
report={'note':'Purple screen guide is approximate; it is not a measured vehicle dimension. Projection inferred from unchanged joint holes. Final curve must retain body clearance and joint continuity.','projection_4x2':P.tolist(),'purple_screen_uv_2048x979':trace.tolist(),'inferred_X_outer_Z_mm':rows,'registration_landmark_max_error_pixels':float(np.linalg.norm(np.c_[xyz,np.ones(6)]@P-uv,axis=1).max())}
(R/'source/Purple_Guide_Registration.json').write_text(json.dumps(report,indent=2))
print(np.round(rows,2))
