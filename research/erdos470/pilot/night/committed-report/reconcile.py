"""Read-only snapshot of completed work. Use with project Python, assertions on."""
from verify_live import verify,H
import ast,json,sqlite3,itertools,math
from collections import Counter
from datetime import datetime,timezone

def db(name):
    return sqlite3.connect((H/(name+'.sqlite')).as_uri()+'?mode=ro',uri=True)
def snapshot():
    assert __debug__
    verify()
    print(datetime.now(timezone.utc).isoformat())
    for stem in ('rank5b','rank7','oddparts'):
        row=json.loads((H/(stem+'.json')).read_text())
        print(stem,row['status'],datetime.fromtimestamp(row['updated'],timezone.utc).isoformat(),
              row.get('nodes',row['stats'].get('odd parts tested')),row.get('stack',row.get('hits')))
    for m in (315,1155):
        groups=set()
        for s in range(12,m+2,12):
            ps=[p for p in [m+s+d for d in (-2,2,4,8)] if all(p%j for j in range(2,math.isqrt(p)+1))]
            for flags in itertools.product([0,1],repeat=len(ps)):
                groups.add((s,tuple(p for p,t in zip(ps,flags) if t)))
        rows=db('affine'+str(m)).execute('select s,near,boxes,hits from searches').fetchall()
        seen={(s,ast.literal_eval(t)) for s,t,b,h in rows}
        assert seen<=groups and len(seen)==len(rows) and all(b>0 for s,t,b,h in rows)
        hits=[x for s,t,b,h in rows for x in ast.literal_eval(h)]
        print(m,'groups',len(seen),'of',len(groups),'boxes',sum(b for s,t,b,h in rows),'hits',hits)
    orig=dict(db('variable').execute('select id,result from results'))
    assert set(orig)==set(range(len(orig)))
    successes=set()
    for name in ('retry','ceiling','widened','mixed','uniform','extras','minimum'):
        table='attempts' if name=='retry' else 'cases'
        successes.update(i for (i,) in db(name).execute("select id from "+table+" where result='covered'") if i in orig)
    assert all(orig[i]!='covered' for i in successes)
    print('processed',len(orig),'recovered',len(successes),'net',Counter('covered' if i in successes else result for i,result in orig.items()))
if __name__=='__main__':snapshot()
