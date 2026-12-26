"""Reconstruct the decision times from saved numerical observations."""
import numpy as np
from trigger import pack,estimates,alarm
from pathlib import Path
import csv,json,hashlib
p=Path(__file__).resolve().parent
def rows(f):
 with f.open(encoding='utf8') as s:return list(csv.DictReader(s))
a=np.load(p/'verified-observations.npz')['motion']
print('Loaded recorded motion.')
n=0
for r in rows(p/'attempts.csv'):
 first,last=float(r['counter_first']),min(float(r['counter_last'])+3.75,float(r['next_screen'])-.0001)
 q=a[(a[:,0]>=first)&(a[:,0]<=last)]
 found=alarm(list(estimates(q,None)),.55)
 assert bool(found)==bool(r['call']),r['spin']
 if not found:continue
 assert found==alarm(list(estimates(q[q[:,0]<=found[0]],None)),.55)
 assert found[0]==float(r['call'])
 base,d,measures=pack(found)
 assert base==int(r['base']) and d==int(r['d'])
 assert all(float(r[k])==float(v) for k,v in zip(['d','ball_deg','zero_deg','frac','ball_speed','rotor_speed','slow'],measures))
 n+=1
print(n,'triggers matched with all later observations removed.')
