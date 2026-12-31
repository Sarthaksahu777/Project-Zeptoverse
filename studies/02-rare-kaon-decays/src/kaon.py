import numpy as np, re, csv
from pathlib import Path
from scipy.optimize import minimize_scalar,brentq,minimize
from scipy.special import xlogy
from scipy.stats import poisson
import matplotlib.pyplot as plt
def extract_rows():
 allrows=[]
 for f,start,N in [('2412.12015','1 2016 15–35 1 0.267',15),('2607.16413','15–20 6 2.57',6)]:
  s=Path('refs/'+f+'.txt').read_text(encoding='utf8')
  rows=re.findall(r'(\d+)–(\d+) (\d+) ([0-9.]+) ± ([0-9.]+) ([0-9.]+)(?:\+| ± )([0-9.]+)(?: −([0-9.]+))?',s[s.index(start):])[:N]
  for r in rows:allrows.append([float(v) for v in (*r[:-1],r[-1] or r[-2])])
 return np.array(allrows)

def read():
 # Both routes must reproduce the same 21 x 8 matrix before fitting.
 if Path('counts.csv').is_file():
  a=np.loadtxt('counts.csv',delimiter=',',skiprows=1,usecols=range(1,9))
 else:
  a=extract_rows()
 assert a.shape==(21,8)
 assert __import__('hashlib').sha256(a.astype('<f8').tobytes()).hexdigest()=='2bd5dc003a1d797e0c82f3e6d22362944dbf14fcb551306cd31fe5c207899665'
 return a[:,2:].T
n,s,ds,b,up,dn=read()
def dev(x,mode='asym',sample=slice(None)):
 r=np.asarray(x)[...,None]/8.4
 m=r*s+b
 eb=np.where(n>m,up,dn) if mode=='asym' else (up+dn)/2
 v=(r*ds)**2+eb**2
 if mode=='fixed':v*=0
 l=(m-v+np.hypot(m-v,2*np.sqrt(n*v)))/2
 return (2*(l-n+xlogy(n,n/l))+v*(1-n/l)**2)[...,sample].sum(-1)
def fit(mode='asym',sample=slice(None)):
 fun=lambda x:dev(x,mode,sample)
 sol=minimize_scalar(fun,bounds=(0,40),method='bounded',options={'xatol':1e-11})
 return np.r_[sol.x,[brentq(lambda x:fun(x)-sol.fun-c,*bounds) for c in [1,3.84146] for bounds in [(0,sol.x),(sol.x,50)]],sol.fun]
def check(x):
 def obj(p):
  m=(s+p[:21]*ds)*x/8.4+b+np.where(p[21:]>0,up,dn)*p[21:]
  return 2*np.sum(m-n+xlogy(n,n/m))+p@p
 out=minimize(obj,np.zeros(42),method='BFGS',options={'gtol':1e-6})
 assert abs(out.fun-dev(x))<1e-7
 return out.fun-dev(x)
def inputs(l=.2251,v=.04137,r=.144,e=.343,t=1.48,pc=.3604,long=.04):
 z=v**2*t/l**4*((r-1)*(1-l*l/2)+1j*e*(1+l*l/2))
 c=-(1-l*l/2)*(pc*(.2255/l)**4+long)
 return z,c
z,c=inputs()
k=8.09/abs(c+z)**2;L=2.58;kl=L/z.imag**2
def branches(x,z=z,c=c,k=k,kl=kl):
 a=k*abs(z)**2;d=k*c*z.real;h=k*c**2
 root=np.sqrt(np.maximum(0,d*d+a*(x-h)))
 t=np.array([(-d+root)/a,(-d-root)/a])
 return t,kl*(z.imag*t)**2
