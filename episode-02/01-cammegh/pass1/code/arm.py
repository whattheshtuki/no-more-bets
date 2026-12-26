from rimtest import *
W=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
def alarm(g,r):
 armed=False;low=None
 for a in g:
  if abs(a[1])>r:armed=True;low=None
  elif armed:
   if low and a[0]-low<=1/6:return a
   low=a[0]
def fmt(v):return ','.join('NA' if x is None else f'{x:.3f}' for x in v)
def crossing(d,x,y):
 mask=bg([r for r in d if r[0]<168])
 for row in d:
  t,z,h,p=row
  if x<=t<=y:
   choices=[(v,j,a,convert(j,a)) for j,a,v in peaks(p) if j>=6 and (j,a) not in mask and v>135]
   if choices:
    v,j,a,(r,b)=max(choices);print(f'{t:6.2f} {a:3} {z:3} {r:.3f} {v:3} {b*360:.1f}')
if __name__=='__main__':
 d,bs=run()
 print(len(d),d[-1][0])
 for i,g in enumerate(bs):
  q=alarm(g,.55)
  print(i+1,g[0][0],g[-1][0],round(min(abs(x[1]) for x in g),3),fmt(q) if q else '-')
 if len(sys.argv)>1:
  for x,y in [(135.2,135.8),(166.8,169.5),(211.3,213)]:crossing(d,x,y)
