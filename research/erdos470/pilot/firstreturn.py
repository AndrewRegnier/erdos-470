"""Elementary certificate for the first return to deficiency h."""
from math import gcd, isqrt, prod
from itertools import combinations
from pathlib import Path
from tempfile import NamedTemporaryFile
import json
from rank import FACTORS, require
import second

def prime(p):
    if p < 10**8:
        require(p>=2 and all(p%i for i in range(2,isqrt(p)+1)),p)
        return
    factors={
        234314140859582403046747:[2,3,11,29,23539,5200780883739851],
        5200780883739851:[2,5,5,104015617674797],
        104015617674797:[2,2,3413,16349,466027],
    }[p]
    require(prod(factors)==p-1,'Lucas factorization')
    for r in set(factors):
        prime(r)
    require(any(pow(x,p-1,p)==1 and all(pow(x,(p-1)//r,p)!=1 for r in set(factors))
                for x in range(2,1000)), 'full multiplicative order')

def check():
    prior=second.check()
    m=prod(p**e for p,e in FACTORS)
    s=prod((p**(e+1)-1)//(p-1) for p,e in FACTORS)
    h=gcd(2*m,s)
    a,b=2*m//h,s//h
    d=a-b
    lo=(b//d+1)|1
    require(d*lo-b>d+1 and d>1,'one prime recurrence')
    factors=[1259,1543,1460629,39870071,234314140859582403046747]
    require(prod(factors)==a*b+d,'pair factorization')
    for p in factors: prime(p)
    divisors=[prod(c) for k in range(len(factors)+1) for c in combinations(factors,k)]
    require(len(set(divisors))==32 and all((x+b)%d for x in divisors),'pair residues')
    M=m*lo**3
    g=h//2
    require(M-h>10**88 and 998*M>1000*10**88,'size')
    require(g+5<=9*h//10 and int(prior['minimum_new_primes'])==g+4,'support')
    require(2*(M-1)>h*h,'ratio')
    return dict(minimum_new_primes=str(g+5), minimum_first_prefix=str(M),
                minimum_fresh_prime=str(lo), conditional_cap=str(9*h//10),
                conditional_excess_power=str(88*(g+2)),pair_divisors=len(divisors))

if __name__=='__main__':
    counts=check()
    item=dict(title='First return to the minimum deficiency',status='ordinary proof and integer certificate',
        summary=f"A weird multiple of the twelve-prime core needs at least {int(counts['minimum_new_primes']):,} fresh primes. Under the support cap an adjacent prime-factor ratio exceeds 10^88.",
        next='Investigate two fresh primes when at least one exponent exceeds one.',counts=counts)
    path=Path(__file__).with_suffix('.json')
    with NamedTemporaryFile('w',dir=path.parent,delete=False) as out: json.dump(item,out,indent=2)
    Path(out.name).replace(path)
    print(counts)
