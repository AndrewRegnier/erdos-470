# An internal-gap obstruction with one unrestricted new prime power

Let B be odd deficient. Write S=σ(B), D=2B−S, R=B−D, h=gcd(2B,S).
Suppose the subset sums X of the proper divisors
of B contain every integer in [L,R−L] and consecutive sums differ
by at most G. Use positive integers L,G satisfying

    2L ≤ h,   2G+2 ≤ h,   S ≥ 10(G+1)(D+2L).

Then B p^a w cannot be weird if p is a fresh odd prime, a≥1, w is
odd and coprime to Bp, and **every prime of w exceeds the excess E**
of the product, with k distinct primes in w subject to

    k ≤ h−1       when 4 | S and D>h,
    k ≤ h−G−2     when 4 | S and D=h,
    k ≤ h/2−1     otherwise.

No bound is imposed on p relative to E, the other primes, or any
exponent. In particular the result addresses arbitrary internal holes
with at most one new prime ≤E. The restriction on w matters.

## Parity and the two windows

Every deficiency and excess here is a multiple of h. When 4 divides S,
oddness of B makes 2B/h odd and S/h even. Thus D/h, E/h and the
normalized deficiency of every full prefix are odd. In particular D=h
or D≥3h. This stronger step fails for an even base. Both 70=2·5·7 and
6071999710=70·331·503·521 start at B=2 with D=h=1, S/h=3
and 2B/h=4. They also lack the size and interval hypotheses.

For U=B or Bp^a write T=σ(U), F=2U−T. Suppose the proper sums
cover [L,U−F−L]. The full sums also cover [U+L,T−L]. When F=h
and h is odd, U is a multiple of h, so the only multiples of h in
the open middle interval are U−h and U, both represented (take all
proper divisors, or take U). When F=h and h is even, U/h is a
half-integer. The sole possible multiple of h in that interval is T/2.
If 8 divides S then T/(2h) is even and E/h is odd, ruling this out.

In fact the midpoint can be handled without that extra factor of two.
If the full number is Uv with gcd(U,v)=1 and E=T/2, then

    T(2σ(v)−1) = 4Uv,     so   T/(2h) divides v,

since gcd(T/h,2U/h)=1 from F=h. Here T/(2h)>1 by size.
No prime of w can divide T/(2h), which divides E. Consequently this
case is impossible for U=Bp^a. For U=B it forces p to divide S/(2h),
giving p(G+1)≤S/4, enough for the lift directly.

## A lift through an arbitrary power

Assume p(G+1)≤S−2L+1. The proper sums of M=Bp^a cover
[L,σ(M)−M−L]. At step i≥1 put z=p^i, V=Bp^(i−1), T=σ(V).
The proper digits are exactly all divisors of V and z times the
proper divisors of B. Put F'=2V−T≤D z/p.

If pG≤R−2L+1, the interval of proper sums of V has length in
integers at least (R−2L+1)z/p, so its translates by zX join.
Adding V then joins as well since zR≥V+2L. This proves the induction
in this case, whether or not V is deficient.

