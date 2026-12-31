"""Verify the distributed snapshot, both research stages and repository links."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]


def verify_manifest(directory, name):
    entries = (directory / name).read_text(encoding='utf-8-sig').splitlines()
    for entry in entries:
        digest, relative = entry.split('  ', 1)
        path = directory / relative
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('Checksum mismatch: ' + str(path))
    return entries


entries = verify_manifest(ROOT, 'SHA256SUMS.txt')
verify_manifest(ROOT / 'phase-ii', 'SHA256SUMS.txt')
links = 0
for entry in entries:
    _, relative = entry.split('  ', 1)
    path = ROOT / relative
    if path.suffix == '.md':
        source = path.read_text(encoding='utf-8-sig')
        targets = re.findall(r'\]\(([^)]+)\)', source)
        targets += re.findall(r'<img[^>]+src="([^"]+)"', source)
        for target in targets:
            if target.startswith(('https://', 'http://', '#', 'mailto:')):
                continue
            target = target.split('#')[0]
            if not (path.parent / target).exists():
                raise ValueError('Broken local link in ' + relative + ': ' + target)
            links += 1
    if path.name == 'main.tex':
        source = path.read_text(encoding='utf8')
        for target in re.findall(r'\\includegraphics\[.*?\]\{([^}]+)\}', source):
            if not (path.parent / target).exists():
                raise ValueError('Missing figure in ' + relative + ': ' + target)
        for item in re.findall(r'\\input\{([^}]+)\}', source):
            if not (path.parent / item).is_file():
                raise ValueError('Missing input ' + item)
        if path.parent.name == 'preprint':
            for plot in re.findall(r'\\plot\{([^}]+)\}', source):
                if not (path.parent / '../../figures' / (plot + '.pdf')).is_file():
                    raise ValueError('Missing plot ' + plot)
            refs = (path.parent / 'references.tex').read_text(encoding='utf-8-sig')
            cited = set(','.join(re.findall(r'\\cite\{([^}]+)\}', source)).split(','))
            if cited != set(re.findall(r'\\bibitem\{([^}]+)\}', refs)):
                raise ValueError('Citation mismatch in ' + relative)
        pdf = PdfReader(path.with_suffix('.pdf'))
        if not all(page.extract_text() for page in pdf.pages):
            raise ValueError('Empty manuscript page: ' + relative)
        print(relative, len(pdf.pages), 'pages')
print(len(entries), 'snapshot hashes and', links, 'local links verified')
