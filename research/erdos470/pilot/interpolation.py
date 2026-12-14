"""Finite controls, not a proof of the asymptotic estimates."""
from math import prod, gcd, factorial
from itertools import combinations, permutations
from flint import fmpz_mat

def check(c, lengths, B):
    k = len(lengths)//2
    A, H = max(lengths), max(lengths)-min(lengths)
    P = [(c<<a)-1 for a in lengths]
    assert all(gcd(p,r)==1 for p,r in combinations(P,2))
    q,j = zip(*(divmod(B,a) for a in lengths))
    J,Q = max(j),min(q)
    assert all(abs(u-v)>2*k*k*H for u,v in combinations(j,2))
    n = prod(P)
    t = pow(2,-B,n)
    d = 1
    X,T,D = c<<A,t<<J,d*c**Q
    xs = [1<<(A-a) for a in lengths]
    ys = [c**(u-Q)<<(J-v) for u,v in zip(q,j)]
    def row(x,r,s):
        return [z*x**i for z in (r,s) for i in range(k)]
    rows=[row(x,1,y) for x,y in zip(xs,ys)]
    F=fmpz_mat(rows)
    det=int(F.det())
    assert det
    cost = [[(z&-z).bit_length()-1 for z in r] for r in rows]
    vals=[sum(cost[i][v] for i,v in enumerate(perm)) for perm in permutations(range(2*k))]
    assert vals.count(min(vals))==1 and abs(det)&-abs(det)==1<<min(vals)
    M=max(ys)*(1<<((k-1)*H))
    bound=factorial(2*k)*M**(2*k-1)*X**(k-1)*max(D,T)
    entries=[]
    for i,p in enumerate(P):
        assert (T-D*ys[i])%p==0 and (X-xs[i])%p==0
        R=rows[:i]+rows[i+1:]
        z=sum((-1)**(i+l)*b*int(fmpz_mat([v[:l]+v[l+1:] for v in R]).det())
              for l,b in enumerate(row(X,D,T)))
        assert z%(n//p)==0 and abs(z)<=bound
        entries.append(z)
    assert any(entries) and min(n//p for p in P)<=bound
    return len(set(q))>1

cases=changes=0
for k in (1,2,3,4):
    H=2*k-1
    # Shared factors divide 2^h-1 for some h <= H.
    c0=prod((1<<h)-1 for h in range(1,H+1))
    a=20*k**4
    for c in (c0,3*c0,5*c0):
        for m in (0,1,3):
            B=m*a*a+(2*k*k*H+H*H*m+5)*(a+H)
            changes+=check(c,range(a,a+2*k),B)
            cases+=1
print('matrix cases',cases,'with changing quotients',changes)
# Check the normalized difference and derivative estimates by cross multiplication.
pairs=0
for B in (931, 4021, 14301, 155533):
    for a in range(20,450):
        for h in range(1,15):
            u,v=divmod(B,a)
            r,s=divmod(B,a+h)
            assert abs(B*h-(u-r)*a*(a+h)) <= (abs(v-s)+h)*(a+h)
            assert (2*a+h)*(a+h)>=a*a
            pairs+=1
print('difference controls',pairs)
