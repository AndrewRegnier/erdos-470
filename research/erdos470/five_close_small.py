"""Five close tails at 1155: certify widths, then inspect small positive excesses."""
from itertools import combinations
from collections import Counter
from math import prod
from five_tail_small import prime,M,SIGMA

def check(ps,stats):
    P,Q=ps[0],ps[-1]
    H=Q-P
    T=SIGMA-M
    W=T-36
    J=max(0,(P-W-1+H-1)//H)
    R=18*(1+P+Q)+P*J
    assert J<=W and H<=W+1
    assert T*(1+P+Q)-2*R>=2*Q
    assert 5*T*P**3 > (2*P**2+2*R)*Q**2
    assert M*P**5>2*R and 2*P**5<3*(P-1)**5
    if H>40:
        assert ps[2]+H<=2*M-42 and R<P*T
        stats['low fringe applies']+=1
        return
    stack=[(ps,set(range(5)))]
    while stack:
        powers,free=stack.pop()
        sums=[(p*w-1)//(p-1) for p,w in zip(ps,powers)]
        n=M*prod(powers)
        e=SIGMA*prod(sums)-2*n
        stats['exponent boxes']+=1
        if e>=0:
            if 0<e<R:
                stats['small excess checks']+=1
                # The central interval theorem covers larger excesses.
                # Test only distinct proper divisors up to this target.
                divisors=[1]
                for p,w in zip((3,5,7,11)+ps,(3,5,7,11)+powers):
                    pp=[1]
                    while pp[-1]<w and p*pp[-1]<=e:pp.append(p*pp[-1])
                    divisors=[d*v for d in divisors for v in pp if d*v<=e]
                bits=1
                for d in divisors:
                    if d<n:bits|=bits<<d
                assert (bits>>e)&1,(ps,powers,e)
            continue
        num=SIGMA*prod(p if i in free else sums[i] for i,p in enumerate(ps))
        den=2*M*prod(p-1 if i in free else powers[i] for i,p in enumerate(ps))
        if num<=den:continue
        i=min(free,key=lambda j:ps[j]*powers[j])
        stack.append((powers,free-{i}))
        raised=list(powers)
        raised[i]*=ps[i]
        stack.append((tuple(raised),free))
def verify():
    stats=Counter()
    for p in range(M-40,(5*M+2)//3,2):
        if not prime(p):continue
        later=[q for q in range(p+2,13*p//12+1,2) if prime(q)]
        for more in combinations(later,4):
            ps=(p,)+more
            if SIGMA*prod(ps)<=2*M*prod(q-1 for q in ps):continue
            stats['supports']+=1
            check(ps,stats)
    print(dict(stats),flush=True)

if __name__=='__main__':verify()
