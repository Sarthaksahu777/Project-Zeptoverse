"""Scale checks only, no combination of experimental confidence limits."""
import numpy as np
from pathlib import Path
f=Path(__file__).with_name
d=np.loadtxt(f('matrix.csv'),delimiter=',')
X=d[:3,3:6]
w=np.linalg.inv(X)[0]
g=d[:3,6:8];m=d[:3,8:10]
print('singular values',np.linalg.svd(d[:,3:6],compute_uv=False))
print('projected dipole per unit',w@m)
for eps in [0,.002,.01,.2]:
 print('independent B7 fractional deviations',eps,eps*abs(w)@abs(g))
print('Ba Hamiltonian rectangular leak ranges')
for j,error in enumerate([28+5,.4]):
 v=(w@m)[j]
 print(j,v+np.array([-1,1])*error*w[2]*4.46*.1/138)
print('neutron benchmark leak at PSI 90% scale',abs((w@m)[1])*.0018)
for eps in [.1,1]:
 # two a priori bounded sources, rectangle in nucleon units
 print('if both bounded at',eps,'worst nominal hybrid bias',eps*sum(abs(w@m)))
print('one-sigma Ba-only shift reaching restricted precision for sigma_B=1',np.sqrt(8.2106935**2-4.49086367**2)/abs(w[2]))
print('linear scale 1e-10 theta, Ba central and quoted spread in U',np.array([7.5,27])*1e-4)
# equal-moment alias between two response labels
for j in [0,1]:
 v=d[:,6+j]
 eq=np.linalg.lstsq(d[:,4:6],v,rcond=None)[0]
 np.testing.assert_allclose(d[:,4:6]@eq,v,atol=1e-12)

