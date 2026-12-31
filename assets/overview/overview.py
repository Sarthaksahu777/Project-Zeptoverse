"""Draw the masthead and a map of the Phase I questions using Matplotlib."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
dest=Path(__file__).resolve().parent
navy='#102d46'
blue='#3169a1'
teal='#007971'
gold='#ae5219'
def canvas(height,color):
 f=plt.figure(figsize=(12,height),facecolor=color)
 a=f.add_axes([0,0,1,1],xlim=(0,12),ylim=(0,height))
 a.axis('off')
 return f,a
def label(x,y,t,size,col,**opts):
 a.text(x,y,t,fontsize=size,color=col,va='center',**opts)
f,a=canvas(2.55,navy)
label(.46,1.99,'I N D E P E N D E N T   R E S E A R C H     /     P H A S E   I',9,'#85dcd0',weight='bold')
label(.42,1.29,'Project Zeptoverse',38,'white',family='DejaVu Serif')
label(.46,.55,'Rare decays   •   Electric dipole moments   •   Statistical inference',12,'#bfd8ea')
for i in range(13):
 x=np.linspace(7,12,600)
 y=1.23+(.19+i*.06)*np.sin((x-7.15)*2.5+i*.13)
 a.plot(x,y,color=plt.cm.winter(.46+i*.044),alpha=.55+i*.032,lw=1.05)
for j in range(3):
 x=7.15+(np.pi/2+j*np.pi)/2.5
 a.scatter(x,1.23+.19*(-1)**j,s=36,c='#ffd397',zorder=5,edgecolors=navy)
f.savefig(dest/'banner.png',dpi=180)
f,a=canvas(2.3,'#f4f7fa')
for i,(name,q,r,col) in enumerate([('BELLE II','Truth spectrum','Reweighted variance',blue),('RARE KAONS','Charged rate','Neutral solutions',teal),('MOLECULAR EDMs','Molecular shifts','Electron dipole',gold)]):
 x=.32+4*i
 a.plot([x,x+3.35],[2.14]*2,color=col,lw=2)
 label(x,1.83,'0'+str(i+1)+'    /    '+name,11,col,weight='bold')
 label(x,1.28,q,15,navy,family='DejaVu Serif')
 a.add_patch(FancyArrowPatch((x+.08,1.03),(x+.08,.62),arrowstyle='-|>',mutation_scale=11,lw=1.2,color=col))
 label(x,.35,r,15,navy,family='DejaVu Serif')
f.savefig(dest/'questions.png',dpi=160)
