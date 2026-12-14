"""Reuse a certified minimum interval for an entire upward exponent box."""
import variable as v
from itertools import product
from math import prod
import sqlite3,json,hashlib,os,fcntl,sys
from functools import lru_cache
H=v.HERE
ordinary=v.seed
def seed_box(f):
    minimum=tuple((p,a) for p,a,o in f)
    L,W,G,bits=ordinary(minimum)
    n=prod(p**a for p,a in minimum)
    for p,a,o in f:
        if not o:continue
        ds=sorted(prod(row) for row in product(*[[q**k for k in range(e+1)] for q,e in minimum if q!=p]))
        m=ds.pop()
        T=gap=0
        for x in ds:
            gap=max(gap,x-T)
            T+=x
        if 2*T<m or W<p**(a+1)*gap or W+p**(a+1)*T<n:
            raise v.Unresolved('cofactor gap')
    @lru_cache(4096)
    def lifted(powers):
        if len(powers)!=len(f) or any(q!=p or e<a or (e>a and not o) for (p,a,o),(q,e) in zip(f,powers)):
            raise RuntimeError('changed support')
        return L,W*prod(p**(e-a) for (p,a,o),(q,e) in zip(f,powers)),G,bits
    return lifted
def main():
    os.nice(12)
    lock=(H/'uniform.lock').open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    data=list(v.rows())
    digest=hashlib.sha256((H/'variable.py').read_bytes()+(H.parent/'sweep.py').read_bytes()+repr(data).encode()).hexdigest()
    src=sqlite3.connect((H/'variable.sqlite').as_uri()+'?mode=ro',uri=True)
    db=sqlite3.connect(H/'uniform.sqlite')
    db.execute('create table if not exists cases(id integer,digest text,version text,result text,nodes integer,primary key(id,digest,version))')
    version=hashlib.sha256((H/'uniform.py').read_bytes()).hexdigest()
    for i,signed in src.execute("select id,digest from results where result='large seed' order by id").fetchall():
        if signed!=digest:raise ValueError(i)
        if db.execute('select 1 from cases where id=? and digest=? and version=?',(i,digest,version)).fetchone():continue
        f,z=data[i]
        budget=[10000000]
        try:
            v.seed=seed_box(f)
            v.visit(f,len(f),z,budget)
            result='covered'
        except v.Unresolved as exc:result=str(exc)
        finally:v.seed=ordinary
        cost=10000000-budget[0]
        with db:db.execute('insert into cases values(?,?,?,?,?)',(i,digest,version,result,cost))
        print(i,result,cost,flush=True)
if __name__=='__main__':main()
