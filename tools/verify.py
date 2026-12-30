"""Verify distributed file bytes, navigation, figure references and PDF links."""
from pathlib import Path
import csv, hashlib, re
from pypdf import PdfReader

root=Path(__file__).resolve().parents[1]
manifest=(root/'SHA256SUMS.txt').read_text().splitlines()
urls=dict(list(csv.reader((root/'project-docs/links.csv').open()))[1:])
for entry in manifest:
    digest,name=entry.split('  ',1)
    path=root/name
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError('Checksum mismatch for '+name)
    if path.suffix=='.md':
        for target in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8-sig')):
            if target.startswith('https://'):
                if target not in urls:raise ValueError('Unreviewed URL '+target)
            elif not (path.parent/target).exists():
                raise ValueError('Missing link in '+name+' to '+target)
    if path.suffix=='.tex':
        tex=path.read_text(encoding='utf8')
        figures=re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',tex)
        for relative in figures:
            fig=path.parent/relative
            if not fig.exists() or not fig.with_suffix('.png').exists():
                raise ValueError('Missing figure '+relative)
        pdf=PdfReader(path.with_suffix('.pdf'))
        links=set()
        for page in pdf.pages:
            for ann in page.get('/Annots',[]):
                uri=ann.get_object().get('/A',{}).get('/URI')
                if uri:links.add(uri)
        expected=set(re.findall(r'\\href\{([^}]+)',tex.replace(r'\#','#')))
        if expected!=links or not links.issubset(urls):
            raise ValueError((name,expected^links,links-urls.keys()))
        print(name,len(pdf.pages),'pages',len(figures),'figures',len(links),'URLs')
print(len(manifest),'file hashes verified')
print('External link audit recorded',sum(v!='200' for v in urls.values()),'restricted responses')
