from pathlib import Path
import trimesh,numpy as np,json
R=Path(__file__).resolve().parents[1];W=R.parent
scan=trimesh.load(W/'VAN_DIGITAL_FIT_2026_11_14/models/Original_Mounting_Scan_A.stl')
scan.export(R/'models/RIGHT_SIDE_Original_Scan.stl')
pts=np.vstack((scan.vertices,scan.triangles_center));report={'side':'RIGHT, confirmed by user','scan_mirrored':False,'important_correction':'Prior A/B names referred to construction variants. Source A is the scanned right-side geometry. B is an X-reflected design; its physical right-side fit is not established by reflecting the scan too.','B_candidate_transform':'translation X=-3.6344 mm only, lining up end fastener X axes without reflecting any geometry','B_alignment_not_confirmed':'Endpoints line up longitudinally, but end identities, stand-offs, body contour and physical placement remain unverified.','parts':{}}
for end in ['Wheel','Bumper']:
 m=trimesh.load(W/'COVER_B_REV3_LIGHTER/assembly'/('Cover_B_'+end+'_Grained.stl'));m.apply_translation([-3.6344,0,0]);m.export(R/'models'/('B_'+end+'_RIGHT_CANDIDATE_UNVERIFIED.stl'))
 lo=m.bounds[0]-1;hi=m.bounds[1]+1;p=pts[((pts>=lo)&(pts<=hi)).all(axis=1)];inside=np.concatenate([m.contains(p[i:i+32]) for i in range(0,len(p),32)])
 report['parts'][end]={'points_tested':len(p),'scan_samples_inside':int(inside.sum()),'inside_points':p[inside].tolist()}
 print(end, len(p),int(inside.sum()),flush=True)
 # Display mesh, geometrically identical transform, simplified <=0.25 mm only for rendering.
 q=trimesh.load(W/'VAN_DIGITAL_FIT_2026_11_14/models'/('Cover_B_'+end+'_DISPLAY_025mm.stl'));q.apply_translation([-3.6344,0,0]);q.export(R/'models'/('B_'+end+'_DISPLAY.stl'))
report['status']='RIGHT-SIDE FIT NOT CONFIRMED; candidate interference found' if any(x['scan_samples_inside'] for x in report['parts'].values()) else 'NO SAMPLED POINT INTERFERENCE, BUT RIGHT-SIDE PLACEMENT STILL UNVERIFIED'
(R/'Right_Side_Check.json').write_text(json.dumps(report,indent=2))
