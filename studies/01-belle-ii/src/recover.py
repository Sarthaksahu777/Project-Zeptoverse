from toys import *
import numba
numba.set_num_threads(6)
@njit(cache=True)
def robust(x,t,y,a,H0):
 v,b,e=opt(x,t,y,a,False,H0)
 if e>.0005:
  if b[-1]>19.5 or b[-1]<.5:
   z=b.copy();z[-1]=20. if b[-1]>19.5 else 0.
   D,c,r=opt(z,t,y,a,True,H0)
   h=fn(c,t,y,a,False)[1][-1]
   if (c[-1]==0 and h>=0) or (c[-1]==20 and h<=0):
    return D,c,r
   v,b,e=opt(c,t,y,a,False,H0)
 return v,b,e
@njit(cache=True,parallel=True)
def restore(T,y,a,H0,old):
 out=old.copy()
 audit=np.zeros((len(y),4))
 for i in prange(len(y)):
  d,x,r=opt(np.zeros(53),T[0],y[i],a[i],True,H0)
  audit[i,0]=d;audit[i,1]=r
  if len(old)>0 and old[i,0,3]>=0:
   z=np.zeros(53);z[:52]=a[i,:52]
   D,c,h=opt(z,T[0],y[i],a[i],True,H0)
   audit[i,2]=D-d
   if D<d:d=D;x=c;r=h
  for l in range(len(T)):
   if old[i,l,3]>=0 and abs(audit[i,2])<1e-5 and old[i,l,2]<.001 and old[i,l,3]<.001:continue
   audit[i,3]+=1
   v,b,e=robust(x,T[l],y[i],a[i],H0)
   out[i,l,0]=d-v;out[i,l,1]=b[52];out[i,l,2]=e;out[i,l,3]=r
 return out,audit
if __name__=='__main__':
 data=np.load('grid0.1_3500.npz');m=data['m']
 T,H0,y,a,w=simulate(m,.1,3500,71245)
 np.testing.assert_allclose(w,data['w'])
 for g in [.1,.5]:
  file='restored'+str(g)+'.npz'
  if Path(file).exists():continue
  old=data['z'] if g==.1 else -np.ones_like(data['z'])
  t=setup(m,g)[0]
  z,aud=restore(t,y,a,H0,old)
  np.savez_compressed(file,z=z,aud=aud,w=w,m=m)
  q=z[:,:,0].max(1);v=w*(q[1:]>q[0])
  print(g,aud.max(0),aud[:,3].sum(),np.sum(z[:,:,2:]>.003),np.percentile(q,[0,50,99,100]),q[0],v.mean(),v.std()/np.sqrt(len(v)),flush=True)
