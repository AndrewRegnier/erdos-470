"""Exact witness for the constrained unit-fraction transfer."""
from math import isqrt
assert __debug__
def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def least_residues(ds,q):
    paths={0:()}
    for d in ds:
        for a,v in list(paths.items()):
            b=(a+d)%q
            if b not in paths or sum(paths[b])>sum(v)+d:
                paths[b]=v+(d,)
    return paths

m,q=1995,13
n=m*q
D=divisors(n)
E=sum(D)-2*n
assert E>0 and all(sum(divisors(d))<2*d for d in D[:-1])
base=divisors(m)
atoms=[1,3,5,7,15,19,21,35]
assert set(atoms)<=set(base) and len(set(d%q for d in atoms))==len(atoms)
assert len(atoms)**2>4*q-3 and all(d%q for d in atoms)
paths=least_residues(atoms,q)
assert len(paths)==q
L=max(map(sum,paths.values()))
sums={0:()}
for x in base[:-1]:
    sums.update({a+x:v+(x,) for a,v in sums.items()})
assert E not in sums and E-m not in sums
a,b=144,145
assert all(y in sums for y in range(a,b+1))
lo,hi=q*(a-1)+L+1,q*(b+1)-1
assert lo<=E<=hi
for e in range(lo,hi+1):
    row=paths[e%q]
    v=(e-sum(row))//q
    cert=row+tuple(q*d for d in sums[v])
    assert a<=v<=b and len(set(cert))==len(cert) and set(cert)<=set(D[:-1]) and sum(cert)==e
    if e==E:
        assert sum(set(D[:-1])-set(cert))==n
        print('N',n,'excess',e,'represented by',sorted(cert))
print('residue cost',L,'lifted interval',lo,hi)
