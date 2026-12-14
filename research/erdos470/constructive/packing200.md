# Quadratic packing at a first reciprocal cutoff

Write I(n)=σ(n)/n and T_n(t)=∑_{d|n, d≤t}1/d. Let k→∞ be the
**first divisor** of n for which T_n(k)+1/k exceeds M. The same
conclusion holds for the first divisor attaining or exceeding M.
The threshold may depend on n. Put R=lcm{d|n:d≤k}. Assume I(R)≤M
and I(R)→2. Then

    R ≤ k^(2+o(1)).

Moreover along any sequence with log R/log k → 2 there is ε>0
such that M−I(R) ≤ k^(−1−ε) eventually. Consequently **every
unbounded family of divisibility-minimal odd deficient strict-gap
bases suffices under Cramér**, with no further assumption on the
deficiency. We do not know whether even one such base exists.

This is an ordinary proof. The packing estimate itself does not
require oddness. The odd deficient case and the distinction between
constructing a base and constructing a weird number are discussed below.

## The comparison

Work on R throughout. Its divisors through k are unchanged and each
full prime power in R is at most k. The total reciprocal mass W of
divisors of R above k is at most 1/k−(M−I(R)). For b|R, 1<b≤k, let
W(b) be the part on multiples of b. Taking the last divisor through
k/b and applying the earlier threshold inequality gives

    W(b) = (I(R/b)−T_{R/b}(k/b))/b ≥ 1/k−(M−I(R/b))/b,
    W−W(b) ≤ (I(R)−I(R/b))/b
            ≤ I(R)/b ∑_{p^i∥b} p^(−(a_p−i+1)),                 (1)

where p^a_p exactly divides R. The last step uses the loss fraction
(p^i−1)/(p^(a_p+1)−1). Call a divisor above k an overflow.

Use weights w(t)=log(t)/log(k), writing limiting values after taking
subsequences. If b uses boundedly many prime bases, write Z for the
least limiting weight of p^(a_p−i+1) in (1). Every overflow c not
divisible by b has weight at least w(b)+Z. If w(b)+Z>1, we say b
locks the tail. Then W(b)=(1+o(1))/k. Two locking divisors cannot
have lcm of limiting weight above one, since the common mass is at
most I(R)/lcm. Also every overflow of limiting weight one must be
divisible by every locking divisor. Subtracting the lower bound
for W(b) from the upper bound for W gives

    M−I(R) ≤ (I(R)−I(R/b))/(b−1).

Thus a lock also forces M−I(R)≤k^(−1−ε) for some ε>0.

## A bound for small powers

We give the auxiliary estimate explicitly to justify compactness.
Split each full power p^a into marks by taking p^ceil(a/2) and
repeating on p^floor(a/2) until the exponent is zero. For **any**
selection of these marks, removing their product loses a fraction
of index at most the sum of their reciprocals. Indeed remove them
in construction order. Skipping earlier marks only increases the
available exponent, so at the removal of p^e that exponent is at
least 2e−1 and the loss fraction is at most 1/p^e.

Suppose a set of such marks has weights ≤η,
0<η≤1, and start with a fixed number of prime powers on distinct
bases disjoint from the marks, forming B≤k. Assume the residual powers in (1) for B are at least
k^η, its factors are at least k^η, and the largest mark fits with B.
The empty B=1 is allowed. With L=log k,

    ∑ log x ≤ log(k/B)+O(√η L)+o(L).                          (2)

The absolute O constant is uniform, with k tending to infinity first.
Process descending bands (P,U], beginning at U=k^η. Take P=U^(2/3)
until the next P would fall below L^6, then halve U successively,
stopping just before going below 1000 L/log L. Below the stopping
point all marks together have total log weight o(L). For a given
base the entire suffix from its first mark ≤U has product ≤U².
Apply the Chebyshev prime bound to U≤2000L/log L. In each nonempty band drop the smallest
previously accepted mark if necessary for the largest new one to
fit. One suffices since earlier marks are larger. The initial B
never needs to be touched. Write A for the retained product.

Let j≥1 be the greatest number of current marks that can fit with A.
All marks of one base within a band are equal, with multiplicity
at most two. Successive unequal exponents have ratio at least 3/2,
and in the halving bands distinct powers differ by a factor ≥2.
Every j-selection fits. Otherwise single exchanges give b≤k<c
with c/b≤U/P, b∤c, contradicting (1) since
I(R)(L/log P)U/P²<1 uniformly for large k. Choose the j largest x_i.
If r≥3 are omitted, for each selected x_i take pairs of omitted
marks excluding its base, leaving at least r−1 choices of marks.
Replacing x_i by such a pair gives an overflow avoiding the
selected product b. Each has reciprocal mass at least 1/(b x_i).
The ratio to b determines the removed base and the inserted powers,
with at most two choices of equal removed copies and four choices
of equal inserted copies. Thus with J=∑1/x_i,

    binom(r−1,2) J / 8 ≤ I(R)(J + (L/log U)/U).

