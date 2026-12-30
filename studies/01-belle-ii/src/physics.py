import numpy as np,json,hashlib
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from pathlib import Path
modelpath='repo/models/knunu_model_bkx.json'
d=json.load(open(modelpath))
A=np.vstack(d['map'])
P=A/A.sum(1,keepdims=True)
E=np.array(d['bins'][0][0][1:])
cases=[('01',.1,3,24),('05',.5,3.2,32)]
def ref(t):
 B,K=5.279495,.495644
 r=np.sqrt(1-t/(B+K)**2)
 z=(r-1)/(r+1)
 f=1.304*np.polynomial.polynomial.polyval(z,[.2545,-.71,.32,(.71+.64)/3])/(1-t/5.4158**2)
 p2=((B**2+K**2-t)/(2*B))**2-K**2
 return 1e6*(1.1663787e-5*1.468*.04185/(127.952*.23124))**2*1.638e-12/6.58211e-25/(32*np.pi**5)*p2**1.5*f**2
S=np.array([quad(ref,l,h,epsabs=1e-15,epsrel=1e-12)[0] for l,h in zip(E,E[1:])])
def line(m,g):
 m=np.asarray(m)[...,None]
 return np.diff(np.arctan((E-m*m)/(g*m)),axis=-1)/((np.pi/2+np.arctan(m/g))*S)
def point(code):
 name='MAP_sm'+code+'.json'
 assert 'md5:'+hashlib.md5(Path(name).read_bytes()).hexdigest()==next(i['checksum'] for i in json.load(open('zen.json'))['files'] if i['key']==name)
 a=json.load(open(name))
 return a['mass'][0],a['NPscale'][0],1+.05*a['SMscale_decorrelated[0]'][0]
if __name__=='__main__':
 import matplotlib.pyplot as plt
 fig,ax=plt.subplots(2,2,figsize=(11,7),layout='constrained')
 print('SM',S.sum(),'mismatch',A[:,0].sum())
 for j,(code,g,M,U) in enumerate(cases):
  m,u,s=point(code)
  L=line(m,g)
  w=np.r_[1,s+u*L]
  q=P@w
  mass=np.linspace(1.5,M,100001)
  peak=np.concatenate([line(t,g).max(1) for t in np.array_split(mass,100)])
  idx=np.argmax(peak)
  opt=minimize_scalar(lambda t:-line(t,g).max(),bounds=(mass[max(0,idx-1)],mass[min(idx+1,len(mass)-1)]),method='bounded',options={'xatol':1e-13})
  best=max([mass[idx],opt.x],key=lambda t:line(t,g).max())
  i=w.argmax()
  print(code,m,u,s,'max, literal, reco, i, edges',w.max(),w.max()/s,q.max(),i,E[i-1:i+1], 'fig1',1+line(2,g).max(),'finite',S@L)
  print('global',best,1+U*line(best,g).max(),line(best,g).argmax()+1,'minimum peak slope',peak.min(),'prior frac >5',np.trapezoid(1-4/(peak*U),mass)/(M-1.5))
  b=A.sum(0)
  print('selected',b.sum(),b@w,b@w/b.sum(),'second',b@w**2/b.sum(),'eff', (b@w)**2/(b.sum()*(b@w**2)),'above 5',sum(w>5),b[w>5].sum()/b.sum(),b@(w*(w>5))/(b@w), b@((w-s)*(w>5))/(b[1:]@(w[1:]-s)),'peak share',b[i]*w[i]/(b@w),'acceptance ratio',b[i]/S[i-1]/(b[1:].sum()/S.sum()))
  t=(E[1:]+E[:-1])/2
  center=s+u*m*g/((t-m*m)**2+(m*g)**2)/(np.pi/2+np.arctan(m/g))/ref(t)
  print('center',center.max(),'max reco relative error',max(abs((P@np.r_[1,center])/q-1)))
  np.savetxt(code+'truth.csv',np.c_[E[:-1],E[1:],S,w[1:],b[1:],b[1:]*w[1:],center],delimiter=',',header='low,high,SM_micro,w,selected,weighted,midpoint')
  np.savetxt(code+'reco.csv',np.c_[A.sum(1),A@w,q,P@w**2,q*q/(P@w**2),A@(w*(w>5))/(A@w),A[:,i]*w[i]/(A@w)],delimiter=',',header='nominal,weighted,mult,second,ESSfraction,tailShare,peakShare')
  np.savetxt(code+'domain.csv',np.c_[mass,peak,4/peak][::10],delimiter=',',header='mass,maxSlope,threshold')
  a=ax[j,0];a.stairs(w[1:],E,baseline=None);a.axhline(5,color='orange',ls='--');a.set(xlabel='True q squared (GeV squared)',ylabel='MAP weight',title=f'Width {g} GeV')
  a=ax[j,1];a.fill_between(mass,4/peak,U,color='#f4c5ac',label='Peak above 5');a.plot(mass,4/peak);a.scatter(m,u,color='black',label='Archive MAP');a.set(xlabel='Mass (GeV)',ylabel='Strength (millionths)',ylim=(0,U));a.legend()
 fig.savefig('domain.png',dpi=170)
