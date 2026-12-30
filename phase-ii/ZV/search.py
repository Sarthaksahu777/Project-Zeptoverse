import json,urllib.request as u,urllib.parse as p,concurrent.futures as cf,pathlib
def get(item):
 name,url=item
 try:
  raw=u.urlopen(url,timeout=20).read()
  pathlib.Path("cache/"+name+".json").write_bytes(raw)
  r=json.loads(raw)
  if 'message' in r:print(name,r['message']['title'][0][:110],r['message']['published'])
  else:print(name,r['hits']['total'],[(a['metadata'].get('arxiv_eprints',[{}])[0].get('value'),a['metadata']['titles'][0]['title'][:78]) for a in r['hits']['hits'][:6]])
 except Exception as e:print(name,str(e))
jobs=[('doi'+str(i),'https://api.crossref.org/works/'+a) for i,a in enumerate('10.1140/epjc/s10052-026-16418-0 10.1016/j.physletb.2026.140693 10.1007/JHEP02(2024)166 10.1103/5rpp-f6h4 10.1007/JHEP07(2025)232 10.5281/zenodo.20528556 10.5281/zenodo.20509926'.split())]
for q in ['refersto:arxiv:2510.14933','refersto:arxiv:2607.16413','refersto:arxiv:2602.09666','collaboration:KOTO and date > 2025','collaboration:NA62 and date > 2026-07','title:dipole and title:molecules and date > 2026-01']:
 jobs.append(('lit'+str(len(jobs)),'https://inspirehep.net/api/literature?size=50&sort=mostrecent&fields=titles,arxiv_eprints,dois,abstracts,earliest_date&q='+p.quote(q)))
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(get,jobs))
