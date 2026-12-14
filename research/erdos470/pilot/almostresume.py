"""Replay ancestors, skipping closed subtrees before a DFS overflow."""
from pathlib import Path
import hashlib,sys
from flint import fmpz
assert __debug__
src=Path(__file__).with_name('almostcost.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='4d9937b484f085ea95034ae75421e06b148223d9d5487439c65fc266ba5769b6'
src=src.decode()
def replace(a,b):
    global src
    assert src.count(a)==1
    src=src.replace(a,b)
replace('def run(digits,three,cap):','''def run(digits,three,cap,target=1,last_target=None,record=None):
    path=set()
    prefix=1
    for primebase,exponent in sorted(fmpz(target).factor()):
        assert fmpz(primebase).is_prime()
        prefix*=int(primebase)**exponent
        path.add(prefix)
    assert prefix==target
    reached=False''')
replace('        n=x*x','''        nonlocal reached
        if not reached:
            if x==target:
                assert last_target is None or last==last_target
                reached=True
            elif x!=1 and x not in path:
                return
        if reached and record is not None:record.append(x)
        n=x*x''')
replace('    print(digits,three,c,flush=True)','''    assert reached
    if record is None:print(digits,three,c,'including replayed ancestors',len(path),flush=True)''')
ns={'__name__':'checked_resume'}
exec(compile(src,'almostcost-derived','exec'),ns)
run=ns['run']
if __name__=='__main__':
    if len(sys.argv)>1:run(*map(int,sys.argv[1:]))
    else:
        for digits,three in [(100,0),(60,1)]:
            baseline=[]
            run(digits,three,1000000,record=baseline)
            for cap in [1,len(baseline)//3,len(baseline)-1]:
                first=[]
                try:run(digits,three,cap,record=first)
                except OverflowError as e:x,last=e.args[0]
                else:raise AssertionError
                second=[]
                run(digits,three,1000000,x,last,second)
                assert first[:-1]+second==baseline
            print(digits,three,len(baseline),'3 exact split replays')
