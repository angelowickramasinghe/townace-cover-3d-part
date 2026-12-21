from pathlib import Path
import numpy as np,json
from scipy.interpolate import PchipInterpolator,BSpline
from scipy.optimize import minimize,LinearConstraint
R=Path(__file__).resolve().parents[1]; W=R.parent
st=np.array(json.load(open(W/'COVER_B_BUMPER_REV4_RIGHT/source/lip_profiles.json'))['stations'])
F=PchipInterpolator(st[:,0],st[:,2],extrapolate=True);body=PchipInterpolator(st[:,0],st[:,3],extrapolate=True)
lo,hi=-18.,133.5; degree=5
knots=np.r_[[lo]*6,np.arange(4.,hi,22.),[hi]*6];n=len(knots)-6
basis=BSpline(knots,np.eye(n),degree)
x=np.linspace(lo,hi,500);B=basis(x);D1=basis(x,1);D2=basis(x,2);D3=basis(x,3)
f=F(x); L=np.maximum(f-32.5,1); desire=np.minimum(np.maximum(f-body(x)-5,0),.9*L);t=np.clip((x-80)/53.5,0,1); old=f-desire*(1-t*t*(3-2*t))
# A fair, low-curvature silhouette with exactly matched position/tangent/curvature at the fixed joint.
# Keep clearance and at least the original protected support depth.
lower=np.maximum(f-.9*L,np.minimum(body(x)+5,f));upper=f
Aeq=np.vstack([basis(hi),basis(hi,1),basis(hi,2)]);beq=np.array([F(hi),F(hi,1),F(hi,2)])
sel=x>=20
constraints=[LinearConstraint(B,lower,upper),LinearConstraint(Aeq,beq,beq),LinearConstraint(D1[sel],-.15,.45),LinearConstraint(D2[sel],-.012,.012)]
Q=B.T@B/len(x)+15000*D2.T@D2/len(x)+5e6*D3.T@D3/len(x);q=B.T@old/len(x)
c0=np.linalg.lstsq(B,f,rcond=None)[0]
r=minimize(lambda c:.5*c@Q@c-q@c,c0,jac=lambda c:Q@c-q,method='SLSQP',constraints=constraints,options={'maxiter':1200,'ftol':1e-11})
assert r.success,r.message
C=BSpline(knots,r.x,degree)
np.savez(R/'source/fair_curve.npz',knots=knots,coeff=r.x,degree=degree)
report={'method':'degree-5 fair B-spline, curvature constrained; C2 connection to unchanged joint','spline_end_X_mm':hi,'max_curvature_second_derivative':float(abs(C(x[sel],2)).max()),'joint_position_error_mm':float(C(hi)-F(hi)),'joint_tangent_error':float(C(hi,1)-F(hi,1)),'joint_curvature_error':float(C(hi,2)-F(hi,2))}
(R/'source/Fair_Curve_Report.json').write_text(json.dumps(report,indent=2))
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(10,4.8));ax.plot(x,f,label='Original REV3',color='gray');ax.plot(x,old,label='Previous REV5',color='#d99850');ax.plot(x,C(x),label='Smoothed REV6',color='#ed6d00',lw=2.5);ax.plot(x,body(x),label='Scan body reference',color='#4d747d',lw=1);ax.set(xlabel='Along bumper X (mm)',ylabel='Outward depth Z (mm)',title='Smoother bumper silhouette — fixed joint at X = 133.5 mm');ax.grid(alpha=.2);ax.legend();fig.tight_layout();fig.savefig(R/'views/Profile_Comparison.png',dpi=180)
print(report)
for xx in [0,20,40,60,80,100,120,133.5]:print(xx,float(C(xx)),float(F(xx)-C(xx)))
