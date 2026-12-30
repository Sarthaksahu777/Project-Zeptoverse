from pathlib import Path
from itertools import product,combinations
import numpy as np,csv
from scipy.optimize import brentq,linprog
from scipy.stats import norm,chi2
from scipy.constants import hbar,c,electron_mass,elementary_charge,alpha
# System, Z, A, raw measurement and sd (in U), d sensitivity, r, r stress
rows=[
 ('HfF',72,180,-1.3,np.hypot(2,.6),1,9.17,.52),
 ('ThO',90,232,4.3,np.hypot(3.1,2.6),1,15.10,.90),
 ('BaF',56,138,2e5,3e5,1,4.46,.18),
 ('YbF',70,174,-240,np.hypot(570,150),1,8.99,.70),
 ('Tl',81,205,-4e5,4.3e5,-558,6770/558,.34e3/558),
 ('Cs',55,133,-1.8e6,np.hypot(6.7e6,1.8e6),123,780/123,80/123),
 ('Hg',80,199,2.2,np.hypot(2.75,1.48),.0116,-1.26/.0116,0)]
Z,A,y,s,eta,R,dr=np.array([a[1:] for a in rows]).T
y=y/eta;s=s/abs(eta);P=Z/A;N=1-P
def X(r,p,delta=0):
 n=(1-p)*(1+delta)
 return np.column_stack([np.ones(len(p)),r*(p+n),r*(p-n)])
def fit(x,Y,S):
 a=x/S[:,None];u,h,v=np.linalg.svd(a,full_matrices=False)
 assert h.min()>1e-11
 L=(v.T/h)@u.T;cov=L@L.T
 m=L@(Y/S)
 np.testing.assert_allclose(m,np.linalg.lstsq(a,Y/S,rcond=None)[0],rtol=1e-7,atol=1e-8)
 return m,np.sqrt(cov.diagonal()),np.sum(((x@m-Y)/S)**2),cov
def folded(m,s):return brentq(lambda x:norm.cdf((x-m)/s)-norm.cdf((-x-m)/s)-.90,0,abs(m)+9*s)
def mass(d):return np.sqrt(hbar*c*electron_mass*c*c/(4*np.pi*abs(d)*1e-32))/elementary_charge/1e12
def weights(r,p,delta=0):
 v=X(r,p,delta)
 w=np.cross(v[:,1],v[:,2])
 return w/w.sum()
def radius(r,p):
 # determinant affine in independent fractional neutron errors
 a=r*p;b=r*(1-p)
 q=np.cross(np.ones(3),a)*b
 return abs(q.sum())/sum(abs(q)), -np.sign(q.sum())*np.sign(q)
def limit(w,s0,target):
 rem=target**2-np.sum((w[:2]*s0)**2)
 return np.sqrt(max(0,rem))/abs(w[2])
def box(r,dr,p,d):
 # every row lies in convex hull of its four corners
 M=np.array([X(r+dr*np.array(j[:3]),p,d*np.array(j[3:])) for j in product([-1,1],repeat=6)])
 det=np.linalg.det(M)
 if det.min()<=0<=det.max():return np.inf,np.inf,0
 W=np.linalg.inv(M)[:,0,:]
 return *[np.linalg.norm(W*[s[0],s[1],sd],axis=1).max() for sd in [1,5]],min(limit(w,s[:2],target) for w in W)
def critical(r,dr,p):
 return min(radius(r+dr*np.array(v),p)[0] for v in product([-1,1],repeat=3))
def lp_radius(r,p,dr):
 # exact alternative. after division by r, electron column lives in [lo,hi]
 # cp p + cn n(1+delta) = 1/r. set q=cp/cn, t=1/cn and minimize ||delta||inf.
 ans=[]
 for sign in (1,-1):
  lo,hi=1/(r+dr),1/(r-dr)
  if sign<0:lo,hi=hi,lo
  n=1-p
  a=np.vstack([np.c_[p,-hi,-n],np.c_[-p,lo,-n]])
  sol=linprog([0,0,1],A_ub=a,b_ub=np.r_[-n,n],bounds=[(None,None),(0,None) if sign>0 else (None,0),(0,None)],method='highs')
  if sol.success:ans.append(sol)
 best=min(ans,key=lambda a:a.fun)
 return best.fun,best.x
