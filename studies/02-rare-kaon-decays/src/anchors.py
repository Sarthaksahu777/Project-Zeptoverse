from kaon import *
x=fit()[0]
for tag,a,l in [('original',8.09,2.58),('LFU',8.38,3.),('Blanke',8.65,3.05)]:
 for u in [fit(sample=slice(15))[0],x]:
  t,Y=branches(u,k=k*a/8.09,kl=kl*l/2.58)
  print(tag,u,t,Y,Y/.085)
for v in [.04056,.04137,.04218]:
 zz,cc=inputs(v=v)
 t,Y=branches(x,zz,cc)
 print(v,t,Y)
 np.testing.assert_allclose(Y,branches(x)[1])
# small angle uncertainty at fixed x
for f in [.93,1.,1.07]:
 zz,cc=inputs(e=.343*f)
 print('eta',f,branches(x,zz,cc)[1])
# exposure sensitivity versus irreducible predictive overlap
for frac in [1.,4.,100.]:
 rng,x0,y=simulate(200000)
 bg=40
 t=(rng.poisson(frac*(bg+y/.085))/frac-bg)*.085
 r=np.arange(3,11,.01)
 F=np.array([np.searchsorted(np.sort(row),r)/len(row) for row in t])
 err=(1-F[0]+F[1])/2
 print('known exposure factors',frac,r[err.argmin()],err.min())

