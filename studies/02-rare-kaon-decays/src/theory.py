from kaon import *
# At fixed neutral rate, invert t exactly before profiling theory
def rate(y,sign,h):
 l,r,e,p,d=np.array([.2251,.144,.343,.3604,.04])+np.array([.0008,.016,.012,.0087,.02])*h[:5]
 zz,cc=inputs(l=l,r=r,e=e,pc=p,long=d)
 I=sign*np.sqrt(y/(kl*(l/.2251)**8))
 return k*(l/.2251)**8*((cc+I*zz.real/zz.imag)**2+I*I)
best=fit();x=best[0];D=best[-1]
def point(y,sign,design,free):
 # lognormal approximated locally by Gaussian fractional errors with quadratic penalty
 def obj(h):
  Y=h[-1] if design else y
  X=rate(Y,sign,h)
  val=dev(X)-D+h[:7]@h[:7]
  if design:
   count=40+y/.085
   mu=40+2.7*h[5]+Y*(1+.4/35.3*h[6])/.085
   val+=2*(mu-count+count*np.log(count/mu))
  return val
 start=np.r_[np.zeros(7),y]
 bounds=([(-5,5)]*7 if free else [(0,0)]*7)+[(.01,30) if design else (y,y)]
 res=minimize(obj,start,method='L-BFGS-B',bounds=bounds,options=dict(ftol=1e-13,gtol=1e-6))
 assert res.success or max(abs(np.nan_to_num(res.jac)))<.002
 return res.fun
if __name__=='__main__':
 for i,sgn in enumerate([1,-1]):
  for u in (3,6,9,13):
   np.testing.assert_allclose(rate(branches(u)[1][i],sgn,np.zeros(7)),u)
 print('low upper and high lower neutral cut at 3.84146')
 for design in (False,True):
  for free in (False,True):
   a,b=branches(x)[1]
   bounds=[brentq(lambda y:point(y,sgn,design,free)-3.84146,a,b,xtol=2e-5) for sgn in [1,-1]]
   h=brentq(lambda y:point(y,1,design,free)-point(y,-1,design,free),a,b)
   print(design,free,bounds,'middle',h,point(h,1,design,free),'wrong at ends',[point(a,-1,design,free),point(b,1,design,free)])
 yy=np.linspace(4.2,7.6,35)
 np.savetxt('profile.csv',[[y,*[min(point(y,sgn,design,free) for sgn in [1,-1]) for design in [False,True] for free in [False,True]]] for y in yy],delimiter=',',header='y,exactFixed,exactFree,designFixed,designFree')
