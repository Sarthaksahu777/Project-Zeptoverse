"""Reintegrate all robust size curves and upper bounds independently."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.stats import poisson
from scipy.special import gammaln
q=.2251
rr=.04137**2*1.48/q**4
ar=rr*(-.856)*(1-q*q/2);ai=rr*.343*(1+q*q/2)
ch=-(1-q*q/2)*(.3604*(.2255/q)**4+.04)
def rate(t):return 8.09*((ch+ar*t)**2+(ai*t)**2)/((ch+ar)**2+ai**2)
def pm(indices,mu):
 # recurrence across consecutive count cells
 v=np.atleast_1d(mu)[:,None]
 first=poisson.pmf(indices[0],v)
 return np.cumprod(np.hstack([first,v/indices[1:]]),axis=1)
for e,f,lo,hi,pad in np.loadtxt('K/robust.csv',delimiter=','):
 tag=f'{int(e)}_{int(f)}'
 src=np.load('K/'+tag+'.npz')
 a=np.load('K/robust'+tag+'.npz')
 i,j=src['charged'],src['neutral'];W=a['reject']
 t=a['t'];assert W.min()>=0 and W.max()<=1+1e-12
 alt=np.outer(poisson.pmf(i,e*(30.432+42.827*9.58029386487/8.4)),poisson.pmf(j,f*(40+5.9/.085)))
 np.testing.assert_allclose(np.sum(alt*W),lo,atol=1e-11)
 def means(t,h):
  X=rate(t)*42.827/8.4;Y=2.58*t*t/.085
  return e*(30.432+[X,1.03*X,.97*X,X,.95*X-3,X*8.65/8.09][h]),f*(40+[Y,1.03*Y,.97*Y,Y*(1+.4/35.3)+2.7,Y,Y*3.05/2.58][h])
 for h in range(6):
  m,n=means(t,h)
  # high t, large means can underflow at low count, so integrate only the range
  # where tails could matter; omitted values are separately bounded
  ok=(poisson.cdf(i[-1],m)>1e-14)&(poisson.cdf(j[-1],n)>1e-14)
  assert poisson.cdf(j[-1],n[-1])<.05
  v=(pm(i,m[ok])@W*pm(j,n[ok])).sum(1)
  np.testing.assert_allclose(v,a['size'][h,ok],atol=1e-10)
  assert v.max()+pad<=.050000001
 u=a['dual']
 def joint(t,h):
  m,n=means(t,h)
  return np.outer(poisson.pmf(i,m),poisson.pmf(j,n))
 mixture=u[2]*joint(u[0],4)+u[3]*joint(u[1],2)
 independent=1-np.minimum(mixture,alt).sum()+.05*sum(u[2:])
 print(tag,lo,hi,independent)
 assert independent>=hi-1e-9 and independent-lo<.001
print('All six null scenarios verified')

