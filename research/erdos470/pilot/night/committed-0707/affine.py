"""Checkpoint each disjoint affine gap shift and near support."""
from contextlib import redirect_stdout
from datetime import datetime
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import ast,fcntl,io,json,os,re,sqlite3,sys,tempfile,time
H=Path(__file__).resolve().parent
R=H.parent.parent
sys.path.insert(0,str(R))
import affine_gap_free_tail as solver

def run(m,size,deadline):
    assert m in (315,1155) and size==6 and __debug__
    os.nice(12)
    key=f'affine{m}'
    lock=(H/(key+'.lock')).open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    names=['affine_gap_free_tail','affine_gap_search','affine_gap_all_powers','factor_design']
    digest=sha256(Path(__file__).read_bytes()+b''.join((R/(n+'.py')).read_bytes() for n in names)).hexdigest()
    db=sqlite3.connect(H/(key+'.sqlite'))
    db.execute('create table if not exists searches(s integer,near text,version text,boxes integer,hits text,primary key(s,near))')
    groups=[]
    for s in range(12,size*m//3-m+3,12):
        near=[m+s+c for c in solver.OFFSETS if solver.prime(m+s+c)]
        for k in range(len(near)+1):
            groups.extend((s,ps) for ps in combinations(near,k))
    # Explore larger shifts first, where the admissible interval is shorter.
    groups.reverse()
    done=nodes=0
    hits=[]
    for s,ps in groups:
        row=db.execute('select version,boxes,hits from searches where s=? and near=?',(s,str(ps))).fetchone()
        if not row:
            if time.time()>=deadline:break
            print('starting',s,ps,flush=True)
            f=io.StringIO()
            with redirect_stdout(f):solver.scan(m,size,[(2*m+s,ps)])
            found=re.fullmatch(r"finished (\d+) (\d+) (\{.*\}) hits (\[.*\])\s*",f.getvalue())
            assert found and int(found[1])==m and int(found[2])==size
            row=(digest,ast.literal_eval(found[3])['boxes'],found[4])
            with db:db.execute('insert into searches values (?,?,?,?,?)',(s,str(ps),*row))
        assert row[0]==digest
        done+=1
        nodes+=row[1]
        hits.extend(ast.literal_eval(row[2]))
        report=dict(title=f'Affine gaps · {m} and six new primes',status='screened' if done==len(groups) else 'running',
          summary=f'{done} of {len(groups)} shift and support choices checked. {len(hits)} exact hits.',
          next='Verify every hit against the divisor-sum equation and the gap criterion.' if hits else 'Check the complete support partition and exponent splits.',
          counts=dict(groups=len(groups),completed=done,boxes=nodes,hits=len(hits)))
        with tempfile.NamedTemporaryFile('w',dir=H,delete=False) as tmp:json.dump(report,tmp)
        Path(tmp.name).replace(H.parent/(key+'.json'))
        if hits:break
    print(done,len(groups),nodes,hits,flush=True)
if __name__=='__main__':run(int(sys.argv[1]),6,datetime.fromisoformat(sys.argv[2]).timestamp())
