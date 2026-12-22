"""Feature construction and circular regression shared by the two fitted models."""
from dataclasses import dataclass
import numpy as np
from scipy.optimize import minimize

ORDER=np.array([0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26])

@dataclass
class State:
    f:int
    z:float
    w:float
    x:float
    r:float
    age:int
    start:int
    inner:int
    speed:float
    slow:float
    vr:float
    q:float
    @property
    def pos(self):return (self.x-self.z)/16%37
    @property
    def direction(self):return 1 if self.w>0 else -1
    @property
    def features(self):
        # Normalize velocity to the direction of the rotor. Position deliberately excluded.
        return [self.r,(self.speed-self.w)*self.direction,(self.slow-self.w)*self.direction,
                self.vr,min(self.f-self.start,75),min(self.f-self.inner,45) if self.inner>=0 else -8,
                abs(self.w)]
    @property
    def state(self):
        if self.age:return 'gap'
        if self.start<0:return 'rim'
        return 'inward' if self.r>1.04 else 'numbers' if self.r>.815 else 'wells'

def wrap(x):return (x+18.5)%37-18.5

def trials(trace,delay=12,rad=.99,vlim=6.):
    start=None
    for s in trace:
        if s.age or s.start<0:continue
        if start is None and s.r<=.82:start=s.f
        if start is not None and s.f>=start+delay and s.r<=rad and abs(s.speed-s.w)<=vlim:
            return s
    return None

OFFSETS=(60,45,30,15,9,6,3)
SPECS=[('coast',0,35.),('velocity',1,25.),('trajectory',2,30.),('trajectory_soft',2,100.),('phase',3,45.)]

def phase(x,z):
    a=x*(np.pi/296)
    b=z*(np.pi/296)
    return np.stack((np.sin(a),np.cos(a),np.sin(b),np.cos(b),np.sin(2*a),np.cos(2*a),
                     np.sin(2*b),np.cos(2*b),np.ones_like(a)),axis=-1)

def calibration(dev):
    # Only training spins supply known pockets after a stay.
    X=[];Y=[]
    for i,seq,end,y in dev:
        for s in seq:
            if end+8<=s.f<end+45 and s.age==0 and s.r<=.88:
                X.append(phase(s.x,s.z));Y.append(wrap(y-s.pos))
    X=np.asarray(X);Y=np.asarray(Y);w=np.zeros(9)
    for _ in range(5):
        wt=1/np.maximum(1,abs(X@w-Y)/.20)
        w=np.linalg.solve((X.T*wt)@X+14*np.eye(9),(X.T*wt)@Y)
    return w

def matrix(seq,cal):
    """Data rows use contemporaneous observations, differences with past, and trailing windows."""
    f,z,x,r,w,age,first,inner,q=np.array([(s.f,s.z,s.x,s.r,s.w,s.age,s.start,s.inner,s.q) for s in seq]).T
    d=np.where(w>0,1.,-1.)
    a=phase(x,z)
    bias=np.clip(a@cal,-.8,.8)
    pos=(x-z)/16+bias
    dz=np.abs(wrap(np.diff(z,prepend=z[0])/16))
    fresh=(age==0)&(dz>.03)
    contact=np.minimum.accumulate(np.where((age==0)&(r<=.82)&(first>=0),f,np.inf))
    since=np.where(f>=contact,np.minimum(f-contact,60.),-1.)
    # Finite differences on observed motion updates avoid treating a held frame as zero speed.
    inds=np.maximum.accumulate(np.where(fresh,np.arange(len(f)),0))
    updates=np.r_[0,np.flatnonzero(fresh)]
    t=np.cumsum(fresh)
    def delta(k):
        now=inds;then=updates[np.maximum(t-k,0)]
        dt=np.maximum(1,f[now]-f[then])
        vel=wrap(pos[now]-pos[then])*d/dt
        return np.clip(vel,-1.25,1.25),np.clip((r[now]-r[then])/dt,-.09,.09)
    v1,dr1=delta(1);v2,dr2=delta(2);v5,dr5=delta(5);v9,dr9=delta(9)
    vel=.5*(v2+v5)
    rc=np.clip((r-.8)/.25,-1,2.2)
    near=np.clip((.96-r)/.17,0,1)
    well=(since>=0)*1.
    beyond=np.clip(since/24,0,1)
    low=np.minimum.accumulate(np.where((age==0)&(first>=0),r,1.3))
    bounce=np.clip((r-low)/.24,0,2)
    stale=np.minimum(age*.5,1.)
    posidx=np.arange(len(f))
    def window(a,n):
        b=np.r_[0.,np.cumsum(a)]
        start=np.maximum(posidx-n+1,0)
        return (b[posidx+1]-b[start])/(posidx-start+1)
    jitter=window(np.minimum(1,abs(v1-v5)*3),8)
    drift=window(np.minimum(1,abs(v1)*2),12)
    slow=np.minimum(1,abs(vel)*3)
    hit=window((r<.835)*1.,10)
    rel=np.clip((abs(w)-3.6)/1.2,-1.5,1.5)
    posmotion=np.clip((d*(pos-np.round(pos))),-.5,.5)
    base=np.ones(len(f))
    # Scale features describe dispersion. Mean features describe signed wheel displacement.
    m0=[base,vel*4];s0=[base,abs(vel)*4,rc]
    m1=[v2*3,v5*3,v9*2,rc,well,dr2*15,vel*near*4,abs(vel)*4]
    s1=[near,well,beyond,jitter,stale,bounce,drift,abs(dr2)*15]
    m2=[v1*2,vel*well*4,v2*beyond*3,v5*beyond*3,near,beyond,bounce,hit,rel,
        dr5*20,dr1*10,dr5*vel*35,jitter,drift,slow,vel*slow*4,v9*near*2,
        np.sin(2*np.pi*posmotion),np.cos(2*np.pi*posmotion)]
    s2=[rel,dr2*15,dr5*20,abs(dr5)*20,abs(v2)*4,abs(v5)*4,abs(v9)*3,hit,slow,
        np.abs(np.sin(np.pi*posmotion)),np.maximum(0,rc),np.clip((q-36)/22,-1,1)]
    m3=list((a[:,:8]*d[:,None]).T)+[d,dr9*18,vel*drift*4,vel*rel*4]
    s3=list(a[:,:8].T)+[d,dr9*18]
    hold=np.maximum.accumulate(np.where(dz>=.5/16,posidx,0))
    return dict(f=f.astype(int),d=d,pos=pos,age=age,r=r,since=since,low=low,v=vel,jitter=jitter,hold=hold,
                m=np.column_stack(m0+m1+m2+m3),s=np.column_stack(s0+s1+s2+s3),
                dims=[(len(m0),len(s0)),(len(m0+m1),len(s0+s1)),(len(m0+m1+m2),len(s0+s1+s2)),
                      (len(m0+m1+m2+m3),len(s0+s1+s2+s3))])

