"""Locked exploratory comparison. One wheel, earlier cases for fitting only. Times use raw points strictly <= trigger."""
import numpy as np, math,csv,json,hashlib
from pathlib import Path
from scipy.stats import binomtest
P=Path(__file__).resolve().parent
work=P/'pass1'
W=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
D=np.array([356.,44.,92.,137.,180.,222.,264.,308.])
def read(f):
 with f.open(encoding='utf-8-sig') as stream:return list(csv.DictReader(stream))
def keyed(f):return {int(r['spin']):r for r in read(f)}
def write(f,rows):
 with f.open('w',encoding='utf8',newline='') as file:
  wr=csv.DictWriter(file,fieldnames=rows[0].keys(),lineterminator='\n');wr.writeheader();wr.writerows(rows)
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def wrap(y):return (y+.5)%1-.5
def deg(a):return 360*wrap(np.asarray(a)/360)
def dist(i,j):return (np.asarray(i)-np.asarray(j)+18)%37-18
def diamond(z,ds=D):return np.abs(deg(np.asarray(z)[...,None]-ds)).argmin(-1)
def ft(v,j=5):return float(round(float(v),j))
def mm(x):return ft(np.median(x))
def mean(x):return ft(np.mean(x))
def rate(v):return dict(hits=int(np.sum(v)),count=len(v),rate=mean(v))
def paired(first,second):
 a=int(sum(first&~second));b=int(sum(second&~first))
 return dict(first_only=a,second_only=b,paired_p=ft(binomtest(a,a+b).pvalue) if a+b else 1)
def time_grade(y,est):
 e=np.asarray(est)-y
 return dict(n=len(y),median_error=mm(abs(e)),mean_error=mean(abs(e)),bias=mm(e),within_010=rate(abs(e)<=.100001),within_025=rate(abs(e)<=.250001),within_050=rate(abs(e)<=.500001),within_100=rate(abs(e)<=1.000001),p90=ft(np.percentile(abs(e),90)))
def p_grade(y,est):
 e=abs(dist(y,est))
 return dict(n=len(y),exact=rate(e==0),within4=rate(e<=4),median_error=mm(e),mean_error=mean(e))
def ang_grade(y,x):
 e=abs(deg(y-x))
 return dict(n=len(y),median_error=mm(e),within10=rate(e<=10),within22=rate(e<=22.5),nearest=rate(diamond(y)==diamond(x)),orientation=rate(diamond(y)%2==diamond(x)%2))
def robust_fit(t,angle,base,vel,acc,maxerr):
 # Determine the nearest complete turn count working back from the call only.
 reference=vel*t+.5*acc*t*t
 d=wrap(angle-base-reference)
 obs=reference+d
 m=np.abs(d)<maxerr
 if m.sum()<6 or np.ptp(t[m])<1.0:return vel,acc,0.,0
 X=np.stack([np.ones(len(t)),t,t*t*.5],1)
 reg=np.diag([.23,.015,.05])
 y0=np.array([0.,vel,acc])
 for j in range(4):
  weights=m.astype(float) if j==0 else m*np.minimum(1.,.007/(abs(obs-X@beta)+1e-8))
  beta=np.linalg.solve((X.T*weights)@X+reg,(X.T*weights)@obs+reg@y0)
 err=abs(obs-X@beta)
 return beta[1],beta[2],beta[0],int(np.sum(err<.018))
def history():
 raw=np.load(work/'analysis/observations.npz')['motion']
 t_all=raw[:,0]
 records=[];timing=keyed(work/'analysis/verification.csv')
 for q in read(work/'analysis/locked.csv'):
  if not q['call']:continue
  k=int(q['spin']);tm=float(q['call']);sg=int(q['direction'])
  b,z,v,r,slow=[float(q[j]) for j in ('ball_deg','zero_deg','speed','rotor','slowing')]
  b/=360;z/=360
  a=raw[t_all.searchsorted(max(tm-5.,float(q['start']))):t_all.searchsorted(tm,'right')]
  assert a[-1,0]<=tm
  t=a[:,0]-tm
  sb,ac,e,ng=robust_fit(t,sg*a[:,1],sg*b,v,-.018,.18)
  sz,az,g,nz=robust_fit(t,-sg*a[:,2],-sg*z,r,-.001,.08)
  r3=t>=-3
  vc,cc,h,nc=robust_fit(t[r3],sg*a[r3,1],sg*b,v,-.018,.13)
  # Regularised speed and deceleration in physical bounds. Fall back on archived input where necessary.
  if not (.39<sb<.64 and -.055<ac<.014 and abs(e)<.052 and ng>=10):sb,ac,e=v,-.018,0.
  if not (.39<vc<.64 and -.055<cc<.014 and abs(h)<.052 and nc>=10):vc,cc,h=sb,ac,e
  if not (.09<sz<.34 and -.012<az<.009 and abs(g)<.04 and nz>=10):sz,az,g=r,-.001,0.
  records.append(dict(spin=k,call=tm,sign=sg,ball_frac=b,zero_frac=z,speed=v,rotor=r,slow=slow,ball_5=sb,acc_5=ac,intercept=e,rotor_5=sz,rotor_acc=az,zero_adjustment=g,ball_3=vc,acc_3=cc,arm_delay=float(timing[k]['arm_delay']),n=ng,n_rotor=nz))
 assert len(records)==974
 return records
def scale(x,tr):
 mu=np.nanmedian(x[tr],0)
 sd=np.maximum(np.nanpercentile(x[tr],90,axis=0)-np.nanpercentile(x[tr],10,axis=0),1e-5)/2.56
 return np.clip((x-mu)/sd,-4,4)
