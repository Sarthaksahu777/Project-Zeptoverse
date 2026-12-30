from edm import *
def envelope(r,dr,p,d,sig,Y):
 mats=np.array([X(r+dr*j[:3],p,d*np.asarray(j[3:])) for j in product([-1,1],repeat=6)])
 det=np.linalg.det(mats)
 if det.min()<=0<=det.max():return -np.inf,np.inf
 W=np.linalg.inv(mats)[:,0,:]
 sd=np.linalg.norm(W*sig,axis=1)
 return np.min(W@Y-norm.ppf(.95)*sd),np.max(W@Y+norm.ppf(.95)*sd)
def run():
 rng=np.random.default_rng(5459)
 for ids in [[0,1,2],[0,1,3],[0,1,2,3],[0,1,2,3,4,5]]:
  print(ids,'radii exact and stressed')
  for err in [np.zeros(len(ids)),dr[ids]]:
   q,(v,t,dd)=lp_radius(R[ids],P[ids],err)
   print(q,v,t)
   assert abs(t)>1.e-6
   # recover an explicit rank-loss witness with r in interval
   p=P[ids];a=(v*p+(1-p))/t
   rr=1/np.clip(a,1/(R[ids]+err),1/(R[ids]-err))
   dn=(t/rr-v*p)/(1-p)-1
   np.testing.assert_allclose(np.max(abs(dn)),dd,atol=1e-9)
   np.testing.assert_allclose(rr*(v*p+(1-p)*(1+dn))/t,1)
   print('witness',rr,dn)
  if len(ids)==3:
   for d in [0,.002,.005,.01,.015]:
    print('union',d,envelope(R[ids],dr[ids],P[ids],d,s[ids],y[ids]))
 for d in [0,.002,.005,.01,.012]:
  p=P[:3];r=R[:3]
  err=dr[:3]
  rows=box(r,err,p,d)
  test=np.r_[s[:2],1]
  v=[]
  for j in range(2000):
   rr=r+rng.uniform(-1,1,3)*err
   delta=rng.uniform(-d,d,3)
   Y=rng.normal(size=3)
   w=weights(rr,p,delta)
   v.append(np.linalg.norm(w*test))
   assert v[-1]<=rows[0]+1e-9
   if j<10:np.testing.assert_allclose(w@Y,np.linalg.solve(X(rr,p,delta),Y)[0],atol=1e-9)
  print('box',d,rows,'sample max',max(v),'null union',envelope(r,err,p,d,test,np.zeros(3)))
 print('crit at perfect and 1U',*[brentq(lambda d:box(R[:3],dr[:3],P[:3],d)[2]-cut,0,.011) for cut in [1e-6,1.]])
 for prec in [.001,.01,.1,1.,10.,100.,1000.]:
  ids=[0,1,2,3,4,5]
  Xr=np.vstack([x[ids],[0,0,1]])
  a=fit(Xr,np.r_[y[ids],0],np.r_[s[ids],prec])
  print('c1 sd',prec,a[0][0],a[1][0])
 # Hg contribution can be absorbed by an independent offset.
 b0=fit(x[:6],y[:6],s[:6]);full=fit(np.c_[x,np.eye(7)[:,-1]],y,s)
 np.testing.assert_allclose(b0[0],full[0][:3],rtol=1e-8)
 np.testing.assert_allclose(b0[1],full[1][:3],rtol=1e-8)
 print('Hg free offset',full[1][0])
 # Wrong central calibration: if cn fixed, a neutron change biases nominal d.
 for model in [0.,.002,.005,.01]:
  w=weights(R[:3],P[:3])
  leak=np.sum(abs(w*R[:3]*N[:3]))*model
  print('delta',model,'max leak per cn',leak,'cn to bias by 1U',1/leak if model else np.inf)
if __name__=='__main__':run()
