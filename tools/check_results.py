"""Numerical checks on the distributed products. No archive or network required."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import binomtest
from numpy.testing import assert_allclose as close

B,K,D=sorted((Path(__file__).resolve().parents[1]/'studies').glob('0*'))
for g,limit,observed,expected in [
    ('0.1',3,13.1412,[.000966,.000907,.00222]),
    ('0.5',3.2,13.1646,[.000724,.000696,.00241])]:
    scan=np.load(B/'data'/('scan'+g+'.npz'))
    m,w=scan['mass'],scan['ratio']
    q=scan['base']
    close(q[0].max(),observed,atol=.00005)
    def tail(grid):
        peak=grid.max(axis=1)
        return np.mean(w*(peak[1:]>peak[0]))
    rates=[tail(q),tail(q[:,(m>=1.5)&(m<=limit)]),tail(scan['wide'])]
    close(rates[:2],expected[:2],atol=5.01e-7)
    close(rates[2],expected[2],atol=5.01e-6)
    print('Belle',g,'full, window, expanded',rates)
q=np.load(B/'data/direct.npz')['q']
k=int((q>13.14119679).sum())
close([k,len(q)],[37,30000])
print('Direct crossings',k,binomtest(k,len(q)).proportion_ci())
diag=np.load(B/'data/diagnostics.npz')
stems='fixed0.1 stress11 stress12 fixed0.5 stress21 stress22 stress00 stress01 stress02'.split()
close([100*np.mean(diag[s]>3.84146) for s in stems],
      [4.90,4.94,5.46,5.33,5.57,5.37,5.11,5.63,5.31],atol=.005001)
for key,cap in [('01',24),('05',32)]:
    for i in range(3):
        close(diag[key+str(i)].sum()*cap/52,1)
c=np.loadtxt(K/'data/cdf.csv',delimiter=',')
err=(1-c[:,0]+c[:,1])/2
with (K/'data/forecast.csv').open() as f:
    row=next(x for x in csv.DictReader(f) if x['model']=='base' and float(x['fraction'])==1)
# Count draws choose the cut. Integrated Poisson probabilities evaluate its risk.
close(err.argmin(),int(row['cut']))
close(err.min(),.0207725)
close(float(row['average']),.020868811947119037)
close([1-c[111,0],c[111,1]],[float(row['lowError']),float(row['highError'])],atol=.005)
print('Kaon cut and empirical error',err.argmin(),err.min())
toys=np.load(K/'data/power.npz')['toys']
for e,want in [(1,[.038,.04768,.14864,.22616,.23464]),(4,[.0506,.05148,.46652,.7064,.68824])]:
    for j,p in enumerate(want):
        q=toys[(toys[:,0]==e)&(toys[:,1]==j),2:].min(axis=1)
        close([len(q),np.mean(q>3.84146)],[25000,p])
r=np.array([9.17,15.10,4.46])
p=np.array([72/180,90/232,56/138])
s=np.hypot([2,3.1],[.6,2.6])
X=np.column_stack([np.ones(3),r,r*(2*p-1)])
a=np.linalg.inv(X[:2,:2])[0]
w=np.linalg.inv(X)[0]
target=np.linalg.norm(s*a)
cross=np.sqrt(target**2-np.sum((s*w[:2])**2))/abs(w[2])
close([a@[-1.3,4.3],target,cross],[-9.9596965,8.2106935,3.0674914])
for r,expected in [(r,.01558154),(np.array([8.65,16,4.64]),.01268464)]:
    q=np.cross(np.ones(3),r*p)*r*(1-p)
    radius=abs(q.sum())/abs(q).sum()
    close(radius,expected,atol=5e-9)
    delta=-np.sign(q*q.sum())*radius
    A=np.column_stack([np.ones(3),r*p,r*(1-p)*(1+delta)])
    close([np.linalg.matrix_rank(M) for M in [A,A[:,1:]]],[2,2])
    print('EDM rank-loss witness',radius)
print('Distributed result checks passed')
