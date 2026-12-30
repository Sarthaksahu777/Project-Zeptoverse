import urllib.request as u,concurrent.futures as cf,subprocess,pathlib,hashlib
def get(i):
 p=pathlib.Path('cache/'+i+'.pdf')
 try:
  if not p.exists():p.write_bytes(u.urlopen('https://arxiv.org/pdf/'+i,timeout=30).read())
  subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=True,stderr=subprocess.DEVNULL)
  return i+' '+hashlib.sha256(p.read_bytes()).hexdigest()
 except Exception as e:return i+' '+str(e)
with cf.ThreadPoolExecutor(3) as pool:pathlib.Path('ZV/papers.txt').write_text('\n'.join(pool.map(get,'2611.34856 2611.08514 2604.25516 2512.16903 2502.06406 2311.04878 1912.10433 2611.16530 2612.07213 2607.01443 2608.29178 2002.05467 2607.12726'.split())))
