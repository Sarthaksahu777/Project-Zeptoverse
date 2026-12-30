from audit import *
data={}
for code,g,M,U in cases:
 for j,a in enumerate([np.load(code+'extended.npy')[:,:,1],np.load(code+'new.npy',mmap_mode='r')[:,:,1],np.load('sources/'+code+'draws.npz')['u']]):
  data[code+str(j)]=np.histogram(a.ravel(),bins=np.linspace(0,U,53),density=True)[0]
x=np.arange(12)*2+1
p,r=get_eff(0)
cells=np.array([(A[:12,1:][:,(E[:-1]>=i)&(E[1:]<=i+2)]>0).sum() for i in x-1])
data.update(cells=cells,equivalent=(p*p*(1-p)/r**2)[:10])
for stem in 'fixed0.1 stress11 stress12 fixed0.5 stress21 stress22 stress00 stress01 stress02'.split():
 data[stem]=np.load(stem+'.npy')[:,0]
import sys
np.savez_compressed(sys.argv[1],**data)
