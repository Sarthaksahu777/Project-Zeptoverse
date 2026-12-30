from worlds import *
import re
from scipy.stats import rankdata,norm
def extract(code):
 f=Path('../ZV_Belle_audit/post_data_sm'+code+'.json')
 b=f.read_bytes()
 r=list(re.finditer(rb'"([^"]+)": ',b))[1:]
 out={}
 for i,j in zip(r,r[1:]):
  t=np.fromstring(b[i.end():j.start()-2].replace(b'[',b'').replace(b']',b''),sep=',').reshape(8,-1)
  assert t.shape==(8,50000)
  out[i[1].decode()]=np.stack([t.mean(1),t.std(1)])
 print(code,len(b),hashlib.sha256(b).hexdigest())
 np.savez(code+'prefix',**out)
def se(x):return x.std(ddof=1)/np.sqrt(len(x))
def rh(x):
 a=x.reshape(2*x.shape[0],-1)
 y=norm.ppf((rankdata(a).reshape(a.shape)-.375)/(x.size+.25))
 return np.sqrt(1-1/y.shape[1]+y.mean(1).var(ddof=1)/y.var(1,ddof=1).mean())
for code,g,M,U in cases:
 f=Path(code+'prefix.npz')
 if not f.exists():extract(code)
 p=np.load(f)
 a=np.load('sources/'+code+'draws.npz')
 b=np.load(code+'new.npy').transpose(2,1,0)
 print('var,archived,se,fit,se,Z,archiveSD,fitSD,rankRhat')
 for key in ['m','u',*p.files]:
  if key in ('m','u'):x=a[key].mean(1);sd=a[key].std();y=b[int(key=='u')]
  else:x,s=p[key];sd=s.mean();y=b[6+(H+N+[p.files[0]]).index(key)]
  z=y.mean(1)
  print(key,*np.round([x.mean(),se(x),z.mean(),se(z),(x.mean()-z.mean())/np.hypot(se(x),se(z)),sd,y.std(),rh(y)],5))
 print('old u',np.load(code+'extended.npy')[:,:,1].mean())
 print('archive',[(k,np.quantile(a[k],[.025,.975])) for k in ('u','m')])
 for j in range(2,6):
  w=np.exp(b[j]);du=np.average(b[1],axis=1,weights=w)-b[1].mean(1)
  print('paired',j,du.mean(),se(du))
 print('w exceed',np.mean(a['p']>5),np.mean(a['active']>5))
