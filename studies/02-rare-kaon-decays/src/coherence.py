from kaon import *
from scipy.integrate import quad
from scipy.stats import chi2
def coherent(x,y):
 # Re and Im parts of the diagonal flavour amplitudes
 s2=y/L
 mean=(x/k-c*c-abs(z)**2*s2)/(2*c*z.real)
 var=s2-mean**2
 assert var>=-1e-11
 g=np.sqrt(max(var,0)/2)
 t=mean+g*np.array([1,1,-2])
 amp=c+z*t
 W=np.array([amp.real,amp.imag])
 M=W@W.T/3
 np.testing.assert_allclose([k*M.trace(),kl*M[1,1]],[x,y],rtol=1e-12)
 np.testing.assert_allclose(np.linalg.det(M),c*c*z.imag**2*var,atol=1e-14)
 # one complex multiplier reproduces both rates
 u=(np.sqrt(M[0,0])+1j*np.sqrt(M[1,1])-c)/z
 np.testing.assert_allclose([k*abs(c+z*u)**2,kl*(c+z*u).imag**2],[x,y])
 return M,mean,var,t,u
def distinguish(M,life=571.,freq=.474):
 # pure tagged K0/K0bar. Time in units of tauS.
 R,I=M.diagonal();j=M[0,1]
 def rates(t):
  a=R*np.exp(-t)+I*np.exp(-t/life)
  b=2*np.exp(-.5*(1+1/life)*t)*np.sin(freq*t)
  return a,b
 def fun(t):
  a,b=rates(t)
  v=np.array([-1,1])*b
  r=a+v*j;s=a+v*np.sign(j)*np.sqrt(R*I)
  return np.sum(r*np.log(r/s)+s-r)
 # expected twice-log-LR per tagged parent for comparison to saturated coherence, equal tag counts
 D=kl*1e-11/(2*life)*quad(fun,0,60,epsabs=1e-14)[0]
 return D,9/D,9/D*kl*1e-11/2*(R/life+I)
x=fit()[0];yy=branches(x)[1];print('x endpoints',x,yy)
rows=[]
for y in np.linspace(*yy,501):
 M,m,var,t,u=coherent(x,y)
 rho=M[0,1]/np.sqrt(np.prod(M.diagonal()))
 rows.append([y,m,var,rho,np.linalg.det(M)])
 if abs(y-yy.mean())<1e-10:
  print('midpoint',y,t,u,M,'rho',rho,'var',var)
  print('D, parents and expected events at D=9',distinguish(M))
  # indirect-CP scale as a mixing sensitivity, common total normalization
  eps=.00223*np.exp(1j*.76)
  W=np.array([[1,1j*eps],[eps,1j]])/np.sqrt(1+abs(eps)**2)
  MM=W@M@W.conj().T
  np.testing.assert_allclose(np.linalg.det(MM),abs(np.linalg.det(W))**2*np.linalg.det(M))
  print('indirect mixing example, neutral shift',kl*MM[1,1].real-y)
np.savetxt('geometry.csv',rows,delimiter=',',header='y,mean,variance,rho,det')
print('smallest |coherence|',min(rows,key=lambda q:abs(q[3])))
for cut in [1.,3.84146]:
 lo,hi=fit()[1:3] if cut==1 else fit()[3:5]
 print('perfect-y excluded central gap at nominal charged cut',cut,branches(hi)[1][0],branches(lo)[1][1])
# Flavour-dependent real charm shifts and explicit counterexample to literal universality inference
for delta in [0.,.01,.03,.1]:
 C=c+delta*np.array([1,1,-2]);rms=np.sqrt(np.mean(C**2))
 _,band=branches(x,c=-rms)
 a=k*abs(z)**2;d=k*c*z.real;h=k*rms**2
 universal=L*((-d+np.array([1,-1])*np.sqrt(d*d+a*(x-h)))/a)**2
 print('charm split',delta,band,universal)
 for target in band:
  t=-C/rms*np.sqrt(target/L)*(1 if target==band[0] else -1)
  np.testing.assert_allclose(k*np.mean(abs(C+z*t)**2),x)
# phase freedom test with any complex common amplitude, complete neutral time distribution
# A flavour-dependent phase or sign can retain a rank-one matrix.
A0=c+z*branches(x)[0][0]
B=A0*np.array([1,1,-1])
W=np.array([B.real,B.imag]);M=W@W.T/3
np.testing.assert_allclose(M,np.outer([A0.real,A0.imag],[A0.real,A0.imag]))
print('indistinguishable nonuniversal complex t',(B-c)/z)
# constant theory, future expected neutral counts. Asimov gap test vs any universal t
for y in [5.,5.9,6.5]:
 for frac in [1,4,100]:
  def D(t):
   lam=frac*(L*t*t/.085+40);mu=frac*(y/.085+40)
   return dev(k*abs(c+z*t)**2)-dev(x)+2*(lam-mu+mu*np.log(mu/lam))
  print('interior',y,frac,[minimize_scalar(D,bounds=pair,method='bounded').fun for pair in [(0,5),(-5,0)]])
