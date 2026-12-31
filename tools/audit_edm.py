"""Separate molecular inference and design checks. No imports from the study."""
from pathlib import Path
from itertools import product
import numpy as np
from scipy.special import ndtr,expit
from scipy.optimize import brentq,minimize_scalar
from scipy.integrate import cumulative_trapezoid,solve_ivp
from scipy.interpolate import CubicSpline
from scipy.constants import alpha
from numpy.testing import assert_allclose as check

data=Path(__file__).resolve().parents[1]/'phase-ii/D'
r=np.array([9.17,15.10,4.46])
p=np.array([72/180,90/232,56/138])
s=np.sqrt([2**2+.6**2,3.1**2+2.6**2])
unit=np.array([1.,0,0])
def matrix(r,d=0):
    return np.column_stack([np.ones(3),r*p,r*(1-p)*(1+d)])
def weights(r,d=0):
    return np.linalg.solve(matrix(r,d).T,unit)
def cross(w):
    return np.sqrt(target**2-np.sum((s*w[:2])**2))/abs(w[2])
A=np.column_stack([np.ones(2),r[:2]])
beta=np.linalg.solve(A,[-1.3,4.3])
cov=np.linalg.inv(A.T@np.diag(s**-2)@A)
target=np.sqrt(cov[0,0])
print('common coefficients, SD, correlation',beta,np.sqrt(cov.diagonal()),cov[0,1]/np.sqrt(cov.diagonal().prod()))
b=brentq(lambda v:ndtr((v-beta[0])/target)-ndtr((-v-beta[0])/target)-.9,0,100)
mass=np.sqrt(1.973269804e-14*.00051099895/(4*np.pi*b*1e-30))/1000
print('folded b, conditional TeV',b,mass,mass*np.sqrt(alpha))
check([beta[0],target,b,mass],[-9.9596965,8.2106935,20.48701,197.906],rtol=2e-6)
X=matrix(r)
v=np.cross(*X[:2])
v/=v[0]
check(X[:2]@v,0,atol=1e-13)
print('null in d,cp,cn basis',v)
w=weights(r)
sig=lambda w,e:np.linalg.norm(w*np.r_[s,e])
print('weights, floor, crossover, SD at 1,5,300000',w,sig(w,0),cross(w),*[sig(w,e) for e in (1,5,300000)])
check(cross(w),3.0674914)
# Derive singularity by evaluating determinants at the 8 signed vertices.
ratios=[r+np.array([.52,.90,.18])*a for a in product([-1,1],repeat=3)]
def radius(t):
    det=np.linalg.det(matrix(t))
    slopes=[np.linalg.det(matrix(t,np.array(a)))-det for a in product([-1,1],repeat=3)]
    return abs(det)/max(map(abs,slopes))
rr=min(ratios,key=radius)
for t,expected in [(r,.01558154427),(rr,.01268464103)]:
    rho=radius(t)
    check(rho,expected)
    loss=matrix(t,np.array([1,-1,-1])*rho)
    assert np.linalg.matrix_rank(loss,tol=1e-11)==np.linalg.matrix_rank(loss[:,1:])==2
    print('radius, ratios',rho,t)
for eps,expected in [(0,[5.84,15.35]),(.002,[6.89,16.98]),(.005,[9.56,21.08]),(.01,[27.79,49.13])]:
    W=[weights(t,eps*np.array(sign)) for t in ratios for sign in product([-1,1],repeat=3)]
    row=[max(sig(a,e) for a in W) for e in (1,5)]
    print('corner maxima',eps,row)
    check(row,expected,atol=.00501)

def overlap(Z,A):
    # Alternate potential quadrature and ODE solver using the same spherical ansatz.
    grid=np.linspace(1e-6,20,20001)
    def integrate(y):return cumulative_trapezoid(y,grid,initial=0)
    def density(rms):
        def raw(c):return expit((c-grid)/.52)
        def moment(c):return np.trapezoid(raw(c)*grid**2*(grid**2-rms*rms),grid)
        y=raw(brentq(moment,1,12))*grid**2
        return y/np.trapezoid(y,grid)
    rp=np.sqrt(.6)*1.2*A**(1/3)
    proton=density(rp)
    neutron=density(rp+1.01*(1-2*Z/A)-.04)
    outer=integrate(proton/grid)
    pot=CubicSpline(grid,-Z*alpha*(integrate(proton)/grid+outer[-1]-outer))
    m=.510999/197.32698
    def ode(x,y):
        a,b,c,d=y
        V=pot(x)
        return (b*(2*m-V),V*a-2*b/x,d*(2*m-V)-2*c/x,c*V)
    v=pot(grid[0])
    result=solve_ivp(ode,(grid[0],20),[1,v*grid[0]/3,(2*m-v)*grid[0]/3,1],
                     method='RK45',rtol=1e-10,atol=1e-12,t_eval=grid)
    assert result.success
    a,b,c,d=result.y
    f=a*d+b*c
    return np.trapezoid(f*neutron,grid)/np.trapezoid(f*proton,grid)-1
delta=np.array([overlap(*x) for x in [(72,180),(90,232),(56,138)]])
print('overlap shifts and crossover',delta,cross(weights(r,delta)))
check(delta,[-.00679019148,-.01131040013,-.00415913494],atol=2e-8)
check(cross(weights(r,delta)),3.08760238,atol=1e-6)
M=np.loadtxt(data/'matrix.csv',delimiter=',')
T,G,J=M[:,3:6],M[:,6:8],M[:,8:]
check(T[:3],X)
assert np.linalg.matrix_rank(np.c_[T[:,1:],G])==2
for i in (0,1):
    assert np.linalg.matrix_rank(np.c_[T[:3,1:],J[:3,i]])==3
print('hybrid leakage',w@J[:3])
check(w@J[:3],[.13685972,.01517336],atol=1e-7)
# Two unbiased contrasts, with and without the Ba row.
a=np.r_[w,0.]
v=np.insert(np.linalg.solve(T[[0,1,3]].T,unit),2,0.)
h=v-a
for row in np.loadtxt(data/'design.csv',delimiter=','):
    sy,rho,L=row[:3]
    sd=np.r_[s,1,sy]
    cov=np.outer(sd,sd)*rho+np.diag(sd**2)*(1-rho)
    def risk(w):return w@cov@w+(L*w[2])**2
    if L<1e5:
        opt=minimize_scalar(lambda t:risk(a+t*h),method='brent')
        check(np.sqrt(opt.fun),row[7],rtol=1e-7)
    check(row[3:7]@T,unit,atol=1e-10)
    check(np.sqrt(risk(row[3:7])),row[7],rtol=1e-7)
    if sy==1 and L==0:print('Yb=1, L=0, rho, RMSE',rho,row[7])
print('contrast excluding Ba, perfect Yb floor',v,np.linalg.norm(s*v[:2]))
for k,L in [(1,0),(1,5),(10,0)]:
    def timecost(t):
        if t==1:return sig(w,1)**2+(L*w[2])**2
        if t==0:return np.sum((s*v[:2])**2)+(k*v[3])**2
        precision=np.diag(np.r_[s**-2,t/(1+t*L**2),(1-t)/k**2])
        return np.linalg.inv(T.T@precision@T)[0,0]
    t=min([0,1,minimize_scalar(timecost,bounds=(0,1),method='bounded',options={'xatol':1e-9}).x],key=timecost)
    print('k, L, Ba time, RMSE',k,L,t,np.sqrt(timecost(t)))
