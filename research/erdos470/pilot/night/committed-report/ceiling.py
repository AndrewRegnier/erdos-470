"""Second pass on tall two-prime ceilings, leaving the first pass immutable."""
import hashlib, json, math, sqlite3, os, fcntl
from collections import Counter
from functools import lru_cache
import variable as v
import sweep
H=v.HERE
@lru_cache(1)
def primes():
    return sweep.primes_through(15_000_000)

def prove(f,start,stats,budget,depth=0):
    n,s,d,u=v.bounds(f)
    stats['splits visited']+=1
    if depth>100 or stats['splits visited']>100000:
        raise v.Unresolved('split budget')
    if s>=2*n or u*start**2<=2*d*(start-1)**2 or (u<2*d and (4*d-1)//(2*d-u)<=v.LIMIT):
        return v.visit(f,len(f),start,budget)
    if u<2*d:
        slots=tuple((p,e) for p,e,o in f)
        low,width,gap,bits=v.seed(slots)
        high=(4*d-1)//(2*d-u)
        h=math.gcd(2*n,v.bounds(tuple(t for t in f if not t[2]))[1])
        # Frozen factors divide every sigma. Minima only need a fresh seed
        # at changed corners, so apply this shortcut to fully fixed slots.
        if not any(o for p,e,o in f):
            if high*gap<=width and h*width>=2*n*gap and all(bits>>e&1 for e in range(0,low,h)):
                stats['gcd shortcuts']+=1
                stats['largest skipped ceiling']=max(stats['largest skipped ceiling'], high)
                return
            if high>15_000_000:raise v.Unresolved('large fixed ceiling')
            result=sweep.screen(n,s,slots,start,primes(),stats)
            if result!='covered':raise v.Unresolved(result)
            stats['fixed screens']+=1
            return
    _,i=min((p**(a+1),i) for i,(p,a,o) in enumerate(f) if o)
    p,a,_=f[i]
    for child in ((p,a,False),(p,a+1,True)):
        prove(f[:i]+(child,)+f[i+1:],start,stats,budget,depth+1)

def main():
    os.nice(12)
    lock=(H/'ceiling.lock').open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    data=list(v.rows())
    digest=hashlib.sha256((H/'variable.py').read_bytes()+(H.parent/'sweep.py').read_bytes()+repr(data).encode()).hexdigest()
    src=sqlite3.connect(f'file:{H}/variable.sqlite?mode=ro',uri=True)
    src.execute("ATTACH DATABASE ? AS more",(f'file:{H}/retry.sqlite?mode=ro',))
    rows=src.execute("""select id,digest from results where result='prime ceiling'
        union select id,digest from more.attempts where result='prime ceiling' order by id""").fetchall()
    out=sqlite3.connect(H/'ceiling.sqlite')
    out.execute('CREATE TABLE IF NOT EXISTS cases(id INTEGER,digest TEXT,version TEXT,result TEXT,stats TEXT,PRIMARY KEY(id,digest,version))')
    version=hashlib.sha256((H/'ceiling.py').read_bytes()).hexdigest()
    for i,signed in rows:
        if signed!=digest: raise ValueError('source mismatch')
        if out.execute('select 1 from cases where id=? and digest=? and version=?',(i,digest,version)).fetchone():continue
        stats=Counter()
        budget=[10_000_000]
        try:
            prove(*data[i],stats,budget)
            result='covered'
        except v.Unresolved as exc:result=str(exc)
        stats['ordinary nodes']=10_000_000-budget[0]
        with out:out.execute('insert into cases values(?,?,?,?,?)',(i,digest,version,result,json.dumps(stats)))
        print(i,result,dict(stats),flush=True)
if __name__=='__main__':main()
