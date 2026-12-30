from recover import *
numba.set_num_threads(4)
@njit(cache=True,parallel=True)
def direct(T,y,a,H0,sub):
 out=np.zeros((len(y),len(T),3))
 for i in prange(len(y)):
  d,x,r=opt(np.zeros(53),T[0],y[i],a[i],True,H0)
  if d>80 or r>.001:
   c=np.zeros(53);c[:52]=.3*a[i,:52]
   D,b,e=opt(c,T[0],y[i],a[i],True,H0)
   if D<d:d=D;x=b;r=e
  top=0.
  for passid in range(2):
   if passid==1 and top<6.5:break
   for l in range(len(T)):
    if sub[l]!=passid:continue
    v,b,e=robust(x,T[l],y[i],a[i],H0)
    out[i,l,0]=d-v;out[i,l,1]=max(r,e);out[i,l,2]=d
    top=max(top,d-v)
 return out
if __name__=='__main__':
 m=np.load('grid0.1_3500.npz')['m']
 sub=(~np.isin(m,[.1,.6,1.1,1.5,1.8,2.11,2.4,2.7,3.,3.4,3.8,4.2,4.6])).astype(int)
 T,mu,J,H0,d=setup(m,.1)
 for i in range(6):
  f='ind'+str(i)+'.npz'
  if Path(f).exists():continue
  rng=np.random.default_rng(250823+i)
  y=rng.poisson(mu,size=(5000,30)).astype(float)
  a=rng.normal(size=(len(y),232))
  z=direct(T,y,a,H0,sub)
  np.savez_compressed(f,z=z,m=m,sub=sub)
  print(i,np.sum(z[:,:,0].max(1)>=13.14119),np.max(z[:,:,0]),np.max(z[:,:,2]),np.sum(z[:,:,1]>.003),flush=True)
