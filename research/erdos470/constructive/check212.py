from pathlib import Path
from math import prod,isqrt
assert __debug__
for m,a,b,q in [(315,631,631+6,3735),(1155,2309,2339,39971)]:
    S=2*m-6
    R=S-m
    ps=[p for p in range(S+1,2500) if all(p%d for d in range(2,isqrt(p)+1))]
    u=S*prod(ps[:6])
    v=2*m*prod(p-1 for p in ps[:6])
    assert (v-1)//(v-u)==q and q<ps[0]**2
    if m==315:
        assert S*631**2*850**5<2*m*630**2*849**5
        assert ps[0]==631 and 850-631<=R-5 and 6+(850-(R-5)+5)//6==97
        assert 424*a>2*q and 424*a>m*(850-631)
    else:
        assert ps[:4]==[2309,2311,2333,2339]
        j=6+(a-(R-5)+29)//30
        B=3+a*j+90
        W=R*(1+a+b)-2*B+1
        assert j<=R and W>max(m*b,2*q) and m*(1+a+b)+1>=2*B
    print(m,ps[:6],q)
a,b=18013,18311
assert all(t%d for t in (a,b) for d in range(2,isqrt(t)+1))
H=624*12*(1+a+b)
assert a*b+H+1==601837644<a*a+a*b<3*a*a
assert 624*12*(a*a+a+1)*(b+1)-630*11*a*a*b==3320165548488978
log=Path('lean212.log').read_text()
assert 'sorry' not in log and 'error:' not in log
for name in ['pair','multiWindow','multi']:
    assert "'Pairs212."+name+"' depends on axioms" in log
print('bridge constants, cap example and Lean log checked')
