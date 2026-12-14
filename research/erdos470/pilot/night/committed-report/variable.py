"""Unbounded two-tail boxes: exact monotone splitting on every open exponent."""
import argparse
from collections import Counter
from datetime import datetime
import fcntl
from functools import lru_cache
import hashlib
import json
from math import prod
import os
from pathlib import Path
import re
import sqlite3
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from sweep import interval, primes_through

LIMIT = 2_000_000
PRIMES = primes_through(LIMIT)
VALID = set(PRIMES)


class Unresolved(Exception):
    pass


def rows():
    with sqlite3.connect(f"file:{HERE.parent}/coverage.sqlite?mode=ro", uri=True) as db:
        for raw, start in db.execute("""
          SELECT substr(target,1,instr(target,'],')-1) AS slots,
                 min(cast(substr(target,instr(target,'],')+2) AS INTEGER))
          FROM boxes WHERE target LIKE '%false%' AND target LIKE '%,2⟩ : Box)%'
          GROUP BY 1 ORDER BY length(slots)-length(replace(slots,'false','')), slots"""):
            f = tuple((int(p),int(e),flag=='false')
                      for p,e,flag in re.findall(r'⟨(\d+),(\d+),(true|false)⟩',raw))
            if len({p for p,e,o in f})!=len(f) or not all(p in VALID and e>=1 for p,e,o in f):
                raise ValueError(raw)
            if raw != '⟨['+','.join(f'⟨{p},{e},{str(not o).lower()}⟩' for p,e,o in f):
                raise ValueError(raw)
            yield f,start


@lru_cache(96)
def seed(f):
    if prod(e+1 for p,e in f)>150000:
        raise Unresolved('large seed')
    result = interval(f)
    if result is None:
        raise Unresolved('no seed')
    return result


@lru_cache(2048)
def bounds(f):
    n = s = den = num = 1
    for p,e,o in f:
        power = p**e
        total = (power*p-1)//(p-1)
        n *= power
        s *= total
        num *= p if o else total
        den *= p-1 if o else power
    return n,s,den,num


def represent(f, k, excess):
    base = f[:k]
    powers = tuple((p,e) for p,e,o in base)
    low,width,gap,bits = seed(powers)
    if excess < low:
        if not (bits >> excess) & 1:
            raise Unresolved('small gap')
        return
    n,s,_,_ = bounds(base)
    scales = 1
    previous = 1
    for p,e,_ in f[k:]:
        if p*gap > width*previous:
            raise Unresolved('layer gap')
        previous *= p**e
        scales *= (p**(e+1)-1)//(p-1)
    if excess > (s-n)*scales-low:
        raise Unresolved('upper gap')


def visit(f, k, start, budget, depth=0):
    budget[0] -= 1
    if budget[0]<0 or depth>100:
        raise Unresolved('budget')
    n,s,den,num = bounds(f)
    if s >= 2*n:
        represent(f,k,s-2*n)
        return
    missing = k+2-len(f)
    if num <= 2*den and missing == 0:
        return
    if missing and num*start**missing <= 2*den*(start-1)**missing:
        return
    if missing == 2 and num < 2*den:
        high = (4*den-1)//(2*den-num)
        if high > LIMIT:
            raise Unresolved('prime ceiling')
        for p in PRIMES:
            if p>high or num*p*p <= 2*den*(p-1)**2:
                return
            if p>=start and n%p:
                visit(f+((p,1,True),),k,p+2,budget,depth+1)
        return
    if missing == 1:
        p,a,_ = f[-1]
        low,width,gap,_ = seed(tuple((r,e) for r,e,o in f[:k]))
        if p*gap>width:
            raise Unresolved('p gap')
        # At the minimum corner all q below first yield E >= low.
        # Such corners represent E, and all larger powers scale the witness.
        first = max(start, (s-low)//(2*n-s)+1)
        if first>start and (first-1)*gap>width*p**a:
            raise Unresolved('q gap')
        start = first
        if num < 2*den:
            high = (2*den-1)//(2*den-num)
            if high < first:
                return
            if high-first<=10:
                for q in range(first|1,high+1,2):
                    if n%q:
                        visit(f+((q,1,True),),k,0,budget,depth+1)
                return
    # Freeze the most uncertain exponent, then increase its minimum in a disjoint sibling.
    options = [(p**(e+1),i) for i,(p,e,o) in enumerate(f) if o]
    if not options:
        raise Unresolved('fixed endpoint')
    _,i = min(options)
    r,e,_ = f[i]
    for choice in ((r,e,False),(r,e+1,True)):
        visit(f[:i]+(choice,)+f[i+1:],k,start,budget,depth+1)


def publish(outcomes, nodes, status, total):
    report = dict(title='Two tails · Variable core powers',status=status,
                  summary=f"{outcomes['covered']:,} of {total:,} source prefixes covered with every marked exponent allowed to grow.",
                  next="Inspect unresolved prefixes and verify the monotone splits.",
                  counts=dict(prefixes=total, processed=sum(outcomes.values()),nodes=nodes,**outcomes))
    dest=HERE.parent/'variable.json'
    with tempfile.NamedTemporaryFile('w',dir=HERE,delete=False) as tmp:
        json.dump(report,tmp)
    Path(tmp.name).replace(dest)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--until',required=True)
    args=parser.parse_args()
    deadline=datetime.fromisoformat(args.until).timestamp()
    os.nice(12)
    lock=(HERE/'variable.lock').open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    data=list(rows())
    digest=hashlib.sha256(Path(__file__).read_bytes()+(HERE.parent/'sweep.py').read_bytes()+repr(data).encode()).hexdigest()
    db=sqlite3.connect(HERE/'variable.sqlite')
    db.execute('CREATE TABLE IF NOT EXISTS results(id INTEGER PRIMARY KEY,digest TEXT,factors TEXT,start INTEGER,result TEXT,nodes INTEGER)')
    outcomes=Counter()
    nodes=0
    for i,d,result,num in db.execute('SELECT id,digest,result,nodes FROM results ORDER BY id'):
        if i!=sum(outcomes.values()) or digest!=d:
            raise ValueError('unmatched prefix or version')
        outcomes[result]+=1
        nodes+=num
    for i in range(sum(outcomes.values()),len(data)):
        if time.time()>=deadline:
            break
        f,start=data[i]
        budget=[100000]
        try:
            visit(f,len(f),start,budget)
            result='covered'
        except Unresolved as e:
            result=str(e)
        cost=100000-budget[0]
        nodes+=cost
        outcomes[result]+=1
        db.execute('INSERT INTO results VALUES (?,?,?,?,?,?)',(i,digest,json.dumps(f),start,result,cost))
        if i%50==0:
            db.commit()
            publish(outcomes,nodes,'running',len(data))
    db.commit()
    db.close()
    publish(outcomes,nodes,'screened' if sum(outcomes.values())==len(data) else 'paused',len(data))


if __name__=='__main__':
    main()
