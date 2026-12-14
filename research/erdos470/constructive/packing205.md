# A second omission at the first weak cutoff

Use the hypotheses and notation of [Run 203](rigidity203.md).
For odd deficient inputs, the lcm R at the first nontrivial
weak cutoff k satisfies

    R ≤ k^(5/3+o(1)).

For the first strict cutoff or the primitive weird application
with R=N, the exceptional equality alternative of Run 203 holds
whenever R≥k^(5/3+ε), with A≥k^(2/3+ε), rather than the
previous exponents 7/4 and 3/4. All statements are asymptotic.
The strict case retains k=Az, the primitive case k=Az or k=C.
This does not establish exponent one.

## A double use of the outside bound

We use the subsequence, selection and vanishing-array arguments of
[quadratic packing](packing200.md) and [Run 203](rigidity203.md).
Weights are limiting logarithms to base k. An overflow is a divisor
above k. For a fitting product b>1, the mass of overflows not
divisible by b, normalized by I(R), is at most

    (1−I(R/b)/I(R))/b.                                      (1)

For a product c on boundedly many positive-weight primes the
normalized mass of its multiples is (1+O(k^−γ))/c for some fixed
γ>0. Requiring those multiples to avoid b costs a power-small
fraction if lcm(c,b)/c has positive weight. This applies also
to intersections of two distinct products of equal weight whose
lcm gains positive weight.

Terminal cases give R/A≤k for a prime A or weight ≤1 as before.
A first omission of two gives weight at most 5/3. With a first
omission of one copy of weight x, the total is at most 1+3x/2,
and x≤1/3 unless the first group consists of two distinct primes
p>q of weight 1/2, retaining p. Indeed the capacity equation is
β+(j+1)x=1 for earlier weight β and retained count j≥1, and a
nonempty earlier product has β>x. It suffices to treat p,q.

With no further omissions the total is at most 3/2. Otherwise
the next omission is of one copy from j+1 with j≥2. Let F be the
intervening product retained in full. Each earlier one-copy omission
allows at least two different fitting selections, and any combination
of them is possible by the exchange argument. At a later omission,
let B be the largest retained prefix, t the smallest current copy,
b the largest current retention including B, and s the number of
distinct current bases fully used in b. The outside allowance at b
is at most

    (s+O(k^−γ))/(bt).

Indeed the residual weights of earlier bases and partially used
ones are strictly larger than w(t). For each alternative B′<B,
the product B′bt/B is an overflow by exchange. Its multiples
avoiding b cost at least (1−O(k^−γ))/(bt) and overlaps cost only
a power-small relative fraction. The original pq avoids b and
is not a multiple of any of these overflows, since it contains
no current prime. As w(bt)=1, its additional mass exceeds the
power-small errors. Hence if there are m choices of prefix including
B, then s≥m. At the second omission m≥2, at any subsequent
omission m≥4. In particular if j≥3 at the second omission, every
omission after p,q costs at most one third of its group's retained
weight. The retained weight after p is at most 1/2, giving 5/3.

Suppose j=2. Then s≥2 forces three distinct primes a>b>c
of common weight y, now using b for a prime and retaining a,b. Write J=Fabc, w(J)=1/2.
Both pJ and qJ overflow. At p, the multiples of qJ avoiding p
give, by (1),

    qJ ≥ p²(1−O(k^−γ)).

At pFab the overflows qJ and pq both avoid the selection and
their multiples have negligible relative overlap. Multiply the
normalized bound by pJ. Since all earlier weights exceed y,

    (p/q + J/q)(1−O(k^−γ)) ≤ c/a+c/b+O(k^−γ) ≤ 2+O(k^−γ).

Both terms on the left are at least 1−O(k^−γ), so the unspent
normalized allowance is O(k^−γ)/(pJ), reducing γ if necessary.
Any further omission gives a weight-one overflow containing p
and using ac in place of ab at this second group, by exchange.
It avoids pFab and is a multiple of neither qJ nor pq. Its own
reciprocal mass exceeds the unspent allowance. Thus there are no
further omissions. Since 3y≤1/2, the total is at most 1+1/2+y≤5/3.
All counts here are on fixed finite prefixes before passing to
the limit. The residual array of vanishing weights costs at most
the remaining capacity by the earlier small-power estimate.

## Terminal transfer

For R≥k^(5/3+ε), terminal deletion gives a linear prime A≥R/k
and C=R/A≤k. Set z as in Run 203. If z grows then z≤k/A implies
A≥z^(2+η) for some fixed η>0. The transfer argument there gives
an additive O(1/A) error in the outside bound on the lcm X through
z. The main allowance is at least 1/z², so the relative error is
O(z^−η), sufficient for the small-power, lock and leading-count
arguments of quadratic packing. The exceptional exact comparison
with three linear primes of weight 1/2 has error O(z^(2+o(1))/A)=o(1).
Thus X≤z^(2+o(1))=o(A). The rational separation 1/X forces
H_C(z)=2. For bounded z the same follows from bounded denominators.
The remaining transfer in Run 203 uses only X=o(A), z²=o(A)
and A tending to infinity, so applies unchanged.

## Limit of the argument

The count at a second omission with three or more retained bases
can have genuine slack. For instance in the outside tests above,
equal leading scales p∼q∼J and four comparable distinct factors
in J give cost 2 against allowance 3 at the retention of three.
This is a limitation of those tests alone. It gives no integer
example satisfying all constraints. A terminal prime of weight
near 1/2 also falls outside the denominator argument since
A need no longer dominate z². Neither observation is a lower
bound on the true exponent. It is possible that no odd deficient
input has any nontrivial weak cutoff.

