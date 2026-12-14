"""Short integer certificates for S-p. Run with python-flint."""
from flint import fmpz_mat
from math import gcd
assert __debug__

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def prove(k):
    L=2*k
    g=[1,0]+[1]*(L-2)
    f=[1]
    for i in range(1,L):
        v=(g[i]<<i)-sum(f[j]*f[i-j] for j in range(1,i))
        assert v%2==0
        f.append(v//2)
    # Search only. F is sqrt(G(2x)).
    rows=[]
    for j in range(k):
        row=[(1<<(L+16*j+8)) if i==j else 0 for i in range(k)]
        row.extend(f[i-j]<<(L-i+j+16*(i-k+1)) for i in range(k-1,L))
        rows.append(row)
    common=0
    for r in fmpz_mat(rows).lll(delta=.76).tolist():
        b=[int(r[i])>>(16*i+8) for i in range(k)]
        a=[sum(b[j]*f[i-j]>>(i-j) for j in range(min(i+1,k))) for i in range(L)]
        if not any(b): continue
        if sum(abs(x)<<(16*i) for i,x in enumerate(a))+sum(abs(x)<<(16*(i+k)-7) for i,x in enumerate(b))>=1<<(16*L):
            continue
        # Verification entirely over integers, independent of the search.
        assert mul([x<<i for i,x in enumerate(b)],f)[:L]==[x<<i for i,x in enumerate(a)]
        h=mul(a,a)
        for i,x in enumerate(mul(mul(b,b),g)):
            h[i]-=x
        assert not any(h[:L])
        common=gcd(common,next(x for x in h if x))
        while common%2==0: common//=2
        if common<=100000: return common
    return common

if __name__=='__main__':
    for k in range(2,65):
        c=prove(k)
        assert 0<c<=100000
        print(k,c,flush=True)
