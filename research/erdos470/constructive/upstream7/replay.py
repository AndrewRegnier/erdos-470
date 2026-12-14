"""Commands: inventory, smoke, one INDEX, verify. No implicit full run."""
import hashlib, json, platform, sys, os
from pathlib import Path
import flint
from solver import *
assert __debug__
here=Path(__file__).resolve().parent
jobs=sorted(cases());keys=[x[0] for x in jobs]
assert len(keys)==len(set(keys))==351
assert Counter(k[0] for k in keys)==dict(def5=50,pos5=61,fresh22=1,signed7=207,new7=32)
def digest(f):return hashlib.sha256((here/f).read_bytes()).hexdigest()
def metadata():
    return dict(solver=digest('solver.py'),driver=digest('replay.py'),python=platform.python_version(),
                flint=flint.__version__,inventory=hashlib.sha256(repr(jobs).encode()).hexdigest())
def verify(path,i):
    data=json.loads(path.read_bytes())
    assert data['meta']==metadata() and data['key']==list(keys[i])
    assert data['result'][0]=='complete' and data['result'][1]['nodes']>0
    return data['result'][2]
def one(i):
    assert 0<=i<len(jobs)
    dst=here/'results';dst.mkdir(exist_ok=True)
    f=dst/f'{i}.json'
    if f.exists():return verify(f,i)
    tmp=f.with_suffix('.partial')
    meta=metadata()
    with tmp.open('x') as out:
        result=solve(jobs[i])
        assert meta==metadata() and result[0]=='complete'
        json.dump(dict(meta=meta,key=keys[i],result=result),out)
        out.flush();os.fsync(out.fileno())
    verify(tmp,i)
    tmp.rename(f)
    return result[2]
def controls():
    # Positive/negative final-prime and open-power controls at exact equality.
    tests=0
    for p in (11,13,17,19,23,29,31):
        for a in range(2,7):
            for b in (2,4):
                n=3**a*5**b*p**2;s=geom(3,a)*geom(5,b)*geom(p,2)
                if s>=2*n:continue
                for q in (37,41,47,71):
                    for r in (73,89,101):
                        for i in (1,2,3):
                            for j in (1,2,3):
                                e=s*geom(q,i)*geom(r,j)-2*n*q**i*r**j
                                if e<=0 or e>=s or s*(q+1)>=2*n*q:continue
                                assert possible_pair(n,s,s,n,q,e,e%2)
                                assert possible_pair(n,s,3*5*p,2*4*(p-1),q,e,e%2)
                                tests+=1
    synthetic=Counter()
    # Pick the integer immediately above the exact critical index.
    # These artificial minima need only satisfy the endpoint inequalities.
    for q in (11,17,29,47,79):
        for r in (83,97,127,151):
            for i in range(1,6):
                for j in range(1,6):
                    X=q**i*r**j;H=geom(q,i)*geom(r,j)
                    n=10**24+1;s=2*n*X//H+1
                    e=s*H-2*n*X
                    assert 0<e<s and s*geom(q,i)<2*n*q**i
                    for square in ([False,True] if i%2==j%2==0 else [False]):
                        assert possible_pair(n,s,s,n,q,e,square)
                        assert possible_pair(n,s,s+1,n,q,e,square)
                        synthetic[(min(i,2),min(j,2),square)]+=1
    assert tests and len(synthetic)==5
    for p in (11,13,17,19,23):
        for a in (1,2,3):
            n=9*25*p**a;d=2*n-13*31*geom(p,a)
            assert d>0
            try:solve((('def5',3,0,0,-d),[(3,2),(5,2)],[11]))
            except ArithmeticError:pass
            else:raise AssertionError(('missed',n))
    print('pair controls',tests,'artificial cases',sum(synthetic.values()),'negative controls',15)
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='inventory':
        print(metadata())
        for i,(key,root,floors) in enumerate(jobs):print(i,*key,root,floors)
    elif cmd=='smoke':
        controls()
        for lane in ('def5','pos5','fresh22','signed7','new7'):
            choices=[i for i,k in enumerate(keys) if k[0]==lane]
            t=0;cnt=Counter();done=0
            for i in choices:
                status,a,b=solve(jobs[i],cap=2000)
                cnt.update(a);t+=b;done+=status=='complete'
            print(lane,len(choices),done,dict(cnt),round(t,5),flush=True)
    elif cmd=='one':print(one(int(sys.argv[2])))
    elif cmd=='verify':
        dst=here/'results'
        assert set(dst.iterdir())=={dst/f'{i}.json' for i in range(len(jobs))}
        print(len(jobs),'verified',sum(verify(dst/f'{i}.json',i) for i in range(len(jobs))),'cpu seconds')
    else:raise ValueError(cmd)
