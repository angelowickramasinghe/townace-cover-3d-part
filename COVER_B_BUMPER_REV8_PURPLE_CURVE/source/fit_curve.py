from pathlib import Path
import numpy as np,json
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.optimize import minimize,LinearConstraint
R=Path(__file__).resolve().parents[1];W=R.parent
st=np.array(json.load(open(W/'COVER_B_BUMPER_REV4_RIGHT/source/lip_profiles.json'))['stations']);F=PchipInterpolator(st[:,0],st[:,2],extrapolate=True);body=PchipInterpolator(st[:,0],st[:,3],extrapolate=True)
a=np.load(W/'COVER_B_BUMPER_REV7_INWARD/source/fair_curve.npz');base=BSpline(a['knots'],a['coeff'],int(a['degree']))
def prev(x,der=0):
 x=np.asarray(x);u=np.clip((x-35)/98.5,0,1)
 from numpy.polynomial import Polynomial as Poly
 poly=Poly([0,0,0,256,-768,768,-256]).deriv(der)
 bump=poly(u)/(98.5**der)
 if der:bump=np.where((x>35)&(x<133.5),bump,0)
 return np.where(x<133.5,base(np.clip(x,-18,133.5),der)-bump,F(x,der))
lo,hi=35.,153.5;k=5;knots=np.r_[[lo]*6,[55,75,95,112,126,139],[hi]*6];basis=BSpline(knots,np.eye(len(knots)-6),k)
x=np.linspace(lo,hi,600);B=basis(x);D1=basis(x,1);D2=basis(x,2);D3=basis(x,3)
guide=np.array(json.load(open(R/'source/Purple_Guide_Registration.json'))['inferred_X_outer_Z_mm']);guide[:,1]+=1.5
G=PchipInterpolator(guide[:,0],guide[:,1],extrapolate=True);target=np.where(x<guide[0,0],prev(x),G(x));lower=np.maximum(F(x)-.9*np.maximum(F(x)-32.5,1),body(x)+5);upper=prev(x)
# No movement outward; measured body clearance overrides the approximate hand-drawn screen guide.
assert (lower<=upper+1e-6).all()
Aeq=np.vstack([basis(lo,i) for i in range(3)]+[basis(hi,i) for i in range(3)]);eq=np.array([prev(lo,i) for i in range(3)]+[prev(hi,i) for i in range(3)])
constraints=[LinearConstraint(B,lower,upper),LinearConstraint(Aeq,eq,eq),LinearConstraint(D1,-.22,.85),LinearConstraint(D2,-.045,.045)]
Q=np.einsum('ni,nj->ij',B,B)/len(x)+500*np.einsum('ni,nj->ij',D2,D2)/len(x)+1e5*np.einsum('ni,nj->ij',D3,D3)/len(x);q=np.einsum('ni,n->i',B,target)/len(x)
c0=np.linalg.lstsq(B,prev(x),rcond=None)[0]
r=minimize(lambda c:.5*c@Q@c-q@c,c0,jac=lambda c:Q@c-q,method='SLSQP',constraints=constraints,options={'maxiter':1600,'ftol':1e-11});assert r.success,r.message
C=BSpline(knots,r.x,k);np.savez(R/'source/purple_curve.npz',knots=knots,coeff=r.x,degree=k)
report={'change':'Approximate purple-guide profile with continuous position, tangent and curvature at both ends','changed_X_mm':[lo,hi],'screenshot_guide_Z_bias_mm':1.5,'screenshot_guide_bias_reason':'Approximate central/inner marked edge offset to outer-wall profile; fit constrained by unchanged endpoint and scan clearance. Not a recovered physical dimension.','max_additional_inward_vs_REV7_mm':float(np.max(prev(x)-C(x))),'min_outer_profile_scan_Z_clearance_mm':float(np.min(C(x)-body(x))),'joint_top_preserved_from_X_mm':hi,'lower_join_bay_preserved_from_X_mm':133.5,'lower_join_bay_protection_Y_mm':30,'profile_end_residuals':(Aeq@r.x-eq).tolist()}
(R/'source/Curve_Report.json').write_text(json.dumps(report,indent=2))
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(10,4.5));ax.plot(x,prev(x),color='#527c9f',lw=2,label='Previous REV7');ax.plot(x,C(x),color='#8e35cd',lw=2.5,label='REV8 — purple guide');ax.plot(x,body(x),color='#888888',label='Scanned body');ax.scatter(guide[:,0],guide[:,1],s=12,color='#bd8ddc',label='Approximate purple trace');ax.set(xlabel='Along bumper X (mm)',ylabel='Outward depth Z (mm)',title='Upper edge reshaped toward the purple guide');ax.grid(alpha=.15);ax.legend();fig.tight_layout();fig.savefig(R/'views/Profile_Comparison.png',dpi=170)
print(report)
for xx in [35,60,80,100,115,125,133.5,140,150,153.5]:print(xx,float(prev(xx)),float(C(xx)))
