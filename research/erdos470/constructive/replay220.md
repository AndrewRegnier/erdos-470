# Run 220 — Squarefree half-gap exclusion through rank eight

Every odd squarefree deficient n with at most eight prime factors
satisfies G*(n)≤D(n)/2, with G* the maximum spacing of proper
divisor subset sums and D(n)=2n−σ(n). There is no size bound.
The [independent verifier](replay220.py) reproduces the [Run 219
floor search](tree219.md) through seven and extends the exclusion
through eight by a new branch bound. Rank eight has one implementation.

If there is a violation, take a divisibility-minimal one V. By
[Run 207](half207.md) it has rank ≥4 and its largest prime q
satisfies q=⌊2C/D(C)⌋ with nonzero remainder, C=V/q. The search
therefore only needs to exclude these floor candidates. Its pruning
does not purport to bound ratios below one half for all inputs.

## A spacing criterion without a central window

Let m have proper divisor sum R, maximum spacing at most g, and
(g+1)R≥gm. For a fresh prime t satisfying

    t ≤ R,     gt ≤ R+m,

adjoining t preserves the spacing bound. Indeed insert the new
digits m and t times all proper m-divisors. Order the latter by
increasing coefficient x. Each x is at most g plus the sum of all
smaller coefficients by the sorted-digit characterization of spacing.

If gt≤R, insert all scaled digits first, then m since (t+1)R≥m.
Otherwise insert t, then m since R+t>R+R/g≥m. The remaining
scaled digits fit since gt≤R+m. Each new digit is at most the sum
of previously inserted digits plus g, sufficient even in this
unsorted order by taking the union of the old sums and their translate.
The new proper index R(mt)/(mt) only increases. This is the spacing
version of [the interval extension](repair218.md).

## Exact enumeration

For a prefix n with a=σ(n) and d=D(n), let j be the number of
primes still needed, including the largest q. At j≥2 the next
prime p is above both the previous prime and a/d by deficiency.
Any possible completion has

    (a/n)(1+1/p)^(j−1) ≥ I(C) > 2−2/q ≥ 2−2/(p+2).

Thus one failed test stops all later starts. This repeats a single
Euler factor instead of packing consecutive primes as in Run 219.
The code also asserts this bound for any unsearched part beyond its
sieve. At j=1 it tests q=1+⌊a/d⌋ with nonzero remainder, using a
sieve or trial division with an explicit exhaustion error. It checks
the equivalent inequality q²D(V)<2V and computes the sorted steps
of every admitted V directly.

Only at rank eight, with j=2, set w=⌊(a+2n)/d⌋. The preceding
index test implies d p<a+2n (replace q by p in the bound 2−2/q).
Compute g=G*(n), R=n−d, h=gcd(2n,d). If

    h≥2g,    w≤R,    gw≤a,    (g+1)R≥gn,

then the spacing criterion applies to p. Both D(np) and D(npq)
are positive multiples of h by multiplicativity. In particular
q<2np/D(np)≤np/g, so q≤R(np) and gq≤σ(np), since
R(np)/(np)≥g/(g+1) and g≥2. Apply the criterion again. This
gives G*(V)≤g≤h/2≤D(V)/2 for every completion of that prefix.

## Results

Run Python 3 with assertions enabled via `python3 replay220.py`.
The [serial WSL ledger](replay220.log) records the source digest,
counts, and SHA-256 of the directly checked triples (V,G*,D).

| Rank | Direct floors | Largest direct G*/D | Prefix closures |
|---|---:|---:|---:|
| 4 | 1 | 2/6 | 0 |
| 5 | 1 | 2/78 | 0 |
| 6 | 20 | 2/6 | 0 |
| 7 | 2,197 | 2/30 | 0 |
| 8 | 3,426 | 4/995322 | 43,454 |

All counts and maxima through rank seven agree with the original
enumeration. At rank eight the aggregate integer interval budget
for penultimate primes fell from 1,708,137,164 to 207,665 over
619 residual prefixes. These are lengths before imposing primality,
not counts of candidate integers V. No direct case exceeded 0.45.
The analytic closures assert only the half bound.

## The sharper constant for least prime at least five

In fact every deficient odd squarefree n of rank at most eight with
least prime P≥5 satisfies **(P−1)G*(n)≤D(n)**. This part needs
no floor assumption or search. For n=P the statement is equality.
At a higher rank write n=Cq with q its largest prime and j=ω(C).
Insert all C-divisors including C, then q times the proper divisors
of C in their increasing order. The step bound gives

    G*(n) ≤ max(G*(C), D(C), qG*(C)−σ(C)).

Indeed the final digit C in the first block has step D(C), and
the scaled steps are reduced by the total σ(C) of that block.
By induction (P−1)G*(C)≤D(C). Thus the third term times P−1
is ≤qD(C)−σ(C)=D(n). To pay for both earlier terms it suffices
that (q−P+1)D(C)≥σ(C).

Now q−P+1≥2j+1 and I(C) is at most the product A_j of the first
j factors (1+1/t) on t=5,7,11,13,17,19,23. The inequality
A_j/(2−A_j)<2j+1 for 1≤j≤7 follows by direct multiplication.
For reproducibility the exact positive differences
(2j+1)·2·∏t − (2j+2)·∏(t+1) are checked by

    from math import prod
    for j in range(1,8):
        ts = [5,7,11,13,17,19,23][:j]
        assert (2*j+1)*2*prod(ts) > (2*j+2)*prod(t+1 for t in ts)

Consequently q−P+1>σ(C)/D(C), completing the induction.
Together with the P=3 exclusion this proves the proposed constant
through rank eight for squarefree odd deficient inputs.

The same argument proves the bound at **rank at most
(1−ε)P²/(2 log P)** for any fixed 0<ε<1 and sufficiently large P.
For j<√P use I(C)≤(1+1/P)^√P=1+o(1), so σ(C)/D(C)<3.
For larger j within the bound, the primes in [P,(1−ε/2)P²]
outnumber j by the prime number theorem. As in [Run 219](tree219.md)
their saturated index is 2+log(1−ε/2)/log P+o(1/log P), an upper
bound for I(C). Thus σ(C)/D(C)=O_ε(log P)<2j+1. This asymptotic
range follows directly from the induction, independently of deletion.
