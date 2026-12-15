"""Finite controls for the residue progression bridge. Run with assertions enabled."""
from math import isqrt
assert __debug__
def digits(m):
    return [t for t in range(1,m+1) if m%t==0]
def bitset(ds):
    w=1
    for d in ds:
        w|=w<<d
    return w
def prime(p):
    return p>=2 and all(p%t for t in range(2,isqrt(p)+1))
def ceildiv(a,b):
    return -((-a)//b)
for m in (315,1155):
    ds=digits(m)
    S=sum(ds)
    R=S-m
    assert R==m-6
    w=bitset(ds[:-1])
    assert [d for d in range(R+1) if not w>>d&1]==[2,R-2]
    u=bitset(ds)
    H={d for d in range(S+1) if not u>>d&1}
    assert H=={2,m-8,m-5,m-4,m-3,m-2,m-1,m+2,S-2}
    print('base',m,'holes',sorted(H))
    for d in range(2,S//2+1,2):
        g=0
        for x in H:
            j=1
            while x+j*d in H:
                j+=1
            g=max(j,g)
        if d in (m-7,m-5,m-3):
            assert (g+1)*d>S+1
            continue
        c=4 if d==2 else 3 if d in (4,6,10) else 2
        assert c==g+1 and c*d<=S+1
    for d in (2,4,6,8,10,12):
        c=4 if d==2 else 3 if d in (4,6,10) else 2
        a=next(x for x in range(S+1,10000,2) if prime(x) and prime(x+d))
        b=a+d
        j=6+ceildiv(a-(R-5),d)
        old=3+a*j+3*d
        h=max(5+c,4+2*c+ceildiv(a-S-1,d))
        B=a*h+(2+c)*d
        assert h<=R and B<old
        total=S+R*(a+b)
        bits=bitset(ds+[p*t for p in (a,b) for t in ds[:-1]])
        assert bits.bit_length()==total+1
        exact=((~bits)&((1<<(total//2+1))-1)).bit_length()
        assert exact<=B
        if d==2:
            assert h<=R-3
            twin=a*max(4,ceildiv(a-S-1,2))
            assert exact==twin
            print('twin radius',twin)
        assert total-2*B+1>=a*m and total-2*B+1+a*m>=b*m
        print('pair',a,b,'step',d,'c',c,'h',h,'old',old,'new',B,'exact',exact)
