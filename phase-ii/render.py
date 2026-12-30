"""Create a combined report with embedded figures, plus an optional print PDF."""
import mistune,re,base64,sys,subprocess,tempfile
from pathlib import Path
import html
root=Path(__file__).resolve().parent
docs=['README.md','K/Report.md','D/Report.md','B/Report.md','ZV/Literature.md','ZV/Validation.md']
sections=['Overview','Rare kaons','Molecular EDMs','Belle II','Literature','Reproduction']
md=mistune.create_markdown(plugins=['table'])
style="""@page{size:A4;margin:18mm 18mm 20mm}
*{box-sizing:border-box}body{max-width:850px;margin:auto;padding:2rem;color:#20313d;font:17px/1.48 Cambria,serif}
h1,h2,nav,header,th{font-family:Calibri,Arial,sans-serif}h1{font-size:2.05em;line-height:1.06;color:#113d58;margin:.45em 0}
h2{font-size:1.35em;color:#0b5d67;margin:1.4em 0 .25em}header{letter-spacing:2px;color:#98602d;font-size:.85em;border-bottom:1px solid #9faeb6;padding-bottom:.5em}
header b{float:right}a{color:#125685;text-decoration:underline;text-decoration-color:#92b8c7;overflow-wrap:anywhere}
table{font-size:.92em;border-collapse:collapse;width:100%}td,th{vertical-align:top;border-bottom:1px solid #b2ccd5;padding:.43em}th{color:#0c525e;background:#eaf3f5;text-align:left}
img{width:100%}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:10px;background:#f3f6fa;border-left:3px solid #176d76;font: .88em Consolas,monospace}
section{margin-bottom:3em}nav{margin:1em 0;font-size:.97em}p,li{orphans:3;widows:3}li{margin-bottom:.5em}
@media print{body{font-size:10.6pt;margin:0;padding:0;line-height:1.31}p{margin:.56em 0}section{break-before:page;margin:0}section:first-of-type{break-before:auto}#s5{font-size:10.15pt}h1,h2,header{break-after:avoid}pre,img,tr{break-inside:avoid}a{text-decoration:none}nav{display:none}a.local{color:inherit}*{print-color-adjust:exact}}"""
parts=['<!doctype html><html lang="en"><meta charset="UTF-8"><title>Project Zeptoverse | Phase II</title><style>'+style+'</style><body>']
parts.append('<nav>'+' · '.join(f'<a href="#s{i}">{v}</a>' for i,v in enumerate(sections))+'</nav>')
for i,name in enumerate(docs):
 p=root/name
 def ref(m):
  url=html.unescape(m[2])
  if url.startswith('https://'):return m[0]
  f=(p.parent/url).resolve()
  assert f.exists(),f
  rel=f.relative_to(root).as_posix()
  if m[1]=='src':return 'src="data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode()+'"'
  return 'class="local" href="'+('#s'+str(docs.index(rel)) if rel in docs else rel)+'"'
 body=re.sub('(src|href)="([^"]+)"',ref,md(p.read_text(encoding='utf-8-sig')))
 parts.append(f'<section id="s{i}"><header>ZEP TOVERSE &nbsp; / &nbsp; PHASE II<b>0{i+1} &nbsp; {sections[i].upper()}</b></header>'.replace('ZEP TOVERSE','ZEPTOVERSE')+body+'</section>')
dest=root/'Phase-II.html'
dest.write_text(''.join(parts)+'</body></html>',encoding='utf8')
if len(sys.argv)>1:
 with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
  printable=Path(t)/'report.html'
  printable.write_text(re.sub(r'class="local" href="(?!#)[^"]+"','class="local"',dest.read_text(encoding='utf8')),encoding='utf8')
  subprocess.run([sys.argv[1],'--headless','--disable-gpu','--no-pdf-header-footer','--disable-background-networking','--user-data-dir='+t,'--print-to-pdf='+str(root/'Phase-II.pdf'),printable.as_uri()],check=True,timeout=90)

