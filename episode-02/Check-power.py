"""Read-only audit of scored cases. Comparisons of prompts are descriptive."""
from pathlib import Path
import csv,collections,zipfile,json
from scipy.stats import binom, binomtest
from scipy.optimize import brentq
p=Path(__file__).resolve().parent
e=p
t=e/'03-fresh'
N=3700
wheel=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
def run():
 f={}
 with zipfile.ZipFile(t/'Evidence.zip') as z:
  for name in z.namelist():
   if '/pass1/answers/batch' in name:
    for a in json.loads(z.read(name))['calls']:
     f[name.split('/')[0][3:],Path(name).stem,a['case']]=a
 tally=collections.Counter();shift=collections.Counter();wins=collections.Counter()
 for r in csv.DictReader((t/'Scored-calls.csv').open()):
  a=f[r['day'],r['batch'],int(r['case'])]
  assert a['M']==int(r['M'])
  def picks(b):
   centre=int(r['base'])+int(r['direction'])*(int(r['M'])+b)
   return [wheel[(centre+c)%37]for c in range(-4,5)]
  l,rp=picks(a['B']),picks(int(r['B']))
  assert rp==list(map(int,r['pockets'].split()))
  y=int(r['outcome'])
  hits=(int(y in l),int(y in rp));tally[hits]+=1
  shrink=9-len(set(l)&set(rp))
  shift[shrink]+=1
  wins[shrink]+=int(y in rp)-int(y in l)
 assert tally=={(0,0):2602,(0,1):182,(1,0):193,(1,1):723}
 print('Paired',tally,binomtest(182,375,.5).pvalue)
 print('Pockets swapped per spin, capped at 9',sorted(shift.items()),'net wins',sorted(wins.items()))
 print('Average common numbers',9-sum(n*i for i,n in shift.items())/N)
 print('95% interval for hit rate',binomtest(905,N).proportion_ci())
 print('Number above counts to reject',int(binom.isf(.05,N,9/37)+1),int(binom.isf(.05,N,.25)+1))
 print('Chance comparison and break-even comparison',binom.sf(904,N,9/37),binom.sf(904,N,.25))
 for k in (944,969):
  for a in (9/37,.25,.2525,.255,.26,264/974):
   print('>=',k,'rate',round(a,6),'expected',round(N*a,3),'power',round(binom.sf(k-1,N,a),7))
  print('80% power at',brentq(lambda p:binom.sf(k-1,N,p)-.8,.25,.35))
 print('If first rate were real',N*264/974,'chance of 905 or less',binom.cdf(905,N,264/974))
if __name__=='__main__':run()
