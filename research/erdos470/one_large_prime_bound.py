"""A uniform last-prime bound above an odd smooth deficient prefix."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, prod
from density_upper import primes_to


def check(P):
    ps = primes_to(P)[1:]
    seen = Counter()
    largest = 0
    def visit(n,s,U,V,free):
        nonlocal largest
        seen["boxes"]+=1
        if s>=2*n:
            return
        if U<2*V:
            # q(2-I(m)) < 2 is necessary at any positive exponent.
            largest=max(largest,(2*V-1)//(2*V-U))
            seen["below"]+=1
            return
        assert free and U>2*V
        i=min(range(len(free)),key=lambda j:free[j][1])
        p,t=free[i]
        rest=free[:i]+free[i+1:]
        new_u,new_v=U*(t-1),V*t
        common=gcd(new_u,new_v)
        visit(n,s,new_u//common,new_v//common,rest)
        visit(n*p,p*s+s//((t-1)//(p-1)),U,V,rest+((p,t*p),))
    visit(1,1,prod(ps),prod(p-1 for p in ps),tuple((p,p) for p in ps))
    print("complete",P,dict(seen),"maximum possible last prime <=",largest,"open 0")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("prime_bound",type=int)
    check(p.parse_args().prime_bound)