Here earlier factors each cost at most 1/U and J≥1/U. Hence
r=O(√(L/log U)). The sum of r log U over geometric bands is
O(√η L) and over halving bands O(√L (log L)^(3/2)). At most one
mark per band is ever dropped, at total log cost O(η L)+o(L).
This proves (2). Taking η=1, B=1 gives log R=O(L) since the
product of all marks equals R.

## Positive limiting prime weights

Take a subsequence on which w(R) converges. Order prime copies
with multiplicity by decreasing size, padding with ones. By diagonal
selection all their weights converge. Equal positive limits x form
finite groups. Stabilize within-group prime identities (which copies
have the same base), comparisons with k and the choices below on
further subsequences. The sum of the positive limits is finite.
The remaining array can be taken to have maximum prime weight o(1)
by cutting after a slowly increasing number of whole groups, so
that the total weight removed converges to the sum of the positive
limits. With finitely many groups simply remove them all.

We process the positive groups in order, retaining a product B≤k of
chosen copies. Put β=w(B), H=1−β. Initially B=1. All prior prime
weights are strictly above the next x. The largest next prime fits
with B. For a group of n copies from s distinct bases let j≥1 be
the maximum number fitting with B. Every choice of j fits, since
one exchange changes a product by a factor k^o(1) and crossing would
contradict (1), with residual weight at least x. Put r=n−j.

Here is a useful terminal argument. Suppose b=B times some copies
of the current group locks. If the product of B and all remaining
copies **excluding the bases used from this group in b** exceeds k,
take its first overflow c starting from B in descending order.
It avoids b, so w(c)>1. Its last prime t has limiting weight z>0,
z≤x. Then c/t also locks since its residual weight is at least z.
Its lcm with b has weight at least w(c) since the omitted bases
add at least x. This is impossible. Thus the indicated product fits.
If the excluded copies have total weight at most one, the entire
weight is at most two provided no earlier copies were skipped.

If r=0, retain all n. If the next smaller prime fails to fit,
H≤nx+w(next)<(n+1)x, so the whole selection locks. The terminal
argument applies with nx≤H. If r>0 and s=1, the j copies lock since
their residual weight is at least 2x, earlier residuals exceed x,
and H≤(j+1)x. The entire power weighs at most one. This also covers
a group consisting of a repeated prime and a single other copy
when at least two copies are omitted, by selecting j copies of the
repeated prime alone. Below we explain why these terminal locks
cannot occur after a previous omission.

### A group with more than one base and r>0

We have H=(j+1)x. Otherwise two different j-products lock with
lcm weight at least β+(j+1)x>1. We claim r≤2 apart from the
terminal cases above.

Suppose r≥3. If s≤r one can select j copies leaving at least one
of every base unused. Such a product locks. For s≥3 replace a
selected copy by two unused copies of other bases. This gives a
weight-one overflow avoiding the lock. For s=2 and both multiplicities
at least two, choose the omissions leaving at least two unused of
one base and at least one unused and one selected of the other.
This is possible by first reserving these four copies and distributing
the remaining r−3 omissions arbitrarily. The same contradiction follows.

If s>r select the largest j copies, giving b. There is a nonempty
set P of fully selected bases. Only these contribute to leading
order in (1), giving an upper bound

    (2+o(1)) ∑_{p in P} 1/(bp).

For each p in P replace one p by any distinct *product* of two
omitted copies u,v. The resulting c=buv/p exceeds k. Its multiples
have mass I(R/c)/c=(2+o(1))/c because c uses boundedly many primes
tending to infinity. Intersections with multiples of b or another
replacement have negligible mass, since the lcm gains a positive
limiting weight over c. Each 1/c≥1/(bp). Thus at most one pair
product occurs. All r omissions must be the same prime y. The same
bound now gives ∑_{p in P}p/y² ≤ (1+o(1))∑_{p in P}1/p. Since
p≥y and the number of terms is bounded, all p/y tend to one.
Change the omissions to r distinct bases. There is still a fully
selected base and every replacement now costs (1+o(1))/(bp) in
reciprocal weight before including its multiples. Three pair products
already contradict (1). This proves the claim.

### Accounting for all groups

