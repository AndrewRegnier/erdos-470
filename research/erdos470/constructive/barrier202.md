# The first equality matters in reciprocal packing

Write I(n)=σ(n)/n, D(n)=2n−σ(n), T_n(x)=∑_{d|n,d≤x}1/d and
H_n(t)=T_n(t)+1/t at divisors t. A step at the digit n/t is that
digit minus the sum of the divisors below it. Its width is
n(H_n(t)−I(n)). The initial value H_n(1)=2 is automatic.

**Power saving.** Let n be odd deficient. Let k>1 be its first
divisor with H_n(k)≥2, and R the lcm of its divisors through k.
There exists an absolute c>0 such that, for all sufficiently large
such k,

    R ≤ k^(2−c).

In particular this covers the first strict crossing **if there
was no earlier nontrivial equality**. Equality is a real distinction
in the proof. The exponent c is ineffective here. For even integers the first
weak cutoff is already 2, so there is no corresponding unbounded
sequence.

**If equality is skipped.** For the first strict crossing H_n(k)>2,
suppose log R/log k tends to two. Then R=AC with A prime, A and C
both k^(1+o(1)), C≤k, and eventually

    k=Az,    1<z|C,    z=k^o(1),    H_C(z)=2,    D(C)<2z.

Here z has at least three distinct prime factors. In particular a
uniform power saving holds on first strict crossings with at most
three distinct cutoff primes, without requiring divisibility
minimality. [Run 200](rank200.md) separately treats minimal bases.

**Primitive odd weird numbers.** Let N have every proper divisor
deficient. For a missing excess E=σ(N)−2N>0 let δ≥2 be the width
between the attainable proper-divisor sums surrounding E. Take k
to be the first divisor with H_N(k)≥I(N)+δ/N as in
[Run 199](cutoff199.md). If R=N and log N/log k tends to two, then
again N=AC with A prime and a nontrivial exact equality H_C(z)=2
at some z|C of weight zero and at least three distinct prime factors.
Here k=Az or k=C. In the second case put t=C/z. Then
D(C)≤2z and A<t<A+2z. A strict power saving therefore holds when R=N
and there is no such equality on a proper divisor. No assertion
that the equality is impossible is made.

These statements are ordinary proofs using the subsequence and
counting lemmas of [quadratic packing](packing200.md). The even
analogue of the first assertion is vacuous asymptotically, since
every even n already has H_n(2)=2. The even examples 70 and
6071999710 cannot use the odd least-prime step below.

## The quadratic boundary requires one large prime

In all three settings use the notation of [packing200](packing200.md).
Its estimates require only earlier values ≤M, so allowing H(1)=2
at the first weak cutoff is harmless. In the deficient applications
R is deficient and I(R)≥2−1/k. In the primitive setting we consider
R=N, where I(N)→2 by deleting one prime with largest full power Q.
Indeed E<σ(N/Q)<2N/Q and Q→∞. Also δ/N≤1/k by the crossing.
Work along a subsequence with w(R)=2 where w denotes limiting
logarithm to base k. A further extraction is always allowed.

Here are the equality details in the accounting, to distinguish
locks that actually stop the selection from incidental ones.

* No first nonterminal omission is possible. In (3) of packing200
  it would require B=1 and j=r. The unspent capacity x is positive.
  The weight-one overflow from this omission rules out every later
  lock using a new prime. Thus the vanishing array costs at most its
  remaining capacity, not twice that capacity. Another positive
  group is necessary, and must again have j=r. Both j=r=1 and
  j=r=2 are excluded by the two comparisons in the section
  “Equality in the exponent forces a lock” there. The comparisons
  use only the prohibition on locks with a new prime, even if a
  different earlier lock occurred.
* If selection reaches the vanishing array without a terminal
  decision, the estimate there gives at most H unless the proof
  deletes one retained prime y. The latter estimate is H+w(y),
  hence total at most 1+w(y). Equality requires w(y)=1, which
  already gives the desired prime with complement ≤k. In the
  infinite-group case freeze a prefix strictly past the first
  group and then let the prefix grow. Its smallest retained weight
  tends to zero, and the discarded positive tail tends to zero.
* At a terminal decision the excluded copies must weigh exactly
  one since their complement fits. In the repeated-base case the
  whole excluded power P has weight one, fits by the full-power
  cap, and locks. If B is nonempty, the triggering lock includes
  B and its lcm with P has weight above one, impossible. If B is
  empty and the group has only one base the full power fits, so
  this is not an omission. In the repeated-base plus singleton
  case with B empty, the repeated power also fits, allowing omission
  of at most one copy, whereas this terminal rule requires two.
* For an all-fitting terminal group its product P has weight one
  and B is empty. If it contains n≥2 copies of weight x=1/n,
  remove one prime p and start at P/p. Append all complementary
  prime copies in descending order. There is an overflow since
  the final weight is 2−x. The first overflow c avoids the lock
  P and therefore has weight strictly above one. Its last prime
  t has positive weight at most x. Now c/t locks since every
  prime in it has weight at least w(t), and its lcm with P has
  weight at least w(c). This is impossible.

