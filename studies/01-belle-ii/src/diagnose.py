from worlds import *
from scipy.stats import norm
for code,g,M,U in cases:
 a=np.load('restored'+str(g)+'.npz')
 w=a['w'];z=a['z'];m=a['m']
 q=z[:,:,0].max(1);id0=z[1:,:,0].argmax(1)
 b=z[1:][np.arange(len(w)),id0]
 v=w*(q[1:]>=q[0])
 print(g,'weight mean,se',w.mean(),w.std()/np.sqrt(len(w)),'tail ESS',v.sum()**2/(v@v),'Z',norm.isf(v.mean()),'tail cap fraction',v[b[:,1]==20].sum()/v.sum())
 print('null disagreements',(abs(a['aud'][:,2])>.001).sum(),'min,max',a['aud'][:,2].min(),a['aud'][:,2].max())
 q2=z[:,(m>=1.5)&(m<=M),0].max(1)
 win=w*(q2[1:]>=q2[0]);print('prior mass window',win.mean(),win.std()/np.sqrt(len(w)))
 assert np.max(z[:,:,2:])<.003
 p=np.load('sources/'+code+'draws.npz')
 x=np.array_split(p['m'].ravel(),100);mask=A[:,1:].sum(0)>0
 slopes=np.vstack([np.c_[r.max(1),r[:,mask].max(1)] for r in (line(t,g) for t in x)])
 peaks=p['s'].reshape(-1,1)+p['u'].reshape(-1,1)*slopes
 np.testing.assert_allclose(peaks,np.c_[p['p'],p['active']],rtol=1e-12)
 print('peak fractions',(peaks>5).mean(0),'literal',np.mean(peaks[:,0]/p['s'].ravel()>5))
 for mass in [2.1,4.5]:
  i=[1.8,2.1,2.5,3.,3.5,4.,4.5].index(mass)
  grad=np.load(code+'derivatives.npz')['limits'][i]
  print(mass,np.sqrt(np.sum(grad**2*cal)),np.sqrt(np.sum(grad**2*eff)))
