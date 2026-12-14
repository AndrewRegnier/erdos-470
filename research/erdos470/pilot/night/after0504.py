"""One-shot continuation for only unresolved cases from the 05:04 snapshot."""
import sqlite3,sys,fcntl,os
from pathlib import Path
H=Path(__file__).resolve().parent
for name in ('ceiling','widened'):
    with (H/(name+'.lock')).open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
with sqlite3.connect((H/'ceiling.sqlite').as_uri()+'?mode=ro',uri=True) as db:
    ids=[str(i) for i, in db.execute("select id from cases where id in (44621,45286,46577,46869) and result!='covered' order by id")]
print('unresolved after ceiling',ids,flush=True)
if ids:os.execv(sys.executable,[sys.executable,'-B',str(H/'widened.py'),*ids])