Hence a prime A of weight one exists with C=R/A≤k. It occurs
linearly by the full-power cap. No assumption that every prime
of C has vanishing weight is needed. In what follows we work
on R, since the truncated values through k are unchanged.

## Transfer to a much smaller equality

Let M be the threshold and write h=M−2≥0. In the primitive case
h=O(1/A+1/k) by deficiency of C and δ/N≤1/k. Otherwise h=0.
Here C is deficient and

    0 < 2−I(C) ≤ 1/k + 2/A,      D(C)=k^o(1).

In particular C is composite. Since k|R and C≤k, either k=Az for a divisor z of C,
or k=C, in which case take z the last divisor of C through C/A.
In either case z≤k/A has weight zero. Separating the A-layer gives

    2 ≤ H_R(k) ≤ I(C)+H_C(z)/A,
    2−D(C)/C ≤ H_C(z) ≤ 2+h.

For the second line use H_C(z)≥AD(C)/C and
(A+1)D(C)≥2C in the deficient case. In the primitive case
use H_R(k)≥I(R)+δ/R instead, yielding H_C(z)≥I(C)+δ/C.
The upper bound uses z<k and the earlier threshold.

We justify why the resulting error k^(−1+o(1)) forces exact
equality, even when z is unbounded. Put X=lcm{t|C:t≤z}. For
bounded z the denominators are bounded. Otherwise the total
reciprocal mass on X-divisors above z is at most
1/z−(2−I(X))+k^(−1+o(1)). The corresponding part on multiples of
b|X, 1<b≤z, is at least 1/z−(2+h−I(X/b))/b by earlier values
through z/b. Subtract to bound the outside mass by

    (I(X)−I(X/b))/b + k^(−1+o(1)).

Here I(X)≤I(C)<2. The first term is ≥1/z², because removing any
prime factor of b loses at least the reciprocal of its full power,
which is at most z in size. Thus the error is absorbed by doubling
the first term. The small-powers estimate (2) of packing200 with
η=1 and empty initial product gives X=z^O(1). Indeed only the
outside bound is used there, and replacing I(X) by 2I(X) preserves
the strict exchange estimate with the stated cutoff 1000 log z /
log log z and changes only the absolute pair-count constant.
As z|X, any nonzero difference H_C(z)−2 is at least 1/X in
absolute value. This proves H_C(z)=2.

The value z=1 is impossible. Write G(C) for the greatest step of C,
so G(C)≥2 by the least odd prime. If k=A≥C, the step at C has
width D(C). In the deficient settings C has no strict gap because
all its divisors are below k. Thus D(C)≥2, whereas the crossing
gives D(C)≤2C/A<2. In the primitive setting δ≤D(C) at this step.
The greatest step on C occurs at some digit >1, so its complementary
cutoff t<C is earlier than k. Thus G(C)<(σ(C)+δ)/A since
H_C(t)≤H_R(t)<M. This implies 2(A−1)≤G(C)(A−1)<σ(C)<2C,
contradicting A≥C+2.

If k=C>A and z=1, all proper C-digits are below A. The step at
A is D(C)−(C−A)>0, so C−A<D(C)=k^o(1). In the deficient case
D(C)≤2C/A by the first display of this section and H_C(1)=2.
In the primitive case D(C)<2C/A by abundance. Thus D(C)≤2
eventually, impossible since C−A≥2.

This proves the first weak assertion by contradiction, since
z>1 is earlier than k. In the first strict deficient case, if
k=C>A the step at A is D(C)−(C/z−A), using the equality at z.
It has to exceed D(R)=(A+1)D(C)−2C>0. Put t=C/z>A. Then
0<t−A<D(C)≤2C/A, so t/A→1. Now D(C)≤2zt/A and D(R)>0 implies
D(C)>2zt/(A+1). Both endpoints differ from 2z by o(1),
since z,D(C) have weight zero. Consequently D(C)=2z, but then
D(R)=2z(A+1−t)<0 by oddness. Hence k=Az and D(C)≤2C/A<2z.

For primitive N and k=C>A, the same step at A gives
0<t−A<D(C), since its width is at least δ. Abundance gives
D(C)<2zt/(A+1)=2z+o(1), so only an upper bound is immediate.
However H_C(z)=2 and H_N(z)<M do not by themselves give a
matching lower bound.

Finally every divisor of X has no strict gap. Otherwise H_X(s)>2
at some s|X by monotonicity of truncated sums, so H_R(s)≥2+1/X
would exceed M at s≤X<k. Therefore [the two-prime exclusion](rank200.md)
applies to z on X. A prime power z is impossible as well. The
prime-power proof of [cutoff199](cutoff199.md) applies with a weak
crossing since I(X)>2−1/z, the reciprocal tail remains strictly
below 1/z and every full power is at most z. Here X>z because
X=z would give D(X)=1 and the odd least-prime step exceeds it.
For exponent one in that proof the last comparison becomes
pD(X/p)≤2X/p, still impossible since X/p<p and D(X/p)≥2 for
X/p>1. Thus ω(z)≥3.

The compactness statements are uniform in their stated classes.
If a claimed power saving failed, choose a sequence with log R/log k
tending to at least two. The preceding quadratic estimate forces
limit two and the corresponding contradiction applies.
