from kaon import *
# Fixed expectation conditional ensembles; identical full charged spectrum for both branches.
def cost(obs,grid,signal=s,background=b):
 mu=background+grid[:,None]*signal/8.4
 return 2*(mu.sum(1)-obs@np.log(mu).T)
def experiment(size=25000):
 rng=np.random.default_rng(9262)
 x=fit()[0];yy=branches(x)[1]
 truth=[*yy,5.,5.9,6.5]
 out=[]
 for exposure in [1.,4.]:
  for k0 in range(0,size,500):
   nobs=rng.poisson(exposure*(x*s/8.4+b),size=(500,len(n))).astype(float)
   # saturation via score bisection
   lo=np.zeros(len(nobs));hi=lo+60
   for step in range(36):
    pt=(lo+hi)/2
    score=((1-nobs/(exposure*(pt[:,None]*s/8.4+b)))*s).sum(1)
    lo=np.where(score<0,pt,lo);hi=np.where(score>=0,pt,hi)
   mu=exposure*(pt[:,None]*s/8.4+b)
   sat=2*(mu-nobs*np.log(mu)).sum(1)
   grid=np.arange(.1,32,.04)
   f=cost(nobs,grid,s*exposure,b*exposure)-sat[:,None]
   T,Y=branches(grid)
   for j,y in enumerate(truth):
    counts=rng.poisson(40+y/.085,size=len(nobs))
    best=[]
    for i in range(2):
     l=40+Y[i]/.085
     m=np.maximum(counts,40)
     obj=f+2*(l-counts[:,None]*np.log(l)-(m-counts*np.log(m))[:,None])
     idx=obj.argmin(1)
     assert (idx>0).all() and (idx<len(grid)-1).all()
     best.append(obj.min(1))
     if k0==0:
      for h in range(3):
       def test(q):
        v=40+branches(q)[1][i]/.085
        return cost(nobs[h:h+1],np.array([q]),s*exposure,b*exposure)[0,0]-sat[h]+2*(v-m[h]-counts[h]*np.log(v/m[h]))
       a=minimize_scalar(test,bounds=(.2,32),method='bounded')
       assert abs(a.fun-best[-1][h])<.002
    out.append(np.column_stack([np.full(len(counts),exposure),np.full(len(counts),j),*best]))
 d=np.vstack(out);np.savez_compressed('power.npz',toys=d)
 for e0 in [1.,4.]:
  a=d[d[:,0]==e0]
  for j,y in enumerate(truth):
   val=a[a[:,1]==j,2:]
   q=val.min(1)
   print(e0,j,y,'reject',np.mean(q>3.84146),'95%',np.quantile(q,.95),'choose high',np.mean(val[:,1]<val[:,0]))
if __name__=='__main__':experiment()
