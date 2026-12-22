"""V5 uses the fitted regressions and a library of training examples."""
import numpy as np
from scipy.spatial.distance import cdist
import motion as m

ORDER = m.ORDER
GRID = np.arange(37, dtype=float)

def smooth_rate(s,field,k):
    """Linear slope over the last k updates, omitting extrapolated observations."""
    f=np.array([u.f for u in s],float)
    raw=np.array([getattr(u,field) for u in s],float)/16
    x=np.cumsum(m.wrap(np.diff(raw,prepend=raw[0])))
    keep=np.array([u.age==0 or field=='z' for u in s],float)
    j=np.arange(len(s))
    def acc(v):
        c=np.r_[0,np.cumsum(v*keep)]
        return c[j+1]-c[np.maximum(j+1-k,0)]
    n=acc(1);t=acc(f)
    v=(n*acc(x*f)-t*acc(x))/np.maximum(n*acc(f*f)-t*t,1)
    return v,n

def describe(s,cal):
    """The state of a moving ball. Nothing here depends on when it will land."""
    a=m.matrix(s,cal)
    d=a['d'];r=a['r']
    slow,n=smooth_rate(s,'x',41)
    fast,nn=smooth_rate(s,'x',13)
    rotor,nz=smooth_rate(s,'z',48)
    w=np.clip(np.where(nz<9,np.array([u.w for u in s])/16,rotor)*d,.12,.36)
    slow=np.clip(np.where(n<5,.445,-slow*d),-.6,.8)
    fast=np.clip(np.where(nn<4,slow,-fast*d),-.6,.8)
    used=np.maximum.accumulate(np.minimum(r,1.35)<1.14)
    well=(a['since']>=0)
    # State 0 is predominantly on the outer track, 1 is the fall, 2 is after contact.
    stage=np.where(well,2,np.where((~used)&(r>=1.29),0,1))
    prior=np.maximum(0,np.arange(len(r))-5)
    radial=np.clip((r-r[prior])*.2,-.08,.08)
    # Distances scale with observed changes over a fraction of a turn.
    common=[w/.037, ((d+1)*.2)]
    outer=np.column_stack(common+[slow/.037,fast/.076,r/.075,radial/.035])
    inner=np.column_stack(common+[fast/.23, a['v']/.15,r/.118,radial/.025,
            np.clip(a['since'],0,30)/23,np.clip(r-a['low'],0,.24)/.14])
    a.update(stage=stage,outer=outer,inner=inner,w=w)
    return a

def bank(training,cal):
    """One candidate sequence per independent training spin."""
    groups=[[],[],[]]
    for _,s,settled,y in training:
        a=describe(s,cal)
        for stage in range(3):
            ids=np.flatnonzero((a['stage']==stage)&(a['age']==0)&(a['hold']==np.arange(len(s)))
                               &(a['f']<settled)&(a['f']>=settled-225))[::2]
            if len(ids)==0:continue
            feat=a['outer' if stage==0 else 'inner'][ids]
            displacement=m.wrap(y-a['pos'][ids])*a['d'][ids]
            groups[stage].append(np.column_stack((feat,displacement,settled-a['f'][ids],a['w'][ids])))
    out=[]
    for group in groups:
        assert group
        out.append((np.vstack(group),np.cumsum([0]+[len(g) for g in group])))
    return out

def analogue(a,library):
    """Transport each analogue's remaining displacement, then integrate over training spins."""
    out=np.full((len(a['f']),37,2),1/37.)
    for stage,(data,bounds) in enumerate(library):
        rows=np.flatnonzero(a['stage']==stage)
        if not len(rows):continue
        x=a['outer' if stage==0 else 'inner'][rows]
        sq=cdist(x,data[:,:-3],'sqeuclidean')
        best=np.column_stack([lo+sq[:,lo:hi].argmin(1) for lo,hi in zip(bounds,bounds[1:])])
        dist=np.take_along_axis(sq,best,axis=1)
        wt=np.exp(-.5*(dist-dist.min(axis=1,keepdims=True)))
        wt/=wt.sum(axis=1,keepdims=True)
        matches=data[best,-3:]
        shift=matches[:,:,0]
        carry=(matches[:,:,2]-a['w'][rows,None])*matches[:,:,1]
        width=(2.2,1.6,.82)[stage]
        for j,amount in enumerate((0.,1.)):
            center=a['pos'][rows,None]+(shift+amount*carry)*a['d'][rows,None]
            error=m.wrap(GRID-center[:,:,None])
            kernels=(1+(error/width)**2/3)**-2
            kernels/=kernels.sum(axis=2,keepdims=True)
            out[rows,:,j]=.98*np.einsum('mk,mkj->mj',wt,kernels)+.02/37
    return out

def components(seq,model):
    a=describe(seq,np.asarray(model['cal']))
    panels=m.distributions(a,model['models'])
    base=panels.mean(axis=2)
    analogues=analogue(a,model['bank'])
    coast=a['pos']+np.clip(a['v']*3.5,-4,4)*a['d']
    width=.55+np.minimum(6,abs(a['v'])*6+np.maximum(0,a['r']-.85)*3)
    kern=(1+(m.wrap(GRID-coast[:,None])/width[:,None])**2/3)**-2
    inertia=.96*kern/kern.sum(axis=1,keepdims=True)+.04/37
    forms=np.stack((np.full_like(base,1/37),base,analogues[:,:,0],
                    analogues[:,:,1],inertia),axis=2)[a['hold']]
    a['stage']=a['stage'][a['hold']]
    return a,forms

def combine(a,forms,weights):
    return np.einsum('ijk,ik->ij',forms,np.asarray(weights)[a['stage']])

def clock(a,prob,rule):
    delay,threshold=rule
    five=np.sort(prob,axis=1)[:,-5:].sum(axis=1)
    ok=(a['since']>=delay)&(a['age']==0)&(a['r']<1.03)&(five>=threshold)&(a['hold']==np.arange(len(prob)))
    ix=np.flatnonzero(ok)
    return int(a['f'][ix[0]]) if len(ix) else -1
