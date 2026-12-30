from pathlib import Path
import os,subprocess,sys
root=Path(__file__).resolve().parents[1]
for d in sorted((root/'studies').glob('0*')):
 out=Path(sys.argv[1]).resolve()/d.name/'figures'
 out.mkdir(parents=True,exist_ok=True)
 subprocess.run([sys.executable,'-B',str(d/'src/plots.py'),str(out)],cwd=d/'data',env=dict(os.environ,MPLBACKEND='Agg'),check=True)
