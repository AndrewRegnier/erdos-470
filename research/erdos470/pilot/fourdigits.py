"""Check the four-layer construction with artificial prefix sums and holes."""
from collections import Counter
from flint import fmpz, fmpz_mpoly_ctx
assert __debug__
p,q,d,E,L=fmpz_mpoly_ctx.get(('p','q','d','E','L')).gens()
u=d*p-E
s=u-d
G=p**3+p**2+p+1
B=p**4+G
C=d*q-u
D=E*G+d
F=L*G-C
assert D==u*p**4-s*B
assert F-(u*p**4-D*q)==(L-u*(p-1)+E*q)*G
assert (u*p**4-D*q)*(q+1)-D==s*B*(q*q+q+1)-u*p**4*q*q
assert u*(p-1)-L==d*p*p-(d+E)*p+E-L
print("four identities passed")
def test(p,d,E,L):
    u=d*p-E
    s=u-d
    q,r=divmod(u*(p-1)-L,E)
    if u%4!=2 or r or not fmpz(q).is_prime():return False
    B=(p**5-1)//(p-1)
    S=q*q+q+1
    e=s*B*S-u*p**4*q*q
    if not 0<e<s*min(B,S):return False
    assert 10*e>9*q*p**3 and 2*q*E>d*p*p
    H=p//(100*(d+E))
    # Reserve an independent q digit at each of the first two stages.
    original=e
    prefix=0
    holes=set(range(H))
    for i in range(2):
        for b in range((p+7)//8,p//4+1):
            x=(e-q*b)%p
            if x<=s and b not in holes and x not in holes:break
        else:raise AssertionError
        prefix+=p**i*(x+q*b)
        e=(e-x-q*b)//p
    rows=[]
    for b in range((p+7)//8,p//4+1):
        z,t=divmod(e-q*b,p*p)
        y,x=divmod(t,p)
        assert 0<=z<=s and prefix+p*p*(x+p*y+p*p*z+q*b)==original
        rows.append((b,x,y,z))
    counts=[Counter(col) for col in zip(*rows)]
    assert [max(c.values()) for c in counts[:2]]==[1,1]
    assert max(counts[2].values())<=d+2*E
    assert max(counts[3].values())<=1+2*E//d
    H=p//(100*(d+E))
    costs=sum(counts,Counter())
    targeted={x for x,_ in costs.most_common(H)}
    assert any(all(x<=s and x not in holes for x in row) for row in rows)
    survivors=sum(all(x<=s and x not in targeted for x in row) for row in rows)
    assert survivors>p//20
    print(p,d,E,L,q,H,len(rows),survivors)
    return True
for d in (3,5,7,9):
    done=0
    for p in range(30001,200001,2):
        if not fmpz(p).is_prime():continue
        for E in range(2,11):
            if p<1000*(d*d+E*E):continue
            for L in range(1,E):
                done+=test(p,d,E,L)
        if done>=2:break
    assert done
from math import gcd,isqrt
def feasible(d,E,L):
    disc=(d-E)**2+4*d*L
    if isqrt(disc)**2==disc:return False
    squares={x*x%(4*E) for x in range(4*E)}
    for r in range(1,8*E,2):
        if gcd(r,8*E)>1:continue
        u=d*r-E
        if u%4!=2 or (u*(r-1)-L)%(2*E)!=E:continue
        if d%2 and u//2%(4*E) not in squares:continue
        return True
    return False
for d in range(1,13):
    pairs=[(E,L) for E in range(2,d*d+1) for L in range(1,min(E,1+d*d//E)) if feasible(d,E,L)]
    print('deficiency',d,pairs)
    if d in (1,2,3,4,6,8):assert not pairs
