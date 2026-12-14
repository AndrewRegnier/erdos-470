"""Small exact checks for oddprimegap. Run with assertions and python-flint."""
import sys,runpy
from math import prod,gcd
from collections import Counter
assert __debug__
checks=shared=0
for E in range(3,32,2):
    sys.argv=['oddprimegap.py',str(E)]
    g=runpy.run_path(sys.argv[0])
    D=-2*E
    ps=[p for p in range(3,200,2) if g['prime'](p) and pow(D,(p-1)//2,p)==1]
    for fs in ({ps[0]:2},{ps[0]:1,ps[1]:1},{ps[1]:1,ps[2]:1,ps[3]:1}):
        h=prod(p**a for p,a in fs.items())
        if E in (15,21):h*=E
        f=Counter(dict(g['roots'](h)))
        assert f==fs
        m=g['outside'](h)
        # Directly enumerate z such that 2z² = -E modulo the retained part.
        base=[z for z in range(m) if (2*z*z+E)%m==0]
        for x in range(1,54,2):
            if gcd(x,h)!=1:continue
            b=min((z*pow(x,-1,m))%m for z in base)
            for threshold in (b-1,b):
                assert g['compatible'](x,h,f,threshold,Counter())==(b<=threshold)
                checks+=1
    if E in (15,21):
        for x in range(1,501,2):
            attainable={0}
            for d in range(1,E+1):
                if x*x%d==0:attainable |= {a+d for a in attainable}
            for s in (1,3,5,7,9,15,21,25,49):
                ok=E not in attainable and all(s%(r*r) and (s%r or x%r==0) for r in (3,E//3))
                assert g['viable'](x,s,1000)==bool(ok)
                shared+=1
print('direct remainder comparisons',checks,'mixed-prime checks',shared)
