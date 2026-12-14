"""Reuse both period engines for S-p=y². Assertions required."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import isqrt,prod
assert __debug__

def change(src, edits):
    for a,b in edits:
        assert src.count(a)==1
        src=src.replace(a,b)
    return src

def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

mask=change(Path('openroute.cpp').read_text(),[
 ('2*i*i%r','i*i%r'), ('S+2*r-2*z','S+r-z'), ('2*i*i+2*z','i*i+z'),
 ('&&(p%8==1||p%8==7)',''),
 ("if(!active.empty())cout<<p<<' '<<active.size()<<' '<<active[0]<<endl;",'''assert(find(active.begin(),active.end(),1)!=active.end());
        for(int k:active)cout<<"2 2 "<<p<<" 1 "<<k<<" "<<k<<"\\n";'''),
 ('return counts.back()!=0;', 'return 0;')])
lift=change(Path('cyclelift.cpp').read_text(),[
 ('J%2&&J>0','J==2&&E==2'),
 ('if(h>16)','if(h!=1 && !(p==3 && (h==3||h==360361)))'),
 ('I step=pw(z,2*L,r);','''bool half=(p==3 && k==360361);
    if(half && L%((r-1)/t))continue;
    I step=pw(z,half?L:2*L,r);'''),
 ('I u=v*pw(z,2*k+E%2,r)%r;', 'I u=v*pw(z,half?2:2*k+E%2,r)%r;')])
# 2J*S - 2E*p = 4(S-p), equivalent at all odd test primes.
L=720720
N=100000
with TemporaryDirectory() as td:
    def compile_engine(name,src):
        binary=Path(td)/name
        run(['c++','-std=c++17','-O3','-x','c++','-','-o',binary],input=src,text=True,check=True)
        return binary
    data=run([compile_engine('mask',mask),str(N)],text=True,capture_output=True,check=True).stdout
    lines=run([compile_engine('lift',lift)],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(lines)==len(data.splitlines())
    special=[]
    seen=[]
    sizes=[]
    for inp,out in zip(data.splitlines(),lines):
        E,J,p,c,k,last=map(int,inp.split())
        a,b,x,*hits=out.split()
        assert (int(a),int(b),int(x))==(E,J,p)
        if k!=1 and (p,k) not in [(3,3),(3,360361)]:
            assert not hits
            continue
        assert hits[0]==':'+str(k)
        ts=list(map(int,hits[1:]))
        assert len(ts)==len(set(ts)) and all(prime(t) and L%t for t in ts)
        sizes.append((L if k==360361 else 2*L)*prod(ts))
        assert sizes[-1]>10**83
        if k==1: seen.append(p)
        else: special.append((p,k))
    assert special==[(3,3),(3,360361)]
    assert (3**6-1)//2-3==19**2
    assert (1+19+19**2)%3==0 and (1+19+19**2+19**3)%4==0
    ds=[1,9,27,81,243,361]
    assert sum(ds)==2*361 and len(set(ds))==len(ds)
    assert all((3**5*19**4)%d==0 for d in ds)
    print('extra classes',special,'representation',ds)
    assert seen==[p for p in range(3,N+1,2) if prime(p)]
    print('primes',len(seen),'classes',len(lines),'minimum period',min(sizes))