def ridge(x,y,tr,reg=14):
 x=np.column_stack((np.ones(len(y)),scale(x,tr)))
 a=x[tr];b=y[tr];pen=np.eye(x.shape[1])*reg;pen[0,0]=0
 weights=np.ones(len(b))
 for j in range(5):
  beta=np.linalg.solve((a.T*weights)@a+pen,(a.T*weights)@b)
  err=abs(b-a@beta);weights=np.minimum(1.,max(.001,np.median(err)*1.6)/(err+1e-7))
 return x@beta
def arrays(R):
 return lambda f:np.array([float(r[f]) for r in R])
def lab():
 if (work/'analysis/observations.npz').exists():pref=history()
 else:
  pref=read(P/'prefix.csv')
  for r in pref:r['spin']=int(r['spin'])
 c=keyed(P/'Crossings/crossings.csv')
 valid=pref
 key=np.array([r['spin'] for r in valid]);x=arrays(valid);cdata=[c[k] for k in key]
 ok=np.array([r['confidence'] in ('high','medium') for r in cdata])
 f=lambda s:np.array([float(r[s]) if o else 0. for r,o in zip(cdata,ok)])
 tr=(key<=500)&ok;te=(key>500)&ok
 assert sum(te)>0 and sum(tr)>0
 sign=x('sign');ball=x('ball_frac');rot=x('zero_frac')
 sb=x('ball_5');sr=x('rotor_5');ab=x('acc_5')
 T=f('elapsed');theta=f('cross_angle');zero=f('zero_angle')
 pocket=np.array([W.index(int(y['pocket'])) if o else -1 for y,o in zip(cdata,ok)])
 base=np.column_stack([sign,x('speed'),x('rotor'),x('slow'),np.sin(ball*2*np.pi),np.cos(ball*2*np.pi),np.sin(rot*2*np.pi),np.cos(rot*2*np.pi)])
 more=np.column_stack([base,x('arm_delay'),sb,ab,x('ball_3'),x('acc_3'),x('intercept'),sr,x('rotor_acc'),x('zero_adjustment'),x('n'),x('n_rotor'),sign*sb,sign*x('speed'),sign*ab,sign*np.sin(ball*2*np.pi),sign*np.cos(ball*2*np.pi)])
 predicted={'training_median':np.full(len(T),np.median(T[tr])),'snapshot':ridge(base,T,tr),'history':ridge(more,T,tr)}
 # Retrospective phase experiment. Fit the mean future travel rate on TRAIN only.
 # Unwrap training angles around a plausible slowing ball and nearly linear rotor.
 bv=sb-.009*T
 bv=bv+wrap((theta/360-ball)*sign-bv*T)/np.maximum(.5,T)
 rv=sr-.0006*T
 rv=rv+wrap((rot-zero/360)*sign-rv*T)/np.maximum(.5,T)
 def phase(tp):
  # Time at inference is predicted, except explicitly labelled hindsight checks.
  def projection(features,y):
   X=np.vstack([features(T),features(tp)]);Y=np.r_[y,np.zeros_like(y)]
   return ridge(X,Y,np.r_[tr,np.zeros_like(tr)],reg=3)[len(y):]
  ball_pred=projection(lambda t:np.column_stack((t,sb,ab,sign,x('ball_3'),np.cos(ball*2*np.pi),np.sin(ball*2*np.pi),sign*sb)),bv)
  rotor_pred=projection(lambda t:np.column_stack((t,sr,x('rotor_acc'),sign,x('rotor'))),rv)
  ba=(ball+sign*(tp*ball_pred+x('intercept')))%1*360
  rz=(rot-sign*(tp*rotor_pred+x('zero_adjustment')))%1*360
  return ba,rz,np.rint((ba-rz)/360*37).astype(int)%37
 out=[];stats={'train':int(tr.sum()),'test':int(te.sum())}
 for j,ti in predicted.items():stats[j]=time_grade(T[te],ti[te])
 a,z,m=phase(predicted['history']);at,zt,mt=phase(T)
 # Later exploration of timing drift. Only earlier measured clocks, no final pockets.
 roll=predicted['history'].copy()
 for j in np.flatnonzero(key>500):
  idx=np.flatnonzero(ok[:j])[-32:]
  roll[j]+=np.median(T[idx]-predicted['history'][idx])
 ba,rz,ma=phase(roll)
 stats['recent32']=time_grade(T[te],roll[te])
 stats['recent32_projection']=p_grade(pocket[te],ma[te])
 stats['projection']=p_grade(pocket[te],m[te])
 stats['true_time_projection']=p_grade(pocket[te],mt[te])
 stats['angle']=ang_grade(theta[te],a[te]);stats['true_time_angle']=ang_grade(theta[te],at[te])
 for j,k in enumerate(key):
  out.append(dict(spin=int(k),split='development' if k<=500 else 'test',t_actual=T[j] if ok[j] else '',t_fixed=predicted['training_median'][j],t_snapshot=ft(predicted['snapshot'][j]),t_history=ft(predicted['history'][j]),ball_angle=ft(a[j]),rotor_angle=ft(z[j]),pocket=W[m[j]],if_known_time_ball=ft(at[j]) if ok[j] else '',if_known_time_rotor=ft(zt[j]) if ok[j] else '',if_known_time_pocket=W[mt[j]] if ok[j] else '',t_recent32=ft(roll[j]),angle_recent32=ft(ba[j]),pocket_recent32=W[ma[j]]))
 saved=keyed(P/'Local-projection.csv')
 assert len(saved)==len(out)==974
 for r in out:
  for column in ['pocket','if_known_time_pocket','split']:
   assert str(r[column])==saved[r['spin']][column],(r['spin'],column)
 assert stats['train']==376 and stats['test']==380
 print('Refit agrees with all saved sectors, including the measured-time comparison.')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable Python assertions.')
 lab()
