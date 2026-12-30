from pathlib import Path
import os,sys,numpy as np
dest=Path(__file__).resolve().parent
os.chdir(sys.argv[1])
sys.path.insert(0,os.getcwd())
from physics import A,E,S,line,point
test=np.stack([line(np.array([.1,2.1,4.5,4.78]),g) for g in (.1,.5)])
np.savez(dest/'inputs.npz',support=A>0,E=E,S=S,test=test)
print(A.shape,A[:,0],S.min(),E[-1])
