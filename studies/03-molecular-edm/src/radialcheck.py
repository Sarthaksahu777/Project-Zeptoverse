from skin import *
def analytic(x):
 return 3*x*x/5-.3*3*x**4/7+(2/75)*x**6/3
for z,a in zip(Z[:3],A[:3]):
 r=np.sqrt(.6)*1.2*a**(1/3)
 h=-.15
 # use a smaller neutron radius to stay within the uniform potential
 truth=analytic(1)-analytic(1+h/r)
 err=[]
 for q in [.20,.10,.05,.025]:
  val=radial(z,a,'sphere',step=.004,coupling=q/z,mass=0.)(h)/q**2
  print(z,q,truth,val,val-truth)
  err.append(abs(val-truth))
 assert err[-1]<1.e-5 and err[0]>45*err[-1]

