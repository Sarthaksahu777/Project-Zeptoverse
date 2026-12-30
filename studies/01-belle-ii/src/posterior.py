from worlds import *
from scipy.optimize._numdiff import approx_derivative
from scipy.special import logsumexp
rng=np.random.default_rng(58427)
def collapsed(X,g,M,U,compare=False):
 m=X[:,-1];u=X[:,-2];s=1+.05*X[:,-3]
 w=np.column_stack([np.ones(len(m)),s[:,None]+u[:,None]*line(m,g)])
 q=w@P.T
 a=X[:,:K];b=X[:,K:51];h=np.clip(a,-1,1)
 c=(15*h**2-10*h**4+3*h**6)/16+.5*abs(a-h)
 base=Y+(.5*a+c)@up+(c-.5*a)@dn
 r=np.zeros_like(b)
 for row in co[::-1]:r=(r+row)*b
 r=np.where(abs(b)>1,np.exp(np.where(b>0,log[0],log[1])*b),1+r)
 base*=np.exp(np.log(r)@inc)
 sq=(base[:,sig]/Y[sig])**2
 base[:,sig]*=q
 a0=4/(4+st**2);mu=(base*a0)@group;v=((base*st)**2*a0)@group
 def val(V):
  L=.5*(mu-V+np.hypot(mu-V,2*np.sqrt(obs*V)))
  R=V/(L*L+obs*V)
  # Laplace with first non-Gaussian correction from cubic and quartic terms
  corr=-.75*obs*R**2+(5/6)*obs**2*R**3
  return (obs*np.log(L/obs)+obs-L-.5*V*(1-obs/L)**2-.5*np.log1p(obs*V/L**2)+corr).sum(1)
 lp=val(v)
 if compare:
  return np.array([val(v+(sq*((w*w)@B.T-q*q*B.sum(1)))@group[sig])-lp for B in Bs]).T
 return np.where((m>=1.5)&(m<=M)&(u>=0)&(u<=U),lp-.625*(X[:,:52]**2).sum(1),-np.inf)
group=np.eye(30)[ix]
import sys
for code,g,M,U in cases:
 if code!=sys.argv[1]:continue
 Bs=[worlds(g)[key] for key in ['cal','eff','high','low']]
 m,u,s=point(code);D,x=fit(m,g)
 H0=approx_derivative(lambda a:loss(a,m,g,0)[1],x)
 L=np.linalg.cholesky(np.linalg.inv(H0))
 n=24
 X=np.tile(np.r_[x,m],(n,1))
 lp=collapsed(X,g,M,U)
 result=[];acc=np.zeros(2)
 for i in range(68000):
  Yp=X.copy()
  if i%3==0:
   Yp[:,-1]+=rng.normal(0,.17,n)
   Yp[:,-2]+=rng.normal(0,1.5,n)
  else:Yp[:,:53]+=rng.normal(size=(n,53))@L.T*.32
  new=collapsed(Yp,g,M,U)
  ok=np.log(rng.random(n))<new-lp
  X[ok]=Yp[ok];lp[ok]=new[ok];acc[int(i%3==0)]+=ok.mean()
  if i>=4000 and i%8==0:result.append(np.column_stack([X[:,[-1,-2]],collapsed(X,g,M,U,True),X[:,:52]]))
  if i%2000==1999:print(code,i,acc/(i+1),X[:,-2:].mean(0),flush=True)
 a=np.array(result);np.save(code+'new',a)
 for j in [None,2,3,4,5]:
  z=np.zeros(a.shape[:2]) if j is None else a[:,:,j]
  wt=np.exp(z);print(code,j,'log10 evidence shift',np.log10(wt.mean()),'max fraction',wt.max()/wt.sum())
  for b in a.transpose(2,0,1)[:2]:
   ids=np.argsort(b.ravel());wts=wt.ravel()[ids]
   print(np.average(b,weights=wt),np.interp([.025,.16,.5,.84,.975],np.cumsum(wts)/wts.sum(),b.ravel()[ids]),'chain se',np.std(np.average(b,axis=0,weights=wt),ddof=1)/np.sqrt(wt.shape[1]))
