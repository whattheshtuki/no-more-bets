"""Recompute the planned test and descriptive checks from a locked call table.
Run with Python 3, NumPy and SciPy. No network access.
"""
from collections import Counter,defaultdict
from pathlib import Path
import csv,json,sys,math
import numpy as np
from scipy.stats import binom,binomtest,t
W=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
def calc(rr):
 n=len(rr);h=sum(r['hit'] for r in rr)
 lo,hi=binomtest(h,n).proportion_ci(.95,method='exact')
 return dict(n=n,hits=h,rate=h/n,ci95=[float(lo),float(hi)],net=36*h-9*n,roi=4*h/n-1,expected=9*n/37,tail_chance=float(binom.sf(h-1,n,9/37)),tail_even=float(binom.sf(h-1,n,.25)))
def group(data,key):
 out=defaultdict(list)
 for r in data:out[r[key]].append(r)
 return {k:calc(out[k]) for k in sorted(out)}
def results(data):
 assert len(data)==3700 and len({(r['day'],r['spin']) for r in data})==3700
 for r in data:
  i=(int(r['base'])+int(r['direction'])*(int(r['M'])+int(r['B'])))%37
  arc=[W[(i+a)%37] for a in range(-4,5)]
  assert arc==list(map(int,r['pockets'].split())) and int(r['centre'])==W[i]
  assert 0<=int(r['outcome'])<=36 and int(r['spin'])>24
  assert int(r['hit'])==int(int(r['outcome']) in arc)
  r.update(day=int(r['day']),spin=int(r['spin']),hit=int(r['hit']),direction=int(r['direction']))
 all_new=calc(data);days=group(data,'day');config=group(data,'setup')
 all_new.update(pass_chance=all_new['tail_chance']<=.05,pass_even=all_new['tail_chance']<=.05 and all_new['tail_even']<=.05)
 assert (all_new['hits']>=944)==all_new['pass_chance']
 assert (all_new['hits']>=969)==all_new['pass_even']
 assert sorted(a['n'] for a in config.values())==[1233,1233,1234]
 omitted={d:calc([r for r in data if r['day']!=d]) for d in days}
 # Session-level sandwich standard error for the call-weighted mean, with small-sample t interval.
 n=all_new['n'];k=len(days);mu=all_new['rate']
 se=math.sqrt(k/(k-1)*sum((q['hits']-mu*q['n'])**2 for q in days.values()))/n
 c=float(t.ppf(.975,k-1))
 cluster=dict(sessions=k,se=se,ci95=[mu-se*c,mu+se*c])
 # Sensitivity to consecutive outcomes within the same video, keeping the directions fixed.
 a=[];b=[]
 for d in days:
  z=sorted([r for r in data if r['day']==d],key=lambda x:x['spin'])
  for x,y in zip(z,z[1:]):
   if y['spin']==x['spin']+1:a.append(x['hit']);b.append(y['hit'])
 cluster.update(adjacent_pairs=len(a),lag1=float(np.corrcoef(a,b)[0,1]))
 return dict(overall=all_new,by_day=days,by_setup=config,by_direction=group(data,'direction'),by_half=group(data,'session_half'),leave_day_out=omitted,dependence=cluster)
if __name__=='__main__':
 base=Path(__file__).resolve().parent
 with open(sys.argv[1] if len(sys.argv)>1 else base/'Scored-calls.csv',encoding='utf-8-sig',newline='') as f:
  print(json.dumps(results(list(csv.DictReader(f))),indent=2))
