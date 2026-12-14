"""Offline file checks and independent direct verification of the finite controls."""
from pathlib import Path
from math import gcd,prod,isqrt,lcm,log
from hashlib import sha256
from flint import fmpz
import json
assert __debug__
def rows(name,ext='cpp',suffix='log'):
    source=Path(name+'.'+ext)
    lines=Path(name+'.'+suffix).read_text().splitlines()
    assert lines[0]==sha256(source.read_bytes()).hexdigest()+'  '+source.name
    return lines[1:]
for name in ('cores202','replay202'):
    out=rows(name)
    assert sorted(t.split()[:2] for t in out[:2])==[['D4','5'],['D5','9']]
    assert out[2].startswith('complete ') and '10000000000000000' in out[2] and 'hits 2' in out[2]
V,p,q,r=map(int,rows('residues202')[0].split()[1::2])
assert all(fmpz(t).is_prime() for t in (p,q,r))
k=p*q*r;S=(p+1)*(q+1)*(r+1)
assert (V-2)*(S-k)==2*k-1 and V<p<q<r and 2*p<3*V
assert V%4==k%4==1 and gcd(S,V*k)==gcd(k,V-2)==1
assert 2*V-sum(d for d in range(1,V+1) if V%d==0)==10026
print('spurious equation solution',V,p,q,r)
def test(N,divs):
    assert max(divs)==N and len(divs)==len(set(divs))
    # Lower-digit totals in decreasing complementary order.
    s=0; G=0;E=sum(divs)-2*N
    for v in divs[:-1]:
        G=max(G,v-s)
        if v+E>s:last=N//v
        s+=v
    assert G==2
    if E<0:
        assert -E>=2
        X=2*len(divs)*isqrt(N)
        Z=[d for d in divs if d<=X]
        z=max(Z)
        assert lcm(*Z)==N and 3*z>=X
        slack=2*N-sum(N//d for d in Z)-N//z
        assert 0<slack<10*isqrt(N)
        print('deficient',N.bit_length(),z.bit_length(),slack*1000//isqrt(N))
        return
    assert E>=23
    assert lcm(*(d for d in divs if d<=last))==N
    return last
for file in ('twins202','control202'):
    lines=rows(file,'py','raw')
    data=json.loads(lines[0]); n=0
    ds=[1,3,5,9,11,15,33,45,55,99,165,495]
    if file=='twins202':assert data==json.loads(Path('twins202.json').read_text())
    for i,row in enumerate(data):
        assert all(fmpz(t).is_prime() for t in row)
        if len(row)==3:
            p,a,b=row
            ds=sorted(ds+[t*p for t in ds])
            assert test(ds[-1]*b,sorted(ds+[t*b for t in ds])) is None
        else:
            a,p=row
            if not i:
                ds=sorted(ds+[t*p for t in ds]);continue
        N=a*ds[-1]
        dig=sorted(ds+[t*a for t in ds])
        K=test(N,dig)
        c=lines[n+1+(file=='control202')].split()
        assert int(c[0])==i and int(c[1])==N.bit_length() and float(c[3])==round(log(N)/log(K),6)
        if file=='control202':ds=sorted(ds+[t*p for t in ds])
        n+=1
    print(file,n,'crossings independently recomputed')
    assert n==(14 if file=='twins202' else 9)
