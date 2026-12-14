# A common factor in an initial part forces a very small relative excess

Write N=wh odd weird with w deficient supported below B and h
supported at primes ≥B. Let a be the part of h through B^D (by
prime base, including full powers), for fixed D>1. Assume

    I(a)−1 ≥ 1/log B,   G=gcd(a,σ(a))/w ≥ B^(1000D)

where the exponent means 1000 times D. As B grows,

    log(N/(σ(N)−2N)) ≥ G^0.32,
    ω(h/a) ≥ G/B^(10D).

In particular the first inequality bounds **relative** excess with
no bound on h. The second bounds the number of distinct further
primes. These conclusions are asymptotic, outside Lean.

## A starting interval and a forced failure

Some dyadic band of a has ≫_D P/log² B bases by the reciprocal
sum and pigeonholing. The [band digits](../rough_pair_digits.md)
lift through the rest of a, supplying the proper interval of radius
R≤B^(6D). Indeed the band width is exponentially large in B/log B,
its normalized width ≫_D 1/log² B, and the omitted weights after
lifting are ≤a/B. As in [tailpoint](tailpoint.md), keep absorbing
whole remaining dyadic bands of h in increasing order while

    2P(R+1) ≤ H/log² B

where H starts at a. The band straddling B^D uses only the remaining
bases. This preserves the proper H interval and F(wH)≤2+R/(wH).
Every such wH is deficient. Otherwise its nonzero excess would be
at most R but divisible by gcd(a,σ(a))>R, since a contains full
powers. Write Δ=2wH−σ(wH)≥wG.

There must be a first failure, and all remaining bases exceed
H/B^(7D). If s remain, abundance and Bernoulli give
1−Δ/(2wH)>(1−B^(7D)/H)^s≥1−sB^(7D)/H. This proves the second
bound. In particular even a very large support bound can follow
from a much smaller finite set of known prime powers.

## Density without fixing the initial product

For fixed B,w,D impose only the hypotheses above and G≥G₀≥B^(1000D).
The upper natural density among positive N is at most

    exp(−Ω(J log J))/w,    J=floor(G₀/B^(8D)).

Indeed at z=H/B^(7D) the remaining reciprocal prime sum exceeds
G/(4H) by log(2/I(wH))≥G/(2H) and −log(1−1/p)≤2/p.
This exceeds 8J/z for large B. The [simultaneous ordered
moment estimate](roughdensity.md) starting at B applies to h
at every real z≥2B, so it covers this variable z without summing
over a or H. More explicitly, round z down to a power of two y.
At a violation the ordered sum over J distinct primes ≥y dividing
h of their reciprocal products exceeds (3J/y)^J by successive
choices. Its mean through any cutoff is at most
(Σ_{p≥y} 1/p²)^J ≤ (C/(y log y))^J. Summing the resulting
(C/(3J log y))^J over dyadic y≥B gives the estimate uniformly
in the cutoff. Scale by w to return to N. Large prime count by
itself would not justify this density conclusion.

## Controlling an arbitrary number of further primes

Set X=G^0.32, Q the first power of two ≥exp(64X), u the part of h
at primes below Q. Start band summation above Q with wu as in
tailpoint. If wu is deficient we obtain I(N)−2≪exp(−4X).
Otherwise the failed band is below Q, so H≤Q². If all residual
bands below Q had d<P G^0.66/H bases, their combined log index
would be O(X G^0.66/H)=o(G/H). But log(2/I(wH))≥G/(2H).
Thus some residual band t has d≥P G^0.66/H.

Here are the parameter checks for the populated-band proof of
tailpoint. We have H≤P², d≥G^(0.66−.007), T(H)≥H/log B,
T(H)≤H+R by nonpseudoperfectness, and R+1≤2G^.006.
Take L=ceil(log P), J=ceil(X²). Then

* (R+1)4P/d < H/log² B, so the pair differences and their
  products join by predecessors.
* log binom(floor(d/5),J) ≫ X² log G, whereas
  (L+1)log(2P)=O(X²). Thus the seed covers the required initial
  scales with radius A≤P^O(J).
* log binom(floor(d/2)−L−1,L) ≫ L log G and 2^L<P. For scales
  with few spare bases, Hd/(4P)≥G^.66/4>R+1. Also d≫J and
  d/log² B tends to infinity, so the consecutive block repair works.
* T(t)/t≥d/(2P), A/t≤P^(O(J)−d). Hence the lower interval
  joins the top proper H digits at scale t. Since log t≥d log P,
  the width then exceeds Q(A+1).

Lift through the rest of u and attach w as in tailpoint, giving
F(wu)≤2+A/(wu)≤2+Q^−2. Band summation finishes the proof.
The exponents .32 and .66 leave slack in both directions. This
uses no distribution theorem on shifted primes.

## Application to incomplete prime supports, including w=3

Fix ν<1.354, suppose I(w)≤ν and log w≤B. Set τ=2/I(w).
There are constants c,η>0 depending only on ν such that, for
sufficiently large B, if

    Σ_{B≤p≤B^τ, p prime, v_p(h) even} 1/p ≤ c

