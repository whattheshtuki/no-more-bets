from trackcheck import *
from functools import lru_cache
@lru_cache(None)
def convert(j,x):
 X,Y=calc(j,x);Y+=.08;X=X-.036+.037*Y
 return float(np.hypot(X,Y)),float(np.arctan2(X,-Y)/math.tau%1)
def diff(x):return (x+.5)%1-.5
def observation(row,mask):
 t,z,g,p=row
 if g<400:return
 near=[]
 for j,x,v in peaks(p):
  if j<9 or (j,x) in mask or v<84:continue
  r,b=convert(j,x)
  if 1.194<r<1.315:near.append((v-170*abs(r-1.26),b,r))
 if not near:return
 best,b,r=max(near)
 if any(w>best-19 and abs(diff(y-b))>.05 for w,y,rad in near):return
 return (t,b,z/360,r)
def slope(q,j=1,span=1):
 a=np.asarray(q)
 if len(a)<4:return
 a=a[a[:,0]>=a[-1,0]-span-1e-6]
 t=a[:,0]
 if len(t)<4 or (t[-1]-t[0])<span*.58:return
 inds=np.where(t[:,None]-t[None,:]>=span/3-1e-6)
 y=np.unwrap(a[:,j],period=1)
 return float(np.median((y[inds[0]]-y[inds[1]])/(t[inds[0]]-t[inds[1]])))
def estimates(q,mask):
 hist=[]
 for row in q:
  ob=observation(row,mask)
  if ob is None: continue
  t,b,z,r=ob
  if hist and t-hist[-1][0]>.33334:hist=[]
  if hist:
   oldt,x,y,_=hist[-1];gap=t-oldt
   if gap<.024 or abs(diff(z-y))<.00081:continue
   v=diff(b-x)/gap
   if not .14<abs(v)<1.7:continue
   if len(hist)>=3 and abs(v-diff(x-hist[-3][1])/(oldt-hist[-3][0]))>.47:continue
  hist=[pt for pt in hist if t-pt[0]<=1.50001]+[ob]
  last=[pt for pt in hist if t-pt[0]<=1.00001]
  if len(last)<8 or last[-1][0]-last[0][0]<.59999:continue
  speed=slope(last);rot=slope(last,2)
  if not speed or not rot or speed*rot>=0 or not .02<abs(rot)<.45:continue
  yield [t,speed,rot,r,b,z,slope(hist,1,.5),slope(hist,1,1.5)]
def run():
 d=rows()
 mask=bg([r for r in d if r[0]<168])
 times=list(estimates(d,mask))
 batches=[]
 for a in times:
  if not batches or a[0]-batches[-1][-1][0]>6:batches.append([])
  batches[-1].append(a)
 return d,batches
if __name__=='__main__':
 data,parts=run()
 print(len(data),data[-1][0])
 for g in parts:
  print(g[0][0],g[-1][0],len(g),'min',round(min(abs(b[1]) for b in g),4),'speeds',[(t,round(v,3)) for t,v,*_ in g[::32]][:12])
