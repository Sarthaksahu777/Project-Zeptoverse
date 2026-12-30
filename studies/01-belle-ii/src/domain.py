from recover import *
numba.set_num_threads(3)
@njit(cache=True,parallel=True)
def expand(T,y,a,H0,z,step):
 out=z.copy()
 for i in prange(len(y)):
  if np.max(z[i,:,1])<19.9999:continue
  D,c,r=opt(np.zeros(53),T[0],y[i],a[i],True,H0)
  for j in range(len(T)):
   if z[i,j,1]<19.9999:continue
   h=H0.copy();h[52,52]=step[j]
   x=c.copy();x[-1]=.4
   v,b,e=robust(x,T[j]*50,y[i],a[i],h)
   if D-v>z[i,j,0]:
    out[i,j,0]=D-v;out[i,j,1]=50*b[-1];out[i,j,2]=e
 return out
for g in [.1,.5]:
 d=np.load('restored'+str(g)+'.npz');m=d['m'];z=d['z'];w=d['w']
 _,H0,y,a,wt=simulate(m,.1,3500,71245)
 np.testing.assert_allclose(w,wt)
 T,mu,J,H0,_=setup(m,g)
 S=T*Y[sig]@np.eye(30)[ix[sig]]
 C=np.diag(mu)+J@J.T
 step=np.minimum(100.,1/(2500*np.sum(S*np.linalg.solve(C,S.T).T,1)))
 b=expand(T,y,a,H0,z,step)
 np.savez_compressed('domain'+str(g),z=b)
 q=b[:,:,0].max(1);old=z[:,:,0].max(1)
 print(g,'q',q[0],q.max(),'grad',np.max(b[:,:,2]),np.sum(b[:,:,2]>.003),'max change',np.max(q-old))
 for mask in [m<=3,m<=4.78]:
  v=w*(b[1:,mask,0].max(1)>q[0])
  u=w*(z[1:,mask,0].max(1)>old[0])
  print('expanded',mask.sum(),np.mean(v),np.std(v)/np.sqrt(len(v)),'delta',np.mean(v-u),np.std(v-u)/np.sqrt(len(v)),'max share',v.max()/v.sum(),flush=True)
