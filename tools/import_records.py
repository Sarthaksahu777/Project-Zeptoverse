"""From verified local archives select project code and derived results only."""
import sys,shutil,json,csv,hashlib
from pathlib import Path
import numpy as np
B,K,D=sorted(Path('studies').glob('0*'))
root=Path(sys.argv[1]);old=root/'ZV_Study1_closure'
for new,src,scripts,logs in [
 (B,old,'physics infer audit worlds support toys recover domain direct check_domain refine','support independent domain wide01 wide05 boundary refine01 refine05 recovery main'),
 (K,root/'ZV_Studies23/K','kaon coherence anchors theory power','fit geometry theory power anchors first'),
 (D,root/'ZV_Studies23/D','edm robust pairs skin radialcheck','edm robust pairs skin radialcheck prior-units')]:
 for script in scripts.split():
  s=(src/(script+'.py')).read_text(encoding='utf-8-sig')
  if script=='kaon':
   s=s[:s.index(' np.testing.assert_array_equal(a,np.loadtxt')]+""" assert a.shape==(21,8)
 assert __import__('hashlib').sha256(a.astype('<f8').tobytes()).hexdigest()=='"""+hashlib.sha256(np.loadtxt(src/'original/kaons.csv',delimiter=',',skiprows=1,usecols=range(1,9)).astype('<f8').tobytes()).hexdigest()+"""'
"""+s[s.index(' return a[:,2:]'):]
  (new/'src'/(script+'.py')).write_text(s,encoding='utf8')
 for name in logs.split():
  raw=(src/(name+'.log')).read_bytes()
  s=raw.decode('utf16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig')
  (new/'validation'/(name+'.log')).write_text(s.replace('\r\n','\n'),encoding='utf8')
 if new!=B:
  for f in src.glob('*.csv'):
   if f.name!='sources.csv':shutil.copyfile(f,new/'data'/f.name)
  for f in src.glob('*.txt'):
   if f.name in ('prior-units.txt','initial.txt'):shutil.copyfile(f,new/'validation'/f.name)
  shutil.copyfile(src/'sources.csv',new/'literature'/'source-index.csv')
for g in ['0.1','0.5']:
 z=np.load(old/('restored'+g+'.npz'))
 np.savez_compressed(B/'data'/('scan'+g),mass=z['m'],ratio=z['w'],base=z['z'][:,:,0],wide=np.load(old/('expanded'+g+'.npy')))
 shutil.copyfile(old/('fits'+g+'.csv'),B/'data'/('fits'+g+'.csv'))
direct=np.vstack([np.load(old/('ind'+str(i)+'.npz'))['z'][:,:,0].max(1)[:,None] for i in range(6)])
np.savez_compressed(B/'data'/'direct',q=direct.ravel())
shutil.copyfile(root/'ZV_Studies23/K/power.npz',K/'data/power.npz')
for target in [K,D]:
 p=target/'literature/source-index.csv'
 p.write_text(p.read_text().replace('E:\\Zeptoverse\\','historical/').replace('\\','/'),encoding='utf8')

