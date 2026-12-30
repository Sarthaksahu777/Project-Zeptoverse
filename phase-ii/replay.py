"""Recalculate to a new directory without touching preserved products."""
import sys,shutil,subprocess,os
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
dest=Path(sys.argv[1]).resolve()
dest.mkdir(parents=True,exist_ok=False)
for d in ['B','D','K','ZV']:
 (dest/d).mkdir()
 for p in (root/d).glob('*.py'):shutil.copyfile(p,dest/d/p.name)
for f in ['B/inputs.npz','K/counts.csv']:shutil.copyfile(root/f,dest/f)
for script in 'B/span D/response D/nucleus K/design K/refine K/robust ZV/crosscheck ZV/validate ZV/plots'.split():
 print(script,flush=True)
 with (dest/(script+'.log')).open('w',encoding='utf8') as log:
  subprocess.run([sys.executable,'-B',script+'.py'],cwd=dest,env=dict(os.environ,PYTHONUTF8='1',MPLBACKEND='Agg'),stdout=log,check=True)
for f in 'B/ranks B/anchor D/matrix D/design D/nuclear K/final K/robust'.split():
 load=lambda base:np.loadtxt(base/(f+'.csv'),delimiter=',',skiprows=1)
 np.testing.assert_allclose(load(root),load(dest),rtol=1e-6,atol=1e-8)
 print(f,'verified')

