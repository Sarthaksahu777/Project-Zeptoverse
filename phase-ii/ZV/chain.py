import urllib.request as u,urllib.parse as p,json,time,pathlib
def grab(k,url):
 f=pathlib.Path('cache/'+k+'.json')
 if not f.exists():
  try:f.write_bytes(u.urlopen(url,timeout=16).read())
  except Exception as e:print(k,str(e));return {}
 return json.loads(f.read_bytes())
for i in ['2510.14933','2607.16413','2602.09666','2607.19055','2411.11237','2601.21781','2611.16530','2612.07213']:
 m=grab(i,'https://inspirehep.net/api/arxiv/'+i).get('metadata',{})
 if not m:continue
 print(i,m.get('control_number'),m.get('dois'),m.get('citation_count'),m.get('abstracts',[{}])[0].get('value','')[:160])
 r=grab('c'+i,'https://inspirehep.net/api/literature?size=80&sort=mostrecent&fields=titles,arxiv_eprints,dois,abstracts,earliest_date&q=refersto%3Arecid%3A'+str(m['control_number'])).get('hits',{})
 print(r.get('total'),[(x['metadata'].get('arxiv_eprints',[{}])[0].get('value'),x['metadata']['titles'][0]['title'][:55]) for x in r.get('hits',[])[:5]])
for i in ['20528556','20509926']:
 a=grab(i,'https://api.datacite.org/dois/10.5281/zenodo.'+i)
 if a:print(a['data']['attributes']['titles'])
for i in ['10.1140/epjc/s10052-026-16418-0','10.1016/j.physletb.2026.140693','10.1007/JHEP07(2025)232','10.1007/JHEP02(2024)166']:
 a=grab(i.split('/')[-1],'https://inspirehep.net/api/doi/'+i).get('metadata',{})
 print(i,a.get('arxiv_eprints'),a.get('titles',[{}])[0].get('title'))
