"""Exact holes among multiples of h through S, then necessary congruence tests."""
from math import gcd, isqrt
assert __debug__
for m,L in [(315,3),(1155,3),(11385,23),(1301375075,16)]:
    ds=sorted({d for i in range(1,isqrt(m)+1) if m%i==0 for d in (i,m//i)})
    S=sum(ds)
    R=S-m
    h=gcd(S,2*m)
    # Verify [L,R-L] by a dense prefix followed by overlapping translates.
    bits=1
    r=0
    G=4 if L==16 else 2
    for d in ds[:-1]:
        assert d<=r+G
        if r<500:
            bits |= bits<<d
            cut=r+d
        else:
            assert d+2*L<=r+1
        r+=d
    assert cut>=2*L and all(bits>>x&1 for x in range(L,cut-L+1)) and r==R
    def proper(x):
        if not 0<=x<=R:
            return False
        y=min(x,R-x)
        return y>=L or bool(bits>>y&1)
    # Test only the complement of [L,R-L] union [m+L,S-L].
    holes=[]
    for a,b in [(0,L),(R-L,m+L),(S-L,S+1)]:
        for e in range((a//h+1)*h,b,h):
            if not (proper(e) or proper(e-m)):
                holes.append(e)
    # For P < D+2L the scaled proper block overlaps the seed window.
    # For P >= D+2L the single digit P covers each hole e >= P+L.
    assert (m-R+2*L)*G+2*L <= R+1 and 4*R-L>=S
    assert all(R-L<e<m+L for e in holes)
    # gcd(E/h,S/h) = gcd(T,S/h). For P>S the latter is one.
    # S/h even forces E/h odd for every odd tail T.
    A=S//h
    assert A%2==0
    print(m, 'S',S,'D',m-R,'h',h,'A',A,'hole count',len(holes))
    for label,items in [('all',holes),('odd quotient',[e for e in holes if (e//h)%2]),
                        ('unit quotient',[e for e in holes if gcd(e//h,A)==1])]:
        print(label,len(items),items if len(items)<10 else (items[:4],items[-4:]))
    # For P>S, any e in (S,P) is missing. S+h has unit quotient A+1.
    # Find a compatible residue for T when sigma(T) is 0 mod 8.
    C=2*m//h
    t=(-(A+1)*pow(C,-1,8*A))%(8*A)
    assert gcd(t,8*A)==1 and (A+1+C*t)%(8*A)==0
    print('first abstract hole above S',S+h,'T residue',t,'mod',8*A)
