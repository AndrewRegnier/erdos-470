# Three remaining cases at rank seven

Assume [the preceding reductions](fourrows.md), including deficiency of
proper prefixes. An odd weird number with at most seven distinct prime
factors must have exactly seven. Its first primes in increasing order and
excess E = σ(N) − 2N must satisfy one of the following.

| First primes | E |
|---|---|
| 3,5,17 | 2 |
| 3,7,13,19 | 6 or 18 |

The new exclusion is the entire row 3,7,13,19 with E=2. No bound on
N or its exponents is assumed. This is computer-assisted and conditional
on the earlier inputs. It has no Lean certificate. Two implementations
share GMP, the mathematical reduction and exponent bounds.

## Partition

Start with powers at least 9,7,13,19. The outside and outcheck programs
use the two traversals of fourrows.md. They omit a pair search only if
all four initial powers are fixed at

    M = 3^7 7^3 13^4 19^3 = 146952546135759,  S = σ(M) = 293904846080000.

For exactly M, middle and midcheck take fifth primes t ≥ 1196000.
Each traversal uses all four residues of the pair visit counter.
Some overlap is harmless. For the rest, deficiency of Mt forces
t > S/(2M−S), leaving 152 primes. Write N=M t^a q^b v^c with t<q<v.
For each t take a=1,2,3,4 separately and a≥5 together, dropping fixed
powers only for a failed gcd test. The arbitrary-exponent argument of
fourrows.md applied anew in curvebounds.py gives a≤32 and b,c≤23
throughout. The full calculation is in phase2/bounds. No prior mask
or divisibility heuristic is needed.

## Lattice enumeration

For a group let n,s be the first eligible product M t^a and its sum,
d=2n−s, and α=2n/d. Use the last eligible power for the upper radius β
by the same formula. Take A≤α and B≥β rounded outward on a dyadic grid.
Write X=q+1 if b=1 and X=q otherwise. Similarly Y=v+1 if c=1 and Y=v
otherwise. Put

    f_R(X) = R(X−1)/(X−R) = R + R(R−1)/(X−R).

Near the pole use a segmented sieve, trying both X coordinates. For q>B
the two-prime inequalities in fourrows.md give

    f_(A−δ)(X) − C/q ≤ Y ≤ f_B(X)

for δ≥1/q sufficiently small (we round 1/(x−1) up at block start x).
Indeed in the repeated case the extra denominator (α−1)/q² is less than
1/q. The minimum deficiency after inserting q is at least d. The error
is at most max(E/d,(1+E)/q), covered by C=1+E+floor(E h/d) for q≤h.
When d>h and E=2 one can use C=3. The replay allows another unit.

Take blocks X=x+i, 0≤i<L, with L≤(x−ceil(B))/r and r³≥ceil(B)².
The chord from x to x+L lies above f_B by at most
B(B−1)L²/(x−B)³ ≤ 1/L by the second derivative bound. The difference
of the upper and lower curves is largest at x, by comparing their
derivatives. Thus the chord is within

    f_B(x) − f_(A−δ)(x) + 1/L + C/(x−1)

of any feasible integer Y. Endpoint values are computed by integer
division in units 1/F. The two implementations find every index near
an integer by different procedures.

* curve.cpp and relaxed.cpp take F=2^32 and radius scale 2^42. Round
  the chord drop per step down to k/F modulo one using floored endpoints.
  Allow L+2 additional units for rounding. For the last convergent p/h
  of k/F with h≤L, the phase error over i<L is at most 1/h since
  the next denominator exceeds L (or the approximation is exact).
  Enumerate i p modulo h near h times the starting fractional part,
  using the preceding convergent for inversion. Rounding the center
  down and allowing ceil(h times the error)+1 residues on either side
  suffices by integrality. Wide tolerances revert to every index.
