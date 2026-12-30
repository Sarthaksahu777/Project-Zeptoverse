from edm import *
from scipy.integrate import solve_ivp,cumulative_simpson,simpson
from scipy.special import expit
from scipy.interpolate import CubicSpline
def radial(z,a,model='skin',step=.01,energy=1.,coupling=alpha,mass=.510999):
 # natural fm units. solve only interior regular waves; normalization cancels.
 m=mass/197.32698;E=m*energy
 size=1.2*a**(1/3);rp=np.sqrt(.6)*size
 r=np.linspace(1e-6,20,round(20/step)+1)
 def density(rad,width):return expit((rad-r)/width)
 def rms(rad,width):
  w=density(rad,width)*r**2
  return np.sqrt(simpson(w*r*r,x=r)/simpson(w,x=r))
 def center(t,w):return brentq(lambda b:rms(b,w)-t,1,12)
 d=.52;cp=center(rp,d)
 def cumulative(w):return cumulative_simpson(w,x=r,initial=0)
 if model=='sphere':
  def V(t):return -coupling*z*((3-(t/size)**2)/(2*size) if t<size else 1/t)
 else:
  rho=density(cp,d)
  charge=cumulative(rho*r*r);outer=cumulative(rho*r)
  pot=CubicSpline(r,-coupling*z*(charge/r+outer[-1]-outer)/charge[-1])
  def V(t):return float(pot(t))
 # radial components divided by r
 def ode(t,y):
  g,h,u,v=y;w=E-V(t)
  return [(w+m)*h,-2*h/t-(w-m)*g,-2*u/t+(w+m)*v,-(w-m)*u]
 t=r[0];w=E-V(t)
 sol=solve_ivp(ode,(t,r[-1]),[1,-t*(w-m)/3,t*(w+m)/3,1],method='DOP853',t_eval=r,rtol=2e-11,atol=2e-13,max_step=.15)
 assert sol.success
 g,h,u,v=sol.y
 F=g*v+h*u
 integral=CubicSpline(r,cumulative(r*r*F))
 def mean(skin):
  if model=='sphere':
   radius=(rp+skin)/np.sqrt(.6)
   return integral(radius)*3/radius**3
  if model=='skin':dist=density(center(rp+skin,d),d)
  else:dist=density(cp,brentq(lambda w:rms(cp,w)-rp-skin,.15,1.6))
  return simpson(r*r*dist*F,x=r)/simpson(r*r*dist,x=r)
 base=mean(0.)
 return lambda skin:mean(skin)/base-1
def evaluate(delta,r=R[:3]):
 w=weights(r,P[:3],delta)
 return np.r_[delta,[np.linalg.norm(w*np.r_[s[:2],u]) for u in (1,5)],limit(w,s[:2],target)]
if __name__=='__main__':
 p=P[:3];asym=1-2*p
 skins=1.01*asym-.04
 print('skin law',skins)
 out=[]
 for model,step,en in [('skin',.01,1.),('skin',.005,1.),('skin',.01,.8),('halo',.01,1.),('sphere',.01,1.)]:
  f=[radial(z,a,model,step,en) for z,a in zip(Z[:3],A[:3])]
  def delta(sk):return np.array([h(t) for h,t in zip(f,sk)])
  assert max(abs(delta(np.zeros(3))))<1e-12
  base=evaluate(delta(skins));print(model,step,en,base)
  if model=='skin' and en==1 and step==.01:ref=base
  if step==.005:np.testing.assert_allclose(ref,base,atol=1e-7)
  for slope,offset in product([.86,1.01,1.16],[-.07,-.04,-.01]):
   row=evaluate(delta(slope*asym+offset))
   out.append([model,step,en,slope,offset,*row])
  print('joint slopes / offsets',np.min(np.array(out[-9:])[:,-1].astype(float)),np.max(np.array(out[-9:])[:,-1].astype(float)))
  lo,hi=delta(np.zeros(3)),delta(np.full(3,.3))
  tests=[evaluate(np.where(np.array(i),hi,lo)) for i in product([0,1],repeat=3)]
  print('independent 0-.30 endpoints',hi,np.min(tests,axis=0)[-3:],np.max(tests,axis=0)[-3:])
  # The nominal molecular ratios could instead absorb the average overlap
  dd=delta(skins)
  print('normalized alternative',evaluate(dd,R[:3]/(1+(1-p)*dd)))
  if model=='skin' and step==.01 and en==1:
   print('common shift check',evaluate(np.full(3,-.02)))
   # s and p regular solutions in zero potential vary slowly on this scale
   assert abs(radial(72,180,coupling=0)(.2))<1e-9
 with open('skin.csv','w',newline='') as file:
  w=csv.writer(file);w.writerow('model grid energy slope offset H T B sd1 sd5 cross'.split());w.writerows(out)

