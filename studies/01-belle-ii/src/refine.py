from toys import *
from scipy.optimize import minimize
def scipy_fit(x,m,g,y,a,fixed=False,factor=1.):
 t=factor*(P[:,1:]@line(m,g))
 def objective(x):
  base,f,dc,dr=shape(x)
  scale=np.ones_like(Y)
  scale[sig]=1+.05*x[51]*(1-P[:,0])+x[-1]*t
  b=base*f
  z=b*scale
  M=1+st*a[52:]
  mu=agg(z*M);V=agg((z*st)**2)
  L=.5*(mu-V+np.hypot(mu-V,2*np.sqrt(y*V)))
  e=(mu-L)/V
  r=e[ix]
  s=x[:52]-a[:52]
  val=(L-y+xlogy(y,y/np.maximum(L,1e-300))+.5*e**2*V).sum()+.5*s@s
  d=r*(M-r*z*st**2)
  u=up@(d*scale*f);l=dn@(d*scale*f)
  grad=np.r_[.5*(u-l)+dc*(u+l),(inc@(d*z))*dr,(d*b)[sig]@(.05*(1-P[:,0])),(d*b)[sig]@t]
  grad[:52]+=s
  return val,grad
 bounds=[(None,None)]*52+([(float(fixed),float(fixed))] if type(fixed)==float else [(0,0 if fixed else 20)])
 result=minimize(objective,x,jac=True,method='L-BFGS-B',bounds=bounds,options={'maxiter':500,'ftol':1.e-13,'gtol':1e-6,'maxcor':30})
 return 2*result.fun,result.x
def study(g):
 file=Path('restored'+str(g)+'.npz')
 if not file.exists():return
 d=np.load(file);z=d['z'];m=d['m'];w=d['w']
 _,_,y,a,wt=simulate(m,.1,3500,71245)
 np.testing.assert_allclose(wt,w)
 q=z[:,:,0].max(1)
 ids=np.unique(np.r_[0,np.argsort(w*(q[1:]>13))[-15:]+1,np.argsort(d['aud'][:,2])[-8:]])
 rows=[]
 for i in ids:
  j=np.argmax(z[i,:,0])
  D,x=scipy_fit(np.zeros(53),m[j],g,y[i],a[i],True)
  v,b=scipy_fit(x,m[j],g,y[i],a[i])
  rows.append([i,q[i],D-v,D-v-q[i]])
 print(g,'scipy',len(ids),np.max(np.abs(np.array(rows)[:,3])),flush=True)
 np.savetxt('validation'+str(g)+'.csv',rows,delimiter=',',header='row,q,scipy,difference')
 # Sample all relevant adjacent intervals on a denser mass grid, holding the toy fixed.
 result=q.copy()
 for i in np.flatnonzero((q>=11)&(q<13.3)):
  j=np.argmax(z[i,:,0]);lo=m[max(j-1,0)];hi=m[min(len(m)-1,j+1)]
  D,x=scipy_fit(np.zeros(53),m[j],g,y[i],a[i],True)
  x[-1]=z[i,j,1]
  for mass in np.linspace(lo,hi,9)[1:-1]:
   v,b=scipy_fit(x,mass,g,y[i],a[i])
   result[i]=max(result[i],D-v)
  if i==0:
   v,b=scipy_fit(x,2.11289345 if g==.1 else 2.22030,g,y[i],a[i])
   result[i]=max(result[i],D-v)
 np.save('dense'+str(g),result)
 v=w*(result[1:]>=result[0])
 print(g,'adjacent',result[0],v.mean(),v.std()/np.sqrt(len(v)),np.sum((result[1:]>=result[0])!=(q[1:]>=q[0])),flush=True)
if __name__=='__main__':study(float(sys.argv[1]))