Otherwise p>(R−2L+1)/G>D+2L by the size assumption, and p≥5.
Also zR≥T since T<zS/(p−1). For L≤t≤zR+L take the largest y in X
with zy≤t−L. Then r=t−zy lies between L and L+zG−1, or equals L
at the last endpoint. Use the lower window [L,T−V−L] or upper
window [V+L,T−L] of V. If r lies between them and y=0, cover t by
subtracting z instead, since 1 belongs to X, z>F'+2L and
z≤T−V−2L+1. Thus r−z is in the lower window.
For y>0 use its predecessor y'. Any two successive gaps in X
sum to at most G+1: every sum has a neighbor at distance one,
by toggling the digit 1. Thus r+z(y−y')≤L+z(G+1)−1≤T−L,
and it is at least V+L since z>F'+2L. The same argument at
the last endpoint is unnecessary. Reflection about (T+zR)/2
finishes the lift. The bound z≤T−V−2L+1 used above follows
from p≤(S−2L+1)/(G+1) and G≥2 for odd B>1, with
R−2L+1>S/3 by the size assumption.

## Why the lift must apply

Suppose the product is weird. Then E>R−L, since E≥h and the
proper sums of B are available. If D=h, the two windows give E>S and hence E≥S+h,
unless the midpoint argument already gives the lift. Here E=S is
represented by all divisors of B. For k=0 abundance implies D<S/(p−1).
For k>0 write F=2M−σ(M). It cannot be negative since that would
give E≥w>E, and zero would make M perfect, hence Mw pseudoperfect. Abundance gives

    F/(2M) < Σ_{q|w prime} 1/q < k/E.

As F/p^a>D−S/(p−1), this implies D−2Bk/E<S/(p−1).
For D=h we have 2B/E≤1. For D≥3h the size condition gives
2B/(R−L)<2.2, so D−2Bk/E>0.8h+2.2≥G+2.
If D=2h we are in the smaller range k≤h/2−1, giving
D−2Bk/E>0.9h+2.2≥G+2. In all cases p<1+S/(G+2), which implies p(G+1)≤S−2L+1
by the size condition. The lift applies.

For k=0 the excess now lies in the proper interval of M.
Otherwise, if F≥3h then E<2Mk/F<2M/3, inside the proper
interval since σ(M)/M≥S/B. If F=2h, then 4 does not divide S,
so E<2Mk/F<M/2, also inside. If F=h, the k distinct primes of w
are at least E+1,...,E+k in order. Saturating their powers gives
σ(w)/w < (E+k)/E by telescoping. Thus E<kσ(M)/h<σ(M).
The two windows of M cover E by the midpoint argument, and every divisor of
M is proper in Mw. In all cases complementing gives pseudoperfection.

## Concrete checks

Run python3 -B internal.py. For B=200542191175557 the exact
certificate gives S=397289387476800, D=3794994874314,
h=12823398, G=3, L=27. Consequently an odd weird product in this
family with at most 12823398 new primes must have at least two
of them ≤E (for a nonempty tail). For B=1155 and 815634435 the
data give D=h=6, G=2, L=3. The seed B=61875 has S=121836
with exactly two factors of two, h=66, G=2 and L=23. These are ordinary arguments with
integer seed checks, without Lean verification.

## Iteration without any restriction on primes below E

Assume in addition 4|S, G≤3, h≥100000, L≤h/100, B≥100h
and D≤.02B. For **every** odd u coprime to B with at most h/2
distinct prime factors, Bu is not weird. Up to h distinct factors,
any weird example must have a full prefix M (starting with B,
possibly B itself) of deficiency exactly h and next prime

    p > M−h−2L+1.

More than h/2 primes must remain at that point. For the displayed
200542191175557 seed this proves an unrestricted extension result
through 6411699 new primes. This argument adapts the batch and
210-residue argument in ../pilot/bridge.md to a class of seeds.
It does not assume the earlier numerical core or its exponent checks.

Process the primes in increasing order. Maintain the proper interval
with the original L and maximum gap ≤3. Any new coverage at this
radius preserves the gap bound by old sums below L and reflection.
A nondeficient prefix is pseudoperfect since a positive excess is at
least h and is M below the proper total, and a zero excess is trivial.
Thus at each unfinished prefix M, write T=σ(M), F=2M−T>0,
R'=M−F, W=R'−2L+1. We have F≤.02M by index monotonicity and
W>.97M. The lift above works when 4p≤T−2L+1, using G=3.
Its size condition persists since F/M and L/M do not increase.

Otherwise p>.45M. If p≤W, take the first 64 remaining primes,
including p. All are at most 2.3M, since otherwise abundance gives

    h ≤ F < 2M Σ 1/q ≤ 2(63/.45 + h/2.3) < h.

Use their product t with full exponents. Start with the proper digits
of M, add p, then M, then the remaining 63 prime digits. Each fits
the current interval length, which after p and M exceeds 2.42M.
At each prime scale q insert all remaining proper M digits scaled
by q. Removing 1 from the digit list increases the gap to at most
4 since every old sum is a new sum or one more. The available
length exceeds 64·.45M, greater than 4q.

At each composite scale z|t in increasing order insert all proper
M digits scaled by z. If z has at least eight distinct prime factors,
eight earlier scales obtained by removing one factor are each at
least z/(2.3M). Otherwise delete two prime factors counted with
multiplicity and multiply by any of at least 57 primes outside z
in the batch. These are distinct earlier divisors, each at least
.45z/(2.3² M), strictly below z because (.45M)²>2.3M.
The earlier scales contribute at least .98M times their sum, which
even after subtracting 2L exceeds 3z in both cases. Finally insert
all remaining Md with d|t and d<t. Each is at most t/.45, inside
the available length R't−2L+1. This accounts for precisely the
proper divisors of Mt and completes the batch.

Only p>W remains. The reciprocal bound gives F<2h/.97<3h,
forcing F=h by odd parity. Suppose at most h/2 primes remain.
The ith one, indexing from 0, is at least M+x_i, where

    x_i = 4.25i − 1.02h − 210.

Indeed every 210 consecutive integers in this range contain at
most 48 primes. Pad the reciprocal upper sum to h/2 terms. For
i+j=h/2−1 we have x_i+x_j>.08h and |x_i|,|x_j|<2h. Therefore
M(x_i+x_j)+2x_i x_j>0 since M≥100h. Their reciprocal sum is
less than 2/M, also for a middle term paired with itself. This
contradicts F/(2M)<Σ 1/q.

## Why simply continuing the same interval cannot prove the h case

For B=1155 and u=1163·1171·1181·1187, the product is abundant with
excess 3532974452502. Even at the end, 1150 cannot be a divisor sum.
All usable divisors are proper divisors of 1155, totaling 1149.
Thus no ordering can preserve the original radius 3. The replay
gives an explicit subset for the actual excess, so the example is
pseudoperfect. This demonstrates the interval obstruction for the
basic hypotheses, without satisfying the large-h iteration assumptions.
The same missing sum R'+1 persists whenever all remaining primes
exceed M at a critical prefix with F=h>1. An invariant allowing
persistent holes would be needed there.

## Two-prime repair for small h, with arbitrary powers

The large batch is unnecessary for a bound strictly below h/2.
Here is a version starting at **h=6**, with no valuation assumption.
Suppose B is odd deficient, h=gcd(2B,S)≥6, B≥max(100h,h²,h(h+2L)/2),
D≤.02B, and its proper sums have gap at most 3 and cover
[L,R−L] with 1≤L≤h. Then no odd coprime tail with k≤h/2−1
distinct primes gives a weird product.

At a deficient full prefix M retain the original h, L and gap bound.
Write T=σ(M), F=2M−T, R'=M−F and W=R'−2L+1. We have F≥h,
F≤.02M, W≥.96M. The proof of the single lift still applies for
4p≤T−2L+1: the numerical inequalities used there hold since
T≥1.98M≥40(F+2L). If a current prefix is nondeficient, its
excess is zero or at least h, so the coverage argument finishes.

Otherwise the next prime p>.49M. With j≤h/2−1 primes remaining,
the reciprocal bound gives p<2Mj/F. If F≥2h, then p<M/2<W.
If F=h, then p<M−2M/h. For this last comparison to ensure
p≤W we use **2M≥h(h+2L)**. For L≤h/2 this follows from B≥h².

There must be a second prime q, since F≥6 and 2M/p<4.09.
Moreover

    q < 2M(j−1)/(h−2M/p) ≤ M(h−4)/(h−2/.49) < 1.1M.

Take the full powers p^a q^b. First insert the single digit p,
then M, then q, all within the current length. The available
length T+p+q−2L+1 is at least 4p because p≤W and q≥p.
Insert the remaining proper M digits at scale p (gap at most 4
after removing 1), then those at scale q since R'p>4q+2L.
The total now permits both Mp and Mq since R'(p+q)>Mq+2L.
Thus both degree-one layers are complete.

At total degree d=2,...,a+b insert the scales z=p^i q^(d−i)
dividing the tail in increasing order. Before the first scale z,
two full layers of degree d−1 are available. If d≤a they have
scales z/p and zq/p². Otherwise they have scales z/p and z/q.
Their total is at least Tz(1/p+1/q)>3.7z. Thus even after the
radius cost 2L there is room for the proper M digits at z.
For each subsequent scale z' the preceding one contributes at
least R'z'/3 since q/p<3. This suffices for its proper digits.
At every nonfinal degree there are at least two scales. Their
last two proper layers total at least (4/3)R' times the largest
scale, enough after subtracting 2L to add all missing top digits
M times each scale. The unique final scale omits its top digit.
This gives exactly the proper divisors of the enlarged prefix.
The old gap bound persists as before and the induction continues.

### A separate dynamic certificate with no bound on the gap

For a deficient prefix B, keep the original h. It suffices to have

    L ≤ h,   S ≥ 10(G+1)(D+2L),   S ≥ h(G+1+2L),
    k(G+1) < h,

where k counts all remaining prime bases. At any unfinished prefix
M the saturation bound gives h(p−1)≤F(p−1)<kT by telescoping.
The width inequality p(G+1)+2L≤T+1 follows by multiplication,
using k(G+1)≤h−1. The single lift applies throughout.

For a primitive abundant number, removing its largest full prime
power q^a gives a deficient prefix B with D/B<2/q. Thus q≥101
forces the .02 bound. It does not force a small gap. If the least
prime exceeds 3, the gap after the digit 1 is at least 4 whenever
a second proper digit exists. If 3 is present but neither 5 nor 7
is, the next digit after 3 is at least 9 and the gap is at least
5 if that digit exists. If fewer than two primes occur to odd
exponent, the value of σ at a prefix can also preclude the stronger
parity argument. A product of sufficiently many primes above any
cutoff reaches abundance, so the index alone cannot force passage
through the small-gap seeds.

The sample in dynamic.py checks 90608 preexisting candidate prefixes,
of which 43180 satisfy 0<D≤.02B. With B≤10¹¹, h≥4 and the more
restrictive seed routine L≤h/2, 1430 pass the general dynamic
certificate for at least one fresh prime. These are selected examples,
not a prevalence estimate.

### Lean scope

Run zsh check.sh in this directory with the local pinned Mathlib cache.
Internal.lean proves the two-neighbor lemma from a maximum-gap
hypothesis and the digit 1, the two-window lift of lists, the
dynamic width inequality, and their combination. The reported
axioms for those lemmas are propext and Quot.sound. The further
theorem notWeirdFreshTwoWindows proves the actual conclusion
¬(p*m).Weird for a fresh multiplier p not dividing m under its
displayed two-window, deficiency and excess inequalities. It verifies
distinctness and proper divisibility of the combined list and uses
Classical.choice as well. The multi-prime and two-prime extensions are checked below. The insertion replay in internal.py
checks 10233 prime-power pairs over 1155, testing each weight against
the current width and checking the final total.

## Checked multi-prime theorem

Multi.lean now proves Internal470.notWeirdMulti, the dynamic criterion
above for G≥2. A Seed supplies a duplicate-free list of proper divisors
starting with 1, its total, interval coverage and a maximum-gap bound.
Tail m n l k records the factorization by k strictly increasing fresh
prime bases at least l≥3 with arbitrary positive exponents. The theorem
accepts any common divisor h of 2m and σ(m) with L≤h and k(G+1)<h,
the displayed size inequalities, 0<m and L≤m. Its conclusion is
¬n.Weird. Saturation, the large and small layer cases, all powers,
propagation of the gap, divisibility, and descent at a nondeficient
prefix are proved in Lean. The earlier large-batch argument at equality k=h/2 remains separate. Run zsh check.sh. The multi-prime axiom
report contains propext, Classical.choice and Quot.sound.


## Lean proof of the strict half bound

[Multi.lean](Multi.lean) now proves `Internal470.notWeirdHalf`. For a
`Seed m L 3 (1::ds)`, an increasing fresh `Tail m n l k` with l≥3,
and any h dividing both 2m and σ(m), it proves ¬n.Weird given

    6 ≤ h,    L ≤ h,    100h ≤ m,    h(h+2L) ≤ 2m,
    50(2m−σ(m)) ≤ m,    2k+2 ≤ h.

Subtraction is truncated in ℕ. The proof infers deficiency under
the weirdness assumption. It needs neither h maximal nor m≥h².
For odd h the displayed count is equivalent to k≤floor(h/2)−1.
The proof does not need parity of the seed. It does require the unit
digit, coverage, distinct proper divisors, the correct total and gap ≤3.

The proof uses the same two-prime repair with a different insertion order.
After a failed single lift, p≥0.49m. With F the deficiency, Fp<2km,
and (F−h)(p−h)≥0 gives hp+hF≤Fp+h². Hence p+F+2L≤m.
The second prime exists, since 2m<hp. With k−1 primes after p,
saturation at p and telescoping from q imply
(q−1)(hp−2m)<2m(k−1)p. These bounds force 10q≤11m.

`pairPowers` first constructs the seed at mpq using p, m, q, then
the remaining proper digits at p and q, their tops, and the proper
digits at pq. To increase one exponent, write w=p^a q^b, with a≥1
and b≥0. The old number is mwq and the new number is mwpq.
Insert proper m digits at wp, then both tops mwq and mwp. All
lower new layers fit individually since their digits are ≤mwp.
The final proper layer at wpq fits by the gap-three test. This partitions
the proper divisors by the exact p valuation. Swapping the two primes
gives induction in either direction. The proof checks distinctness,
totals and coverage throughout. Strong induction on k finishes.
Run `zsh checkRank7.sh` to check the entire local import chain serially.
[Output](halfLean.log) reports only propext, Classical.choice and
Quot.sound. The earlier Multi source and manifests are preserved in
`preHalf/`. Only the Multi digest and its enclosing manifest digest
changed in the existing manifests.
