# A conditional two-prime construction and the first wide gap

Write S(m)=σ(m), D(m)=2m−S(m), and G(m) for the maximum successive
difference among subset sums of **all** distinct divisors of m,
including 0 and S(m). The usual excess test follows by complementing
a subset in the proper divisors. The results below are ordinary
arguments, not Lean proofs.

## A reduction to deficient bases

Assume consecutive primes at height x have gap O(log² x) (Cramér).
For every sufficiently large odd m>1 satisfying

    0 < d = D(m) < ℓ−1,     ℓ = least prime dividing m,

there are at least ≫ m/(d² log⁴ m) distinct primitive odd weird
numbers mpq with p,q fresh primes. Primitive means every proper
divisor is deficient. In particular **an unbounded supply of these
bases would suffice under Cramér**. No such supply is established.
This includes the hypothetical case of arbitrarily large odd
almost-perfect numbers, since then d=1.

Indeed d < ℓ ≤ m^(1/3) for large such m. A prime m has d=ℓ−1,
and for two prime factors counted with multiplicity, m=ℓt with
t≥ℓ, the deficiency is at least (ℓ−1)(t−1)−2 ≥ ℓ−1.
Put S=S(m). Choose the first prime p>S/d. It is fresh since
p>m/ℓ and m is composite. Write

    r = D(mp) = dp−S,     0<r≪d log² m,     p ≍ m/d.

For a fresh prime q, E=S(p+1)−rq is the excess of mpq. Target

    S+p < E < (d+2)p ≤ ℓp,     q > (d+2)p.

The unscaled divisors of m sum to S. Only p itself among p-scaled
divisors can enter a sum below ℓp. No q-scaled digit fits. Thus E
is missing. Equivalently q lies in the open interval

    ((S(p+1)−(d+2)p)/r,  p(S−1)/r).

The endpoints have order mp/r. Their ratio to (d+2)p tends to
infinity since m/(d² log² m) tends to infinity. Its length is
1+p/r ≫ m/(d² log² m). Both endpoints are polynomially bounded in m.
The prime-gap assumption therefore gives the claimed count. For
primitivity mp is deficient. For every other prime t dividing mpq,
write t^a for its exact power. Since E<q and S(mpq/t^a)≥q,
the identity E=t(S(mpq/t)−2mpq/t)+S(mpq/t^a) forces deficiency
after deleting one t.

These bases necessarily escape every fixed rank along an unbounded
sequence. Their index tends to two. With bounded rank pass to a
subsequence stabilizing each ordered base or sending it to infinity,
and likewise for the exponents at fixed primes. The fixed finite part
B and the set P of fixed primes with diverging exponents would satisfy
S(B)∏_{p∈P}p=2B∏_{p∈P}(p−1). The largest odd prime of P cannot divide
the right side. With P empty a perfect B divides a deficient number.
The same argument fails for a saturated factor 2.

This uses the earlier two-prime interval in pilot/gapcharge.md. More
generally let u<v be consecutive subset sums for m with v−u>d.
The same proof targets S+pu<E<pv whenever d² log⁴ m=o(m) and
vd log² m=o(m). Pick the first prime above S/d not dividing m,
skipping at most one since S/d>√m eventually. Then q>pv and
at most one q has to be discarded. If v−u=d, the interval has
length exactly one and a prime gap bound alone cannot guarantee a
hit. No claim about other methods of using Cramér is implied.

### A necessary prefix condition if odd weird numbers do not exist

Still under Cramér, suppose there are no odd weird numbers. Fix any
positive ε<1/2. Then every sufficiently large odd deficient m with
d≤m^(1/2−ε) must satisfy, for **every** integer x with
1≤x≤m^(1−ε)/d,

    x − Σ_{t|m, t<x} t ≤ d.

Indeed a violation gives u equal to that sum and v=x. The interval
(u,v) contains no divisor subset sum. Attainability of v was never
needed for the construction, and the two small-o bounds hold uniformly.
This excludes isolated violations even on a subinterval of a much
larger jump. For fixed d the implication extends to all x up to
m/(log m)^3 for sufficiently large m by the same argument.

