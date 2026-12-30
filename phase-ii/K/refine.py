"""Shrink cells in count blocks. Dual upper bound remains that of the full experiment."""
from pathlib import Path
from design import np, pm, x, y, x0, k, z, c, S, B, poisson, csv, linprog, out
def shrink(e,f):
 tag=f'{e}_{f}'
 src=np.load(out/(tag+'.npz'))
 i,j,t,R=[src[key] for key in ['charged','neutral','t','reject']]
 A=e*S/8.4; C=f/.085
 mu=lambda X:e*B+A*X
 nu=lambda Y:f*40+C*Y
 r=pm(mu(x(t)),i);s=pm(nu(y(t)),j)
 H=4*(A*k*abs(z)**2+C*2.58)+A*k*abs(z)**2/np.sqrt(e*B)+C*2.58/np.sqrt(40*f)
 pad=H*(t[1]-t[0])**2/8
 assert poisson.cdf(j[-1],nu(y(3)))<.05
 R=R/R.max()
 p=poisson.pmf(i,mu(x0));q=poisson.pmf(j,nu(5.9))
 alt=np.outer(p,q)
 cuts=[np.arange(0,len(m),6) for m in [i,j]]
 def blocks(a):return np.add.reduceat(np.add.reduceat(a,cuts[0],axis=0),cuts[1],axis=1).ravel()
 gain=blocks(R*alt)
 ix=list(range(0,len(t),120))
 for it in range(24):
  P=np.array([blocks(R*np.outer(r[h],s[h])) for h in ix])
  fit=linprog(-1e5*gain,A_ub=P*100,b_ub=np.full(len(ix),100*(.05-pad)),bounds=(0,1),method='highs')
  assert fit.success
  W=R*fit.x.reshape(len(cuts[0]),-1)[np.arange(len(i))[:,None]//6,np.arange(len(j))//6]
  size=((r@W)*s).sum(1)
  if size.max()+pad<.05000001:break
  ix+=list(np.where((size[1:-1]>=size[:-2])&(size[1:-1]>size[2:])&(size[1:-1]+pad>.05))[0]+1)
 fac=.05/max(.05,size.max()+pad+1.e-10)
 W*=fac;size*=fac
 # Independent check of the upper bound using scipy PMFs
 mix=sum(l*np.outer(poisson.pmf(i,mu(x(u))),poisson.pmf(j,nu(y(u)))) for u,l in zip(src['dual_t'],src['dual_weight']))
 hi=1-np.minimum(alt,mix).sum()+.05*sum(src['dual_weight'])
 lo=p@W@q
 assert hi>=lo and size.max()+pad<=.05
 print(e,f,lo,hi,hi-lo,flush=True)
 np.savez_compressed(out/('test'+tag+'.npz'),charged=i,neutral=j,t=t,reject=W,size=size)
 def check(X,Y):return poisson.pmf(i,mu(X))@W@poisson.pmf(j,nu(Y))
 np.testing.assert_allclose(check(x(t[size.argmax()]),y(t[size.argmax()])),max(size))
 np.savetxt(out/('curve'+tag+'.csv'),[[Y,check(x0,Y)] for Y in np.linspace(2,12,201)],delimiter=',',header='y,power')
 trials=[]
 for name,u,b,d,a,th in [('nominal',1,0,0,1,1),('common+',1.03,0,0,1.03,1),('common-',.97,0,0,.97,1),('neutral+',1,0,2.7,1+.4/35.3,1),('charged-',.95,-3,0,1,1),('anchor',1,0,0,1,3.05/2.58)]:
  X=x(t)*(8.65/8.09 if name=='anchor' else 1)
  prob=((pm(mu(X*u)+e*b,i)@W)*pm(nu(y(t)*a*th)+f*d,j)).sum(1)
  trials.append([e,f,name,t[prob.argmax()],prob.max(),check(x0*u+b*8.4/S,5.9*a+d*.085)])
 return [e,f,lo,hi,pad],trials
rows=[];stress=[]
for e,f in [(1,1),(4,1),(1,4),(4,4),(1,.5)]:
 a,b=shrink(e,f);rows.append(a);stress+=b
for name,h,data in [('final','charged neutral lower upper pad',rows),('sensitivity','charged neutral case t size_grid target_power',stress)]:
 with (out/(name+'.csv')).open('w',newline='') as file:
  w=csv.writer(file);w.writerow(h.split());w.writerows(data)