* euclid.cpp uses F=2^30 and radius scale 2^44. Start one unit above
  the floored left endpoint and round the drop down after subtracting
  one unit from the difference. This gives an integer affine majorant
  with at most L+4 extra units of error. List small residues of
  (a i+b) mod m. Reverse the block if a>m/2. For tolerance w<a only
  the first point after each wrap j can qualify. Its residue is
  (b−jm) mod a, so recurse with modulus a, also testing i=0.
  For w≥a enumerate the intersecting intervals directly.

Both apply a pointwise enclosure before expensive arithmetic. In the
primary, floating point only proposes an integer upper bound, which must
pass an exact cross-product check to discard a point. For the native
products X≤2^39+1 and the radius scale is at most 2^44. The scaled
numerator fits in 128 bits, and the remainder times F also fits.
Large pointwise products have overflow guards. The replay selector
passed exhaustive comparisons for lengths and moduli through 32.
The primary strip test retained all 39,584 forced exact hits.

For each remaining q and power b put H=σ(M t^a q^b), D=2M t^a q^b−H>0.
Linear v must equal (H−E)/D. For c≥2 the first two powers require
H+v(H−Dv)≤E, so v>H/D, while saturation gives v<1+H/D.
Thus v=floor(H/D)+1 and v divides H−E. The primary tests whether

    (H+E(v−1))/(H−D(v−1))

is exactly a power of v of exponent at least two. The replay evaluates
the geometric sums through the proved cap, stopping at nondeficiency.
In general p^e divides σ(N/p^e)+E(p−1), obtained by multiplying by
p−1. Replacing the latter expression by σ(N/p^e)−E only works
automatically modulo p. Probable-prime screens retain uncertain inputs.

[Completion totals](phase2/verified.log) include 2,493,344,458 primary
blocks and 3,148,028,388 replay blocks. Widths count integer positions
with multiplicity and differ from earlier censuses. The five small-d
groups use relaxed.cpp in place of curve.cpp. Empty logs left by the
original guard failures are excluded from the manifest.

## Transfer to the three open rows

For E=6 and 18 the same two implementations test

    M = 3^9 7^3 13^6 19^2 = 11763938035394181, S = 23527857267076800,
    t = 1251247.

Both implementations excluded this entire prefix for both excesses,
with arbitrary positive exponents on t,q,v. Other prefixes remain open.
The second power of t gives gcd 63, which cannot divide either excess.
Use the other groups as above with caps 37,20,20. Retain gcd divisors
of 18 and allow both residue classes of q modulo 3. Both excesses are
tested at each final step. The scale guards allow h<2^39. The original
2^38 guard passed for a=1 only, so groups 3,4,5 use crossfix outputs.
Independent integer checks in auditbounds.py confirm both sets of caps
using trial division and the bound K^4/t³ from fourrows.md with
K=(6S+E)t h R and R≤(t l)², l the odd lower bound for q.

The separate transfer census extracts every two-prime interval of width
at least a billion in transport.cpp. These are algorithm-dependent boxes,
not counts of candidate numbers.

| Initial primes | E | Boxes | Integer positions | Upper bound on either final exponent after exceptions |
|---|---:|---:|---:|---:|
|3,7,13,19|6|1,172|7,270,045,722,557|50|
|3,7,13,19|18|2,175|11,158,995,843,345|91|
|3,5,17|2|12,461|1,051,038,668,458,234|387|

For the cap calculation, let k count all open primes including q,v.
Take upper bounds on their bases with product P and maximum J. Let
F be the fixed divisor sum. For any nonempty subset still open,
freeze the other open powers with product W. In the saturation identity
of fourrows.md, the sum of frozen divisors is at most 2^k W. Thus
the first error is at most k 2^k F W P/Z where Z is the smallest
remaining p^(e+1). The excess error is at most E P J/Z since one
power is at least Z/J. As the saturated difference is a positive integer,

    Z ≤ (k 2^k F + E J) P W.

Start at W=1 and update the bound B to floor(B²/minbase) after each
freeze. The v bounds use the same near-pole and decreasing-function
argument as before. For two exceptional q values, 1399072933 and
4294901753, solveedge.cpp runs the exact one-prime traversal separately
before applying the uniform bound elsewhere. See phase2/edge.log and
phase2/transferfull.log.

