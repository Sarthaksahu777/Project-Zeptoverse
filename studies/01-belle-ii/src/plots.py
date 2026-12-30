import sys
from pathlib import Path
out=Path(sys.argv[1])
import numpy as np, csv
import matplotlib.pyplot as plt
from scipy.stats import binomtest
blue='#125776';teal='#008576';gold='#bf591d'
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'axes.labelcolor':blue,'font.size':10,'axes.titleweight':'bold','axes.titlecolor':blue,'axes.grid':True,'axes.axisbelow':True,'grid.alpha':.2})
data=np.load('diagnostics.npz')
cases=[('01',.1,3,24),('05',.5,3.2,32)]
fig,axes=plt.subplots(1,2,figsize=(10,3.6),layout='constrained')
for ax,(code,g,M,U) in zip(axes,cases):
 for j,(name,color) in enumerate([('Auxiliary only',gold),('Updated prior',teal),('Archive',blue)]):
  ax.stairs(data[code+str(j)],np.linspace(0,U,53),label=name,color=color,linewidth=1.5)
 ax.set(title=f'Width {g} GeV',xlabel='Branching product in millionths',ylabel='Posterior density',xlim=(0,U))
axes[1].legend(frameon=False)
fig.savefig(out/'posterior.pdf',metadata={'CreationDate':None})
fig.savefig(out/'posterior.png',dpi=200)
fig,axes=plt.subplots(1,2,figsize=(10,3.6),layout='constrained')
x=np.arange(12)*2+1
cells=data['cells']
axes[0].bar(x,cells,width=1.55,color=blue,label='Populated interior cells')
axes[0].scatter(x[:10],data['equivalent'],color=gold,label='Selected equivalents',zorder=3)
axes[0].set(yscale='log',title='Inclusive tag',xlabel='Truth interval center (GeV²)',ylabel='Count or count equivalent',ylim=(1,8000))
axes[0].legend(frameon=False)
for g,col in [(.1,blue),(.5,teal)]:
 rows=[a for a in csv.DictReader(open('influence.csv')) if float(a['g'])==g][2:]
 axes[1].plot([float(a['key']) for a in rows],[100*float(a['sd'])/float(a['central']) for a in rows],'-o',label=f'Width {g} GeV',color=col)
axes[1].set(yscale='log',title='Reference simulation model',xlabel='Resonance mass (GeV)',ylabel='Limit variation, one SD (%)')
axes[1].legend(frameon=False)
fig.savefig(out/'response.pdf',metadata={'CreationDate':None})
fig.savefig(out/'response.png',dpi=200)
fig,axes=plt.subplots(1,2,figsize=(10,3.9),layout='constrained')
for g,color in [(.1,blue),(.5,teal)]:
 a=np.load('scan'+str(g)+'.npz')
 axes[0].plot(a['mass'],a['base'][0],'-',color=color,label=f'Width {g} GeV')
axes[0].set(title='Observed scan, strength ≤ 20',xlabel='Resonance mass (GeV)',ylabel='Twice log likelihood gain',ylim=(0,14))
axes[0].legend(frameon=False)
for i,stems in enumerate([['fixed0.1','stress11','stress12'],['fixed0.5','stress21','stress22'],['stress00','stress01','stress02']]):
 for j,stem in enumerate(stems):
  z=data[stem]
  n=len(z);k=int((z>3.84146).sum())
  ci=binomtest(k,n).proportion_ci()
  axes[1].errorbar(i+(j-1)*.19,100*k/n,yerr=[[100*(k/n-ci.low)],[100*(ci.high-k/n)]],color=[blue,teal,gold][j],fmt='o',capsize=3,label=['Fixed','Reference','Efficiency'][j] if not i else None)
axes[1].axhline(5,color='gray',linestyle='--')
axes[1].set(title='Fixed-mass two-sided test',ylabel='Rejected (%) with 95% interval',xticks=[0,1,2],xticklabels=['2.1 narrow','2.1 broad','4.5 narrow'],ylim=(3.7,7.35),xlim=(-.48,2.48))
axes[1].legend(frameon=False,ncol=3,fontsize=8)
fig.savefig(out/'calibration.pdf',metadata={'CreationDate':None})
fig.savefig(out/'calibration.png',dpi=200)

import matplotlib.pyplot as plt
import numpy as np
fig,axes=plt.subplots(1,2,figsize=(10,3.6),sharey=True,layout='constrained')
for ax,g in zip(axes,[.1,.5]):
 d=np.load('scan'+str(g)+'.npz');m=d['mass'];w=d['ratio']
 for q,name,col in [(d['base'],'Cap 20','#125776'),(d['wide'],'Cap 1,000','#bf591d')]:
  k=m>=2.3
  v=1000*w[:,None]*(np.maximum.accumulate(q[1:],1)[:,k]>q[0].max())
  y=v.mean(0);e=v.std(0)/np.sqrt(len(v))
  ax.fill_between(m[k],y-e,y+e,color=col,alpha=.16,step='post')
  ax.step(m[k],y,where='post',label=name,color=col,lw=2)
 ax.set(title=f'Width {g} GeV',xlabel='Highest mass searched (GeV)',ylim=(0,3.1))
 ax.grid(alpha=.2);ax.legend(frameon=False)
 ax.spines[['top','right']].set_visible(False)
axes[0].set_ylabel('Null tail probability × 1,000')
fig.savefig(out/'search.pdf',metadata={'CreationDate':None})
fig.savefig(out/'search.png',dpi=200)
