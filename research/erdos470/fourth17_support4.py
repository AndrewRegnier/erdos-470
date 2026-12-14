"""Additional exact pair and fringe tests for the fourth17 support (3,7,13,17)."""

from argparse import ArgumentParser
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from time import monotonic
import json

from factor_design import prime
from fourth_largest13 import covers_final_interval
from fringe_equation import excludes_small_excesses
from six_distinct import is_prime, next_prime, stats, tree
from smooth_odd import digit_seed, divisors_below
from variable_digit_pair import covers_pair


class FringeBudgetExceeded(Exception):
    """The bounded shortcut left the original frame open."""


def prime_interval(lo, hi):
    composite = bytearray(hi - lo + 1)
    for p in range(2, isqrt(hi) + 1):
        if is_prime(p):
            start = max(p * p, -(-lo // p) * p)
            if start <= hi:
                composite[start-lo::p] = b"\1" * ((hi-start) // p + 1)
    return (lo + i for i, mark in enumerate(composite) if not mark)


def power_exponent(p, power):
    exponent = 0
    while power > 1:
        power, remainder = divmod(power, p)
        assert not remainder
        exponent += 1
    return exponent


def interval_holes(lo, hi1, hi2, factors, n, frozen_sum):
    """Return the only possible unrepresented excesses, or None."""
    fs = [(p, power_exponent(p, w), op) for p, _, w, op in factors]
    stride = gcd(2*n, frozen_sum)
    for width in (1, 2):
        for size in range(min(len(fs), 7), 2, -1):
            seed = tuple((p, min(a, width)) for p, a, _ in fs[:size])
            cert = digit_seed(seed)
            if cert is None:
                continue
            L, G, W = cert
            lengths = {p: a+1 for p, a in seed}
            options = [range(a, a+lengths.get(p, 1)) if op else (a,) for p, a, op in fs]
            for exponents in product(*options):
                total = W + 2*L - 1
                powers = []
                radices = []
                for (p, _, op), a in zip(fs, exponents):
                    b = lengths.get(p, 1)
                    powers.append(p**a)
                    copies = (a+1)//b
                    if copies > 1 or op:
                        radices.append((p**b, copies))
                for radix, copies in sorted(radices):
                    if radix*G > total - 2*L + 1:
                        break
                    total *= (radix**copies - 1)//(radix-1)
                else:
                    if hi1*G <= total-2*L+1 and hi2*G <= total*(1+lo)-2*L+1:
                        P = max(lo, *powers)
                        if (total*P-2*prod(powers))*lo**2 >= L*P:
                            continue
                break
            else:
                divisors = divisors_below([(p, a) for p, a, _ in fs], L, 4096)
                if divisors is None:
                    continue
                bits = 1
                for d in divisors:
                    bits |= bits << d
                return frozenset(
                    e for e in range(stride, L, stride)
                    if not (bits >> e)&1 and (frozen_sum % 4 or e % 4 == 2)
                )
    return None


def small_excess_possible(n, S, U, V, free, frozen, targets, budget):
    """Test an exact support box. Strict descendants of a nondeficient minimum
    have excess greater than the target range because each growth adds a
    coprime divisor sum at least the frozen divisor sum."""
    budget[0] -= 1
    if budget[0] < 0:
        raise FringeBudgetExceeded
    if U <= 2*V:
        return False
    excess = S-2*n
    if excess >= 0:
        if excess not in targets:
            return False
        return all(
            S//g*(g-w) < 2*(n//p) for p,g,w,_ in frozen + free
        )
    i = min(range(len(free)), key=lambda j: free[j][0]*free[j][2])
    p,g,w,op = free[i]
    rest = free[:i] + free[i+1:]
    if small_excess_possible(n, S, U*g*(p-1), V*w*p, rest,
                             frozen + ((p,g,w,False),), targets, budget):
        return True
    step = 1 if op is True else 2
    next_w = w*p**step
    next_g = g + sum(w*p**j for j in range(1, step+1))
    return small_excess_possible(n*p**step, S//g*next_g, U, V,
                                 rest+((p,next_g,next_w,op),), frozen, targets, budget)


def certify_pair_range(lo, factors, max_width=1_200_000):
    """Exclude or advance the current r=2 frame by an exact finite interval."""
    U = prod(p if op else g for p,g,w,op in factors)
    V = prod(p-1 if op else w for p,g,w,op in factors)
    delta = 2*V-U
    if lo*delta <= 2*V:
        return None
    bound = (2*V + isqrt(2*V*U))//delta
    if bound < lo:
        return bound
    hi = min(bound, lo+max_width-1)
    # Avoid a square-root-sized sieve for an enormous physical prime range.
    if hi > 10**12:
        return None
    n = prod(w for _,_,w,_ in factors)
    S = prod(g for _,g,_,_ in factors)
    frozen = tuple(f for f in factors if not f[3])
    free = tuple(f for f in factors if f[3])
    frozen_sum = prod(g for _,g,_,_ in frozen)
    den = V*(lo-1)
    hi2 = (2*den-1)//(2*den-U*lo)
    targets = interval_holes(lo, hi, hi2, factors, n, frozen_sum)
    if targets is None or (targets and max(targets) >= frozen_sum):
        return None
    if not targets:
        return hi

    H = max(targets)
    fringe_frozen = tuple((p,power_exponent(p,w)) for p,_,w,_ in frozen)
    fringe_slots = tuple((p,power_exponent(p,w),w) for p,_,w,_ in free)
    budget = [2_000_000]
    for p in prime_interval(lo, hi):
        den = V*(p-1)
        delta = 2*den-U*p
        last_high = (2*den-1)//delta
        if last_high <= p:
            break
        np = n*p
        Sp = S*(p+1)
        deficiency = 2*np-Sp
        assert deficiency > 0
        # D_actual ≥ np*delta/den. The first-power exact excess gives
        # q ≥ S_actual/D_actual − H/D_actual, including when q grows.
        allowance = (H*den + np*delta-1)//(np*delta)
        last_low = max(p+2, (Sp+deficiency-1)//deficiency-allowance)
        if last_high-last_low > 100:
            if not excludes_small_excesses(
                fringe_frozen, fringe_slots+((p,1,p),), last_low, last_high, targets
            ):
                return None
            continue
        for q in range(last_low|1,last_high+1,2):
            if not prime(q):
                continue
            if small_excess_possible(np*q, Sp*(q+1), U*p*q, den*(q-1),
                                     free+((p,p+1,p,True),(q,q+1,q,True)),
                                     frozen, targets, budget):
                return None
    return hi


def save(path, state, pending):
    data = dict(state, pending=pending, stats=dict(stats))
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data))
    tmp.replace(path)


def run(source, output, max_nodes):
    state = json.loads((output if output.exists() else source).read_text())
    assert tuple(state["support"]) == (3,7,13,17) and not state["use_stride"]
    pending = [(p,r,tuple(map(tuple, f))) for p,r,f in state["pending"]]
    stats.clear()
    stats.update(state["stats"])
    start = stats["nodes"]
    saved_at = monotonic()
    while pending and (max_nodes is None or stats["nodes"]-start < max_nodes):
        p,r,f = pending.pop()
        if r <= 2 and r:
            p = max(p,47)
        covered = False
        if r == 2:
            if covers_pair(p,f):
                stats["two-prime digit interval"] += 1
                covered = True
            else:
                try:
                    hi = certify_pair_range(p, f)
                except FringeBudgetExceeded:
                    hi = None
                if hi is not None:
                    stats["two-prime fringe interval"] += 1
                    covered = True
                    if hi >= p:
                        # An early saturation prune avoids creating needless
                        # continuation blocks when the cap has been reached.
                        pp = next_prime(hi if hi % 2 else hi-1)
                        U = prod(q if op else g for q,g,w,op in f)
                        V = prod(q-1 if op else w for q,g,w,op in f)
                        qq = next_prime(pp)
                        if U*pp*qq > 2*V*(pp-1)*(qq-1):
                            pending.append((pp,r,f))
        if r == 1 and covers_final_interval(p,f):
            stats["variable digit interval"] += 1
            covered = True
        if covered:
            stats["nodes"] += 1
        else:
            pending.extend(tree(p,r,f,max_nodes=1,skip_anchors=False,all_parity_moduli=True))
        if stats["nodes"] % 50000 == 0 or monotonic()-saved_at >= 20:
            save(output,state,pending)
            saved_at = monotonic()
            print("checkpoint",stats["nodes"],"pending",len(pending),flush=True)
    save(output,state,pending)
    print("pending",len(pending),dict(stats),flush=True)


def split_three_prime_frames(source, output):
    """Project a saturated-deficient three-prime frame onto its first prime."""
    state = json.loads(source.read_text())
    assert tuple(state["support"]) == (3,7,13,17) and not state["use_stride"]
    projected = []
    other = []
    for lo,r,f in state["pending"]:
        n = prod(w for _,_,w,_ in f)
        S = prod(g for _,g,_,_ in f)
        U = prod(p if op else g for p,g,w,op in f)
        V = prod(p-1 if op else w for p,g,w,op in f)
        if r and S >= 2*n:
            continue
        if r != 3 or U >= 2*V:
            other.append((lo,r,f))
            continue
        first = max(lo,S//(2*n-S)+1)
        last = (6*V-1)//(2*V-U)
        if last < first:
            continue
        if last > 10**7:
            other.append((lo,r,f))
            continue
        for p in prime_interval(first,last):
            if U*p**3 > 2*V*(p-1)**3:
                projected.append((next_prime(p),2,f+[[p,p+1,p,True]]))
    output.mkdir(parents=True,exist_ok=False)
    (output/"baseline.json").write_text(json.dumps(dict(state,pending=[])))
    parts = [other]+[projected[i::4] for i in range(4)]
    for i, part in enumerate(parts):
        (output/f"{i}.json").write_text(json.dumps(dict(state,stats={},pending=list(reversed(part)))))
    print("projected prime supports",len(projected),"other frames",len(other))


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("source",type=Path)
    cli.add_argument("output",type=Path)
    cli.add_argument("--max-nodes",type=int)
    cli.add_argument("--split",action="store_true",help="write disjoint first-prime partitions to output directory")
    args = cli.parse_args()
    if args.split:
        split_three_prime_frames(args.source,args.output)
    else:
        run(args.source,args.output,args.max_nodes)
