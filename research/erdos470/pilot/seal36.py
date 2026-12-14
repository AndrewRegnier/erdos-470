"""Snapshot the completed run files after checking the case counts."""
from pathlib import Path
import json,hashlib
assert __debug__
stems='size18 sizeseven squaresize fivecost36 fiveevenlimit fast36 sevennewpair2 sevenbranch_seed sevenbranch_exact squarefloors nativeaudit size18audit testsize18 sevenkernel'.split()
files=[s+'.py' for s in stems]+['powers36.cpp']
for s,n in [('size18',1),('sizeseven',6),('squaresize',5),('squaresize36',5),('fast36',7)]:
    f=s+'.log'
    lines=Path(f).read_text().splitlines()
    assert len(lines)==n and all(l.startswith('complete ') for l in lines)
    files.append(f)
p=Path('rank36-manifest.json')
assert not p.exists()
p.write_text(json.dumps({f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in files},indent=2)+'\n')
