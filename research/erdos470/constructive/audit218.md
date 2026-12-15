# Run 218 — Proof audit and a size bound for squarefree prefixes

I checked the arguments in [Run 217](run217.md), [the short-excess
analysis](test217.md) and [the prime-window note](gap217.md).
They pass as written with the hypotheses below. This is a written
proof review. It does not independently replay the enumeration.

## A consequence for the unrestricted squarefree escape branch

Let m be odd squarefree, P its least prime tending to infinity,
I(m)=σ(m)/m tending to 2 from below, and D=2m−σ(m)>0.
For some absolute c>0,

    D = O(log m)  implies  log m ≫ P^(2+c) log P.               (1)

First suppose log D=o(P^1.045 log P). Apply the [shifted-prime
edge inequality](cubes215.md) at P to m. Its proof for an arbitrary
support uses no abundance inequality until the final index estimate.
All exponents are one, and gcd(m,σ(m)) divides D. Thus the common
divisor term W is at most log D/(P^1.045 log(P^1.045))=o(1).
The reciprocal mass U of missing primes in [P,P²] is at least some
absolute μ>0. By Mertens,

    log 2−o(1) ≤ log I(m)
        ≤ log(2+c)−μ+o(1)+∑_{q prime dividing m, q>P^(2+c)} 1/q.

Choose c>0 with log(1+c/2)<μ/2. The last sum is ≥μ/3 for large P,
giving (1) by multiplying through by P^(2+c) log(P^(2+c)).
For D=O(log m), split at log m=P^(2+c) log P. Above this threshold
(1) already holds. Below it log D=O(log P), so the preceding proof
applies. This split proves the size bound, without asserting the
tail-mass bound in the case of unrestrictedly large log D.

Now use [Run 217](run217.md) at a failed descent step of a primitive
squarefree odd weird N=mT, with k≥2 tail primes, p and Q the least
and greatest, H=m−D−2B∼m and e=E/N. Enlarge the absolute constant
in the relative fringe e≪BD/m² to at least one. Outside that fringe,

    Q < 2/e < 2m²/(BD),   k ≤ 41 Q/H ≪ m,    D ≪ 1+log k ≪ log m.

The deficiency-one case is excluded by parity. Applying (1) and
p>H gives

    log Q ≥ log p ≥ log m−o(1) ≫ P^(2+c) log P.

This uses **no small-E or floor-failure hypothesis**. It applies only
outside the relative fringe at the stated failed step. It does not
replace P by max(P,E) there. For D=2 alone, (1) also gives the
size bound for any such squarefree deficient base as P grows,
without requiring an abundant completion.

## Scope of the short-excess theorem

For squarefree odd N with 0<E<Q, writing C=N/Q, the largest
prime has floor Q+1 exactly when E<D(C), by
2C=(Q+1)D(C)+E. Deleting Q maximizes the index of single deletions
and C is deficient. For p<Q put M=N/(pQ)>1. Deficiency at least
two and the comparison 4M(M−1)<(2M−1)² imply p<2M−1, whence
(p+2)E<2MQ. This proves the other floor identities.

Under the extra E≤exp(P^(1+η)) condition with sufficiently small
fixed η>0, the large lower bound holds for **log C** in all cases.
The edge weights in [Run 215](cubes215.md) have bounded incoming
weight O(1/p), using the upper cutoff x^(1−δ) for receivers.
For X=P the common-divisor weight tends to zero by η<0.045.
For X=E>P and N weird, retaining primes >E removes every collision.
The [missing-target bound](run214.md) and Mertens give the claimed
loss ≤log(1+η)+o(1) in log I. The positive mass above X^(2+c)
and the lower bound on log C follow as in (1).

To transfer that estimate to **log Q**, [the note](test217.md)
uses failure of the largest floor. Then D(C)≤E, hence
2C≤(Q+2)E<Q(Q+2). More generally, in this same small-E range,
log E=o(log C) and

    log Q + log D(C) = log C + log 2 + o(1).

Thus log D(C)=o(log C) suffices for the transfer even if that
floor passes. A passing floor on its own gives no such estimate.
The source of [the sweep](test217.py) enumerates short crossings
using the strict interval σ(c)/(D(c)+1)<q<σ(c)/D(c), with the
possible perfect endpoint excluded by assertion. The consecutive
prime packing and truncated subset sums are valid for these inputs.

## Pooled intervals and prime windows

In the pooled argument, the coefficient at the larger prime for
fixed coefficient sum j has diameter min(j,2R−j)−2B. An increment
of j changes the left endpoint by one of the paired primes. The
pooled spread criterion covers that entire increment. The largest
selected prime b has mate greater than b/2, so the diameter before
adding tops exceeds mb. The exchange for composite scales also
works for repeated prime factors, since absent t tags the image
uniquely, and Q<p². The exact expression for Z/T absorbs the BZ
reserve uniformly. Matching extremes costs at least floor(n²/2)
in each bin of n odd primes. Partial summation gives the claimed
logarithm. On fixed-k subsequences the two-residue lengths still
have the needed margins because m²/Q≫λBD and (4−x)m/B tends to
infinity. The k=2 case uses the latter proof, not the pooled cost
estimate for k≥3.

For odd almost-perfect m, the two individual windows in
[the note](gap217.md) give missing offsets by complementation or
directly. Cramér's asymptotic gaps need not guarantee either window.
For the two-prime construction let θ=(3−√5)/2, r=p−σ(m)>0 and
X=m²/r. The q interval has length 1+p/r and lies at height
comparable to X. Since 1−2θ=θ(1−θ), the condition r=o(m^θ)
makes that length divided by X^θ tend to infinity. The same
prime-gap bound thus supplies q. The excess falls strictly between
σ(m)+p and 3p, below q. Deleting q leaves deficiency r, and all
other single deletions are deficient by the displayed σ recurrence.
Cramér therefore implies that absence of odd weird numbers would
force **finiteness** of odd almost-perfect numbers. Excluding all
remaining bases requires an additional argument.
