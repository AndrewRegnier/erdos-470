# Run 218 — The first five prime factors repair all 24 cases

[Serial WSL replay](repair218.log) of [the Run 217 scan](test217.py)
found certificates supported on the first five prime factors in **all 24**
squarefree cases with least prime 3, N≤10¹³, 0<E<Q and every exact floor
passing. Every digit used is ≤1785. For example N=724239285 has
E=150=105+35+7+3. The proof below also works beyond the size limit.

## An interval extension with a larger allowed jump

Let R=σ(m)−m. Suppose proper divisor sums cover [L,R−L] with L≥1,
and the proper divisors admit an ordering with each digit at most
G plus the sum of all previous digits, G≥2. Write W=R−2L+1 for
the width in integers. Assume (G+1)W≥Gm. A fresh prime t satisfying

    t ≤ W,     Gt ≤ W+m

preserves both certificates with the same L,G on adjoining **any**
positive power of t. The ratio W/m cannot decrease. For deficient m
and G=2 the first inequality suffices. In that case the threshold
in [Run 208](run208.md) was approximately 2m/3 for near-perfect m.
Here it reaches m−D(m)−2L+1. This lemma uses an order on the digits
and assumes a large initial ratio W/m.

To prove it, a digit no larger than the current width joins the interval
to its translate, enlarging the width by the digit. At step i≥1 set
v=t^(i−1), z=tv. The proper divisors of mv are already present with
width at least vW. The new digits are mv and z times all proper
divisors of m, by coprimality. Order the proper divisors of m increasingly.
Sorting preserves the step bound, since interchanging an inverted
adjacent pair can only lower its maximum step.

* If Gt≤W, insert the scaled digits first. Each fits by the step
  bound. The width then reaches vW+zR≥mv since R≥W≥2m/3.
  Insert mv.
* Otherwise insert z first, which fits since t≤W. Then insert mv,
  since W+t>W+W/G≥m. Each remaining scaled digit fits since the
  starting width plus mv is at least v(W+m)≥Gz.

Each newly inserted digit was at most the previous digit sum plus
one, so the G bound persists in this insertion order. The new width
is at least zR≥zW. Induction proves the claim and permits successive
distinct prime powers whenever the displayed tests hold.

## Six families

For each of the first five rows, **any abundant product of the seed
with powers of at most three fresh odd primes is pseudoperfect**.
For the sixth row the same conclusion holds with a squarefree tail
on primes >23. All 24 scan cases fall within these statements.

| m | D=2m−σ(m) | W | G | L | h=gcd(2m,σ(m)) | cases |
|---:|---:|---:|---:|---:|---:|---:|
| 1155 | 6 | 1144 | 2 | 3 | 6 | 11 |
| 1365 | 42 | 1318 | 2 | 3 | 42 | 3 |
| 1785 | 114 | 1642 | 2 | 15 | 6 | 7 |
| 1995 | 150 | 1810 | 2 | 18 | 30 | 1 |
| 2415 | 222 | 2158 | 2 | 18 | 6 | 1 |
| 85215 | 9150 | 75966 | 4 | 50 | 30 | 1 |

Insert the fresh powers in increasing prime order until the first
nondeficient prefix. A perfect prefix suffices, and any multiple of
a pseudoperfect integer inherits a representation by scaling. At a
deficient prefix u with r distinct primes remaining, the least remaining
prime t satisfies t<2ur/D(u) by abundance and geometric saturation,
using (1−1/t)^r≥1−r/t. Also h divides D(u).

For G=2 and r≤2 this forces t<2u/3≤W(u). At r=3 the same follows
directly from the initial deficiencies except for 1155. In that case
t>1144 forces three primes at least 1151,1153,1163 respectively.
Even saturation fails since
2310·1150·1152·1162−2304·1151·1153·1163=13158144>0.
For G=4 we have t<u/5, sufficient for both tests. Thus the interval
persists all the way to the first nondeficient prefix n.

Its positive excess E=σ(n)−2n is at most R(n)−L. For E≥L it is
therefore represented, and taking the complement represents n.
Otherwise E≡6 mod 12 since 3 divides n and 12 divides σ(n).
In the first five rows only 6 can occur, repaired by 1+5.
In the last row 30 divides E, leaving only E=30. A factor 29 gives
1+29. Otherwise all appended primes exceed 29. To exclude this last
case, enumerate deficient prefixes c starting at 85215. With r≥2
remaining primes the bound t<2cr/D(c) leaves a finite list. For
r=1 the unique candidate is (σ(c)−30)/D(c). The [verifier](repair218.py)
checks 1, 2 and 29 final candidates at tail ranks 1, 2 and 3 respectively.
None is an admissible prime. This last check uses squarefreeness of the tail.

## Evidence

Run `python3 -B repair218.py` beside the original scan. It verifies the
six finite seeds by exact bitsets, the prime bounds and the exceptional
E=30 enumeration. It also instruments the original scan to construct
a witness using only the first five prime factors in each case. The
instrumented scan reuses the Run 217 enumeration, so it does not count
as an independent replay of that enumeration. The general lift is a
written proof. The [manifest](repair218.sha256) records the inputs.
