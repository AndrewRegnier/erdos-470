"""Exact, fail-closed two-prime extension screen for fixed cores."""
import csv
import json
import math
import re
import sqlite3
import tempfile
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def primes_through(n):
    sieve = bytearray(b'\1') * (n+1)
    sieve[:2] = b'\0\0'
    for p in range(2, math.isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(3, n+1) if sieve[p]]


def cores():
    with sqlite3.connect(f'file:{HERE}/coverage.sqlite?mode=ro', uri=True) as db:
        for prefix, start in db.execute("""
            SELECT replace(substr(target,1,instr(target,'],')-1),'false','true'),
                   min(cast(substr(target,instr(target,'],')+2) AS INTEGER))
            FROM boxes WHERE target LIKE '%,2⟩ : Box)%'
            GROUP BY 1 ORDER BY 1"""):
            factors = [(int(p), int(e)) for p,e in re.findall(r'⟨(\d+),(\d+),true⟩', prefix)]
            if not factors or len(set(p for p,e in factors)) != len(factors):
                raise ValueError(prefix)
            m = math.prod(p**e for p,e in factors)
            sigma = math.prod((p**(e+1)-1)//(p-1) for p,e in factors)
            yield m, sigma, factors, start


def interval(factors):
    divisors = sorted(math.prod(t) for t in product(*[[p**j for j in range(e+1)] for p,e in factors]))
    total, gap, bits = 0, 0, 1
    low = None
    remaining = []
    subtotal = sum(divisors[:-1])
    slack = subtotal
    for d in reversed(divisors[:-1]):
        remaining.append(slack)
        subtotal -= d
        slack = min(slack, subtotal - d + 1)
    for d, room in zip(divisors[:-1], reversed(remaining)):
        gap = max(gap, d-total)
        if low is None:
            if total + d > 2000000:
                return None
            bits |= bits << d
            if total + d >= 4096:
                # Central run of 1 bits, symmetric about half the sum.
                half = (total+d)//2
                holes = (~bits) & ((1 << (half+1))-1)
                candidate = holes.bit_length()
                if 2*candidate <= min(room, total+d):
                    low = candidate
        elif d > total - 2*low + 1:
            return None
        total += d
    if low is None:
        return None
    return low, total - 2*low + 1, gap, bits


def pair(m, sigma, p, q, low, bits, a, free_a):
    # Partition into exact exponents and the last unbounded orthant.
    for i in range(a, a+10):
        pa = p**i
        sp = (pa*p-1)//(p-1)
        for j in range(1, 12):
            qb = q**j
            sq = (qb*q-1)//(q-1)
            excess = sigma*sp*sq - 2*m*pa*qb
            if excess >= 0:
                if excess < low and not (bits >> excess) & 1:
                    return False
                # This corner covers all larger exponents by divisibility.
                if j == 1:
                    return True
                break
            if sigma*sp*q <= 2*m*pa*(q-1):
                break
        else:
            return False
        if not free_a:
            return True
        # The whole remaining strip below j must be nonabundant.
        if j > 1 and sigma*p*((qb-1)//(q-1)) <= 2*m*(p-1)*(qb//q):
            if excess >= 0:
                return True
        if sigma*p*q <= 2*m*(p-1)*(q-1):
            return True
    return False


def screen(m, sigma, factors, start, primes, stats):
    seed = interval(factors)
    if seed is None:
        return 'seed'
    low, width, gap, bits = seed
    d = 2*m-sigma
    if d <= 0:
        return 'core'
    for p in primes:
        if d*p >= 4*m:
            break
        if p < start or m % p == 0:
            continue
        if gap*p > width:
            return 'p gap'
        stats['p_checks'] += 1
        for a in range(1, 12):
            pa = p**a
            sa = sigma*((p*pa-1)//(p-1))
            da = 2*m*pa-sa
            if da <= 0:
                if -da < low and not (bits >> (-da)) & 1:
                    return 'single excess'
                break
            # For a fixed exponent, q must be below 2*m*p^a / da.
            # At the lower edge the corner (a,1) is already covered.
            first = max(p+1, (sa-low)//da+1)
            ceiling = (2*m*pa-1)//da
            limit_den = d*p-2*m
            if limit_den > 0:
                cap = (2*m*(p-1)-1)//limit_den
                if cap < p+1:
                    break
            else:
                cap = None
            free = cap is not None and cap-ceiling <= 2
            if free:
                ceiling = cap
            if ceiling*gap > width*pa and ceiling > p:
                return 'q gap'
            if ceiling-first > 200:
                return 'wide'
            for q in range(first | 1, ceiling+1, 2):
                if m % q == 0:
                    continue
                stats['edge_checks'] += 1
                if not pair(m, sigma, p, q, low, bits, a, free):
                    return 'edge'
            if free:
                break
        else:
            return 'cap'
    return 'covered'


def main():
    rows = list(cores())
    maximum = max(4*m//(2*m-s) for m,s,_,_ in rows if 2*m>s)
    primes = primes_through(max(maximum,max(p for _,_,f,_ in rows for p,e in f)))
    valid = set(primes)
    if len({m for m, _, _, _ in rows}) != len(rows):
        raise ValueError("Duplicate core")
    stats = Counter()
    outcomes = Counter()
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        output = Path(tmp)/'sweep.csv'
        with output.open('w') as file:
            writer = csv.writer(file)
            writer.writerow(['core','sigma','factors','source_start','result'])
            for m,s,f,start in rows:
                if not all(p in valid and e>=1 for p,e in f):
                    raise ValueError(f)
                result = screen(m,s,f,3,primes,stats)
                outcomes[result] += 1
                writer.writerow([m,s,' '.join(f'{p}^{e}' for p,e in f),start,result])
        print(len(rows), maximum, outcomes, stats)
        output.replace(HERE/output.name)
        report = dict(title="Two fresh prime powers", status="exact replay",
                      summary=f"Excluded odd weird extensions of {outcomes['covered']:,} fixed cores by any two fresh odd prime powers. Variable slots use their minimum exponents.",
                      next="Extend the exponent analysis to variable core slots. The layer lemma has a separate Lean check.",
                      counts=dict(cores=len(rows), covered=outcomes['covered'],
                                  unresolved=len(rows)-outcomes['covered'], **stats))
        summary = Path(tmp)/'sweep.json'
        summary.write_text(json.dumps(report, indent=2))
        summary.replace(HERE/summary.name)


if __name__ == '__main__':
    main()
