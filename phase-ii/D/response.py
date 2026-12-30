from pathlib import Path
import numpy as np,csv
from scipy.constants import alpha
from scipy.linalg import null_space
from scipy.optimize import minimize_scalar
from itertools import product
out=Path(__file__).resolve().parent
Z=np.array([72,90,56,70]);A=np.array([180,232,138,174])
r=np.array([9.17,15.10,4.46,8.99])
P=Z/A
N=1-P
X=np.column_stack([np.ones(4),r*P,r*N])
unit=np.array([1.,0,0])
w=np.linalg.solve(X[:3].T,unit)
F=np.sqrt(2)*(4*np.pi*alpha)**2*.000510999/(18*np.pi*1.1663787e-5*.939*.19732698**2)
# per nucleon EDM unit 10^-23 e cm, scalar coefficients in billionths
g=-9.74*F*np.array([2.792847,-1.913043])*.1
G=X[:,1:]*g
M=G.copy();M[2]=r[2]*np.array([-433+67,387])*.1/A[2]
h=M[2]-G[2]
print('F,g,scaled,Ba matched,residual,w,leak',F,g,G[2],M[2],h,w,w[2]*h)
print('Ba one at time',1/abs(M[2]))
for j in range(2):
 mask=np.column_stack([X[:3,1:],M[:3,j]])
 v=np.linalg.solve(mask,np.ones(3));print('mimic',j,v)
 np.testing.assert_allclose(mask@v,1)
 np.testing.assert_allclose(v[-1],1/(w[2]*h[j]))
print('ranks',*[np.linalg.matrix_rank(m) for m in (X,np.c_[X,G],np.c_[X,M],np.c_[X[:,1:],M])])
ns=null_space(X.T)[:,0]
a=np.r_[w,0.]
b=a-a[2]*ns/ns[2]
np.testing.assert_allclose(b@np.c_[X,M],[1,0,0,0,0],atol=1e-12)
print('cancel Ba',b)
sd=np.array([np.hypot(2,.6),np.hypot(3.1,2.6),1.,np.hypot(570,150)])
print('independent SD',np.linalg.norm(a*sd),np.linalg.norm(b*sd),'perfect Yb floor',np.linalg.norm((b*sd)[:3]))
print('threshold using only H T',np.sqrt(8.2106935**2-np.linalg.norm((a*sd)[:2])**2)/abs(w[2]))
# ellipsoid for external nucleons, independent per-system fractional box on B7
print('20pct worst leak per unit',.2*(abs(a)@abs(G)), 'ratio stress per unit',abs(a)@abs(G))
for i in [0,1]:
 vals=[a@((G[:,i]*np.array(j))*.2) for j in product([-1,1],repeat=4)]
 np.testing.assert_allclose(max(vals),.2*abs(a)@abs(G[:,i]))
# Robust estimation with a bounded unknown Ba-only offset L in U, or variance-equivalent random error
rows=[]
for sy,rho in product([1,5,sd[3]],[-.25,0.,.5]):
 s=sd.copy();s[3]=sy
 V=np.outer(s,s)*(np.eye(4)*(1-rho)+rho)
 for L in [0,.01,.1,1,3,10,100,1e4,1e8]:
  U=V.copy();U[2,2]+=L**2
  coef=-ns@U@a/(ns@U@ns)
  weights=a+ns*coef
  risk=lambda v:np.hypot(np.sqrt(v@V@v),v[2]*L)
  if L<1e5:
   root=np.linalg.cholesky(U)
   check=np.linalg.solve(root.T,np.linalg.lstsq(np.linalg.solve(root,X).T,unit,rcond=None)[0])
   np.testing.assert_allclose(check,weights,atol=2e-6)
  rows.append([sy,rho,L,*weights,risk(weights),np.sqrt(weights@V@weights),abs(weights[2])*L])
np.savetxt(out/'design.csv',rows,delimiter=',',header='YbSD,rho,BaBound,H,T,B,Y,RMSE,SD,bias')
# allocate a fixed idealized time, same Ba precision at t=1, Yb SD k at t=1
# minimize the square of the weighted 1-norm of the two new coefficients
for ratio in [.1,1,10,100]:
 for L in [0,5,30]:
  def fun(z):
   v=a+z*ns
   return np.sum((v[:2]*sd[:2])**2)+(abs(v[2])+ratio*abs(v[3]))**2+(L*v[2])**2
  z0=min([0,-a[2]/ns[2],minimize_scalar(fun).x],key=fun)
  v=a+z0*ns
  print('split',ratio,L,'Ba fraction',abs(v[2])/(abs(v[2])+ratio*abs(v[3])),'risk',np.sqrt(fun(z0)))
# electron loss with 4 rows and a free Ba offset is equivalent to H,T,Y singularity
R=r.copy();R[[1,3]]=16,8.29
def det(x):
 R[0]=x
 return np.linalg.det(np.column_stack([np.ones(4),R*P,R*N])[ [0,1,3]])
from scipy.optimize import brentq
root=brentq(det,8.65,9.69)
det(root)
Y=np.c_[R*P,R*N,np.eye(4)[:,2]]
fit=np.linalg.lstsq(Y,np.ones(4),rcond=None)[0]
np.testing.assert_allclose(Y@fit,1)
print('witness ratios',R,'mimic',fit)
np.savetxt(out/'matrix.csv',np.c_[Z,A,r,X,G,M],delimiter=',',header='Z,A,r,d,p,n,B7p,B7n,hybrid_p,hybrid_n')