### Both final exponents one

[Reconciliation](phase2/linearverified.log) excludes b=c=1 in all
15,808 extracted boxes. For each of 14,530 step-two slots the check
confirms an even starting exponent and gcd(2n,F(p+1)) not dividing E,
where n is the minimum prefix and F its fixed local sum product.
An odd exponent would make p+1 divide that local geometric sum.

For fixed prefix m,s and d=2m−s, test the closest q directly. Farther
out use the decreasing v=(s(q+1)−E)/(dq−s), the congruence
s(q+v+1) ≡ E mod d, and the discriminant of the two roots.
The alternative for costly fixed cases enumerates the divisors of
(dq−s)(dv−s)=2ms−dE with verified complete factorization.

When earlier primes are open, let U=σ(fixed)∏p, V=fixed∏(p−1)
over those primes. With q≤h, v≤R, the positive integer
U(q+1)(v+1)−2Vqv is bounded above by

    [k σ(fixed)(h+1)(R+1) + E] ∏p / T,

where k now counts just the open earlier primes and T=min p^e.
Indeed p^(e+1)≥T for each error in the product expansion, and the
excess term is E ∏(p−1)/∏p^e ≤ E ∏p/T.
Split the smallest current power into its present value and the next
allowed progression until this bound rules out the branch. rest45.cpp
uses divisibility by gcd(U,2V) and checks the excess error is below
one half. For E=2 both linear primes are 1 modulo 3, so s≡2 modulo 3.

The last fully open 3,5,17,257,65539 box uses lastlinear.cpp instead.
Only 65539 is 1 modulo 3, so its exponent must be 1 modulo 3.
After advancing to the first such power the code permits all later
even exponents. It sieves q and recursively intersects the linear v
interval between the minimum and saturated prefixes, retaining only
possible primes whose successor is coprime to the assigned radical.
The last test means gcd(v+1,3·5·17·257·65539)=1, and similarly for q.
The transfer census uses one coverage calculation per box and has no
second full replay. In particular it leaves mixed exponents elsewhere
and all smaller intervals outside this transfer claim.

## Reproduction

Use the GMP and Python-flint setup in squareclosure.md, assertions
enabled, and an empty phase2 directory in a separate replay copy.
The generators use source files from the previous reductions.

~~~sh
mkdir phase2
python3 outer.py
python3 middle.py
python3 runout.py 8 4 outside outcheck middle midcheck
python3 curvebounds.py >phase2/bounds
python3 auditbounds.py >phase2/auditbounds.log
python3 -c "from maprows import build; [build(n) for n in ('curve','relaxed','euclid','rest45','lastlinear')]"
python3 striptest.py >phase2/striptest.log
/tmp/r7build/euclid test >phase2/euclid.test
python3 curvejob.py curve 6
python3 repaircurve.py
python3 curvejob.py euclid 3
python3 bridge618.py >phase2/cross.log
python3 audit618.py
python3 finish2.py >phase2/verified.log
python3 transport.py
python3 transfer.py >phase2/transfer.log
python3 solveedge.py >phase2/edge.log
python3 transferfull.py >phase2/transferfull.log
python3 linearwide.py 2 >phase2/linearwide.log
python3 linearrest.py >phase2/rest.log
python3 linear3.py >phase2/linear3.log
awk '($6>0)+($9>0)+($12>0)+($15>0)+($18>0)>=4' phase2/leftlinear-2 | head -59 | /tmp/r7build/rest45 >phase2/rest45.log
python3 finishwide.py
/tmp/r7build/lastlinear <phase2/leftlinear-2 >phase2/lastlinear.log
python3 checktransfer.py >phase2/linearverified.log
~~~

The original sequential rest45 run was stopped after 59 complete rows.
finishwide.py reuses those outputs and runs rows 60–71 individually.
The last two counters in wide71.log are cumulative within each process.
The final box uses lastlinear. A fresh run of bridge618.py uses the
larger guard from the outset, so finish2.py accepts cross logs without
crossfix. Timings are not part of the mathematical checks.
