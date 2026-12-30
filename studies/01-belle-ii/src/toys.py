from worlds import *
from numba import njit,prange
from time import time
import sys
j,k=np.where((up!=0)|(dn!=0));du=up[j,k];dd=dn[j,k]
ni,nk=np.where(inc)
@njit(cache=True,error_model="numpy")
def fn(x,t,y,a,fixed):
 h=x[:39];b=x[39:51];v=x[:52]-a[:52]
 obj=.5*v@v
 grad=np.zeros(53);grad[:52]=v
 c=np.zeros(39);dc=c.copy()
 for i in range(39):
  r=min(max(h[i],-1.),1.)
  c[i]=(15*r**2-10*r**4+3*r**6)/16+.5*abs(h[i]-r)
  dc[i]=(30*r-40*r**3+18*r**5)/16
 base=Y.copy()
 for l in range(len(j)):
  i=j[l];base[k[l]]+=(.5*h[i]+c[i])*du[l]+(c[i]-.5*h[i])*dd[l]
 R=np.ones(12);dr=np.zeros(12)
 for i in range(12):
  if abs(b[i])>1:
   dr[i]=log[int(b[i]<0),i];R[i]=np.exp(dr[i]*b[i])
  else:
   for l in range(6):
    R[i]+=co[l,i]*b[i]**(l+1);dr[i]+=co[l,i]*(l+1)*b[i]**l
   dr[i]/=R[i]
 F=np.ones(180)
 for l in range(len(ni)):F[nk[l]]*=R[ni[l]]
 B=base*F;C=B.copy()
 for i in range(18):C[sig[i]]*=1+.05*x[51]*(1-P[i,0])+x[52]*t[i]
 V=np.zeros(30);mu=V.copy();e=V.copy()
 for i in range(180):
  V[ix[i]]+=(C[i]*st[i])**2
  mu[ix[i]]+=C[i]*(1+st[i]*a[i+52])
 for i in range(30):
  d=mu[i]-V[i];n=y[i]
  L=.5*(d+np.sqrt(d*d+4*n*V[i]))
  if d<0 and n>0:L=2*n*V[i]/(np.sqrt(d*d+4*n*V[i])-d)
  e[i]=(mu[i]-L)/V[i]
  obj+=L-n+.5*V[i]*e[i]**2
  if n>0:obj+=n*np.log(n/L)
 z=e[ix];db=z*(1+st*a[52:]-z*C*st**2)
 for i in range(18):
  l=sig[i]
  grad[51]+=.05*db[l]*B[l]*(1-P[i,0])
  if not fixed:grad[52]+=db[l]*B[l]*t[i]
  db[l]*=1+.05*x[51]*(1-P[i,0])+x[52]*t[i]
 for l in range(len(ni)):
  i=ni[l];grad[39+i]+=dr[i]*db[nk[l]]*B[nk[l]]
 for l in range(len(j)):
  i=j[l];grad[i]+=db[k[l]]*F[k[l]]*((.5+dc[i])*du[l]+(dc[i]-.5)*dd[l])
 return obj,grad
@njit(cache=True,error_model="numpy")
def opt(x0,t,y,a,fixed,H0):
 x=x0.copy();D,g=fn(x,t,y,a,fixed)
 H=H0.copy()
 for it in range(160):
  if not fixed and ((x[52]==0 and g[52]>0) or (x[52]==20 and g[52]<0)):
   g[52]=0.
   H[52,:]=0.;H[:,52]=0.;H[52,52]=3.
  if g@g<1e-8:break
  p=-(H@g)
  if fixed:p[52]=0.
  step=1.
  for m in range(26):
   b=x+step*p
   b[52]=min(20.,max(0.,b[52]))
   r=b-x;v=g@r
   if v>=0:p=-g;step=1.;continue
   d,h=fn(b,t,y,a,fixed)
   if d<=D+1.e-4*v:break
   step*=.5
  if m==25:break
  w=h-g;den=w@r
  if den>1e-13:
   U=H@w;fac=(1+w@U/den)
   for i in range(53):
    for l in range(53):H[i,l]+=((fac*r[i]-U[i])*r[l]-r[i]*U[l])/den
  x=b;g=h;D=d
 return 2*D,x,np.sqrt(g@g)
@njit(cache=True,error_model="numpy",parallel=True)
def run(T,ys,aux,H0,truth):
 out=np.empty((len(ys),len(T),4))
 for i in prange(len(ys)):
  x=np.zeros(53);x[:52]=aux[i,:52]
  d,x,r=opt(x,T[0],ys[i],aux[i],True,H0)
  for l in range(len(T)):
   v,b,e=opt(x,T[l],ys[i],aux[i],False,H0)
   q=d-v
   if truth>0:
    z=b.copy();z[-1]=truth
    D,_,r=opt(z,T[l],ys[i],aux[i],True,H0)
    q=D-v
   out[i,l,0]=q;out[i,l,1]=b[-1];out[i,l,2]=e;out[i,l,3]=r
 return out
def setup(m,g):
 T=np.ascontiguousarray(line(m,g)@P[:,1:].T)
 mu=agg(Y)
 J=np.column_stack([np.stack([agg(v) for v in (up-dn)*.5]+[agg(v) for v in inc*Y*co[0,:,None]]+[agg(np.bincount(sig,.05*Y[sig]*(1-P[:,0]),minlength=180))],1),np.eye(30)[:,ix]*(st*Y)])
 C=np.diag(mu)+J@J.T
 R=np.linalg.solve(C,J[:,:52])
 H0=np.eye(53);H0[:52,:52]-=J[:,:52].T@R;H0[-1,-1]=3
 S=T*Y[sig]@np.eye(30)[ix[sig]]
 d=np.linalg.solve(C,S.T).T;d/=np.sqrt((d*S).sum(1))[:,None]
 return T,mu,J,H0,d
def simulate(m,g,n,seed):
 T,mu,J,H0,d=setup(m,g)
 rng=np.random.default_rng(seed)
 a=3.5*d[::4];a=np.vstack((a,np.zeros((max(1,len(a)//6),30))))
 b=-a@J;rate=mu*np.exp(a)
 i=rng.integers(len(a),size=n)
 y=rng.poisson(rate[i]).astype(float);aux=rng.normal(size=(n,232))+b[i]
 from scipy.special import logsumexp
 wt=np.exp(np.log(len(a))-logsumexp(y@a.T-(rate-mu).sum(1)+aux@b.T-.5*(b*b).sum(1),axis=1))
 return T,H0,np.vstack((obs,y)),np.vstack((np.zeros(232),aux)),wt
if __name__=='__main__':
 import numba
 numba.set_num_threads(5)
 n=int(sys.argv[1])
 for g in [.1,.5]:
  m=np.unique(np.round(np.r_[np.arange(.1,4.8,.1),4.78,2.11,2.22],3))
  T,H0,y,a,w=simulate(m,g,n,71235+int(g*100))
  start=time()
  z=run(T,y,a,H0,0.)
  print(time()-start,g,m[z[0,:,0].argmax()],z[0,:,0].max(),np.percentile(z[:,:,2:],[50,99,99.99,100]),(z[:,:,2:]>.003).sum(),w.mean(),flush=True)
  np.savez_compressed('grid'+str(g)+'_'+str(n),z=z,w=w,m=m)
  for lo,hi in [(1.5,3.),(.1,4.78)]:
   q=z[:,(m>=lo)&(m<=hi),0].max(1)
   v=w*(q[1:]>=q[0])
   print(lo,q[0],v.mean(),v.std()/np.sqrt(n),flush=True)

