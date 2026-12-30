from recover import *
numba.set_num_threads(2)
@njit(cache=True,parallel=True)
def fitpair(t,y,a,H0,u):
 z=np.zeros((len(y),5))
 for i in prange(len(y)):
  x=np.zeros(53);x[-1]=u
  d,b,r=opt(x,t,y[i],a[i],True,H0)
  v,c,e=robust(b,t,y[i],a[i],H0)
  z[i,0]=d-v;z[i,1]=c[-1];z[i,2]=r;z[i,3]=e;z[i,4]=d
 return z
n=3500
for i,(m,g,u,factor) in enumerate([(4.5,.1,10.,50.),(2.1,.1,9.,1.),(2.1,.5,11.,1.)]):
 T,mu,J,H0,d=setup(np.array([m]),g)
 for bno,B in enumerate([None,cal,eff]):
  if bno==0 and i>0:continue
  file='stress'+str(i)+str(bno)+'.npy'
  if Path(file).exists():continue
  rng=np.random.default_rng(74606+10*i+bno)
  t=T[0]*factor
  rates=np.tile(mu,(n,1))
  if B is None:r=t
  else:
   r=np.zeros((n,18))
   for row in range(18):
    keep=Z[row]>0
    mark=B[row,keep]/Z[row,keep]
    a=rng.poisson(Z[row,keep]/mark,size=(n,len(mark)))*mark
    r[:,row]=a@np.r_[0.,line(m,g)*factor][keep]/a.sum(1)
  rates+=(r*Y[sig]*u)@np.eye(30)[ix[sig]]
  y=rng.poisson(rates).astype(float)
  a=rng.normal(size=(n,232))
  z=fitpair(t,y,a,H0,u)
  np.save(file,z)
  print(file,np.mean(z[:,0]>3.84146),np.mean((z[:,0]>2.70554)&(z[:,1]<u)),np.sum(z[:,2:4].max(1)>.003),np.max(z[:,4]),np.percentile(z[:,0],[0,95,100]),np.mean(z[:,1]==20),flush=True)