(count absence as even), then

    log(N/(σ(N)−2N)) ≥ exp(B^(1+η)),
    ω(h) ≥ exp(B^(1+η)).

Thus a sparse set of omissions and even exponents is permitted
in reciprocal weight. This improves the scope of the earlier
[consecutive support argument](../consecutive_deficient_core.md)
for a quantitative obstruction, though it still allows enormous
continuations. The application uses the positive-shift Baker–Harman
input as stated there. We have not independently verified that
published input in this calculation.

Choose 1/.677<α<β<2/ν and θ<.677 with αθ>1. In every dyadic
interval (x/2,x] with B^α≤x≤B^β, that input supplies ≫x/log x
prime sources p with a prime receiver r|p+1 above x^θ. Remove
r>x^(1−δ) for a sufficiently small fixed δ>0 by the [endpoint
sieve](roughcost.md). At least b x/log x sources remain for fixed
b>0. All receivers lie between B and B^τ. Missing receivers cost
at most 2cx/(δ log x) sources by Brun–Titchmarsh. Choose c so
this is below b x/(4 log x). In at least one such band at most
b x/(4 log x) sources have even or zero exponent, since otherwise
their total reciprocal weight exceeds a fixed positive constant
(sum over disjoint dyadic bands, then reduce c). At least
b x/(2 log x) edges therefore survive.

Take D=2. Each surviving receiver divides both a and σ(a), since
p has odd exponent. Each receiver accounts for at most 2x^(1−θ)
sources. Hence log gcd(a,σ(a))≫x^θ≥B^(αθ), and
Mertens’ theorem on the whole interval gives I(a)−1≥
1/log B (use the whole interval, whose reciprocal weight is at
least log(2/ν)−c+o(1)). Thus log G≫B^(αθ) and any fixed
0<η<αθ−1 works. For w=3 one can take α=1.49, β=1.495, θ=.676
and η=.006.

For the special equation e=2w, every receiver above B is already
impossible because gcd(a,σ(a)) divides e. This last exclusion
needs neither log w≤B nor weirdness. In fact under the displayed
support condition any positive excess is divisible by a product
of primes with log at least a constant times B^(αθ).

[Finite controls](tailgcd.py) · [Output](tailgcd.log).

## A strict improvement with no condition on omissions or exponents

Keep I(w)≤ν<1.354, log w≤B and put Y=B^τ. There exists a constant
ε=ε(ν)>0 such that **every** odd weird N=wh in this regime satisfies

    log(N/e) > (1+ε)Y.

Their upper natural density for fixed B,w is ≤exp(−(1+ε)Y)/w
(after shrinking ε). In particular for w=3 this rules out even
e=6 through log h≤(1+ε)B^1.5. In fact for the exact equation
e=2w the log h conclusion requires neither weirdness nor log w≤B.

Here is the argument. Suppose a product m of full powers of h
has I(m)≥τ−o(1/log B) and log m≤(1+ρ)Y, for small fixed ρ>0.
The [saturation loss inequality](tailsigma.md) with λ=u(Y)/log Y
bounds the total loss from missing and repeated primes by
(ρ+o(1))/log Y, since B=o(Y). In particular:

* The missing primes in [B,Y/2] have reciprocal sum
  ≤(3ρ+o(1))/log Y since each costs ≥1/(3p).
* In (Y/4,Y/2] at most (2ρ+o(1))Y/log Y bases are missing
  or repeated, since either costs at least 1/(2Y).

Use the same Baker–Harman and endpoint inputs on this one band
(x=Y/2), with ν/2<θ<.677. There are ≫_ν Y/log Y sources with
x^θ<r≤x^(1−δ), and missing receivers now account for
O_ν(Y/log² Y) sources by Brun–Titchmarsh. Choosing ρ sufficiently
small leaves ≫_ν Y/log Y sources of exponent one with receivers
present in m. Thus for a through B³, log gcd(a,σ(a))≫_ν Y^θ,
since all these exponents and receivers persist in a. Also
I(a)−1≥1/log B by the missing-prime bound and Mertens on [B,Y/2].
Here Y^θ≥B^(2θ/ν), with 2θ/ν>1. In particular e=2w is impossible
by divisibility alone, taking m=h if log h≤(1+ρ)Y.

For weird N with log(N/e)≤(1+ρ/2)Y, [tailpoint](tailpoint.md)
supplies such an m, since log m≤log(N/e)+110 log B. The G bound
above contradicts this relative excess. For density use instead
m the part through Y(log B)^5. Outside upper density
exp(−Ω(Y log B))/w it meets the index condition by the ordered
moment estimate of [tailcover](tailcover.md). Those with
log m>(1+ρ)Y cost ≤exp(−(1+ρ−o(1))Y)/w by the smooth reciprocal
sum there. For all others the G lower bound just proved exceeds
exp(B^(1+η)) for any fixed 0<η<2θ/ν−1, so the density estimate
above suffices. This gives both claims with ε=ρ/2. No numerical
value for the improvement is asserted.