At the **first** omission not handled by a terminal lock choose
the j largest copies. There have been no omissions before this.
The weight spent so far plus twice the new capacity is

    β+(j+r)x+2(H−jx) = 2−β+(r−j)x ≤ 2.                      (3)

Indeed only j=1,r=2 requires attention. A nonempty B gives β>x.
If B=1 the three primes must be distinct since a repeated prime's
square fits. Write p>q>t. All occur linearly. Multiples of qt
avoiding p cost I(R)p/[(p+1)(q+1)(t+1)] whereas the exact outside
allowance at p is I(R)/[p(p+1)]. This forces p²≤(q+1)(t+1),
impossible.

Fix an overflow c₀ from the first j+1 copies with the old B.
It has weight one and uses no later prime. Thus no later selection
involving a new prime can lock. In each subsequent group all copies
fit or r≤2 as above. In fact r≤j. The only issue is j=1,r=2 with
three distinct primes p>q>t of this later group. In the current B,
replace the first omitted group's retained j-product by a different
fitting selection from that group, giving B′<B. The product B′qt
still overflows, since Bqt does and their ratio has weight zero
while all factors have positive weight. Both products avoid Bp.
Their multiples give outside mass at least (4−o(1))/(Bp²) by the
same lcm estimate, contradicting (1) at Bp, which allows at most
(2+o(1))/(Bp²). Thus each later group costs at most twice the
weight retained. When a group has omissions the capacity left is
x, enough for the strictly smaller next prime. The all-fitting
case was treated above.

## Prime bases of vanishing weight

Freeze any finite prefix of the completed groups, with product B and
capacity H as above. In case of infinitely many groups, ignore the
later positive groups for now. Apply the following argument only to
the array with maximum prime weight tending to zero. All comparisons
(1) still use the original R. Order this array by decreasing *full
power* weight, and take limits λ_i, a summable sequence.

If H=0, a nonempty fixed B locks. This is impossible after an
omission since the capacity immediately after the first omission
is positive, and any later B would contain a prime outside c₀.
Before omissions delete one prime y from B and append the array.
Any first overflow would have weight one and avoid B. Thus the
array weighs at most w(y)≤1, which suffices.

Suppose H>0. If ∑λ_i>H, choose finitely many positive λ_i with sum
above H. Select interior portions of them adding to H, rounding
the powers down to fit with B. Here one can first adjust the real
portions by o(1) to sum to the actual capacity. The resulting divisor
has weight one and locks by its positive residuals. It contains
a new prime, so this is impossible after an omission. Before any
omission, if B≠1 delete one prime y from B and add the array as
above. The resulting product must fit because any first overflow
would avoid the new locking divisor, so the array weighs at most
one. With B=1 there must be at least two interior portions since
each λ_i≤1. Perturb two in opposite directions by a small fixed
amount. This gives two locks with lcm weight above one, impossible.

It remains to treat ∑λ_i≤H, H>0. Fix τ>0 small relative to H and
all earlier positive prime weights. For each λ_i>6τ retain weight
λ_i−3τ, rounded down, appending these factors to B. Their total
limiting weight A tends to ∑λ_i as τ decreases since τ times the
number of λ_i>4τ tends to zero by summability. Disregard all powers
with 4τ<λ_i≤6τ at a total cost o(1) as τ decreases. Each retained
factor and residual now has limiting weight at least 3τ. The other
marks have weight at most 2τ+o(1), and there is room for the largest
since H−A≥3τ if anything was retained. Take η=5τ/2.
Estimate (2) bounds the total full weight of the
remaining array, including retained portions and restoring the
discarded weights, by

    A + (H−A) + O(√τ) + o(1) = H + o(1)

as τ decreases after the subsequence limit. This reasoning does
not need B to be unlocked. Before any omission the prefix weighs
β, and β+2H≤2. After an omission use (3) and the subsequent
two-for-one accounting. Letting the frozen prefix grow restores
any ignored positive groups at a total cost tending to zero.
This proves the quadratic estimate.

## Equality in the exponent forces a lock

Suppose w(R)=2 and no lock occurs. The vanishing array then costs
at most H for each frozen prefix, and there must be an omission.
Otherwise the total is at most one. At the first omission equality
must hold in (3). Since β>x if B≠1, this requires B=1 and j=r,
either 1 or 2. The capacity after this step is x>0. There must
be another positive group since the vanishing array costs at most
the remaining capacity. In this second group again j=r, since any
strict saving cannot be recovered. In this paragraph B denotes
the product retained from the first group, B′ the smaller alternate
selection, x the **second** group's weight, and c₀ the first
overflow of weight one from the first group.

