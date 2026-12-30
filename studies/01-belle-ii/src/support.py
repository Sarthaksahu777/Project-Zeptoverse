from worlds import *
for tag in [0,1]:
 e,r=get_eff(tag)
 t=e*(1-e);N=(t-2*r*r+np.sqrt(t*t+r*r*(1-4*t)))/(2*r*r)
 print(tag,'Wilson inferred N',N,'k',N*e)
 for i,(lo,hi) in enumerate(zip(coarse,coarse[1:])):
  row=A[J[tag],1:][:,(E[:-1]>=lo)&(E[1:]<=hi)]
  pos=row[row>0]
  print(lo,'strict positive cells',len(pos),'sum',pos.sum(),'min',pos.min(initial=99),'Wald selected',e[i]*t[i]/r[i]**2)
 if not tag:
  print([(E[i],E[i+1],A[:12,1+i].sum()) for i in range(78,100) if A[:12,1+i].sum()>0])
for c,g,M,U in cases:
 m,u,s=point(c);w=weights(m,u,s,g)
 print('benchmark',max(weights(2,1,1,g)),'u below',4/line(m,g).max(),'normalized',w.max()*S.sum()/(w[1:]@S))
 print('ESS ratio', (P@w)**2/(P@(w*w)))
 for name in ('low','high'):
  b=np.load(c+name+'.npz')
  n0=b['n'];x=b['big'];y=b['small'];B=b['B']
  print(name,np.max(abs(x+(n0-1)*y-Z)),np.max(abs(x*x+(n0-1)*y*y-B)),np.max(abs(B.sum(1)-budget)),(B@(w*w)).sum())
  assert (x>=-1e-12).all() and (y>=-1e-12).all()
 for mass in [2.1,4.5]:
  for name in ['base','cal','eff']:
   print(c,mass,name,limit(mass,g,worlds(g)[name]),flush=True)
