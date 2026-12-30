"""Check supplied prior archives against the unpacked originals. Never writes inside them."""
from pathlib import Path
import sys,hashlib,csv,zipfile
root=Path(sys.argv[1])
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
archives=[('ZV_Belle_audit','Zeptoverse.zip'),('ZV_Belle_final','Study1.zip'),('ZV_Study1_closure','Closure.zip'),('ZV_Studies23/K','../Study2_Kaons.zip'),('ZV_Studies23/D','../Study3_Dipoles.zip')]
def digest(s):return hashlib.file_digest(s,'sha256').hexdigest()
with (out/'archive-files.csv').open('w',newline='') as f,(out/'archives.csv').open('w',newline='') as a:
 w=csv.writer(f);w.writerow(['workspace','path','bytes','sha256','class'])
 v=csv.writer(a);v.writerow(['archive','bytes','sha256','listed_files'])
 for src,name in archives:
  base=root/src;p=(base/name).resolve()
  rows=(base/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines()
  with zipfile.ZipFile(p) as z:
   names=z.namelist()
   for row in rows:
    h,rel=row.split('  ',1)
    file=base/rel
    with file.open('rb') as stream: assert digest(stream)==h,rel
    matches=[n for n in names if n==rel or n.partition('/')[2]==rel]
    assert len(matches)==1,(src,rel,matches)
    with z.open(matches[0]) as stream:assert digest(stream)==h
    suffix=file.suffix.lower()
    kind='source' if suffix in ['.py','.toml'] else 'simulation' if file.name.startswith(('stress','grid','cover','restored','expanded','domain0.','ind0','ind1','ind2','ind3','ind4','ind5','power.npz')) and suffix in ['.npy','.npz'] else 'derived' if suffix in ['.csv','.npz','.npy'] else 'reference or input' if suffix in ['.dat','.json'] or rel.startswith(('refs/','sources/','original/cache/')) else 'record'
    w.writerow([src,rel,file.stat().st_size,h,kind])
   print(src,len(rows),'files checked against archive',flush=True)
  with p.open('rb') as stream:v.writerow([p.relative_to(root).as_posix(),p.stat().st_size,digest(stream),len(rows)])
