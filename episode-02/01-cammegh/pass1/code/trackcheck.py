from pathlib import Path
import json,sys,math,collections
import numpy as np
from scipy.optimize import least_squares
P=Path(__file__).resolve().parent
def rows():
 q={}
 for f in sorted(P.glob('pilot*.jsonl')):
  for ln in f.read_text().splitlines():
   if ln and ln.endswith(']'):
    rec=json.loads(ln);q.setdefault(rec[0],rec)
 return [q[x] for x in sorted(q)]
def peaks(p):
 for j,ar in enumerate(p):
  for x,v in zip(ar[0::2],ar[1::2]):yield j,x,v
def bg(data):
 c=collections.Counter((j,x) for t,z,h,p in data for j,x,v in peaks(p))
 return {k for k,v in c.items() if v/len(data)>.026}
def calc(j,x):
 r=.74+.04*j
 a=math.radians(x)
 return np.array([r*math.sin(a),-r*math.cos(a)])
def cand(data,mask):
 for t,z,h,p in data:
  choices=[(v,x,j) for j,x,v in peaks(p) if j>=9 and (j,x) not in mask and v>92]
  if not choices:continue
  v,x,j=max(choices)
  if sum(q[0]>v-30 and abs(q[1]-x)>16 for q in choices)>=3:continue
  w=[(a-76,k) for a,y,k in choices if abs(y-x)<=2 and abs(k-j)<=1]
  rad=sum(g*k for g,k in w)/sum(g for g,k in w)
  yield t,z,h,rad,x,v
if __name__=='__main__':
 data=rows();batch=[r for r in data if r[0]<168]
 bgmap=bg(batch)
 good=list(cand([r for r in batch if 119<r[0]<133.9 or 156<r[0]<168],bgmap))
 print(len(data),data[-1][0],len(good),len(bgmap))
 for i in range(0,360,20):
  tt=[j for t,z,h,j,x,v in good if i<=x<i+20]
  print(i,len(tt),np.round(np.percentile(tt,[20,50,80]),1) if tt else 0)
 def resid(par):
  X,Y,A,B,H=par
  return [(np.hypot((x-X+(y-Y)*H)/A,(y-Y)/B)-1) for x,y in [calc(j,a) for t,z,h,j,a,v in good]]
 print('fit',least_squares(resid,[0,-.12,1.27,1.29,0],loss='soft_l1',f_scale=.016).x)