def fit(dev,cal):
    rows=[]
    for i,seq,end,y in dev:
        a=matrix(seq,cal)
        lead=end-a['f']
        use=(lead>0)&(lead<=75)
        # Equalise spin contributions. Emphasise later calls, including the reference cue.
        weights=1+.55*(lead<=33)+.5*(lead<=18)+5*(a['f']==trials(seq).f)
        weights=weights[use]/weights[use].mean()
        rows.append((a['m'][use],a['s'][use],wrap(y-a['pos'][use])*a['d'][use],weights))
    mu,sc,y,wt=[np.concatenate(x) for x in zip(*rows)]
    models=[]
    for name,k,reg in SPECS:
        n,m=a['dims'][k]
        X=mu[:,:n].copy();Z=sc[:,:m].copy()
        prior=np.zeros(n+m);prior[1]=1.5;prior[n]=.15;prior[n+1]=.48
        penalty=reg*np.r_[np.ones(n),np.full(m,.8)]
        penalty[[0,1,n,n+1]]*=.1
        def loss(beta):
            err=wrap(y-X@beta[:n])
            logscale=Z@beta[n:]
            u=np.exp(np.clip(logscale,-5.,4.))
            scale=.23+u
            q=err**2/(3*scale**2)
            nll=np.log(scale)+2*np.log1p(q)
            # Trim influence of catastrophic tracker misses via uniform contamination.
            p=.35*np.exp(-nll)
            cost=.5*np.dot((beta-prior)**2,penalty)-wt@np.log(.0008+p)
            h=wt*p/(p+.0008)
            grad_m=-4*h*err/(3*scale**2+err**2)
            grad_s=h*(1-4*q/(1+q))*(u/scale)*((logscale>-5)&(logscale<4))
            grad=np.r_[X.T@grad_m,Z.T@grad_s]+penalty*(beta-prior)
            return cost,grad
        res=minimize(loss,prior,method='L-BFGS-B',jac=True,options={'maxiter':180,'ftol':1e-8})
        assert np.isfinite(res.fun)
        models.append([res.x[:n].tolist(),res.x[n:].tolist()])
    return models

def distributions(a,models):
    panels=[]
    for bm,bs in models:
        shift=(a['m'][:,:len(bm)]@bm)*a['d']
        scale=.23+np.exp(np.clip(a['s'][:,:len(bs)]@bs,-5.,4.))
        err=wrap(np.arange(37)[None,:]-(a['pos']+shift)[:,None])
        q=(1+(err/scale[:,None])**2/3)**-2
        panels.append(.97*q/q.sum(axis=1,keepdims=True)+.03/37)
    return np.stack(panels,axis=-1)[a['hold']]

def call(a,p,rule):
    delay,threshold=rule
    five=np.sort(p,axis=1)[:,-5:].sum(axis=1)
    ok=(a['since']>=delay)&(a['age']==0)&(a['r']<1.03)&(five>=threshold)&(a['hold']==np.arange(len(p)))
    if not ok.any():return -1
    return int(a['f'][np.argmax(ok)])
