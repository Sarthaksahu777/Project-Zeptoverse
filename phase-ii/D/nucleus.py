"""Gaussian charge mixtures with fixed second moment. fm units."""
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp,simpson
from scipy.special import erf
from scipy.constants import alpha
from scipy.optimize import brentq
def delta(z,a,tail,mode,step):
 R=1.2*a**(1/3)*np.sqrt(.6)
 skin=1.01*(1-2*z/a)-.04
 def widths(r,t):
  return np.array([1,1.6])*r/np.sqrt(3*(1+1.56*t))
 def weights(t):return np.array([1-t,t])
 L=widths(R,tail);w=weights(tail)
 if mode==0:ln=widths(R+skin,tail);wn=w
 else:ln=L;wn=weights(((1+skin/R)**2*(1+1.56*tail)-1)/1.56)
 def v(x):return -alpha*z*(w@erf(x/(np.sqrt(2)*L)))/x
 m=.510999/197.32698
 # reduced radial functions, P=r*g,Q=r*f
 def rhs(t,Y):
  g,h,u,b=Y;V=v(t)
  return [g/t+(2*m-V)*h,-h/t+V*g,-u/t+(2*m-V)*b,b/t+V*u]
 t=1e-5
 grid=np.linspace(t,45,round(45/step)+1)
 sol=solve_ivp(rhs,(t,45),[t,v(t)*t*t/3,(2*m-v(t))*t*t/3,t],t_eval=grid,method='DOP853',max_step=.35,rtol=1e-11,atol=1e-14)
 assert sol.success
 g,h,u,b=sol.y
 def contact(L,w):
  d=w@(np.exp(-.5*(grid/L[:,None])**2)/L[:,None]**3)
  np.testing.assert_allclose(simpson(grid**2*d,x=grid),np.sqrt(np.pi/2),rtol=1e-9)
  return simpson((g*b+h*u)*d,x=grid)
 return contact(ln,wn)/contact(L,w)-1
rows=[]
for tail in [0,.05,.2]:
 for mode in [0,1]:
  for step in [.04,.02]:
   Z=np.array([72,90,56,70]);A=np.array([180,232,138,174]);R=np.array([9.17,15.1,4.46,8.99])
   d=np.array([delta(z,a,tail,mode,step) for z,a in zip(Z,A)])
   if step==.02:np.testing.assert_allclose(d,prev,rtol=0,atol=1e-9)
   prev=d
   X=np.c_[np.ones(4),R*Z/A,R*(1-Z/A)*(1+d)]
   w=np.linalg.inv(X[:3])[0]
   cross=np.sqrt(8.2106935**2-(w[0]**2*4.36+w[1]**2*16.37))/abs(w[2])
   G=R*(1-Z/A)
   leak=w@G[:3]*.46953572
   print(tail,mode,step,d,cross,leak)
   rows.append([tail,mode,step,*d,cross,leak])
np.savetxt(Path(__file__).with_name('nuclear.csv'),rows,delimiter=',',header='tail,mode,step,H,T,B,Y,crossover,neutronLeak')

