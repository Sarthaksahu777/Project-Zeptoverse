"""Independent spot and algebra checks. Run from the Phase II root."""
import numpy as np
from scipy.stats import poisson
from pathlib import Path
from numpy.testing import assert_allclose as eq
from itertools import product
# independently rounded kaon inputs
c=-.392759;z=-.823114+.346969j;k=8.09/abs(c+z)**2;H=2.58/z.imag**2
x=9.58029386487;y=5.9
v=y/H;u=x/k-v
J=np.sqrt(u*v)
print('rate wedge',H*x/k,'norm squares',u,v,'max J',J)
for j in [0,J/2,J]:
 E=np.diag([1.,1.,1.])
 F=np.diag([1.,-1.,0.])*np.sqrt(1.5)
 for m in [F,np.roll(F,1,axis=0)+np.roll(F,1,axis=0).T]:
  m=m*np.sqrt(3)/np.linalg.norm(m)
  R=np.sqrt(u)*E;I=j/np.sqrt(u)*E+np.sqrt(max(0,v-j**2/u))*m
  A=R+1j*I
  eq([k*np.linalg.norm(A)**2/3,H*np.linalg.norm(A-A.conj().T)**2/12,np.trace(R@I).real/3],[x,y,j],atol=1e-11)
# real LFV amplitude gives y without a weak phase
A=np.sqrt(u)*np.eye(3);A[0,1]=np.sqrt(1.5*v);A[1,0]=-A[0,1]
eq([k*np.linalg.norm(A)**2/3,H*np.linalg.norm(A-A.T)**2/12],[x,y])
print('real LFV',A)
for row in np.genfromtxt('K/final.csv',delimiter=',',names=True):
 e,f,lo,hi,pad=tuple(row)
 tag=f'{int(e)}_{f:g}'
 src=np.load('K/'+tag+'.npz')
 a=np.load('K/test'+tag+'.npz')
 i,j,W=a['charged'],a['neutral'],a['reject']
 assert W.min()>=0 and W.max()<=1+1e-12
 def prob(x,y):return np.outer(poisson.pmf(i,e*(30.432+42.827*x/8.4)),poisson.pmf(j,f*(40+y/.085)))
 alt=prob(x,y)
 eq(np.sum(alt*W),lo,atol=1e-11)
 def model(t):return prob(k*((c+t*z.real)**2+(t*z.imag)**2),2.58*t*t)
 mix=sum(l*model(t) for t,l in zip(src['dual_t'],src['dual_weight']))
 bound=1-np.minimum(alt,mix).sum()+.05*src['dual_weight'].sum()
 eq(bound,hi,atol=2e-5)
 assert max(a['size'])+pad<=.050000001
 for t in np.r_[src['dual_t'],np.linspace(-3,3,41)]:
  assert (W*model(t)).sum()<.05001
 print(tag,lo,hi,bound)
# alternative molecular ratios from 2604.25516 Eqs 4.9-11
r=np.array([320/34.9,1816/120.6,4.46,176/19.6])
p=np.array([72/180,90/232,56/138,70/174])
d=np.loadtxt('D/matrix.csv',delimiter=',')
for R in [d[:,2],r]:
 for inds in [[0,1,2],[0,1,3]]:
  M=np.c_[np.ones(4),R*p,R*(1-p)][inds]
  w=np.cross(M[:,1],M[:,2]);w/=w.sum()
  eq(w@M,[1,0,0],atol=1e-12)
  print('ratio check',R,inds,w,'floor',np.linalg.norm(w[:2]*np.sqrt([4.36,16.37])))
for row in np.loadtxt('D/design.csv',delimiter=','):
 sy,rho,L,*_=row
 w=row[3:7]
 eq(w@d[:,3:6],[1,0,0],atol=1e-10)
 a=w*np.sqrt([4.36,16.37,1,sy*sy])
 eq((1-rho)*(a@a)+rho*a.sum()**2+(w[2]*L)**2,row[7]**2,rtol=1e-10)
print('checks passed')
