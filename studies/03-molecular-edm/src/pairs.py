from edm import *
from scipy.optimize import minimize_scalar
# fix total precision budget, assuming equal single-time cost
def design(aa,sB=1.,d=None,ratios=None):
 p=np.r_[P[:3],56/aa]
 r=np.r_[R[:3],R[2]*aa/138] if ratios is None else ratios
 L=X(r,p,0 if d is None else d)
 def error(f):
  iv=np.r_[1/s[:2]**2,(1-f)/sB**2,f/sB**2]
  return np.sqrt(np.linalg.inv(L.T@(iv[:,None]*L))[0,0])
 res=minimize_scalar(error,bounds=(0,1),method='bounded',options={'xatol':1e-10})
 f=min([0.,res.x,1.],key=error)
 sigma=np.r_[s[:2],sB/np.sqrt(max(1-f,1e-15)),sB/np.sqrt(max(f,1e-15))]
 np.testing.assert_allclose(error(f),fit(L,np.zeros(4),sigma)[1][0],rtol=1e-8)
 return f,error(f),error(.5)
for aa in [130,132,134,136]:
 for sd in [1.,3.,5.]:
  print(aa,sd,design(aa,sd))
# correlated channel noise, signed relative effect on d
w=weights(R[:3],P[:3])
for sd in [1,3,5]:
 v=w*np.r_[s[:2],sd]
 print('unknown correlation limits',sd,max(0,2*max(abs(v))-sum(abs(v))),sum(abs(v)))
 for rho in [-.4,0.,.5]:
  cov=(1-rho)*np.eye(3)+rho
  print('equicorrelation',rho,np.sqrt(v@cov@v))
# robust versus fixed response when an unknown nuclear effect is limited to negative sign
for rad in [.005,.01,.015,.02]:
 for unc in [np.zeros(3),dr[:3]]:
  W=[];D=[]
  for r in product([-1,1],repeat=3):
   for mask in product([0,1],repeat=3):
    u=X(R[:3]+unc*r,P[:3],-rad*np.array(mask))
    D.append(np.linalg.det(u));W.append(np.linalg.inv(u)[0])
  print('one sided',rad,max(unc),max(np.linalg.norm(W*np.r_[s[:2],1.],axis=1)) if min(D)*max(D)>0 else np.inf)

