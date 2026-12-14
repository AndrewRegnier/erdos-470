"""Run variable.visit with a larger prime sieve and budget on explicit unresolved IDs."""
import sqlite3,hashlib,sys,os,fcntl
import variable as v
H=v.HERE
os.nice(12)
lock=(H/'widened.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
data=list(v.rows())
digest=hashlib.sha256((H/'variable.py').read_bytes()+(H.parent/'sweep.py').read_bytes()+repr(data).encode()).hexdigest()
orig=sqlite3.connect(f'file:{H}/variable.sqlite?mode=ro',uri=True)
db=sqlite3.connect(H/'widened.sqlite')
db.execute('create table if not exists cases(id integer,digest text,version text,result text,nodes integer,primary key(id,digest,version))')
version=hashlib.sha256((H/'widened.py').read_bytes()).hexdigest()
v.LIMIT=8_000_000
v.PRIMES=v.primes_through(v.LIMIT)
for i in map(int,sys.argv[1:]):
    if not orig.execute("select 1 from results where id=? and digest=? and result!='covered'",(i,digest)).fetchone():raise ValueError(i)
    if db.execute("select 1 from cases where id=? and digest=? and version=?",(i,digest,version)).fetchone():continue
    f,start=data[i]
    budget=[150_000_000]
    try:
        v.visit(f,len(f),start,budget)
        result='covered'
    except v.Unresolved as exc:result=str(exc)
    cost=150_000_000-budget[0]
    with db: db.execute('insert into cases values(?,?,?,?,?)',(i,digest,version,result,cost))
    print(i,result,cost,flush=True)
