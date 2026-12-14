"""Disjoint resolution of 45286 by a fixed-core support lemma and two residual boxes."""
import variable as v
import fcntl,os,sqlite3,json,hashlib
from math import gcd
H=v.HERE
os.nice(12)
lock=(H/'mixed.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
data=list(v.rows())
digest=hashlib.sha256((H/'variable.py').read_bytes()+(H.parent/'sweep.py').read_bytes()+repr(data).encode()).hexdigest()
original=sqlite3.connect((H/'variable.sqlite').as_uri()+'?mode=ro',uri=True)
assert __debug__ and original.execute('select digest from results where id=45286').fetchone()==(digest,)
f,z=data[45286]
assert f==((3,2,False),(5,4,False),(11,2,True),(163,1,True),(853,1,True)) and z==855
out=sqlite3.connect(H/'mixed.sqlite')
out.execute('create table if not exists cases(id integer,digest text,version text,result text,nodes integer,primary key(id,digest,version))')
version=hashlib.sha256((H/'mixed.py').read_bytes()).hexdigest()
if out.execute('select 1 from cases where id=45286 and digest=? and version=?',(digest,version)).fetchone():raise SystemExit
for a in (3,4,5):
    core=f[:2]+((11,a,False),)
    n,s,_,_=v.bounds(core)
    l,w,g,bits=v.seed(tuple((p,e) for p,e,o in core))
    h=gcd(2*n,s)
    assert 2*n>s and 2*s>=3*n+l and h>=l and h*w>=2*n*g*4
    print(a,h,h*w//(2*n*g),flush=True)
for b,c in ((1,2),(2,1)):
    corner=f[:2]+((11,6,False),(163,b,False),(853,c,False))
    n,s,_,_=v.bounds(corner)
    assert s>=2*n
    v.represent(corner,len(corner),s-2*n)
v.LIMIT=2400000
v.PRIMES=v.primes_through(v.LIMIT)
cost=0
for core in (f[:2]+((11,2,False),)+f[3:],f[:2]+((11,6,True),(163,1,False),(853,1,False))):
    budget=[100000000]
    v.visit(core,len(core),z,budget)
    cost+=100000000-budget[0]
    print('passed',core,cost,flush=True)
with out:out.execute('insert into cases values(45286,?,?,?,?)',(digest,version,'covered',cost))
