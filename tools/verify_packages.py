"""Compare all reviewer snapshots to their canonical files without extracting them."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    '01-belle-ii': ('01-belle-review.zip', 'Belle-II.pdf'),
    '02-rare-kaon-decays': ('02-kaons-review.zip', 'paper.pdf'),
    '03-molecular-edm': ('03-edm-review.zip', 'paper.pdf'),
}


def verify(study_name, filename, pdf_name):
    study = ROOT / 'studies' / study_name
    article = study / 'manuscript/preprint'
    sources = [ROOT / 'project-docs/layout.tex', *article.glob('*.tex')]
    figures = {p.name: p for p in (study / 'figures').glob('*.pdf')}
    with ZipFile(ROOT / 'review-packages' / filename) as archive:
        names = archive.namelist()
        if len(set(names)) != len(names) or archive.testzip() is not None:
            raise ValueError(f'Invalid ZIP contents in {filename}')
        records = archive.read('SHA256SUMS.txt').decode('utf-8-sig').splitlines()
        expected = {}
        for line in records:
            digest, member = line.split('  ', 1)
            expected[member] = digest
        if len(expected) != len(records) or set(expected) != set(names) - {'SHA256SUMS.txt'}:
            raise ValueError(f'Incomplete package manifest in {filename}')
        for member, digest in expected.items():
            if sha256(archive.read(member)).hexdigest() != digest:
                raise ValueError(f'{filename} checksum mismatch for {member}')
        if archive.read(pdf_name) != (article / 'main.pdf').read_bytes():
            raise ValueError(f'Stale paper in {filename}')
        for path in sources:
            flat = path.read_bytes().replace(b'../../../../project-docs/', b'')
            flat = flat.replace(b'../../figures/', b'')
            actual = archive.read('source/' + path.name)
            if actual.replace(b'\r\n', b'\n') != flat.replace(b'\r\n', b'\n'):
                raise ValueError(f'Stale {path.name} in {filename}')
        for name, path in figures.items():
            if b'\\plot{' + path.stem.encode() + b'}' in (article / 'main.tex').read_bytes():
                if archive.read('source/' + name) != path.read_bytes():
                    raise ValueError(f'Stale {name} in {filename}')
        for folder, local in [('code', 'src'), ('data', 'data')]:
            src = f'studies/{study_name}/{local}' if study_name == '01-belle-ii' else folder
            for path in (study / local).iterdir():
                if path.is_file() and archive.read(f'{src}/{path.name}') != path.read_bytes():
                    raise ValueError(f'Stale {path.name} in {filename}')
        print(filename, len(expected), 'hashes, paper, sources, printed figures, study code and data verified')


if __name__ == '__main__':
    for study, package in PACKAGES.items():
        verify(study, *package)
