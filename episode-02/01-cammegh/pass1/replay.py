"""From the video-derived numerical tracks, reproduce both triggers without new model or network calls."""
import sys,csv,json,hashlib,bisect
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'code' if (root/'code').exists() else root.parent/'ep2v4'))
from arm import alarm
import rimtest as rt
def main():
 locked=list(csv.DictReader((root/'analysis/locked.csv').open(encoding='utf-8')))
 ids=json.loads((root/'analysis/idmap.json').read_text())
 times=[x[0] for x in ids]
 rt.observation=lambda row,mask:row
 V=np.load(root/'analysis'/'observations.npz')['motion']
 series={k:[] for k in range(25,1001)}
 for u in V:
  j=bisect.bisect_right(times,u[0])-1
  if j<0 or u[0]-times[j]>7.2:continue
  k=ids[j][1]+1
  if k in series:series[k].append(u)
 ok=0
 for r in locked:
  k=int(r['spin'])
  def read(sequence):return list(rt.estimates(sequence,None))
  seq=series[k];original=read(seq)
  for rate,field in ((.36,'original_alarm'),(.55,'call')):
   result=alarm(original,rate)
   assert bool(result)==bool(r[field]),(k,rate)
   if result:assert result[0]==float(r[field])
  if r['call']:
   # Recompute without any data after the alarm timestamp.
   cut=float(r['call']);t,s,rot,rad,b,z,short,long=alarm(read([x for x in seq if x[0]<=cut]),.55)
   assert alarm(original,.55)==[t,s,rot,rad,b,z,short,long]
   assert [round(y,6) for y in (abs(s),abs(rot),abs(long or s)-abs(short or s))]==[float(r[x]) for x in ('speed','rotor','slowing')]
   assert round((b-z)%1*37)%37==int(r['base'])
   assert round(b*360,3)==float(r['ball_deg']) and round(z*360,3)==float(r['zero_deg'])
   assert round(rad,5)==float(r['radius'])
   ok+=1
 print(len(locked),'fresh spins checked.',ok,'predictions reproduced using only preceding motion.')
if __name__=='__main__':main()
