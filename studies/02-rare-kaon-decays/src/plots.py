import sys
from pathlib import Path
out=Path(sys.argv[1])
import matplotlib.pyplot as plt
import numpy as np
# Central fit and unit-deviance endpoints from validation/fit.log
def fit():return [9.58029386,7.79549432,11.49395435]

def inputs(l=.2251,v=.04137,r=.144,e=.343,t=1.48,pc=.3604,long=.04):
 z=v**2*t/l**4*((r-1)*(1-l*l/2)+1j*e*(1+l*l/2))
 c=-(1-l*l/2)*(pc*(.2255/l)**4+long)
 return z,c
z,c=inputs()
k=8.09/abs(c+z)**2;L=2.58;kl=L/z.imag**2
def branches(x,z=z,c=c,k=k,kl=kl):
 a=k*abs(z)**2;d=k*c*z.real;h=k*c**2
 root=np.sqrt(np.maximum(0,d*d+a*(x-h)))
 t=np.array([(-d+root)/a,(-d-root)/a])
 return t,kl*(z.imag*t)**2

plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold','axes.grid':True,'grid.alpha':.18,'font.size':10})
blue,red,green='#164c73','#b14b19','#00836e'
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.6),layout='constrained')
X=np.linspace(4,16,251);Y=branches(X)[1]
a.fill_between(X,*Y,color=green,alpha=.15,label='Independent real flavours')
for i,lab in enumerate(['Positive solution','Negative solution']):a.plot(X,Y[i],color=[blue,red][i],label=lab)
a.axvspan(*fit()[1:3],color=blue,alpha=.1)
a.scatter([fit()[0]]*2,branches(fit()[0])[1],color=[blue,red],zorder=5)
a.set(xlabel='Charged rate x (10⁻¹¹)',ylabel='Neutral rate y (10⁻¹¹)',title='How the two rates fit together',ylim=(0,18))
a.legend(frameon=False,fontsize=8)
c=np.loadtxt('cdf.csv',delimiter=',');p=np.diff(c,axis=0,prepend=0)
for i,col in enumerate([blue,red]):b.plot(p[:,i],color=col)
b.axvline(111.5,color='black',linestyle='--',lw=1);b.text(116,.019,'Count cut',fontsize=9)
b.set(xlim=(28,245),title='Proposed exposure with background',xlabel='Total neutral candidates',ylabel='Predictive probability per count',ylim=(0,1.10*p.max()))
fig.savefig(out/'branches.pdf',metadata={'CreationDate':None})
fig.savefig(out/'branches.png',dpi=200)
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.65),layout='constrained')
r=np.loadtxt('profile.csv',delimiter=',').T
for i,label in enumerate(['Perfect neutral, fixed','Perfect neutral, profiled','Design, fixed','Design, profiled']):
 a.plot(r[0],r[i+1],color=[blue,blue,red,red][i],ls=['--','-'][i%2],label=label)
a.axhline(3.84146,ls=':',color='black')
a.set(title='Can both solutions be rejected?',xlabel='Hypothetical neutral rate y (10⁻¹¹)',ylabel='Smaller profile deviance',ylim=(0,10))
a.legend(ncol=2,fontsize=8,frameon=False)
d=np.load('power.npz')['toys']
for i,e in enumerate([1,4]):
 values=[np.mean(d[(d[:,0]==e)&(d[:,1]==j),2:].min(1)>3.84146) for j in [0,2,3,4,1]]
 b.bar(np.arange(5)+(i-.5)*.36,np.array(values)*100,.36,color=[blue,green][i],label=f'Charged exposure ×{e}')
b.axhline(5,ls=':',color='black')
b.set(title='Conditional repeated experiments',xlabel='True neutral rate y (10⁻¹¹)',ylabel='Rejected (%)',xticks=np.arange(5),xticklabels=['3.27','5.0','5.9','6.5','9.67'],ylim=(0,94))
b.legend(frameon=False,fontsize=8)
fig.savefig(out/'tests.pdf',metadata={'CreationDate':None})
fig.savefig(out/'tests.png',dpi=200)
