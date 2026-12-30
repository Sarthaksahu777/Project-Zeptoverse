from physics import *
from scipy.optimize import minimize, brentq
from scipy.special import xlogy,ndtr
from functools import lru_cache
obs=np.array(d['data'])
samples=[];ix=[];off=0
for channel in d['spec']['channels']:
 for a in channel['samples']:
  n=len(a['data'])
  samples.append(a);ix.extend(range(off,off+n))
 off+=n
ix=np.array(ix);Y=np.concatenate([a['data'] for a in samples])
def keys(t):return sorted({b['name'] for a in samples for b in a['modifiers'] if b['type']==t})
H=keys('histosys');N=keys('normsys');K=len(H)
up=np.zeros((K,len(Y)));dn=up.copy()
inc=np.zeros((len(N),len(Y)));ratios=np.ones((2,len(N)))
st=np.zeros_like(Y);slices={};sig=[];offset=0
for a in samples:
 end=offset+len(a['data']);j=slice(offset,end)
 for b in a['modifiers']:
  name,t,v=b['name'],b['type'],b['data']
  if t=='histosys':
   up[H.index(name),j]=v['hi_data']-Y[j];dn[H.index(name),j]=v['lo_data']-Y[j]
  elif t=='normsys':
   
   inc[N.index(name),j]=1;ratios[:,N.index(name)]=v['hi'],v['lo']
  elif t=='staterror':
   assert name not in slices
   slices[name]=j;st[j]=v/Y[j]
  else:
   assert t in d['name']
   sig.extend(range(offset,end))
 offset=end
sig=np.array(sig)
assert len(Y)==180 and K+len(N)==51 and len(sig)==18
# Independent polynomial by even/odd endpoint matching
degree=np.arange(1,7)
log=np.log(ratios)*np.array([[1],[-1]])
co=np.empty((6,len(N)))
for parity in [0,1]:
 sel=degree%2==parity
 k=degree[sel]
 target=np.stack([ratios-1,ratios*log,ratios*log**2])
 co[sel]=np.linalg.solve([np.ones(3),k,k*(k-1)],(target[:,0]+(-1.)**(parity+np.arange(3))[:,None]*target[:,1])/2)
def shape(x):
 a=x[:K];b=x[K:51];h=np.clip(a,-1,1)
 c=(15*h**2-10*h**4+3*h**6)/16+.5*abs(a-h)
 dc=(30*h-40*h**3+18*h**5)/16
 base=Y+(.5*a+c)@up+(c-.5*a)@dn
 r=1+(co*b**degree[:,None]).sum(0)
 dr=(co*degree[:,None]*b**(degree[:,None]-1)).sum(0)
 for i,mask in enumerate([b>1,b< -1]):
  r[mask]=np.exp(log[i,mask]*b[mask]);dr[mask]=log[i,mask]*r[mask]
 return base,np.exp(np.log(r)@inc),dc,dr/r
def agg(y):return np.bincount(ix,y)
# proxy compound-Poisson variance fraction with per-event mark a
marks=np.repeat([.00036,.000032],[12,6])
proxy=marks/(Y[sig]*st[sig]**2)
@lru_cache(5000)
def design(m,g):
 l=line(m,g)
 return np.vstack([np.r_[0.,np.ones(100)],np.r_[0.,l]])
def loss(x,m,g,k,data=obs,mode='line',detail=False):
 base,f,dc,dr=shape(x)
 T=design(m,g)
 free=mode=='free'
 s=x[-2] if free else 1+.05*x[-2]
 w=np.r_[1.,np.zeros(100)]+np.array([s,x[-1]])@T
 if mode=='original':w[0]=s
 q=P@w
 scale=np.ones_like(Y);scale[sig]=q
 v=scale**2;v[sig]+=k*((P@(w*w))-q*q)
 y=base*f
 B=(y*st)**2
 mu=agg(y*scale);V=agg(B*v)
 lam=.5*(mu-V+np.hypot(mu-V,2*np.sqrt(data*V)))
 e=1-data/lam;z=e[ix]
 if detail:return lam,1-z*y*st**2*np.sqrt(v),mu,V
 penalty=x.copy();penalty[-1]=0
 if free:penalty[-2]=0
 obj=(lam-data+xlogy(data,data/lam)+.5*V*e**2).sum()+.5*penalty@penalty
 db=z*scale-z*z*y*st**2*v
 u=up@(db*f);l=dn@(db*f)
 gh=.5*(u-l)+dc*(u+l)
 gn=(inc@(db*y))*dr
 r=z[sig]*y[sig];t=z[sig]**2*B[sig]
 gp=T@(P.T@(r-t*q*(1-k))-w*(P.T@(t*k)))
 if not free:gp[0]*=.05
 return obj,penalty+np.concatenate([gh,gn,gp])
def fit(m,g,k=0,data=obs,mode='line',fixed=None,start=None):
 if start is None:start=np.r_[np.zeros(51),[4.5,0] if mode=='free' else [0,9]]
 bounds=[(-5,5)]*51+([(0,12)] if mode=='free' else [(-5,5)])+([(0,40)] if fixed is None else [(fixed,fixed)])
 res=minimize(loss,start,args=(m,g,k,data,mode),bounds=bounds,jac=True,method='L-BFGS-B',options=dict(ftol=2e-12,gtol=2e-6,maxcor=20,maxiter=600))
 err=max(abs(res.x-np.clip(res.x-res.jac,*np.array(bounds).T)))
 if err>.002 or not res.success:print('warning',m,g,err,res.message,flush=True)
 assert err<.03
 return 2*res.fun,res.x
if __name__=='__main__':
 print(K,N,proxy)
 for a in ['free','line']:
  D,x=fit(2,.1,mode=a,fixed=0);print(a,D,x[-2:])
 for _,g,M,U in cases:
  for k in (0,proxy,1):
   D,x=fit(2.11 if g==.1 else 2.22,g,k);print(g,D,x[-2:])

