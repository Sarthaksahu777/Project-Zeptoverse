import sys
from pathlib import Path
out=Path(sys.argv[1])
from edm import *
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold','axes.grid':True,'grid.alpha':.18,'font.size':10})
blue,red,green='#164c73','#b14b19','#00836e'
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
g=np.linspace(-2,3,120)
for i in range(2):
 h=y[i]-R[i]*g
 a.fill_between(g,h-s[i],h+s[i],alpha=.15,color=[blue,red][i])
 a.plot(g,h,color=[blue,red][i],label=rows[i][0])
a.scatter(m[1],m[0],color='black',s=24);a.scatter([0],[0],color=green,marker='x',s=50)
a.legend(frameon=False)
a.set(title='Two sources, equal nucleon couplings',xlabel='Scalar strength in billionths',ylabel='Electron dipole (U)',ylim=(-45,35))
r=R[:3];p=P[:3];w=weights(r,p)
u=np.linspace(0,6,181)
b.plot(u,np.hypot(np.linalg.norm(w[:2]*s[:2]),u*w[-1]),color=blue,label='Three sources')
b.plot(u[1:],[fit(x[:3,:2],np.zeros(3),np.r_[s[:2],j])[1][0] for j in u[1:]],color=red,label='Two sources')
b.axhline(target,ls=':',color='k',label='Current two-source SD')
b.axvline(3.06749,ls='--',color='gray')
b.set(title='Projected BaF precision',xlabel='BaF measurement SD (U)',ylabel='Inferred electron dipole SD (U)',ylim=(0,17))
b.legend(frameon=False,fontsize=8)
fig.savefig(out/'basis.pdf',metadata={'CreationDate':None})
fig.savefig(out/'basis.png',dpi=200)
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
for err,col,lab in [(np.zeros(3),blue,'Fixed ratios'),(dr[:3],red,'Ratio intervals')]:
 rad=critical(r,err,p);grid=np.linspace(0,rad*.999,110)
 res=np.array([box(r,err,p,d) for d in grid])
 a.plot(100*grid,res[:,0],color=col,label=lab)
 a.axvline(100*rad,color=col,ls=':',lw=1)
 b.plot(100*grid,res[:,2],color=col,label=lab)
a.axhline(target,color='gray',ls='--',lw=1)
a.set(title='BaF at 1 U, worst case',xlabel='Independent neutron variation (%)',ylabel='Electron dipole SD (U)',yscale='log',ylim=(3.5,500),xlim=(0,1.65))
b.set(title='Matching the 8.21 U reference',xlabel='Independent neutron variation (%)',ylabel='Largest acceptable BaF SD (U)',ylim=(0,3.5),xlim=(0,1.1))
for ax in [a,b]:ax.legend(frameon=False,fontsize=9)
fig.savefig(out/'bounds.pdf',metadata={'CreationDate':None})
fig.savefig(out/'bounds.png',dpi=200)
