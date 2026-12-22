"""Rebuild final V4 and V5 fits from the episode's numeric measurements."""
import os
for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"

import json
import argparse
import numpy as np
import itertools
from scipy.optimize import minimize
from study import dataset, training, frozen
import motion as m
from motion import calibration, fit, matrix, distributions, call, trials, SPECS, OFFSETS
from ensemble import bank, components, clock, combine


def fit_once(dev):
    cal=calibration(dev)
    return cal,fit(dev,cal)
def train_v4(dev):
    assert [i for i,*_ in dev]==list(range(1,31))
    pool=[]
    for fold in range(6):
        tr=[s for s in dev if s[0]%6!=fold]
        cal,models=fit_once(tr)
        for i,seq,end,y in dev:
            if i%6!=fold:continue
            a=matrix(seq,cal)
            Q=distributions(a,models)
            pool.append((i,a,Q,end,y,trials(seq).f))
    rows=[];ls=[];gates=[]
    for k in range(len(SPECS)):
        out=[]
        for i,a,Q,e,y,at in pool:
            p=Q[:,:,k]
            lead=e-a['f']
            keep=(lead>0)&(lead<=60)
            weight=1+1.4*np.isin(lead,OFFSETS)+8*(a['f']==at)
            score=np.average(-np.log(p[keep,y]),weights=weight[keep])
            out.append(score)
        ls.append(np.mean(out))
    weights=np.exp(-22*(np.array(ls)-min(ls)));weights/=weights.sum()
    for k in range(len(SPECS)+1):
        for lead in list(OFFSETS)+['same']:
            acc=[]
            for i,a,Q,e,y,at in pool:
                p=Q@weights if k==len(SPECS) else Q[:,:,k]
                t=at if lead=='same' else e-lead
                r=np.where(a['f']==t)[0]
                if len(r)==0:
                    acc.append([False,False,np.log(37)]);continue
                prob=p[r[0]]
                order=np.argsort(-prob)
                eligible=(e-t>=9 if lead=='same' else True)
                acc.append([eligible and order[0]==y,eligible and y in order[:5],-np.log(prob[y])])
            acc=np.array(acc)
            rows.append(dict(model='ensemble' if k==len(SPECS) else SPECS[k][0],lead=lead,exact=int(acc[:,0].sum()),five=int(acc[:,1].sum()),loss=round(acc[:,2].mean(),5)))
    for delay in [0,5,10,15,20,25]:
        for gate in [0,.25,.4,.50,.6,.7,.8,.9]:
            acc=[]
            for i,a,Q,e,y,at in pool:
                p=Q@weights
                t=call(a,p,(delay,gate))
                if t<0 or e-t<9:
                    acc.append([0,0,0,0,0,0]);continue
                order=np.argsort(-p[np.searchsorted(a['f'],t)])
                acc.append([1,order[0]==y,y in order[:5],e-t>=15,(e-t>=15 and y in order[:5]),(e-t>=15 and order[0]==y)])
            counts=np.sum(acc,axis=0)
            # An additional bonus for keeping half a second of warning.
            quality=counts@np.array([.08,1,1,.05,.35,.35])
            gates.append(dict(delay=delay,gate=gate,timely=int(counts[0]),exact=int(counts[1]),five=int(counts[2]),quality=round(quality,4)))
    rule=max(gates,key=lambda z:z['quality'])
    print('CV losses',ls,'weights',weights,'trigger',rule)

    cal,models=fit_once(dev)
    return dict(cal=cal.tolist(),models=models,weights=weights.tolist(),rule=[rule['delay'],rule['gate']],cv_loss=ls),rows,gates

LEADS=(150,120,90,60,45,30,15,9)
FOLDS=range(5)
DEFAULT=(15,.8)
RULES=[DEFAULT]+[q for q in itertools.product((5,10,15,20,25),(.55,.70,.80,.90)) if q!=DEFAULT]

def train(rows):
    c=m.calibration(rows)
    return dict(cal=c.tolist(),models=m.fit(rows,c),bank=bank(rows,c))