## A rigorous barrier at 13/8 for outside-mass arguments

There are odd deficient R with k|R tending to infinity, R the
lcm through k, I(R)→2, all earlier nontrivial H strictly below
two, W<1/k, and **every** outside comparison (1) satisfied, yet

    log R/log k → 13/8.

Here W denotes the unnormalized reciprocal mass above k. These
examples also have H_R(k)<2. They show exactly why retaining
the deficiency in W≤1/k−D(R)/R matters. They disprove an
exponent of 3/2 or one from the listed relaxed hypotheses only.

Start L at 495=9·5·11 and repeatedly multiply by the first
prime above 3L/D(L). With x=2L/D(L), adjoining t gives

    D(Lt)=D(L)(t+1−x),   x′=xt/(t+1−x).

Initially x>18 and D(L)=54. By [Nagura's theorem](https://doi.org/10.3792/pja/1195570997)
at 1.5x≥25, we have 1.5x<t<1.8x. Thus x′/x stays bounded
above and bounded away from one.
Thus x′>t, and t<2L. In particular I(L)→2. Every nontrivial
H is strictly below two on 495 by direct inspection of its proper
steps, and this persists when adjoining any fresh t>2L/D(L).
Indeed the maximum proper spacing on Lt is bounded by the
larger of D(L) and t times the old proper spacing minus σ(L),
by putting the full L block before the scaled proper block.
Both are less than D(Lt). See [the block argument](three203.md).

Take four consecutive primes a₁<…<a₄ starting just above 100L
and let J be their product. Take q<p the next two primes above
0.9J. By the prime number theorem aᵢ∼100L and p∼q∼0.9J. Put

    R=Lp q J,        k=L p J/a₁.

Adjoining these primes in increasing order preserves strict
H<2 away from 1. Indeed I(L)≤2−1/L and the combined index
increment is below 0.1/L for large L, so the pole throughout
is below 3L. The full powers fit. The only overflows are the
multiples of pq, pJ or qJ, since every product missing one
of the four middle primes and one large prime fits. Hence

    kW ≤ k I(R)(1/(pq)+1/(pJ)+1/(qJ)) < 0.07

eventually. The logarithmic ratio follows from R of order L¹³
and k of order L⁸.

For any fitting b=b₀l with l|L, b₀|pqJ, suppose first that l>1.
Take the smallest prime t|l. If t is 3,5 or 11 then the index
loss I(R)−I(R/b) is at least 1/11 by the lost full power.
Otherwise all of the prefix before t divides L/l, and t was
less than twice that prefix, so the loss is ≥1/t>l/(2L).
In either case the outside allowance before normalization is
at least 1/(11b₀L)≥1/(11k), since b₀L also fits. This pays W.

For l=1 and b a nontrivial divisor of J, the normalized allowance
is at least 1/((a₄+1)J), far larger than W. For b=p the only
outside contribution comes from qJ and is at most 1/(qJ)
after normalization, less than 1/(p(p+1)). Similarly for q.
For b=p h with 1<h|J proper, only pq and qJ can contribute
outside. Their combined normalized mass times pJ is at most
J/q+p/q→19/9. If h uses three primes, the normalized allowance
times pJ tends to three, by expanding

    (J/h)(1−[p/(p+1)]∏_{aᵢ|h} aᵢ/(aᵢ+1)).

With fewer primes it diverges. Exchanging p and q gives the same
limits. This exhausts all fitting divisors and proves the claim.

[Exact controls](model205.py) recompute σ and the mass on each
multiple list from the divisors of R/b, without using the three
overflow families. The [record](model205.log) includes the
bit lengths of R,k, number of tested b>1, logarithmic ratio,
kW and D(R)/R. The missing condition is large on the cutoff
scale, since D(R)/R>0.9/L. No actual crossing is inferred.

## What the actual cutoff demands in this configuration

There is also a necessary condition for a true first weak cutoff
in the four-factor configuration. Keep R=Lp q J with coprime
blocks, J=a₁a₂a₃a₄ and a₁ the smallest of the four primes.
Allow the ratios to vary. Suppose p>q, the logarithmic weights
of p,q are 1/2 and those of the four primes and L are 1/8 each.
Assume pq,pJ,qJ exceed k, but pJ/a₁ fits. Then

    G(proper L) ≥ (3/4−o(1)) D(L).

In fact with v=R/k, each of the three blocks p,q,J times all
L-divisors lies strictly below v. The additional block qa₁ times
the L-divisors below v/(qa₁) is disjoint. Its unscaled sum is
at least v/(qa₁)−G(proper L), since the argument has weight zero
and the largest proper L-divisor has positive weight. Indeed
I(L)→2 so L is composite and its largest proper divisor is at
least √L. The step at v is positive, giving

    qa₁ G(proper L) > (p+q+J) σ(L).

The outside test at p gives qJ≥(1−o(1))p². Also
D(L)/L=2−I(L)≤(8+o(1))/a₁ by I(R)≥2−1/k and saturation
of the four primes, p and q. Substitution proves the bound.
The large proper gap can be taken at a divisor of weight zero:
the next digit is at most v/(qa₁)+D(L) because H_L≤2,
and D(L)≤(8+o(1))L/a₁. This gives a concrete additional
constraint that the outside-mass examples do not approach.
