import numpy as np
def observation(x,mask):return x
def diff(x):return (x+.5)%1-.5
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
def alarm(g,r):
 armed=False;low=None
 for a in g:
  if abs(a[1])>r:armed=True;low=None
  elif armed:
   if low and a[0]-low<=1/6:return a
   low=a[0]
def pack(a):
 t,s,r,rad,b,z,short,long=a
 sign=1 if s>0 else -1
 pos=((b-z)%1)*37;start=round(pos)%37
 return start,sign,[sign,round(b*360,3),round(z*360,3),round((pos-round(pos))*sign,4),round(abs(s),6),round(abs(r),6),round(abs(long or s)-abs(short or s),6)]
