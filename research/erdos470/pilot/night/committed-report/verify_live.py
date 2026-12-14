import json, sqlite3, sys, hashlib, pathlib
from pathlib import Path
import run,variable as v
H=run.HERE
def verify():
    import flint
    meta=json.loads((H/'sources.json').read_text())
    assert sys.version==meta['python'] and flint.__version__==meta['flint']
    for k,d in meta['sha256'].items():assert hashlib.sha256((run.SOURCE/k).read_bytes()).hexdigest()==d,k
    for sector in ('rank5','rank7'):
        row=json.loads((H/(sector+'.stack')).read_text())
        assert row['metadata']==dict(sector=sector,sources=run.seven.source_digests(),root='9+second;next=11;five slots')
        print(sector,row['stats']['nodes'],[(p,r) for p,r,f in row['pending']])
    if (H/'rank5b.stack').exists():
        b=json.loads((H/'rank5b.stack').read_text())
        entry=b['metadata']
        assert entry['sources']==run.seven.source_digests() and entry['sector']=='rank5b'
        assert entry['parent']==hashlib.sha256((H/'rank5.stack').read_bytes()).hexdigest()
        for path,d in entry['proof'].items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==d
        assert all(f[1][2]>=25 for p,r,f in b['pending'])
        print('rank5b',b['stats']['nodes'],len(b['pending']))
    odd=json.loads((H/'oddparts.json').read_text())
    assert odd['source']==meta['sha256']['oddpart_inverse.py'] and 2*odd['stats']['odd parts tested']==odd['through']-10000000
    print(odd['through'],odd['hits'])
    data=list(v.rows())
    base=hashlib.sha256((H/'variable.py').read_bytes()+(H.parent/'sweep.py').read_bytes()+repr(data).encode()).hexdigest()
    for name,table in [('variable','results'),('retry','attempts'),('ceiling','cases'),('widened','cases'),('mixed','cases'),('uniform','cases'),('extras','cases'),('minimum','cases'),('affine315','searches'),('affine1155','searches')]:
        db=sqlite3.connect((H/(name+'.sqlite')).as_uri()+'?mode=ro',uri=True)
        if table=='searches':
            names=['affine_gap_free_tail','affine_gap_search','affine_gap_all_powers','factor_design']
            digest=hashlib.sha256((H/'affine.py').read_bytes()+b''.join((run.SOURCE/(n+'.py')).read_bytes() for n in names)).hexdigest()
            assert db.execute('select count(*) from searches where version!=?',(digest,)).fetchone()[0]==0
        else:
            assert db.execute('select count(*) from '+table+' where digest!=?',(base,)).fetchone()[0]==0
            if table=='cases':
                assert db.execute('select count(*) from cases where version!=?',(hashlib.sha256((H/(name+'.py')).read_bytes()).hexdigest(),)).fetchone()[0]==0
        print(name,db.execute('select count(*) from '+table).fetchone()[0])
        db.close()
if __name__=='__main__':verify()
