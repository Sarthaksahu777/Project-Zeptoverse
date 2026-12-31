"""Separate evaluation of manuscript quantities without importing study code."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import minimize_scalar,brentq
from scipy.special import xlogy,gammaincc
from scipy.stats import poisson
from numpy.testing import assert_allclose as check

root=Path(__file__).resolve().parents[1]
base=root/'studies/02-rare-kaon-decays'
p=root/'phase-ii/K'
n,s,ds,b,up,down=np.loadtxt(p/'counts.csv',delimiter=',',skiprows=1,usecols=range(3,9)).T
assert n[:15].sum()==51 and n[15:].sum()==33
# Minimize over the category mean directly, separately for each x.
def profile(x,rows=slice(None)):
    value=0.
    for N,M,V in zip(n[rows],(b+s*x/8.4)[rows],((ds*x/8.4)**2+np.where(n>b+s*x/8.4,up,down)**2)[rows]):
        def loss(mu):
            return 2*(mu-N+xlogy(N,N/mu))+(mu-M)**2/V
        value+=minimize_scalar(loss,bounds=(1e-14,max(M,N)+2),method='bounded',options={'xatol':1e-12}).fun
    return value
for rows in [slice(15),slice(15,None),slice(None)]:
    f=lambda x:profile(x,rows)
    sol=minimize_scalar(f,bracket=(1,9,35),tol=1e-9)
    edge=lambda x:f(x)-sol.fun-1
    print('min, endpoints',sol.x,brentq(edge,.1,sol.x),brentq(edge,sol.x,35))
check(sol.x,9.58029386,atol=2e-6)
x=sol.x
def inputs(l,v,r,e,t,h,g):
    z=(v/l**2)**2*t*((r-1)*(1-l**2/2)+1j*e*(1+l**2/2))
    return z,-(1-l*l/2)*(h*(.2255/l)**4+g)
params=np.array([.2251,.04137,.144,.343,1.48,.3604,.04])
z,c=inputs(*params)
k=8.09/abs(c+z)**2
H=2.58/z.imag**2
roots=np.sort(np.roots([abs(z)**2,2*c*z.real,c*c-x/k]))[::-1]
print('roots, neutral, complex upper',roots,2.58*roots**2,H*x/k)
check(2.58*roots**2,[3.26946,9.67061],atol=5e-6)
m=(x/k-c*c-abs(z)**2*5.9/2.58)/(2*c*z.real)
g=np.sqrt((5.9/2.58-m*m)/2)
for t in [np.array([m+g,m+g,m-2*g]),(np.sqrt(x/k-5.9/H)+1j*np.sqrt(5.9/H)-c)/z]:
    a=c+z*t
    check([k*np.mean(abs(a)**2),H*np.mean(a.imag**2)],[x,5.9])
    print('interior witness',t)

# Same seed and quadrature grid for direct comparison. Profiled means by Newton iteration.
grid=np.linspace(.5,35,20000)
M=grid[:,None]*s/8.4+b
V=(grid[:,None]*ds/8.4)**2+np.where(n>M,up,down)**2
mu=M.copy()
for _ in range(14):
    mu-=(mu-M+V*(1-n/mu))/(1+V*n/mu**2)
logL=(xlogy(n,mu)-mu-.5*(mu-M)**2/V).sum(axis=1)
cdf=np.exp(logL-logL.max()).cumsum()
rng=np.random.default_rng(1729)
N=400000
l,v,r,e,t,h,u=rng.normal(params,[.0008,.00081,.016,.012,.01,.0087,.02],(N,7)).T
zz,cc=inputs(l,v,r,e,t,h,u)
scale=(l/.2251)**8
obs=np.interp(rng.random(N),cdf/cdf[-1],grid)
center=-cc*zz.real/abs(zz)**2
rad=np.sqrt(obs/(k*scale*abs(zz)**2)-(cc*zz.imag/abs(zz)**2)**2)
y=H*scale*(zz.imag*(center+np.array([[1],[-1]])*rad))**2
def noise(cv):
    var=np.log1p(cv**2)
    return rng.lognormal(-var/2,np.sqrt(var),N)
lam=y/.085*noise(.4/35.3)+40*noise(2.7/40)
for frac,cut in [(.1,11),(.25,28),(.5,56),(1,111)]:
    low,high=gammaincc(cut+1,frac*lam).mean(1)
    print('exposure, cut, averaged tail risk',frac,cut,(1-low+high)/2)
check((1-low+high)/2,.020868811947,atol=1e-9)
draws=rng.poisson(lam)
emp=np.array([np.bincount(row,minlength=401)[:401].cumsum()/N for row in draws])
risk=(1-emp[0]+emp[1])/2
assert risk.argmin()==111
check(risk.min(),.0207725)
print('empirical cut and risk',risk.argmin(),risk.min())

toys=np.load(base/'data/power.npz')['toys']
assert toys.shape==(250000,4) and np.isfinite(toys).all()
for e,expected in [(1,[950,1192,3716,5654,5866]),(4,[1265,1287,11663,17660,17206])]:
    for j,count in enumerate(expected):
        a=toys[(toys[:,0]==e)&(toys[:,1]==j),2:]
        hits=(a>3.84146).all(1).sum()
        assert len(a)==25000 and hits==count
        print('exposure, truth index, hits, fraction',e,j,hits,hits/len(a))

# Integrate the saved randomized rules under the target and six null settings.
for table,prefix in [('final','test'),('robust','robust')]:
    for e,f,lo,hi,pad in np.loadtxt(p/(table+'.csv'),delimiter=',',skiprows=1):
        tag=f'{int(e)}_{f:g}'
        axes=np.load(p/('test'+tag+'.npz'))
        rule=np.load(p/(prefix+tag+'.npz'))
        W=rule['reject']
        i,j=axes['charged'],axes['neutral']
        assert W.min()>=-1e-9 and W.max()<=1+1e-9
        target=poisson.pmf(i,e*(b.sum()+s.sum()*9.58029386487/8.4)) @ W @ poisson.pmf(j,f*(40+5.9/.085))
        check(target,lo,atol=1e-10)
        assert lo<=hi
        cases=[(1,0,1,0),(1.03,0,1.03,0),(.97,0,.97,0),(1,0,1+.4/35.3,2.7),(.95,-3,1,0),(8.65/8.09,0,3.05/2.58,0)]
        peak=0.
        for U,B,A,D in cases[:6 if prefix=='robust' else 1]:
            for chunk in np.array_split(rule['t'],32):
                t=chunk[:,None]
                left=poisson.pmf(i,e*(b.sum()+B+s.sum()*U*k*abs(c+z*t)**2/8.4))
                right=poisson.pmf(j,f*(40+D+A*2.58*t*t/.085))
                peak=max(peak,((left@W)*right).sum(1).max())
        assert peak+pad<=.05000001
        print(table,tag,'target, upper, grid size + stored pad',target,hi,peak+pad)
