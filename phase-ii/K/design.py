"""Smoothed dual, feasible-test scaling and dual bound for all real t."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import numpy as np,csv
from scipy.stats import poisson
from scipy.optimize import linprog
from scipy.special import gammaln
out=Path(__file__).resolve().parent
obs,S,B=np.loadtxt(out/'counts.csv',delimiter=',',skiprows=1,usecols=(3,4,6)).sum(0)
np.testing.assert_allclose([obs,S,B],[84,42.827,30.432])
q=.2251
z=.04137**2*1.48/q**4*((.144-1)*(1-q*q/2)+1j*.343*(1+q*q/2))
c=-(1-q*q/2)*(.3604*(.2255/q)**4+.04)
k=8.09/abs(c+z)**2
x0=9.58029386487
x=lambda t:k*abs(c+z*t)**2
y=lambda t:2.58*t*t
def pm(m,j):
 return np.exp(np.log(m[:,None])*j-m[:,None]-gammaln(j+1))
def box(mu):
 return np.arange(max(0,int(poisson.ppf(1e-10,mu))),int(poisson.ppf(1-1e-10,mu))+1)
def run(e,f,target=5.9):
 A=e*S/8.4; C=f/.085
 mu=lambda X:e*B+A*X
 nu=lambda Y:f*40+C*Y
 i,j=box(mu(x0)),box(nu(target))
 p=poisson.pmf(i,mu(x0));q=poisson.pmf(j,nu(target))
 alt=np.outer(p,q).ravel()
 # largest column omitted by either tail is accounted for via total omitted mass
 T=3.
 t=np.linspace(-T,T,12001)
 r=pm(mu(x(t)),i);s=pm(nu(y(t)),j)
 def curve(R):
  return ((r@R)*s).sum(1)
 H=4*(A*k*abs(z)**2+C*2.58)+A*k*abs(z)**2/np.sqrt(e*B)+C*2.58/np.sqrt(40*f)
 pad=H*(t[1]-t[0])**2/8
 outside=poisson.cdf(j[-1],nu(y(T)))
 assert outside<.0001
 from scipy.optimize import minimize
 from scipy.special import expit
 def dual(v,eps,report=False):
  ts=v[:2];lam=v[2:]
  m=mu(x(ts));n=nu(y(ts))
  P=(pm(m,i)[:,:,None]*pm(n,j)[:,None,:]).reshape(2,-1)
  gain=alt-lam@P
  R=expit(gain/(eps*alt))
  if report:return R.reshape(len(i),-1),P,lam,ts
  da=A*2*k*(c*z.real+abs(z)**2*ts)
  db=C*5.16*ts
  dm=da[:,None]*(i/m[:,None]-1)
  dn=db[:,None]*(j/n[:,None]-1)
  dP=P*(dm[:,:,None]+dn[:,None,:]).reshape(2,-1)
  return .05*lam.sum()+np.sum(eps*alt*np.logaddexp(0,gain/(eps*alt))),np.r_[-lam*(dP@R),.05-P@R]
 start=np.array([1.35,-1.62,1.,1.])
 for eps in [.1,.02,.003,.0005,.00008,.00001]:
  fit=minimize(dual,start,args=(eps,),jac=True,method='L-BFGS-B',bounds=[(.4,2),(-2.4,-.6),(0,20),(0,20)],options=dict(ftol=1e-15,gtol=1e-10,maxiter=300,maxls=50))
  start=fit.x
 R,P,lam,ts=dual(start,eps,True)
 v=curve(R)
 print('solution',start,v.max(),t[v.argmax()],flush=True)
 upper=.05*sum(lam)+np.maximum(alt-lam@P,0).sum()+1-alt.sum()
 scale=.05/max(.05,v.max()+pad,outside)
 R*=scale
 power=p@R@q
 assert upper>=power-1e-10 and upper<=1.00001
 check=lambda a,b:poisson.pmf(i,a)@R@poisson.pmf(j,b)
 np.testing.assert_allclose(check(mu(x0),nu(target)),power)
 np.testing.assert_allclose(v.max()*scale,check(mu(x(t[v.argmax()])),nu(y(t[v.argmax()]))))
 tag=f'{e}_{f}'
 np.savez_compressed(out/(tag+'.npz'),charged=i,neutral=j,reject=R,t=t,size=v*scale,dual_t=ts,dual_weight=lam)
 # stress tests outside nominal model: each row applies one joint shift
 trials=[]
 for name,u,b,d,a,th in [('nominal',1,0,0,1,1),('common+',1.03,0,0,1.03,1),('common-',.97,0,0,.97,1),('neutral+',1,0,2.7,1+.4/35.3,1),('charged-',.95,-3,0,1,1),('anchor',1,0,0,1,3.05/2.58)]:
  X=x(t)*(8.65/8.09 if name=='anchor' else 1)
  prob=((pm(mu(X*u)+e*b,i)@R)*pm(nu(y(t)*a*th)+f*d,j)).sum(1)
  trials.append([e,f,name,t[prob.argmax()],prob.max(),check(mu(x0*u)+e*b,nu(target*a)+f*d)])
 np.savetxt(out/('power'+tag+'.csv'),[[Y,check(mu(x0),nu(Y))] for Y in np.linspace(2,12,201)],delimiter=',',header='y,power')
 print(tag,len(ts),pad,power,upper,trials,flush=True)
 return [e,f,power,upper,pad,scale,outside],trials
if __name__=='__main__':
 rows=[];stress=[]
 for e,f in [(1,1),(4,1),(1,4),(4,4),(1,.5)]:
  a,b=run(e,f);rows.append(a);stress+=b
 for name,h,data in [('bounds','charged neutral lower upper interpolation scale outside',rows),('stress','charged neutral case t size_grid target_power',stress)]:
  with (out/(name+'.csv')).open('w',newline='') as file:
   w=csv.writer(file);w.writerow(h.split());w.writerows(data)
