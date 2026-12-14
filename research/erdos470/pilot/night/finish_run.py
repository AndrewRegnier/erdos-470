"""Await the four already-running processes and reconcile their successful exits."""
from clean_finished import clean,H
import os,select,subprocess,json,time,fcntl,re,sqlite3
from datetime import datetime,timezone
lock=(H/'finish.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
q=select.kqueue()
jobs={60483:'rank5b',46218:'after0504',33816:'affine1155',36541:'retire'}
def log(*args):
    print(datetime.now(timezone.utc).isoformat(),*args,flush=True)
def finish(name):
    for _ in range(120):
        state=clean(name)
        if state not in ('busy','inspect exit'):break
        time.sleep(.25)
    log(name,state)
    if state not in ('absent','retired'):return
    if name=='affine1155':
        path=H.parent/'affine1155.json'
        report=json.loads(path.read_text())
        with sqlite3.connect((H/'affine1155.sqlite').as_uri()+'?mode=ro',uri=True) as db:
            groups,boxes=db.execute('select count(*),sum(boxes) from searches').fetchone()
        assert (groups,boxes)==(report['counts']['completed'],report['counts']['boxes'])
        if report['status']=='running':
            report['status']='paused' if not report['counts']['hits'] else 'candidate'
            tmp=H/'affine1155.finished.tmp'
            tmp.write_text(json.dumps(report))
            tmp.replace(path)
        log(name,report)
    if name=='rank5b':
        row=json.loads((H/'rank5b.json').read_text())
        log(name,row['status'],row['nodes'],row['stack'])
    if name=='after0504':log(name,(H/'after0504.log').read_text())
active={}
for pid,name in jobs.items():
    data=subprocess.run(['launchctl','print',f'gui/{os.getuid()}/org.lefttosolve.470night.{name}'],text=True,capture_output=True).stdout
    if not re.search(r'\bpid = '+str(pid)+r'\b',data):
        finish(name)
        continue
    try:q.control([select.kevent(pid,filter=select.KQ_FILTER_PROC,flags=select.KQ_EV_ADD|select.KQ_EV_ONESHOT,fflags=select.KQ_NOTE_EXIT)],0,0)
    except ProcessLookupError:finish(name);continue
    active[pid]=name
log('awaiting',active)
while active:
    for ev in q.control([],len(active),None):
        finish(active.pop(ev.ident))
log('done')