* If j=r=2, retain the two largest copies to form b with B. Some
  current base must be saturated, since otherwise b locks. For
  each saturated base p replace one p by the two omitted copies.
  Duplicate each resulting overflow by replacing B by B′. These
  are still overflows by (1) since the ratios have limiting weight
  zero. They avoid b, and distinct products have negligible overlap
  as in the earlier pair count. Their multiples cost at least
  (4−o(1))∑1/(bp) over saturated bases against an allowance of
  (2+o(1))∑1/(bp).
* If j=r=1 the primes p>q must be distinct, since otherwise Bp
  locks. Put b=Bp. The earlier prime weights are strictly greater
  than x. Therefore for some fixed γ>0 the outside allowance at b
  is at most I(R)(1+O(k^(−γ)))/(Bp²). But c=B′pq is an overflow
  by the same exchange, and is missing a factor of B. Its multiples
  avoiding b alone weigh at least I(R)(1−O(k^(−γ)))/(Bp²), reducing
  γ if needed. Indeed I(R/c)/I(R)=1+O(k^(−γ)) by (1)'s index loss
  formula, lcm(b,c)/c grows by a positive power, and c<Bp².
  The earlier c₀ avoids b and is not a multiple of c, since it
  contains no p. Its additional mass 1/c₀=k^(−1+o(1)) cannot
  fit the remaining O(k^(−γ))/(Bp²), since w(Bp²)=1.

Both possibilities fail. Thus every such extracted sequence has a
lock. If no uniform positive saving held along the given sequence,
take a subsequence with M−I(R)>k^(−1−o(1)) and perform the extraction
there. The lock inequality contradicts this. This proves the second
assertion.

## Consequences

More generally R(M−I(R))≤R^(1/2−ε) for some absolute ε>0 when
k is sufficiently large. Otherwise take a sequence on which the
left side has log to base R tending to at least 1/2. It is at
most R/k, so the quadratic estimate forces log R/log k→2. The
second assertion then contradicts this sequence. No effective
value of ε is claimed.

For any odd deficient n with a divisor subset-sum step wider than
D(n)=2n−σ(n), take M=2 and strict crossing. Complementing divisors
shows that T_n(k)+1/k−2 is the step at n/k minus D(n), divided
by n. Set m=R and d=D(m). This preserves the first crossing
and I(m)→2 as k grows. In particular m=n if n is minimal under
divisibility. The step at v=m/k has width v−u>d, where u is the
sum of divisors below v. Thus

    d < v ≤ m^(1/2+o(1)).

In fact d≤m^(1/2−ε) by the stronger assertion. Consequently
**unbounded first strict cutoffs**, even without minimality, yield
infinitely many odd weird numbers under Cramér's conjectured
O(log²x) bound on consecutive prime gaps. Here is the construction. Write S=σ(m) and take the first
prime p>S/d not dividing m. At most one prime needs skipping because
S/d>√m eventually. Then r=dp−S is positive and O(d log²m).
The excess E of mpq equals S(p+1)−rq. Choose a fresh prime q with

    S+pu < E < pv.

The interval in q has length (p(v−u)−S)/r ≥ 1+p/r, which exceeds
log²m by a factor tending to infinity. Its endpoints are of order
mp/r and exceed pv by a factor tending to infinity since
vd log²m=o(m). Cramér supplies primes since the endpoints are
polynomially bounded. No q-digit fits, and the p-scaled digits
cannot bridge the step even with all unscaled digits. Thus E
is missing and mpq is odd weird by complementing proper-divisor
subsets. It is primitive as well. Deleting q leaves mp deficient.
For any other prime t of exact power t^a, put N=mpq. Then
E=t(σ(N/t)−2N/t)+σ(N/t^a), and the last term is at least q>E.
Thus every single-prime deletion is deficient. A finite base alone gives no
prime guarantee. Oddness is necessary to produce odd outputs. Powers of two have
D=G=1 and are outside this sufficient condition. For the even control 70 the prefix 10 has maximum gap equal to
its deficiency 2. The control 6071999710 already has abundant
divisor 70. Neither requires a strict-gap construction.

For the first gap-width threshold of a primitive odd weird N in
[the earlier application](cutoff199.md), the same proof now gives
δ≤N^(1/2−ε) if R=N, since M−I(R)=δ/N. When R is proper it
supplies a deficient strict-gap base with D(R)+(E+δ)R/N≤R^(1/2−ε)
for large k, since that left side equals R(M−I(R)). This does not imply a bound on every
localized missing-sum step or exclude all odd weird numbers.
