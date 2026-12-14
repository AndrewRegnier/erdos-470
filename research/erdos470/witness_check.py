"""Verify a complete factorization and an integer residue-mask certificate."""
from math import prod

from flint import fmpz


def verify(factors, modulus=2):
    if modulus<1:
        raise ValueError("modulus must be positive")
    if len({p for p,a in factors})!=len(factors):
        raise ValueError("repeated prime")
    if any(p<3 or p%2==0 or a<1 or not fmpz(p).is_prime() for p,a in factors):
        raise ValueError("expected exact positive powers of odd primes")
    n=prod(p**a for p,a in factors)
    sigma=prod((p**(a+1)-1)//(p-1) for p,a in factors)
    excess=sigma-2*n
    if excess<=0:
        return n,excess,"not abundant"
    ds=[1]
    for p,a in factors:
        old=tuple(ds)
        power=1
        for _ in range(a):
            power*=p
            if power>excess:
                break
            ds.extend(power*d for d in old if power*d<=excess and power*d<n)
    # Restrict all elements to proper divisors before any residue test.
    ds=[d for d in ds if d<n and d<=excess]
    if sum(ds)<excess:
        return n,excess,"certified weird: eligible sum below excess"
    bits=1
    mask=(1<<modulus)-1
    for d in ds:
        shift=d%modulus
        bits |= ((bits<<shift)|(bits>>(modulus-shift))) & mask
        if bits==mask:
            break
    if not ((bits>>(excess%modulus))&1):
        return n,excess,"certified weird: missing residue"
    return n,excess,"inconclusive"


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('factors',nargs='+',help='prime or prime^exponent')
    ap.add_argument('--modulus',type=int,default=2)
    args=ap.parse_args()
    fs=[]
    for term in args.factors:
        fields=term.split('^')
        fs.append((int(fields[0]),1 if len(fields)==1 else int(fields[1])))
        if len(fields)>2:
            raise ValueError("invalid exponent")
    print(*verify(fs,args.modulus),sep=' | ')
