from pathlib import Path
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
from math import gcd,prod
from ast import literal_eval
assert __debug__
for f in ['fringe211','threshold211','seedless211']:
    assert Path(f+'.log').read_text().split()[0]==sha256(Path(f+'.py').read_bytes()).hexdigest()
def sig(p,k):return sum(p**i for i in range(k+1))
for mod in [3,5,7,8,9]:
    X={10*i*i%mod for i in range(mod) if (mod not in (7,8) or gcd(i,mod)==1) and (mod not in (3,9) or i%3==0)}
    found=set()
    for x,p,q,r in product(X,*[[j for j in range(mod) if gcd(j,mod)==1]]*3):
        A=(x-1)*sig(p,2);y=x*p*p
        if (A*q*r-y*(q-1)*(r-1)-1)%mod:continue
        if (A*sig(q,4)*sig(r,6)-y*q**4*r**6+1)%mod:continue
        found.add((x,p,q,r))
        if mod==9:assert q==(p+3)%9 and r==(3-p)%9
        if mod==5:assert (q,r) in [(3,1),(4,2),(4,3)] and sig(p,2)%5 in [2,3]
        if mod==8:assert q==7 and (p+r+2)%8==0
    assert found
    if mod==7:assert found=={(3,5,3,5),(5,6,6,3),(6,1,5,6),(5,1,1,3),(3,1,1,6),(6,1,3,2)}
    print('saturation residues',mod,len(found))
assert F(2,5)**4/(F(1999,10000)**2*F(2,5)*F(9999,10000))<F(161,100)
lines=Path('seedless211.log').read_text().splitlines()
for i in [1,3]:
    n=int(lines[i].split()[0]);digits=literal_eval(lines[i+1].split('certificate ')[1])
    factors=literal_eval(lines[i].split(' ',1)[1].split(' E')[0])
    assert prod(p**a for p,a in factors)==n and len(set(digits))==len(digits)
    assert all(d<n and n%d==0 for d in digits)
    S=prod(sig(p,a) for p,a in factors)
    assert S>2*n and sum(digits)==S-2*n
    for p,a in factors:assert 51*(S//sig(p,a)*sig(p,a-1))<100*(n//p)
    print('seedless verified',n)
log=Path('lean211.log').read_text()
assert not any(x in log for x in ('sorry','warning','error'))
for key in ['Weighted211.automatic','Harmonic211.harmonic','Fringe211.fringe']:
    assert "'"+key+"' depends on axioms: [propext, Classical.choice, Quot.sound]" in log
print('checks passed')
