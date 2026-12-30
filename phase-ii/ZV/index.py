"""Index INSPIRE metadata already fetched by chain.py, keeping reference identifiers."""
from pathlib import Path
import csv,json,re
with open('ZV/literature.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['seed','direction','id','doi','title'])
 for file in sorted(Path('cache').glob('*.json')):
  a=json.loads(file.read_bytes());m=a.get('metadata')
  if not m:continue
  seed=m.get('arxiv_eprints',[{}])[0].get('value')
  if not seed:continue
  def emit(s,d,v):
   w.writerow([s,d,v.get('arxiv_eprints',[{}])[0].get('value'),v.get('dois',[{}])[0].get('value'),re.sub('<[^>]*>','',v.get('titles',[{}])[0].get('title',''))])
  emit(seed,'seed',m)
  for v in m.get('references',[]):
   r=v.get('reference',{})
   if r.get('arxiv_eprint') or r.get('dois'):w.writerow([seed,'cited by seed',r.get('arxiv_eprint'),';'.join(r.get('dois',[])),r.get('title',{}).get('title','')])
  c=Path('cache/c'+seed+'.json')
  if c.exists():
   for v in json.loads(c.read_bytes())['hits']['hits']:emit(seed,'cites seed',v['metadata'])