def predict_panel(rows,model):
    for key,seq,end,y in rows:
        a,u=components(seq,model)
        ix={int(f):j for j,f in enumerate(a['f'])}
        yield key,end,y,a,u,ix

def fit_weights(preds):
    stage=[];parts=[];factor=[]
    for key,end,y,a,u,ix in preds:
        keep=[ix[end-f] for f in LEADS if end-f in ix]
        for j in keep:
            stage.append(a['stage'][j]);parts.append(u[j,y]);factor.append(len(LEADS)/len(keep))
    w=[]
    # Multipliers sum to about one training spin per stage.
    prior=[[5.,.4,1.,1.,.1],[2.,3.,1.,1.,.5],[.08,6.,.5,.5,.5]]
    for b in range(3):
        subset=(np.array(stage)==b)
        A=np.array(parts)[subset];factor_b=np.array(factor)[subset]
        alpha=np.array(prior[b])
        def loss(x):
            p=A@x
            return float(-np.log(p)@factor_b-np.log(x)@alpha), -A.T@(factor_b/p)-alpha/x
        res=minimize(loss,alpha/alpha.sum(),method='SLSQP',jac=True,
                     constraints=[{'type':'eq','fun':lambda x: x.sum()-1,'jac':lambda x:np.ones(len(x))}],
                     bounds=[(1.e-7,1)]*5,options=dict(maxiter=120,ftol=1.e-8))
        assert res.success, res.message
        w.append((res.x/res.x.sum()).tolist())
    return w

def select_rule(preds,w):
    raw=np.zeros((len(RULES),3),dtype=int)
    for key,end,y,a,u,ix in preds:
        prob=combine(a,u,w)
        for j,rule in enumerate(RULES):
            f=clock(a,prob,rule)
            if f<0 or end-f<9:continue
            top=np.argsort(-prob[ix[f]])[:5]
            raw[j]+=(1,top[0]==y,y in top)
    objective=raw@np.array([4,20,7])
    return RULES[int(np.argmax(objective))]


def train_v5(examples, fold):
    # Recreate the out-of-fold probabilities used for final weights and timing.
    # The paper-trail inner folds graded development choices only.
    panels = []
    for j in FOLDS:
        print("Training V5 fold", j+1, "of 5", flush=True)
        tr = [r for r in examples if fold[r[0]] != j]
        val = [r for r in examples if fold[r[0]] == j]
        if len(tr) != 72 or len(val) != 18:
            raise ValueError("Unexpected fold size")
        panels.extend(predict_panel(val, train(tr)))
    model = train(examples)
    model['weights'] = fit_weights(panels)
    model['rule'] = select_rule(panels, model['weights'])
    return model


def refit(info, traces):
    v4 = train_v4(training(info, traces, 4))[0]
    v5 = train_v5(training(info, traces, 5),
                  {k:int(r["fold"]) for k,r in info.items() if r["fold"]})
    return v4, v5


def params(model):
    values = list(model["cal"]) + list(np.ravel(model["weights"]))
    for location, spread in model["models"]:
        values.extend(location)
        values.extend(spread)
    return np.asarray(values)


if __name__ == "__main__":
    from replay import verify
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--save", type=str, help="Optional new folder for refitted parameters")
    options = args.parse_args()
    info, traces = dataset()
    originals = frozen(info, traces)
    rebuilt = refit(info, traces)
    for ver, (before, after) in enumerate(zip(originals, rebuilt), start=4):
        delta = np.max(np.abs(params(before)-params(after)))
        print(f"V{ver} largest absolute parameter difference {delta:.3g}")
        print(f"V{ver} timing rule {list(after['rule'])}, reference {before['rule']}")
    verify(info, traces, rebuilt)
    if options.save:
        from pathlib import Path
        folder = Path(options.save)
        folder.mkdir(exist_ok=False)
        for ver, model in enumerate(rebuilt, start=4):
            saved = {k:model[k] for k in ("weights", "cal", "models", "rule")}
            (folder / f"v{ver}.json").write_text(json.dumps(saved,indent=2),encoding="utf8")
        print("V5 uses the example library reconstructed from the training tracks.")
