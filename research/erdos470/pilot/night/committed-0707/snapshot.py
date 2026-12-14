"""Capture committed run artefacts with SQLite online backup and SHA-256."""
from pathlib import Path
import sqlite3,hashlib,json,shutil,sys
from datetime import datetime,timezone
here=Path(__file__).resolve().parent
dest=here/sys.argv[1]
dest.mkdir(exist_ok=False)
for src in here.iterdir():
    if src.suffix=='.sqlite':
        with sqlite3.connect(src.as_uri()+'?mode=ro',uri=True) as db,sqlite3.connect(dest/src.name) as out:
            db.backup(out)
            assert out.execute('pragma integrity_check').fetchall()==[('ok',)]
    elif src.suffix in {'.stack','.json','.py'}:shutil.copyfile(src,dest/src.name)
for src in (here.parent/'GapLift.lean',here.parent/'sector.md',here.parent/'tworeturn.md',here.parent/'variable.json',here.parent/'affine315.json',here.parent/'affine1155.json'):
    shutil.copyfile(src,dest/src.name)
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in dest.iterdir()}
(dest/'manifest.json').write_text(json.dumps(dict(time=datetime.now(timezone.utc).isoformat(),sha256=hashes),indent=2))
print(len(hashes),'files',len(list(dest.glob('*.sqlite'))),'databases')