x=X(R,P)
m,t,_,cov=fit(x[:2,:2],y[:2],s[:2])
target=t[0]
if __name__=='__main__':
 np.set_printoptions(precision=7,suppress=True)
 print('nominal',m,t,cov[0,1]/np.prod(t),sum((y[:2]/s[:2])**2))
 for mu,sd in [(y[0],s[0]),(m[0],t[0])]:
  b=folded(mu,sd);print('folded',b,'TeV if d',mass(b),mass(b)*np.sqrt(alpha))
 print('folded scalar in billionths',folded(m[1],t[1]))
 q=np.cross(*x[:2]);print('null',q/q[0])
 for ids in [[0,1,2],[0,1,3],[0,1,2,3],[0,1,3,4],[0,1,2,3,4,5],[0,1,2,3,4,5,6]]:
  m1,t1,d,_=fit(x[ids],y[ids],s[ids])
  print('fit',ids,m1,t1,'chi2',d,'folded',folded(m1[0],t1[0]))
 # Alternative measured phase rates from 2403.02052 tables
 f=np.array([-.0459,-.510,5.30]);sf=np.hypot([.0716,.373,12.6],[.0217,.310,3.3])
 e=np.array([.0349,-.121,-.0196]);k=np.array([.320,-1.82,-.176])
 a=X(k/e,P[[0,1,3]])
 for n in [2,3]:print('frequency fit',n,fit(a[:n,:n],(f/e)[:n],(sf/abs(e))[:n])[:2])
 r=R[:3];p=P[:3]
 w=weights(r,p)
 np.testing.assert_allclose(w,np.linalg.inv(x[:3])[0])
 print('weights, floor, crossover',w,np.linalg.norm(w[:2]*s[:2]),limit(w,s[:2],target))
 for sd in [1,3,5]:
  for cols in [2,3]:
   z=fit(x[:3,:cols],np.zeros(3),np.r_[s[:2],sd])[1][0]
   print(sd,cols,z)
   if cols==3:np.testing.assert_allclose(z,np.linalg.norm(w*np.r_[s[:2],sd]))
 print('varying comparator')
 for signs in product([-1,1],repeat=3):
  rr=r+dr[:3]*signs
  btarget=fit(X(rr,p)[:2,:2],y[:2],s[:2])[1][0]
  print(signs,limit(weights(rr,p),s[:2],btarget))
 for unc in [np.zeros(3),dr[:3]]:
  rad=critical(r,unc,p);check,sol=lp_radius(r,p,unc)
  print('critical',rad,check,sol)
  np.testing.assert_allclose(rad,check,atol=1e-10)
  for d in [0,.002,.005,.01,.015,.02,.03,.04,.05]:print('box',d,box(r,unc,p,d))
 rad,u=radius(r,p);xx=X(r,p,rad*u)
 print('singular witness',rad*u,'singular values',np.linalg.svd(xx,compute_uv=False),'scalar rank',np.linalg.matrix_rank(xx[:,1:]))
 assert np.linalg.matrix_rank(xx)==2 and np.linalg.matrix_rank(xx[:,1:])==2
 # Sensitivity of the true mean of nominal estimator to a relative neutron shift
 print('max first-order leak per unit cn per percent',sum(abs(w*r*(1-p)))*.01)
 for ids in [[0,1,2,3],[0,1,2,3,4,5]]:
  print('rank radius extended',ids,lp_radius(R[ids],P[ids],dr[ids]))
 with open('isotopes.csv','w',newline='') as out:
  writer=csv.writer(out);writer.writerow('mass r nominal_sd_1 nominal_sd_5 crossover rankradius ratio_radius worst_sd_1 worst_sd_5 robust_cross'.split())
  for aa in [130,132,134,136,138]:
   pp=p.copy();pp[2]=56/aa
   rr=r.copy();rr[2]*=aa/138
   err=dr[:3]*rr/r
   ww=weights(rr,pp)
   row=[aa,rr[2],*[np.linalg.norm(ww*np.r_[s[:2],sd]) for sd in [1,5]],limit(ww,s[:2],target),radius(rr,pp)[0],critical(rr,err,pp),*box(rr,err,pp,.005)]
   writer.writerow(row);print('isotope',np.round(row,5))

