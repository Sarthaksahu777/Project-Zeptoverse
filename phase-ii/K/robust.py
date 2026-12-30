"""Simultaneous control over six specified scenarios, nominal target."""
from pathlib import Path
from design import np, pm, x, y, x0, k, z, c, S, B, poisson, csv, linprog, out
cases=[(1,0,1,0),(1.03,0,1.03,0),(.97,0,.97,0),(1,0,1+.4/35.3,2.7),(.95,-3,1,0),(8.65/8.09,0,3.05/2.58,0)]
def run2(e,f):
 tag=f'{e}_{f}'
 src=np.load(out/(tag+'.npz'))
 i,j,t,R=[src[key] for key in ['charged','neutral','t','reject']]
 t=t[::2];R=R/R.max()
 A=e*S/8.4; C=f/.085
 def means(t,h):
  u,b,a,d=cases[h]
  return e*(B+b)+A*u*x(t),f*(40+d)+C*a*y(t)
 alt=np.outer(poisson.pmf(i,e*B+A*x0),poisson.pmf(j,40*f+C*5.9)).ravel()
 # use a two-point dual search for the charged-down and common-down scenarios
 from scipy.optimize import minimize
 from scipy.special import expit
 def dual(v,eps,report=False):
  ts=v[:2];lam=v[2:]
  m,n=np.array([means(ts[0],4),means(ts[1],2)]).T
  P=(pm(m,i)[:,:,None]*pm(n,j)[:,None,:]).reshape(2,-1)
  gain=alt-lam@P
  R=expit(gain/(eps*alt))
  if report:return R.reshape(len(i),-1),P,lam,ts
  da=np.array([.95,.97])*A*2*k*(c*z.real+abs(z)**2*ts)
  db=np.array([1.,.97])*C*5.16*ts
  dm=da[:,None]*(i/m[:,None]-1)
  dn=db[:,None]*(j/n[:,None]-1)
  dP=P*(dm[:,:,None]+dn[:,None,:]).reshape(2,-1)
  return .05*lam.sum()+np.sum(eps*alt*np.logaddexp(0,gain/(eps*alt))),np.r_[-lam*(dP@R),.05-P@R]
 start=np.array([1.35,-1.62,1.,1.])
 for eps in [.1,.02,.003,.0005,.00008,.00001]:
  fit=minimize(dual,start,args=(eps,),jac=True,method='L-BFGS-B',bounds=[(.4,2),(-2.4,-.6),(0,20),(0,20)],options=dict(ftol=1e-15,gtol=1e-10,maxiter=300,maxls=50))
  start=fit.x
 R,P,lam,ts=dual(start,eps,True)
 dualupper=1-np.minimum(lam@P,alt).sum()+.05*lam.sum()
 R=R/R.max()
 alt=alt.reshape(len(i),len(j))
 cuts=[np.arange(0,len(m),5) for m in [i,j]]
 def blocks(a):return np.add.reduceat(np.add.reduceat(a,cuts[0],axis=0),cuts[1],axis=1).ravel()
 gain=blocks(R*alt)
 pad=0
 for h,(u,b,a,d) in enumerate(cases):
  assert poisson.cdf(j[-1],means(3,h)[1])<.05
  pad=max(pad,1e-6/8*(4*(A*u*k*abs(z)**2+C*a*2.58)+A*u*k*abs(z)**2/np.sqrt(e*(B+b))+C*a*2.58/np.sqrt(f*(40+d))))
 points=[(h,l) for h in range(6) for l in range(0,len(t),90) if .5<abs(t[l])<2.6]
 data=[(pm(m,i),pm(n,j)) for m,n in [means(t,h) for h in range(6)]]
 for step in range(12):
  P=np.array([blocks(R*np.outer(data[h][0][l],data[h][1][l])) for h,l in points])
  fit=linprog(-1e5*gain,A_ub=P*100,b_ub=np.full(len(points),100*(.05-pad)),bounds=(0,1),method='highs')
  assert fit.success
  W=R*fit.x.reshape(len(cuts[0]),-1)[np.arange(len(i))[:,None]//5,np.arange(len(j))//5]
  curves=np.array([((r@W)*s).sum(1) for r,s in data])
  if curves.max()+pad<.0500001:break
  if step<11:
   for h,v in enumerate(curves):
    points.extend((h,l+1) for l in np.where((v[1:-1]>=v[:-2])&(v[1:-1]>v[2:])&(v[1:-1]+pad>.05))[0])
 factor=.0499999999/max(.05,curves.max()+pad+1.e-10)
 W*=factor;curves*=factor
 lam=np.maximum(0,-fit.ineqlin.marginals*.001)
 mix=sum(v*np.outer(data[h][0][l],data[h][1][l]) for v,(h,l) in zip(lam,points) if v>0)
 upper=1-np.minimum(mix,alt).sum()+.05*sum(lam)
 lower=np.sum(alt*W)
 # also use the nominal upper bound
 upper=min(upper,dualupper,next(float(row['upper']) for row in csv.DictReader((out/'final.csv').open()) if row['charged']==str(e) and row['neutral']==str(f)))
 print(tag,lower,upper,curves.max()+pad,flush=True)
 assert lower<=upper and curves.max()+pad<=.05
 print(tag,lower,upper,curves.max(1),flush=True)
 np.savez_compressed(out/('robust'+tag+'.npz'),reject=W,size=curves,t=t,points=points,lam=lam,dual=start)
 return [e,f,lower,upper,pad]
np.savetxt(out/'robust.csv',[run2(*v) for v in [(1,1),(4,1),(1,4),(4,4)]],delimiter=',',header='charged,neutral,lower,upper,pad')

