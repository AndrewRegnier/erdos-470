"""Replay the all-exponents quotient-one exclusion with the existing sieve."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory
from flint import fmpz
assert __debug__
T = 720720
divs = [i for i in range(1,T+1) if T%i==0]

def rows():
    # Keep the original sieve and change only its output to print all residues.
    source = Path(__file__).with_name('oneprime.cpp').read_text().splitlines()
    i, = [i for i,line in enumerate(source) if 'if(!active.empty())cout' in line]
    source[i] = '        for(int k:active)cout<<p<<" "<<k<<endl;'
    with TemporaryDirectory() as d:
        cpp = Path(d)/'rows.cpp'
        exe = Path(d)/'rows'
        cpp.write_text('\n'.join(source)+'\n')
        check_call(['g++','-std=c++17','-O3',str(cpp),'-o',str(exe)])
        data = check_output([str(exe),'1000000000'])
    return [tuple(map(int,line.split())) for line in data.splitlines()]

def factors(n):
    for r,a in fmpz(n).factor():
        assert r.is_prime()
        yield int(r),int(a)

def check(q,k):
    t = isqrt((q+1)//2)
    assert q==2*t*t-1 and 0<=k<T
    for r,a in factors(t):
        w = (r**(2*a+1)-1)//(r-1)
        assert t%r**a==0 and t%r**(a+1) and w<q
        for p,_ in factors(w):
            assert w%p==0 and q%p
            z = (1-q)*pow(q,-2*k,p)%p
            if pow(z,(p-1)//gcd(p-1,2*T),p)==1:
                continue
            # Now k_actual must be 1 modulo r.
            if T%r==0:
                if k%r!=1:
                    return 'direct'
                continue
            b = k+T*((1-k)*pow(T,-1,r)%r)
            assert b%T==k and b%r==1
            for d in divs:
                ell = 2*d*r+1
                if q%ell in (0,1) or not fmpz(ell).is_prime():
                    continue
                assert 2*T*r%(ell-1)==0
                value = 2*((pow(q,2*b+1,ell)-1)*pow(q-1,-1,ell)+q)%ell
                if pow(value,(ell-1)//2,ell)==ell-1:
                    return 'CRT'
    raise AssertionError((q,k))

if __name__=='__main__':
    data = rows()
    assert len(set(data))==len(data)==1741 and len(set(q for q,k in data))==1501
    counts = Counter((k==0,check(q,k)) for q,k in data)
    print('Classes by zero residue and exclusion:',counts)
    assert counts=={(True,'direct'):693,(True,'CRT'):808,
                    (False,'direct'):116,(False,'CRT'):124}
