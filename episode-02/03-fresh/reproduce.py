"""Offline reconstruction of the 3,700 predictions from the model replies.
Python 3.9+ standard library. Run this script in the extracted study folder.
"""
from collections import Counter,defaultdict
from csv import DictReader,reader
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from itertools import zip_longest
import io, json, math, random, sys

if not __debug__:
    raise RuntimeError("Run without Python's -O flag to enable all checks.")
root=Path(__file__).resolve().parent
wheel=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
fields='d ball_deg zero_deg frac ball_speed rotor_speed slow'.split()

def load(name):
    return json.loads((root/name).read_bytes())
def rows(name):
    with (root/name).open(encoding='utf-8-sig',newline='') as f:
        return list(DictReader(f))
def identity(r):
    return int(r['day']),int(r['spin'])
def tail(n,h,a=9,b=37):
    # Integer arithmetic, summed from h through n before a single division.
    mass=math.comb(n,h)*a**h*(b-a)**(n-h)
    total=mass
    for k in range(h,n):
        mass=mass*(n-k)*a//((k+1)*(b-a))
        total+=mass
    return total/(b**n)
def main():
    expected=load('Summary.json')
    sessions=rows('Sessions.csv')
    assert len(sessions)==len({r['source'] for r in sessions})==15
    chosen=rows('chosen.csv')
    assert len(chosen)==len(set(map(identity,chosen)))==3700
    predictions=rows('predictions.csv')
    labels=rows('labels.csv')
    scored=rows('Scored-calls.csv')
    assert len(predictions)==len(labels)==len(scored)==len(chosen)
    index={identity(r):r for r in chosen}
    ledger=rows('Eligibility.csv')
    assert len(ledger)==len(set(map(identity,ledger)))==4263
    selected=sorted([r for r in ledger if r['status']=='selected'],key=lambda r:int(r['order']))
    assert list(map(identity,selected))==list(map(identity,chosen))
    assert all(int(r['spin'])>24 and r['prefix']=='pass' and float(r['ball_speed'])<=0.55 for r in chosen)
    print('Ledger',dict(Counter(r['status'] for r in ledger)))
    hashes={}
    def include(lock):
        for path,checksum in lock['files'].items():
            if path.startswith('work/fresh3700/') or path.startswith('outputs/Fresh-3700/'):
                rel=path.split('/',2)[-1]
                assert hashes.setdefault(rel,checksum)==checksum
    locks=[load(name+'-lock.json') for name in ['plan','duplicates','input','predictions','labels','scores']]
    assert all(a['created']<b['created'] for a,b in zip(locks,locks[1:]))
    for lock in locks: include(lock)
    with ZipFile(root/'Evidence.zip') as z:
        assert not z.testzip()
        paths=set(z.namelist())
        for f in sorted(paths):
            if f.endswith('-lock.json'):include(json.loads(z.read(f)))
        for f in sorted(paths):
            assert sha256(z.read(f)).hexdigest()==hashes[f],f
        for name in ['Protocol.md','candidates.json','duplicates.json','plan-lock.json','duplicates-lock.json','input-lock.json','chosen.csv','reserve.json','predictions.csv','predictions-lock.json','provenance.json','labels.csv','labels-lock.json','Sessions.csv','Eligibility.csv','Scored-calls.csv','Summary.json','statistics3700.py']:
            assert sha256((root/name).read_bytes()).hexdigest()==hashes[name],name
        eligible=defaultdict(list)
        by_day={}
        for s in sessions:
            day=int(s['day'])
            d='day'+str(day)+'/'
            cam=json.loads(z.read(d+'camera.json'))
            assert s['source'].endswith(cam['id']) and int(s['listed'])==cam['spins']
            attempts=list(DictReader(io.StringIO(z.read(d+'attempts.csv').decode('utf-8-sig'))))
            assert [int(x['spin']) for x in attempts]==list(range(25,cam['spins']+1))
            usable=[x for x in attempts if x['status']=='call']
            assert len(usable)==int(s['eligible'])
            for x in usable:eligible[s['setup']].append(dict(day=str(day),setup=s['setup'],**x))
            by_day[day]=[r for r in chosen if int(r['day'])==day]
            assert len(by_day[day])==int(s['test'])
        order=[x for rr in zip_longest(*(eligible[k] for k in sorted(eligible))) for x in rr if x]
        assert order[:3700]==chosen and len(order)==3854
        assert order[3700:]==[{k:str(v) for k,v in r.items()} for r in load('reserve.json')]
        manifest={(r['session'],r['pass_no'],r['batch']):r for r in load('provenance.json')}
        assert len(manifest)==80
        answers=defaultdict(dict)
        for day,rr in by_day.items():
            session=f'day{day}'
            calibration=json.loads(z.read(session+'/calibration.json'))
            assert calibration['setup']==rr[0]['setup']
            assert [r['n'] for r in calibration['rows']]==[1,2,3]
            shuffled=sorted(rr,key=lambda r:int(r['spin']))
            random.Random(106317).shuffle(shuffled)
            nb=math.ceil(len(rr)/124)
            for j in (1,2):
                folder=f'{session}/pass{j}/'
                key=json.loads(z.read(folder+'analysis/key.json'))
                check_key=[]
                for b in range(nb):
                    batch=f'batch{b+1:02d}'
                    records=shuffled[b::nb]
                    prompt=z.read(folder+'requests/'+batch+'/forecast.txt').decode().replace('\r','')
                    training,test=prompt.split('\nTraining\n')[1].split('\nTest\n')
                    assert len(training.strip().splitlines())==4
                    if j==2:
                        assert json.dumps(calibration['marks'],separators=(',',':')) in prompt
                    for example,line in zip(calibration['rows'],reader(training.strip().splitlines()[1:])):
                        final=([example['time'],example['M'],example['B'],example['F']] if j==1 else
                               [int(round(100*example['time'])),example['A'],example['B']])
                        assert list(map(float,line))==[example['n'],*example['inputs'],*final]
                    lines=test.split('\n\n')[0].splitlines()
                    assert lines[0]=='case,dir,ball_deg,zero_deg,frac,ball_speed,rotor_speed,slow'
                    data=list(reader(lines[1:]))
                    raw=z.read(folder+'answers/'+batch+'.json')
                    prov=manifest.pop((session,j,batch))
                    assert prov['output_sha256']==sha256(raw).hexdigest()
                    assert (prov['provider'],prov['model'])==('openai','gpt-6.3-astra')
                    obj=json.loads(raw)['calls']
                    calls={r['case']:r for r in obj}
                    assert len(records)==len(data)==len(calls)==len(obj)==prov['count']<=124
                    for case,(r,line) in enumerate(zip(records,data),1):
                        assert list(map(float,line))==[case]+[float(r[k]) for k in fields]
                        check_key.append(dict(batch=batch,case=case,spin=int(r['spin']),base=int(r['base']),d=int(r['d'])))
                        assert j not in answers[identity(r)]
                        answers[identity(r)][j]=(batch,case,calls[case])
                assert key==check_key
        assert not manifest and len(answers)==3700
        print('Verified all bundled lock entries, eligibility, 80 requests and replies, 7,400 input rows and mappings.')
    outcomes={identity(r):r for r in labels}
    assert len(outcomes)==3700 and outcomes.keys()==index.keys()
    counts=defaultdict(Counter)
    paired=Counter()
    first_changes={}
    for num,(x,r,a) in enumerate(zip(chosen,predictions,scored),1):
        k=identity(x)
        assert k==identity(r)==identity(a) and int(a['order'])==num
        batch,case,u=answers[k][1]
        b,c,v=answers[k][2]
        assert batch==b==r['batch']==a['batch'] and case==c==int(r['case'])==int(a['case'])
        m,delta=u['M'],v['B']
        assert 0<=m<37 and 0<=delta<37
        assert m==int(r['M'])==int(a['M']) and delta==int(r['new_B'])==int(a['B'])
        assert int(r['pred_cs'])==v['cs'] and int(r['pred_angle'])==v['A']
        assert x['d']==a['direction']==r['d'] and x['base']==a['base']==r['base']
        assert x['setup']==a['setup'] and x['call']==a['cutoff_s']
        i=(int(x['base'])+int(x['d'])*(m+delta))%37
        nine=(wheel*3)[37+i-4:37+i+5]
        assert nine[4]==int(r['primary_center'])==int(a['centre'])
        assert ' '.join(map(str,nine))==r['primary']==a['pockets']
        y=int(outcomes[k]['outcome'])
        hit=int(y in nine)
        # One post-score descriptive comparison to the original, simpler prompt.
        original=(int(x['base'])+int(x['d'])*(m+u['B']))%37
        old_hit=int(y in (wheel*3)[37+original-4:37+original+5])
        paired[old_hit,hit]+=1
        if old_hit!=hit:
            first_changes.setdefault(hit,(k,a['cutoff_s'],(wheel*3)[37+original-4:37+original+5],nine,y))
        assert y in wheel and y==int(a['outcome']) and hit==int(a['hit'])
        assert int(a['net_units'])==36*hit-9
        for tag in ['overall',x['setup'],x['day']]:counts[tag].update(n=1,hits=hit)
    for tag,t in counts.items():
        h,n=t['hits'],t['n']
        result=expected['overall'] if tag=='overall' else expected['by_day' if tag.isdigit() else 'by_setup'][tag]
        assert h==result['hits'] and n==result['n'] and 36*h-9*n==result['net']
        prob=tail(n,h)
        assert abs(prob-result['tail_chance'])<1e-10
        if not tag.isdigit():print(f'{tag:21} {h:3}/{n}  {h/n:7.3%}  units {36*h-9*n:+4}  p vs chance {prob:.8f}')
    for threshold,a,b in [(944,9,37),(969,1,4)]:
        assert tail(3700,threshold,a,b)<=.05<tail(3700,threshold-1,a,b)
    overall=counts['overall']
    mu=overall['hits']/overall['n']
    groups=[counts[x] for x in expected['by_setup']]
    best=max(groups,key=lambda x:x['hits']/x['n'])
    adj=min(1,3*tail(best['n'],best['hits']))
    chi=sum((g['hits']-g['n']*mu)**2/(g['n']*mu*(1-mu)) for g in groups)
    print(f'Exploratory only. Best group Bonferroni p {adj:.6f}. Three-group Pearson chi-square {chi:.6f}, df 2, p {math.exp(-chi/2):.6f}.')
    left=[(overall['hits']-counts[d]['hits'])/(overall['n']-counts[d]['n']) for d in expected['by_day']]
    print(f'Leave one session out {min(left):.4%} to {max(left):.4%}.')
    print('Descriptive comparison. Both hit',paired[1,1], 'first prompt only',paired[1,0],
          'locked rule only',paired[0,1], 'both miss',paired[0,0])
    for gained,x in first_changes.items():
        print('First gain' if gained else 'First loss',x)
    print('Probability of reaching 944 if the true hit rate is 264/974 or 1/4, respectively',
          round(tail(3700,944,264,974),6), round(tail(3700,944,1,4),6))
    print('All 3,700 pocket sets, outcomes, hits and paper returns agree.')
if __name__=='__main__': main()
