from audit import *
from scipy.special import log_ndtr
from scipy.optimize._numdiff import approx_derivative
# Y may differ slightly from map totals. Convert square marks to units of the nominal sample.
Z=P*Y[sig,None]
D2=delta**2
resid=D2.copy();resid[12:]-=(.16*Y[sig][12:])**2
eff=effweights()*Z
cal=marks[:,None]*Z
cal[12:]=resid[12:,None]*P[12:]
# Same event counts for low and high mixed-weight worlds. Budget per row fixed.
n=np.ceil(Z/(marks[:,None]*.75)).astype(int)
Bmin=Z**2/np.maximum(n,1)
budget=np.minimum(eff.sum(1),resid)
budget[12:]=resid[12:]
assert (Bmin.sum(1)<budget).all() and ((Z**2).sum(1)>budget).all()
def allocate(cost,high):
 rank=np.argsort(cost if not high else -cost,axis=1)
 cap=np.take_along_axis(.999*(Z**2-Bmin),rank,axis=1)
 take=np.clip((budget-Bmin.sum(1))[:,None]-np.cumsum(cap,axis=1)+cap,0,cap)
 B=Bmin+np.take_along_axis(take,np.argsort(rank,axis=1),axis=1)
 np.testing.assert_allclose(B.sum(1),budget)
 return B
def weights(m,u,s,g):return np.r_[1,s+u*line(m,g)]
def worlds(g):
 m,u,s=point('01' if g==.1 else '05')
 w=weights(m,u,s,g)
 v=np.broadcast_to(w*w,A.shape)
 return {'base':np.zeros_like(A),'cal':cal,'HTA':cal*(np.arange(18)>=12)[:,None],'eff':eff,'low':allocate(v,False),'high':allocate(v,True),'ten':np.minimum(10*cal,Z**2),'pooled':budget[:,None]*P}
def variance(w,B,kind):
 q=P@w
 if kind=='replace':
  return ((B@(w*w))-q*q*B.sum(1))/D2
 if kind=='shape':
  return (B*(w-q[:,None])**2).sum(1)/D2
 if kind=='independent':
  return (B@(w*w))/D2
 if kind=='lower':
  return (B*np.minimum(0,w*w-q[:,None]**2)).sum(1)/D2
 if kind=='upper':
  return (B*np.maximum(0,w*w-q[:,None]**2)).sum(1)/D2
 raise KeyError(kind)
def forms(m,g,B,kind):
 # exact quadratic increment in coordinates (1,SMpull,u); piecewise envelopes handled separately
 H=np.stack([np.ones(101),.05*design(m,g)[0],design(m,g)[1]],axis=1)
 R=P@H
 if kind=='shape':
  difference=H[None,:,:]-R[:,None,:]
  mat=np.einsum('ij,ijk,ijl->ikl',B,difference,difference)
 else:
  mat=np.einsum('ij,jk,jl->ikl',B,H,H)
  if kind=='discard':mat=-np.minimum(B.sum(1),resid)[:,None,None]*R[:,:,None]*R[:,None,:]
  elif kind=='replace':mat-=B.sum(1)[:,None,None]*R[:,:,None]*R[:,None,:]
  else:assert kind=='independent'
 return R,mat/D2[:,None,None]