For example, all sufficiently large odd m of deficiency two would
have to be divisible by 15. At x=4 the absence of 3 gives a violation,
and then at x=7 the absence of 5 does likewise. At x=12, at least
one of 7,9,11 must divide m. Thus an infinite family of deficiency-two
bases omitting 15 would suffice without requiring m−2 to be prime.
The existence of such a family is also open in this argument.

## A necessary condition for creating a wide gap at arbitrary rank

For a deficient m, G(m)≥D(m) because the proper divisors sum to
m−D(m) before the digit m. Call the strict inequality a wide gap.
For coprime p prime and C put z=p^a with a≥1. Then

    H = D(Cz) + z(G(C)−D(C)),
    H ≤ G(Cz) ≤ max(G(C),H).

For the lower bound take a largest old gap (u,v). In any sum the
top layer contributes z times an old sum. All lower layers together
weigh S(C)(z−1)/(p−1), so the interval from zu plus this weight to
zv is missing if positive in length. Its length is H. For the upper
bound the whole sumset is the union of translates of the unscaled
sumset by p times each attainable sum for Cp^(a−1). Thus the new
gap is at most max(G(C),pG(Cp^(a−1))−S(C)). Iteration gives the
maximum of p^j G(C)−S(C)(p^j−1)/(p−1) for 0≤j≤a. Successive
differences have constant sign, giving the bound.

Consequently if an odd deficient m is minimal under divisibility
with G(m)>D(m), then **every** full prime power p^a exactly dividing
m, with C=m/p^a, must satisfy

    D(m) < D(C),              p = floor(2C/D(C)),
    0 < (2C−pD(C)) σ(p^(a−1)) < D(C).

Indeed G(C)=D(C), and D(m)=D(C)−(2C−pD(C))σ(p^(a−1)).
The displayed strict inequalities force p<2C/D(C)<p+1.
There is at most one possible next prime from each such deletion.
For h=gcd(2C,S(C)), if 4 divides S(C), both 2C/h and D(C)/h
are odd. For odd p the positive difference 2C−pD(C) is therefore
at least 2h. In particular 2hσ(p^(a−1))<D(C). The doubling uses
the oddness of C. This is necessary, not sufficient.

Once a strict gap occurs it persists at every deficient multiple
formed with coprime prime powers, by the lower bound. Conversely
if no deficient divisor has a strict gap, a last linear prime q
on any deficient prefix H has excess S(H)−qD(H). Each gap holds at
most one candidate odd prime because successive candidate excesses
are separated by at least 2D(H). This permits isolated hits.
For a repeated last prime in a primitive abundant completion,
Hq must be deficient but the saturated index must exceed two.
These force S(H)/D(H)<q<1+S(H)/D(H), again at most one prime.

For 70, the even seed 2 has d=ℓ−1=1, outside the strict construction.
The prefix 10 has D=G=2 and the isolated excess 4 at q=7 really
does work. The larger even control 6071999710 already contains the
abundant divisor 70. Neither test rules out these even examples.

## A separate parity test on the actual target

For any strictly increasing list of positive odd digits x₁,…,xₙ
with n≥2 put Tⱼ=Σ_{i<j}xᵢ. The exact maximum successive difference
among sums of an even number of digits is

    J = max_{2≤j≤n} (xⱼ + x₁ − Tⱼ + [j even] x₁).

It bounds the odd-count gaps too. On adding xⱼ, the old even maximum
is Tⱼ−[j even]x₁ and the new even minimum using xⱼ is xⱼ+x₁.
The analogous odd bridge is no larger. Where the two ranges overlap
their combined gaps do not exceed the larger internal gap. Induct
from two digits. Each positive even bridge persists because every
later even selection touching any later digit has sum ≥xⱼ+x₁.

For an odd abundant N, split the proper divisors into reserved digits
and the remaining list x. If the reserve realizes a,a+2,…,b of the
same parity as E, the excess can be missing inside
[a,b+Σxᵢ−[n odd]x₁] only if J>b−a+2. Otherwise the progressions
translated by even-count sums cover every required parity value.
This applies to every partition with at least two remaining digits.
It is a necessary spacing test, not a proof that an adequate reserve
exists. Mixed even and odd divisors in both even controls destroy
the count-to-parity implication.

The accompanying check195.py tests the formula on 1969 odd lists,
422 prime-power layers and 3976 synthetic interval endpoint cases.
It provides no evidence of a seed satisfying the unbounded hypothesis.
