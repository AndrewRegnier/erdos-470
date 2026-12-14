"""Construct exact synthetic hits to check all final-branch directions."""
from size18 import *
assert __debug__
counts=Counter()
for u,v in [(23,29),(29,31),(37,61),(53,109)]:
    for i,j in [(1,1),(1,2),(2,1),(3,2),(2,3),(3,3)]:
        P=u**i*v**j
        H=sigma(u,u**i)*sigma(v,v**j)
        if H%2 or gcd(H,P)>1:continue
        for split in [True,False]:
            b=(9*pow(H//2,-1,P))%P
            if not split:b+=30*P
            a=(b*H-18)//(2*P)
            if gcd(a,P)>1:continue
            g=gcd(2*a,b)
            D=2*a-b
            assert b*H==2*a*P+18 and D>0 and b//D<u and 18%g==0
            B=max(P,6*(b//g)) if split else P
            assert (B>=6*(b//g))==split
            try:solve(a,b,D,g,max(23,b//D+1),B,Counter())
            except AssertionError as e:
                expected=(a,P) if not split else (a,u**i,v**j)
                assert e.args==(expected,), (e,expected)
                counts['product' if not split else 'sum' if i==j==1 else 'last linear' if j==1 else 'last power']+=1
            else:raise ValueError('missed synthetic hit')
assert len(counts)==4
print(counts)