def solve(m,g,B,kind='replace',fixed=None,data=obs,start=None,pert=None):
 R,Q=forms(m,g,B,kind)
 if pert is not None:R+=pert
 def fun(x):
  base,f,dc,dr=shape(x)
  y=base*f
  t=np.r_[1,x[-2:]]
  q=R@t;scale=np.ones_like(y);scale[sig]=q
  v=scale**2
  dt=(Q@t);v[sig]+=dt@t
  mu=agg(y*scale);b=(y*st)**2;V=agg(b*v)
  L=.5*(mu-V+np.hypot(mu-V,2*np.sqrt(data*V)))
  e=1-data/L;z=e[ix]
  obj=(L-data+xlogy(data,data/L)+.5*V*e**2).sum()+.5*x[:-1]@x[:-1]
  a=(z*scale-z*z*y*st**2*v)*f
  h=up@a;l=dn@a
  grad=np.empty(53)
  grad[:K]=.5*(h-l)+dc*(h+l)
  grad[K:51]=(inc@(a*base))*dr
  grad[51:]=(z*y)[sig]@R[:,1:]-(z*z*b)[sig]@(q[:,None]*R[:,1:]+dt[:,1:])
  grad[:-1]+=x[:-1]
  return obj,grad
 if start is None:start=np.r_[np.zeros(52),9]
 if isinstance(fixed,str):
  return fun
 bounds=[(-5,5)]*52+([(0,500)] if fixed is None else [(fixed,fixed)])
 opt=minimize(fun,start,method='L-BFGS-B',jac=True,bounds=bounds,options=dict(maxiter=500,maxcor=20,ftol=2e-12,gtol=2e-6))
 err=max(abs(opt.x-np.clip(opt.x-opt.jac,*np.array(bounds).T)))
 if not opt.success or err>.001:print('check',m,g,fixed,opt.message,err)
 assert err<.01
 return 2*opt.fun,opt.x
null=loss(np.zeros(53),2,.1,0,detail=True)[0]
def limit(m,g,B,kind='replace'):
 b,x=solve(m,g,B,kind)
 def val(u):
  q=max(0,solve(m,g,B,kind,u,start=x)[0]-b)
  qa=solve(m,g,B,kind,u,data=null)[0]
  z=np.sqrt(q) if q<=qa else (q+qa)/(2*np.sqrt(qa))
  return log_ndtr(-z)-log_ndtr(np.sqrt(qa)-z)-np.log(.05)
 top=max(25,x[-1]+12)
 while val(top)>0:
  top*=2
  if top>2000:return np.nan
 return brentq(val,x[-1],top,xtol=.00002)
def best(g,B,kind='replace'):
 grid=np.arange(1.86,2.57,.05)
 r=np.array([solve(m,g,B,kind)[0] for m in grid])
 i=r.argmin();assert 0<i<len(grid)-1
 m=minimize_scalar(lambda t:solve(t,g,B,kind)[0],bounds=(grid[i-1],grid[i+1]),method='bounded',options={'xatol':2e-6}).x
 D,x=solve(m,g,B,kind)
 return m,x[-1],D
if __name__=='__main__':
 print('selected count witnesses',n.sum(1),n.sum())
 print('B budget',budget,'varfraction',budget/D2)
 for c,g,M,U in cases:
  m,u,s=point(c);w=weights(m,u,s,g)
  for label,B in worlds(g).items():
   fun=solve(m,g,B,fixed='gradient')
   x=np.r_[np.random.default_rng(87).normal(0,.12,52),u]
   v,j=fun(x);grad=max(abs(j-approx_derivative(lambda a:fun(a)[0],x)))
   assert grad<1e-5
   if label=='base':assert abs(v-loss(x,m,g,0)[0])<1e-8
   R,Q=forms(m,g,B,'replace');t=np.r_[1,(s-1)/.05,u]
   np.testing.assert_allclose(Q@t@t,variance(w,B,'replace'),atol=1e-9)
   sd=np.sqrt(B@(w*w))/(Z@w)
   mult=np.sqrt(1+variance(w,B,'replace')/(P@w)**2)
   print(c,label,grad,sd.min(),sd.max(),mult.min(),mult.max())
   if label in ('low','high'):
    # one large and n-1 equal small events per cell
    nn=np.maximum(n,1)
    big=(Z+np.sqrt(np.maximum(0,(nn-1)*(nn*B-Z**2))))/nn
    small=(Z-big)/np.maximum(1,nn-1)
    assert small.min()>=-1e-12
    np.testing.assert_allclose(big**2+(nn-1)*small**2,B,atol=1e-12)
    print('largest mark',big.max(),'minimum',small.min())
    np.savez(c+label,n=n,big=big,small=small,B=B)

