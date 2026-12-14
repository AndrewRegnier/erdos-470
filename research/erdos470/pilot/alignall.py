"""Exact controls for alignall.md. Requires python-flint."""
from flint import fmpz_mpoly_ctx
from collections import Counter
from math import comb
assert __debug__

def parts(n,lo=1):
    if not n: yield ()
    for e in range(lo,n+1):
        for tail in parts(n-e,e):
            yield (e,)+tail

def low(n):
    return n&-n

def shapes():
    c=Counter()
    for t in range(3,41):
        for pattern in parts(t-1):
            if len(pattern)<2: continue
            c['tested']+=1
            mask=1
            for e in pattern:
                out=0
                for i in range(e+1):out^=mask<<i
                mask=out
            if mask!=(1<<t)-1: continue
            c['mod2']+=1
            h=low(t)
            u=t//h
            assert all(t%(e+1)==0 for e in pattern)
            if h>=4:
                assert max(low(e+1) for e in pattern if (e+1)%u==0)<h
                assert comb(t,h//2)%4==2
                c['mod4 exclusion']+=1
            else:
                assert h==2 and pattern==(1,u-1,u-1)
                c['three bases']+=1
    print(c)

def moments():
    R=fmpz_mpoly_ctx.get(('w','z','a'))
    w,z,a=R.gens()
    W=2+w
    # Scaled deviations W(center-mu) with the two repeated centers at ±a.
    left,right,third=-a*W-w*z,a*W-w*z,2*z
    assert left+right+w*third==0
    assert left**2+right**2+w*third**2==2*a*a*W**2+2*w*W*z*z
    # Cubic equation for exponent two, a=1. Clear 2W³.
    l,r=-W-w*z,W-w*z
    expr=2*(l**3+r**3+w*third**3)+W**2*(-11*(l+r)+w**3*third)//2
    assert expr-2*W**2*z*(1+w)==z*(2-w)*W*(4*w*z*z-W*(1+w)**2)
    print('weighted moment identities passed')

def local():
    count=0
    for t in range(4,257,4):
        h=low(t)
        for l in range(2,t):
            if t%l or l%(t//h):continue
            for j in range(1,low(l)//2):
                assert comb(l,j)%4==0
                count+=1
    print('binomial low coefficients',count)
shapes()
moments()
local()

def even_branch():
    c=Counter()
    for t in range(5,41):
        for pattern in parts(t):
            if len(pattern)<5:continue
            c['tested']+=1
            mask=1
            for e in pattern:
                out=0
                for i in range(e+1):out^=mask<<i
                mask=out
            if mask!=(1<<t)+1:continue
            h=low(t)
            u=t//h
            assert h>=4
            assert max(low(e+1) for e in pattern if (e+1)%u==0)<h
            assert comb(t,h//2)%4==2
            c['mod4 exclusion']+=1
    print('even branch',c)
even_branch()
