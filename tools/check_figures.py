"""Compare the two replay directories with the distributed scientific plots."""
from pathlib import Path
import argparse
import hashlib

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('public', type=Path)
parser.add_argument('followup', type=Path)
args = parser.parse_args()

for source, replay, pattern, count in [
    (root / 'studies', args.public, '0*/figures/*', 16),
    (root / 'phase-ii', args.followup, '[BDK]/*', 10),
]:
    plots = sorted(p for p in source.glob(pattern) if p.suffix in {'.png', '.pdf'})
    if len(plots) != count:
        raise ValueError(f'Expected {count} plots under {source}, found {len(plots)}')
    for original in plots:
        path = original.relative_to(source)
        generated = replay / path
        if hashlib.sha256(original.read_bytes()).digest() != hashlib.sha256(generated.read_bytes()).digest():
            raise ValueError(f'Plot bytes differ for {path}. Check plotting versions and fonts.')
    print(f'{count} plot files matched in {source.name}')
