"""Run from any directory. Refuse to reuse an output directory."""
from pathlib import Path
import os,sys,subprocess,zipfile,csv,hashlib,re,argparse,shutil
import numpy as np
root=Path(__file__).resolve().parents[1]
arg=argparse.ArgumentParser()
arg.add_argument('dest',type=Path)
arg.add_argument('--sources',type=Path,help='private parent directory of ZV_*')
arg.add_argument('--pdfs',type=Path,help='NA62 PDFs named by arXiv ID without version')
args=arg.parse_args()
out=args.dest.resolve()
out.mkdir(parents=True)
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1',MPLBACKEND='Agg',PYTHONDONTWRITEBYTECODE='1')
def extract(name,files):
 row=next(v for v in csv.DictReader((root/'project-docs/archives.csv').open()) if v['archive'].endswith(name+'.zip'))
 path=args.sources/row['archive']
 assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256']
 with zipfile.ZipFile(path) as z:
  for f in files:
   (tmp/f).parent.mkdir(exist_ok=True,parents=True)
   (tmp/f).write_bytes(z.read(name+'/'+f))
def run(script):
 print(tmp.name,script,flush=True)
 with (tmp/(script+'.log')).open('w') as log:
  subprocess.run([sys.executable,'-u',script+'.py'],cwd=tmp,env=env,check=True,stdout=log,stderr=subprocess.STDOUT)
def numbers(f):
 return np.array([float(v) for v in re.findall(r'[-+]?(?:\d*\.)?\d+(?:e[-+]?\d+)?',f.read_text(encoding='utf8'))])
for study in sorted((root/'studies').glob('0*'),reverse=True):
 i=int(study.name[:2])
 tmp=out/study.name
 shutil.copytree(study/'src',tmp)
 if i==1:
  if not args.sources:
   # Supplementary mode tuples (m, width, strength, SM scale).
   # Integrate the normalized resonance independently of physics.line().
   from scipy.integrate import quad
   with np.load(root/'phase-ii/B/inputs.npz') as inputs:
    edges,sm=inputs['E'],inputs['S']
   for m,g,u,s,expected in [(2.10502958,.1,9.10229527,1.00001361,44.6446),
                             (2.22600063,.5,11.06925729,.99994954,12.7718)]:
    def density(t):
     return m*g/((t-m*m)**2+(m*g)**2)
    areas=np.array([quad(density,a,b,epsabs=1e-13)[0] for a,b in zip(edges,edges[1:])])
    peak=np.max(s+u*areas/((np.pi/2+np.arctan(m/g))*sm))
    np.testing.assert_allclose(peak,expected,atol=5e-5,rtol=0)
    print(f'Belle width {g} GeV, maximum truth weight {peak:.4f}')
   print('Skipped archive-only Belle scores, response allocations and limits')
   continue
  extract('Closure','repo/models/knunu_model_bkx.json MAP_sm01.json MAP_sm05.json zen.json 4043047.json 3999113.dat 3999114.dat 3999115.dat 3999116.dat table9.json table10.json 01high.npz 01low.npz 05high.npz 05low.npz'.split())
  run('scores')
  def scores(f):
   return [line.split() for line in f.read_text().splitlines() if 'weight' in line or line.startswith('standardized')]
  for actual,expected in zip(scores(tmp/'scores.log'),scores(study/'validation/scores.log'),strict=True):
   for x,y in zip(actual,expected,strict=True):
    if x!=y:np.testing.assert_allclose(float(x),float(y),rtol=1e-6,atol=1e-9)
  run('support')
  def report(f):
   return [float(l.split()[-1]) for l in f.read_text().splitlines() if l.startswith(('01 ','05 ','low ','high '))]
  a=report(tmp/'support.log')
  assert len(a)==16
  np.testing.assert_allclose(a,report(study/'validation/support.log'),rtol=1e-6)
  for code in ['01','05']:
   a,b=[np.load(tmp/(code+v+'.npz')) for v in ['low','high']]
   np.testing.assert_array_equal(a['n'],b['n'])
   np.testing.assert_allclose(a['B'].sum(1),b['B'].sum(1))
  print('paired counts, budgets, 4 variances and 12 limits verified')
  continue
 if i==2:
  if args.pdfs:
   import pypdf
   (tmp/'refs').mkdir()
   for f in ['2412.12015','2607.16413']:
    pdf=pypdf.PdfReader(args.pdfs/(f+'.pdf'))
    (tmp/'refs'/(f+'.txt')).write_text('\n'.join(p.extract_text() or '' for p in pdf.pages),encoding='utf8')
  elif args.sources:extract('Study2_Kaons',['refs/2412.12015.txt','refs/2607.16413.txt'])
  else:
   shutil.copyfile(root/'phase-ii/K/counts.csv',tmp/'counts.csv')
   print('Using included NA62 transcription (no PDF extraction)')
 steps='edm robust skin radialcheck pairs' if i==3 else 'kaon coherence anchors theory power'
 for s in steps.split():
  run(s)
  target={'kaon':'fit','coherence':'geometry'}.get(s,s)
  np.testing.assert_allclose(numbers(tmp/(s+'.log')),numbers(study/'validation'/(target+'.log')),rtol=1e-5,atol=1e-7)
 for f in (study/'data').glob('*.csv'):
  def rows(path):return list(csv.reader(path.open(encoding='utf8')))
  for r,t in zip(rows(f),rows(tmp/f.name),strict=True):
   for x,y in zip(r,t,strict=True):
    if x!=y:np.testing.assert_allclose(float(x),float(y),rtol=1e-6,atol=1e-7)
  print(f.name,'verified')
 if i==2:
  np.testing.assert_allclose(np.load(tmp/'power.npz')['toys'],np.load(study/'data/power.npz')['toys'],atol=1e-7)
  print('250000 trial rows verified')
subprocess.run([sys.executable,str(root/'tools/figures.py'),str(out)],env=env,check=True)
print('Replay passed')