def simulate(N,mode='base',seed=1729):
 rng=np.random.default_rng(seed)
 p=np.array([.2251,.04137,.144,.343,1.48,.3604,.04])
 sig=np.array([.0008,.00081,.016,.012,.01,.0087,.02])
 l,v,r,e,xt,pc,long=(p+sig*rng.normal(size=(N,7))).T
 zz,cc=inputs(l,v,r,e,xt,pc,long)
 K=k*(l/.2251)**8;H=kl*(l/.2251)**8
 if mode=='fixed':zz,cc,K,H=z,c,k,kl
 if mode=='Brod':K,H=5.173*.997*(l/.225)**8,22.31*(l/.225)**8
 if mode=='alt':K,H=K*8.38/8.09,H*3/2.58
 X=np.linspace(.5,35,20000)
 q=np.exp(-dev(X)/2)
 if mode=='flat_t':q/=np.sqrt(X-k*c*c*z.imag**2/abs(z)**2)
 xx=np.interp(rng.random(N),np.cumsum(q)/sum(q),X)
 tt,Y=branches(xx,zz,cc,K,H)
 return rng,xx,Y
def forecast(mode,exposure=1,N=400000,seed=1729):
 rng,x,Y=simulate(N,mode,seed)
 e,bg=(.10,8.) if mode=='stress' else (.4/35.3,2.7)
 if mode=='fixed':e=bg=0
 # positive lognormal multiplier with specified mean 1 and SD
 def noise(s):
  a=np.sqrt(np.log1p(s*s))
  return np.exp(a*rng.normal(size=N)-a*a/2)
 lam=exposure*(Y/.085*noise(e)+40*noise(bg/40))
 draws=rng.poisson(lam)
 C=np.array([np.bincount(d,minlength=401).cumsum()[:401]/N for d in draws])
 errors=(1-C[0]+C[1])/2
 j=errors.argmin()
 exact=np.array([poisson.cdf(j,l).mean() for l in lam])
 assert max(abs(C[:,j]-exact))<.005
 return [mode,exposure,*np.quantile(Y,[.025,.5,.975],axis=1).T.ravel(),j,1-exact[0],exact[1],(1-exact[0]+exact[1])/2],C
if __name__=='__main__':
 print('count totals',sum(n[:15]),sum(n[15:]))
 for i in [slice(15),slice(15,None),slice(None)]:print(i,fit(sample=i))
 for mode in ['asym','fixed','sym']:
  a=fit(mode);print(mode,a,branches(a[0]),branches(a[1:3])[1])
 print('unprofiled differences',[check(t) for t in (6,9.58,13)])
 x=fit()[0];T,Y=branches(x)
 print('z,c,k,kl',z,c,k,kl,'complex max',kl*x/k,'tau',(2*L+branches(3*x-2*8.09)[1])/3)
 print('KOTO LR',np.exp(-np.diff(Y)/93.3),'signals',Y/.085,'known x')
 for ref in Y:
  mu=40+ref/.085
  for i in range(2):
   def f(u):
    m=40+branches(u)[1][i]/.085
    return dev(u)-dev(x)+2*(m-mu+mu*np.log(mu/m))
   bfit=minimize_scalar(f,bounds=(.5,42),method='bounded')
   print('true',ref,'fit',i,bfit.x,bfit.fun)
 print('nominal gap')
 for y in np.arange(4,9,.5):
  xx=k*abs(c+z*np.array([1,-1])*np.sqrt(y/L))**2
  print(y,xx,dev(xx)-dev(x))
 runs=[('base',.1),('base',.25),('base',.5),('base',1),('fixed',1),('stress',1),('alt',1),('Brod',1),('flat_t',1)]
 rows=[]
 for name,t in runs:
  row,C=forecast(name,t);rows.append(row)
  print(name,t,np.round(row[2:],5))
  if (name,t)==('base',1):np.savetxt('cdf.csv',C.T,delimiter=',')
 with open('forecast.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow('model fraction low025 low50 low975 high025 high50 high975 cut lowError highError average'.split());w.writerows(rows)
 vals=[forecast('base',seed=q,N=100000)[0][-1] for q in range(11,19)]
 print('repeat mean and sd',np.mean(vals),np.std(vals,ddof=1))

