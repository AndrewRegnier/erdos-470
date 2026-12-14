# Seven-prime odd weird squares must be divisible by 3¹²

Using the earlier rankseven.md and sevenfresh.md reductions in
../pilot, the remaining square row with third prime 11 is excluded.
The argument is computational, with no bound on the size or exponents.
The Lean theorem in Multi.lean is a separate result.

## Updated support map

In the following tables the first two primes are 3 and the indicated
second prime. The inputs force 9|N, and in the 5 sector the exponent
of 5 is even. The last column gives the surviving excesses.

| Second prime | Third prime | Fourth prime if restricted | E |
|---|---|---|---|
|5|11| |2, 22|
|5|13| |2|
|5|17, 19| |2, 7, 11|
|5|23, 29| |2, 22|
|5|31| |2|
|7|11|19, 23|2, 6|
|7|11|29|6|
|7|13|19|2, 6, 18|
|7|13|23|2, 6|
|7|17|19|2, 6|

This is 26 rows counting each support and target separately.
The four squares have third prime 17 or 19. By sevenfresh.md the
exponent of 3 is at least 12 for E=7 and at least 16 for E=11.
That earlier computation is an input. No existence is asserted.

## Excluding 3,5,11 with E=7

Since σ(N) is odd, N is a square. Each local divisor sum is coprime
to 3·5·7·11 and to every assigned prime base, since gcd(N,σ(N))=1
and 7 is absent. At every prime divisor l of a local sum, −14 is
a square modulo l by (2√N)²≡−14. The exponent floors on 5 and 11
are both ten, checked for every smaller even exponent by branches.py.
At these minima 3⁴ already makes the prefix abundant. Hence 3 occurs
exactly twice. Every proper divisor must be deficient: if N/r were
nondeficient at an exact power r^a, then its excess multiplied by r,
plus σ(N/r^a), would exceed 7. The index increases under divisibility.

The exponent-box search rank7.py begins with 3² fixed, 5 and 11
open from exponent ten. Each open exponent advances by two. We
split it into its present value and all larger even values. The
local square test uses Jacobi and small factors as in sevenfresh.py,
plus full factorization for local sums of at most 110 bits. Every
geometric sum whose length divides the current length must pass
as well, since it divides that local sum. Failure at an exponent
only discards that exponent. The normalization loop stops after six
skips even if more skips would be possible. No cap on an exponent
is inferred. Nondeficient minima cannot extend, and full equality
is checked explicitly.

Let n,s be the minimum product and its divisor sum, d=2n−s,
and U/V the upper index obtained by saturating open powers. With
k missing bases and U<2V, the next prime q has

    q>s/d,   q(2V−U)<2kV.

The first uses deficiency of nq since q has exponent at least two.
The second follows by saturation. For one remaining prime the
minimum excess s+q(s−dq) must be at most E. For two set

    S=s(q²+q+1),   D=2nq²−S,   H=2V(q−1)−Uq.

Require D>0. If H>0 the last prime r satisfies
S/D<r<2V(q−1)/H and S+r(S−Dr)≤E. The quadratic decreases on
this range. All exclusions at the upper endpoint are therefore
necessary. The native filter is the outward rounding from ranknext.md.
The second run audit11.py replaces it with a segmented Python sieve
and the exact endpoint inequality 2n(qr)²+E≥S(r²+r+1).
It shares the box recursion and local arithmetic with rank7.py.

Both completed in 155575 boxes. The second run checked 24722199
prime trials in the long pair ranges of total span 279776888.
Those are trial counts, not counts of distinct primes. A third, standalone implementation in independent11.py imports
neither the pilot code nor rank7.py. It uses the sharper telescoping
bound (q−1)(2V−U)<kU, advances up to nine invalid powers per
normalization, visits the higher powers first and uses exact integer
arithmetic throughout. It completed 342261 nodes with total pair
span 279835675, also excluding this row. The four other runs in
strong.log remain open. A budget exit never certifies
a row. The initial rank7.log predates the strengthened tests.

## Why interval coverage stops here

branches.py allows **all** exponents on the prescribed prime bases
when enumerating possible digits ≤E. Additional primes are above E.
For (3,5,11;22) a fourth prime ≤22 would already make 9·25·11
times that prime abundant. In all 27 original rows the resulting
superset of digits still misses E. Thus solving the exact equation
on one of these supports suffices for weirdness by complementation.

At every full prefix m, h=gcd(2m,σ(m)) divides E by multiplicativity.
Once its proper total R≥2E, any covered interval [L,R−L] with L≤h
would contain E, contradicting the missing digits. This applies
even if k(G+1)<h. In particular it applies at the prefixes of four
and five primes proposed for the new lift. More generally, for any
odd weird N and unitary prefix m with R≥2E, a central interval at
that prefix must start **above E**, regardless of rank or whether
3 divides N. This is a direct restriction on the usefulness of the
seed hypothesis, independent of the width estimates. Theorems
Internal470.prefixDvdExcess and Internal470.radiusEscape in
Multi.lean check the gcd and radius arguments for arbitrary rank.

## Exact remaining Diophantine test

Choose the first five full powers m, with s=σ(m), d=2m−s>0.
Write the rest as x=u^a, y=v^b for primes u<v beyond the prefix.
Deficiency and saturation give s/d<u and d(u−1)<2s. For fixed u
put A=du−2m≠0 (u is fresh and odd). If A<0 then x<s/(−A) by
deficiency of mx. If A>0, saturation at u gives v≤V=ceil(su/A).
Indeed v<1+su/A by saturating v too.

Let Δ=suv−2m(u−1)(v−1)>0. Exact equality is equivalent to

    (Δx−sv)(Δy−su)=(u−1)(v−1)(2ms+ΔE).

Both factors are positive: for example
(Δx−sv)y=su x−s+E(u−1)(v−1)>0. Hence for A>0 it suffices to
test x≤sV+(u−1)(V−1)(2ms+suVE), since Δ≥1. The bound in
terminal.py can be loose but uses no exponent cutoff. For each x
put S=s(ux−1)/(u−1), D=2mx−S. The linear last prime must equal
(S−E)/D. Otherwise v=floor(S/D)+1 by deficiency at mxv and
saturation. It must divide S−E and

    y = [S+E(v−1)]/[S−D(v−1)]

must be an exact power of v. This leaves just the first five powers
to choose, followed by a finite exact test. No uniform bound on
the cost of the five-power traversal is claimed.

The two exact minima from sevennewfinal18.log and sevenfrontcheck.log
were checked with all last prime pairs and all positive exponents:

|First five powers|u tested|powers x tested|
|---|---:|---:|
|3⁶ 7⁷ 13² 19⁶ 3851⁴|1352|23274|
|3⁶ 7¹³ 13² 19⁹ 2999³|115962|1566957|

Neither admits any completion at E=18. The checkpoint exponents
marked flexible may still increase, so neither entire subtree is
declared closed. branches.py tests 340 synthetic exact completions
covering final exponents 1 through 4.

## Reproduction

From this directory with python-flint installed and assertions enabled:

```sh
clang++ -O3 -std=c++17 -dynamiclib ../pilot/squarefast.cpp -o /tmp/construct470s.dylib
export PAIRLIB=/tmp/construct470s.dylib
python -B branches.py
python -B rank7.py 250000 11,7
python -B audit11.py
python -B independent11.py
python -B terminal.py
zsh check.sh
```
