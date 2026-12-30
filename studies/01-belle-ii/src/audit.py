from infer import *
import math,csv
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import chi2
from io import StringIO
def get(file):return json.load(open(file))
J=[slice(0,12),slice(12,18)]
delta=Y[sig]*st[sig]
orig=json.loads(get('4043047.json')['file_contents'])
orig.pop('content')
assert orig==json.loads(get('3999113.dat')['file_contents'])
for v,file in zip(d['map'],range(3999114,3999117)):
 assert np.array_equal(v,np.loadtxt(StringIO(get(str(file)+'.dat')['file_contents']),delimiter=','))
def get_eff(no):
 r=get(f'table{9+no}.json')['values']
 return np.array([[float(x['y'][0][k] if k=='value' else x['y'][0]['errors'][0]['symerror']) for x in r] for k in ['value','error']])/100
coarse=np.arange(0,26,2)
C=np.maximum(0,np.minimum(coarse[1:,None],E[1:])-np.maximum(coarse[:-1,None],E[:-1]))/np.diff(E)
SC=np.array([quad(ref,l,min(h,E[-1]))[0] for l,h in zip(coarse,coarse[1:])])
def compare(i):
 e,de=get_eff(i)
 y=C@A[J[i],1:].sum(0)
 N=e*(1-e)/de**2
 gen=2*387*.516*SC
 emap=y/gen
 a=np.divide(y*de**2,e*e*(1-e),out=np.zeros_like(y),where=e>0)
 return np.c_[coarse[:-1],e,de,N,y,gen,emap,a]
def effweights():
 result=[]
 for i in [0,1]:
  a=compare(i)[:,7]
  result.extend(np.tile(np.r_[marks[J[i]][0],C.T@np.where(a>0,a,marks[J[i]][0])],(len(A[J[i]]),1)))
 return np.array(result)
if __name__=='__main__':
 print('ITA and HTA',A.sum(1))
 for i in [0,1]:
  tab=compare(i);print(i,'N effective',sum(tab[:,3]),'coarse table');print(tab.round(7))
  np.savetxt('eff'+str(i)+'.csv',tab,delimiter=',',header='q2_low,p,dp,Neff_generated,yield,SM_generated,eff_map,conditional_mark')
 print('16% subtraction',np.sqrt(st[sig][12:]**2-.16**2),Y[sig][12:]*(st[sig][12:]**2-.16**2))
 for c,g,_,_ in cases:
  m,u,s=point(c)
  w=np.r_[1,s+u*line(m,g)]
  print(c,w.max(),(P@w).max())
  print('eff marks counts',(A@w)**2/((A*effweights())@(w*w)))
  print('eff model nominal fraction',np.sum(A*effweights(),1)/delta**2)
 # published profile at nearest grid nodes, scale all signal including special cell
 P[:,1]+=P[:,0];P[:,0]=0
 table=np.array([[float(a['x'][0]['value']),float(a['y'][0]['value'])] for a in get('table13.json')['values']])
 def run(t):
  def fn(a):
   v,grad=loss(np.r_[a,t,0],2,.1,0,mode='free');return v,grad[:51]
  r=minimize(fn,np.zeros(51),jac=True,method='L-BFGS-B',bounds=[(-5,5)]*51,options={'ftol':1e-12})
  assert r.success
  return 2*r.fun
 best=fit(2,.1,mode='free',fixed=0)[0]
 for t in (0,1,2.5,3.5,4.6,6,7,9):
  a,b=table[np.argmin(abs(table[:,0]-t))]
  print('official profile',a,b,run(a)-best)

