"""Build three preprints from clean inputs without modifying distributed PDFs."""
import subprocess
import sys
import tempfile
import shutil
from pathlib import Path
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1]).resolve()
out.mkdir(parents=True, exist_ok=False)
for study in sorted((root / 'studies').glob('0*')):
    with tempfile.TemporaryDirectory() as temp:
        scratch = Path(temp)
        (scratch / 'project-docs').mkdir()
        shutil.copy(root / 'project-docs/layout.tex', scratch / 'project-docs')
        local = scratch / 'studies' / study.name
        work = local / 'manuscript/preprint'
        work.mkdir(parents=True)
        shutil.copytree(study / 'figures', local / 'figures')
        original = study / 'manuscript/preprint'
        for source in original.glob('*.tex'):
            shutil.copy(source, work)
        # Resolve cross-references and any contents links before comparing pages.
        for _ in range(3):
            subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                           cwd=work, stdout=subprocess.DEVNULL, check=True)
        log = (work / 'main.log').read_text(errors='replace')
        shutil.copy(work / 'main.log', out / (study.name + '.log'))
        if any(s in log for s in ['undefined references','undefined citations','Missing character','Overfull','Underfull','Rerun to get','Label(s) may have changed']):
            raise ValueError(study.name + ' has typesetting problems')
        def pages(path):
            return [p.extract_text() for p in PdfReader(path / 'main.pdf').pages]
        if pages(original) != pages(work):
            raise ValueError(study.name + ' text changed')
        shutil.copy(work / 'main.pdf', out / (study.name + '.pdf'))
        print(study.name, 'text matches')
