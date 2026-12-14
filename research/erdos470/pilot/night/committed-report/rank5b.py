"""Continue exactly the v5>=2 portion of the saved frontier, leaving rank5.stack intact."""
import run,os,fcntl,hashlib,json,time,traceback
from datetime import datetime
import sector
H=run.HERE
seven=run.seven
def prepare():
    sector.verify()
    src=H/'rank5.stack'
    original=dict(sector='rank5',sources=seven.source_digests(),root='9+second;next=11;five slots')
    assert json.loads(src.read_bytes())['metadata']==original
    todo=seven.read_checkpoint(src,original)
    narrowed=[]
    for p,r,f in todo:
        assert f[0][0]==3 and f[0][2]>=9 and f[1][0]==5 and p>=11 and all(q!=7 for q,_,_,_ in f)
        if f[1][2]==5:
            if not f[1][3]:continue
            assert f[1][3] is True
            f=f[:1]+((5,31,25,True),)+f[2:]
        narrowed.append((p,r,f))
    print('old and new frames',len(todo),len(narrowed),narrowed,flush=True)
    meta=dict(original,sector='rank5b',root='v5>=2 restriction of rank5 frontier',
              parent=hashlib.sha256(src.read_bytes()).hexdigest(),
              proof={str(path):hashlib.sha256(path.read_bytes()).hexdigest() for path in
                     [H/name for name in ['rank5b.py','sector.py','support_probe.py','deficits.py','check_deficits.py','run.py']]+
                     [run.SOURCE/name for name in ['deficiency_six_cores.py','anchor105_equation.py']]})
    return meta,narrowed

if __name__=='__main__':
    import sys
    assert __debug__
    if '--check' in sys.argv:prepare(); raise SystemExit
    os.nice(10)
    lock=(H/'rank5.lock').open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    meta,todo=prepare()
    path=H/'rank5b.stack'
    if path.exists():
        seven.stats.clear()
        todo=seven.read_checkpoint(path,meta)
    else:seven.write_checkpoint(path,meta,todo)
    state=json.loads((H/'rank5.json').read_bytes())
    deadline=datetime.fromisoformat('2026-12-12T07:04:00+00:00').timestamp()
    state.update(lane='rank5b',status='running',deadline=deadline,pid=os.getpid())
    def save():
        state.update(nodes=seven.stats['nodes'],stack=len(todo),stats=dict(seven.stats))
        run.publish(state)
    save()
    try:
        while todo and time.time()<deadline:
            todo=seven.tree(11,5,(),pending=todo,max_nodes=10000,two_prime_scan=seven.scan,skip_anchors=True,all_parity_moduli=True)
            seven.write_checkpoint(path,meta,todo)
            save()
        state['status']='paused' if todo else 'complete'
    except BaseException:
        state.update(status='interrupted',error=traceback.format_exc()[-1200:])
        raise
    finally:save()
