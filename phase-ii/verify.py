from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
rows=(root/'SHA256SUMS.txt').read_text().splitlines()
for row in rows:
 h,p=row.split('  ',1)
 if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h:raise ValueError(p)
print(len(rows),'verified')
