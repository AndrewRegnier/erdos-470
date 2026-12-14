# Two-prime exclusion and the remaining three-prime cutoffs

For odd deficient m whose proper divisors have no strict gap,
**every** divisor F with exactly two distinct prime factors satisfies
T_m(F)+1/F<2. This includes equality exclusion, with no rank, size
or exponent cutoff on m. The finite part uses [pair_all200.py](pair_all200.py) and [replay_pair200.py](replay_pair200.py).
This strengthens the earlier two-prime finiteness result and removes
the bounded-prime alternative for three primes. The three-prime result
is a reduction, **not** finiteness.

Write S(n)=σ(n), I(n)=S(n)/n, D(n)=2n−S(n) and
T_n(x)=∑_{j|n, j≤x}1/j. Let G(n) be the largest consecutive difference
between subset sums of all distinct divisors of n. For sorted digits it
equals the maximum of a digit minus the total of all earlier digits.
Indeed such a positive difference persists, and inserting one digit
joins the old set to a translate with no larger new gap than the
difference between the start of the translate and the old endpoint.

Let m be odd deficient, d=D(m)>0, G(m)>d, and assume no proper
divisor has such a strict gap. Let k be the least divisor with
T_m(k)+1/k>2, and v=m/k. Complementing divisors shows that this is
exactly the strict step at v, the largest digit with such a step.
Every full prime power of m is ≤k, since the lcm of its divisors
through k would otherwise be a smaller deficient example preserving
this same inequality. Every proper divisor C>1 is deficient by index
monotonicity and has G(C)=D(C)≥2, by the steps at C and at its least
prime. In particular 1<v<m. These statements use the absence of 2.
For example powers of two have D=1 and the step at 2 only has width
one, so the argument below does not apply to the even controls 70
and 6071999710.

Suppose there are infinitely many distinct such m with
k=p^a q^b r^c, p<q<r primes and a,b,c≥1. Pass to subsequences
as needed. Then k tends to infinity, since m divides lcm(1,…,k).
After discarding bounded exceptions, p tends to infinity, m=Vk
with V<p, and all primes of V are below p. Necessarily D(V)=4 or 5.
At 4 one has d=2, V>2p/3 and (V−2)(S(k)−k)=2k−1. At 5, V is a
square, 3|V, 5∤V, V>5p/6, and (2V−5)(S(k)−k)=5k−d with 1≤d≤4.
In both cases q=O(p), and r=O(p²) at 4 or r=O(p) at 5.

The assertions about sequences allow bounded exceptions. We prove
them below.

## Reciprocal charges

Write δ=2−I(v). The sum of k/j over j|m above k is less than 1,
since T_m(k)>2−1/k and I(m)<2. Multiples of k consume I(v)−1.
Whenever s|k and t|v with t>s and s∤t, the remaining budget
therefore pays s/t for the divisor kt/s. Distinct such divisors
together cost less than δ. We have I(m)>2−1/k. If v′ is v with
all powers of p removed, then

    ∑_{t|v′, t>p} 1/t < δ/p,
    I(v) ≥ I(v′) ≥ I(m)(1−1/p)(1−1/q)(1−1/r).

The first line takes s=p, and the second uses submultiplicativity
since m/v′ is supported on p,q,r. Set V=lcm{t|v′:t≤p}. Thus

    I(V) ≥ T_{v′}(p) > I(v′)−δ/p.                       (1)

## The two-prime exclusion

For this section use F=p^a q^b, p<q, in place of k and v=m/F.
Assume T_m(F)+1/F≥2. We need no earlier-cutoff hypothesis. Replace
m by the lcm through F, preserving this inequality and the hypothesis
on proper divisors. All full prime powers are now at most F. Since
m is deficient, the total cost F/j above F is strictly below one.
Equivalently, in lowest terms j/F=t/s,

    ∑_{t|v} ∑_{s|F, s<t, gcd(s,t)=1} s/t < 1.                  (A)

This is a bijection by cancellation against F. Again let v′ be
the p-free part of v, V the lcm of its divisors through p, δ=2−I(v).
The charges with s=p and the saturated p,q bounds give

    I(v′)>f=(2−1/(pq))(1−1/p)(1−1/q),
    ∑_{t|v′,t>p} p/t < δ ≤ 2−max(f,I(V)),
    T=T_{v′}(p)> f−(2−f)/p > 2−4/p.

For the last inequality put q=p+2, minimizing f. With z=1/[p(p+2)]
the surplus over 2−4/p is (1−1/p)(z−z²).

### Exact small-prime cases

For p≤41 the program enumerates every possible V by including
powers below p at primes below p. It rejects nondeficient prefixes
by index monotonicity and uses G(V)=D(V) for V>1. For each surviving
T it increases q until the displayed lower bound reaches T, and
also checks the tail charge on V alone. The only triples (p,q,V) left
are (3,q,1) with q=5,7,11,13,17 and (5,q,3) with q=7,11.

Write m=p^A q^B U where U is coprime to pq. Take L=200 for the
primary calculation, L=160 in an independent integer replay.
At each of p,q truncate both the exponent
in F and that in m at the last exponent with power ≤L. An exponent
in m at the cap uses saturation as an index upper bound. Write D
for the divisor list of truncated F and J for that of the quotient
of the truncated p,q-part of m by truncated F. These are subsets
of the true lists for F,v since truncation cannot increase exponent
differences. Write F₀ for the truncated F, so F₀≤F.
Enumerate every possible list T₀ of
U-divisors through L by retaining prime powers through L. With
S=∑_{t in T₀}1/t it charges a subtotal B₀ of (A) on products
t e with t in T₀ and e in J, using s in D. Each omitted U-divisor
t>L costs at least C/t with C=∑_{s in D,s≤L}s, disjoint from the
subtotal by coprimality. Hence

    I(U) < S+(1−B₀)/C.

If this upper bound times the upper p,q indices exceeds 2−1/F₀
on any deficient-compatible box the code fails. Intermediate
prefixes are checked as possible completed T₀ lists. Their extensions
are still visited unless the subtotal reaches one or the lower
index reaches two. Thus every box contradicts I(m)≥2−1/F.
The [primary log](pair_all200.log) uses fractions in ascending prime
order. The [replay](replay_pair200.log) uses integer arithmetic
and descending prime order. It checks the V list using D(V)≥2
for V>1 instead of all gaps, then computes the subtotal directly
from all d dividing the truncated p,q part of m with dt>F₀,
charging F₀/(dt). Cancellation gives precisely the reduced fractions
above. The common denominator lcm(1,…,L) times the truncated p,q
part divided by F₀ makes every charge integral. Neither L bounds
the input. Run both scripts with Python 3.10+ and assertions enabled.

### Large p

Suppose p≥43. If V>p, its least divisor above p exceeds p²/4,
so every prime factor of that divisor exceeds p/4. Pairing one
with any divisor of V in (4,p/4] is impossible by the same tail
bound. Thus the part on primes ≤4 is at most 4 (otherwise 9 occurs).
There are at most three primes above p/4 since each distinct pair
costs more than 1/p in the displayed tail. But then
I(V)≤(4/3)(p/(p−4))³<2−4/p. Thus V≤p−2. Since D(V)≥2,
we have V>p/2 and D(V)∈{2,3}. No higher power of a prime of V
occurs in v. Its first omitted power would exceed p²/4, forcing
a prime above p/4 in V and a cofactor ≤3, impossible by the same
index bound. Also q<p², since otherwise f≥2−2/p−2/p² gives
T>2−2/p−4/p²−2/p³>2−2/(p−2)≥I(V).

For t|v coprime to V no s|F lies strictly between t and Vt.
Indeed successive divisors i<j of V have j/i≤4 for i≤4 by
G(V)≤3 and j≤i(i+1)/2+3, and j/i≤V/5 otherwise. Taking the
first x|V above s/t would give tx/s<p/4, violating the charge
bound since s∤tx. For a prime l|v outside V,p,q, take neighboring
divisors h<l<z of F. They exist by the full-power cap. Then
l/h>p/4 and z/l≥V, so z/h>p²/8. Yet the lists of powers of p
scaled by q^i have internal ratio p and disjoint successive lists
have ratio q/p^a<p. Thus no such prime occurs.

Saturating p,q now gives

    1/(pq)>2−I(m)≥2[(p−V)q−V(p−1)]/[V(p−1)(q−1)].

This yields q<V[(p−1)+(p−1)/(2p)]/(p−V)<pV/2. If p|v then
q lies in the forbidden interval. If q|v, the charges with s=p
and t=qx for x|V give pI(V)/q<δ<4/p, whereas pI(V)/q>2I(V)/V>4/p.
Thus v=V. The step at V is D(V), so D(m)≤D(V). Strict inequality
is impossible. For D(V)=2, V and m are nonsquare, forcing even
D(m). For D(V)=3, G(V)=3 forces 3|V and then 3|D(m). Equality
is precisely the exact return excluded below with H=F. This proves
the two-prime assertion.

## Bounded prime cases

If a fixed prime l|k occurs with unbounded exponent, take a
subsequence with its full power Z in k tending to infinity. For
each prime t|m outside the support of k with t≤Z, choose s the
largest power of l below t. The charges s/t≥1/l are distinct by
unique factorization, so at most l such primes occur. The remaining
external primes t>Z have ∑1/t<1/Z by taking s=Z. Dropping these
latter full powers changes the index by a ratio tending to one
since ∑log(t/(t−1))≤2∑1/t. This would give odd deficient integers
of bounded rank with index tending to two, impossible. Indeed on a
subsequence the fixed powers give a product B, diverging prime bases
have limiting index one, and fixed bases P with diverging exponents
would give S(B)∏_{l in P}l=2B∏_{l in P}(l−1). The largest prime in
P cannot divide the right side. With P empty, B would be perfect
and divide a deficient integer. Thus exponents on fixed bases may
be taken fixed. In particular p,q,r cannot all stay bounded.

If p,q are fixed and r diverges, put F=p^a q^b. Then I(m/r^c)
tends to two. The tail terms divisible by r^c cost
F[I(m/r^c)−T_{m/r^c}(F)]<1. For large r the truncation equals
T_m(F). Since this takes only finitely many values, it cannot stay
strictly below 2−1/F, contradicting the two-prime exclusion.

With p fixed and q diverging, (1) yields δ≤2/p+o(1) and
T_{v′}(p)≥2−2/p−2/p²−o(1). For p=3,5,7 this exceeds respectively
1,4/3,23/15, the sums of all possible odd reciprocal terms below p.
For p≥11 it exceeds 2−2/(p−2). If V≤p then V≤p−2 and V>1,
contradicting D(V)≥2. If V>p, its least divisor above p is
composite, exceeds p²/3 by (1)'s tail estimate, and has all prime
factors above p/3 since dividing by any of them gives at most p.
Any prime of V at most p/3 would pair with one of these factors
to give a divisor in (p,p²/3], impossible. At most two primes
can now divide V, since three pair products would contribute
at least 3/p² to the tail. Thus T_{v′}(p)≤1+6/p, a contradiction.

## Structure for p tending to infinity

From (1) we have δ<6/p and I(V)>2−6/p for all sufficiently large
p. Indeed the lower bound (2−1/(pqr))∏_{l=p,q,r}(1−1/l) is
minimized at q=p+2,r=p+4, giving 2−6/p+18/p²+O(p^−3);
subtracting 6/p² still suffices. Here the product uses three primes.

If V>p, its least divisor above p exceeds p²/6 and every prime
factor of that divisor exceeds p/6. There is no divisor of V in
(6,p/6], since pairing it with one such prime would contradict
the tail bound. The part supported on primes ≤6 is at most 6
(otherwise take the first product above 6, at most 36). The
number of primes above p/6 in V is bounded since every distinct
pair contributes at least 1/p² to the tail. Thus I(V) stays below
two by a fixed amount, impossible. Consequently

    p/3 < V ≤ p−2,       2 ≤ D(V) ≤ 5.

V contains the entire powers in m of all primes below p. Otherwise
the first omitted power above p would exceed p²/6, requiring a
prime above p/6 in V. But then V divided by that prime is ≤6,
again incompatible with I(V) tending to two.

For each t|v coprime to V, no divisor s|k lies strictly between
t and Vt. In fact consecutive divisors i<j of V satisfy
j≤i(i+1)/2+5 by G(V)≤5. Together with j≤V this gives j/i=O(√p).
Take the first x|V above s/t. Then tx/s=O(√p), whereas s∤tx
since gcd(s,V)=1 and s>t. A charge would force tx/s>p/6.
We call this the forbidden interval.

Write m=V p^A q^B r^C U where all primes of U are above p and
outside k. Taking t=xy with x|V and 1<y|U gives

    I(V)(I(U)−1) < δ/p.                                  (2)

In particular q=O(p²). To see this, in the only case of concern
q/p→∞, δ≤(2+o(1))/p and I(U)≤1+(1+o(1))/p².
Since

    I(V)p/(p−1) ≤ 2−2(p−V)/[V(p−1)] ≤ 2−4/p²,

even with U the shortfall is at least (2−o(1))/p². Saturating
q,r must cover this up to 1/k=o(p^−2), proving the bound.

## No external prime

Put H=p^a q^b. Consecutive divisor ratios of H are O(p), since
the lists p^i q^j have within-list ratio p and the gap between
successive disjoint lists is q/p^a=O(p). If t is a prime of U,
it is below k. Its neighboring divisors l<t<z of k satisfy
t/l>p/6 by a charge and z/t≥V>p/3 by the forbidden interval.
The same argument with divisors of H shows t>H. By the scaled
H-lists forming divisors of k, we must have r/H≫p². Indeed each list
has internal ratios O(p), while any gap between disjoint successive
lists has ratio r/H.

In this regime r∤v since every full prime power of m is at most k.
Moreover s=H and t=xy with x|V, 1<y|U give
I(U)−1=O(1/(pH))=o(p^−2). If q/p is bounded, then q∤v by
the charge p/q, and p∤v by the forbidden interval at s=q.
Otherwise take q/p→∞. Then V∼p, D(V)=2 by I(V)≥2−(2+o(1))/p,
and δ≤(2+o(1))/p. Saturating p as above now gives
q≤(1/2+o(1))p² since U and r both contribute o(p^−2).
If q|v, the charges s=p,t=qx for x|V give pI(V)/q<δ,
impossible. If p|v, q lies in the forbidden interval. Thus v=VU.

Taking all s|H, t=xy with x|V and 1<y|U gives distinct charges
by coprimality. Hence

    S(VH)(I(U)−1) < Vδ ≤ D(V).

The step at V in VH has width D(V), so minimality gives
D(VH)≥D(V). Also D(VH)=VH(2−I(m))+VH(I(m)−I(VH)).
The first term is below V/r^c=o(1), and the index increment from
r^c after U costs at most 2VH/(r−1)=o(1). By integrality,

    D(VH)=D(V),        D(V)(H−1)=S(V)(S(H)−H).             (3)

We next exclude this exact return, completing the proof that U=1.

### Excluding the exact return

This argument also applies to the preceding two-prime equality
case for p≥43, where D(V)∈{2,3} has already been proved.
In the three-prime setting, by (3), I(V)≥(2−5/(VH))(1−1/p)(1−1/q)>2−4/p for
large p (use V>p/3, H≥pq). Thus D(V)=2 or 3.
Set L=S(V)/D(V). When D(V)=2 the least prime of V is 3
by G(V)=2, and L=V−1. When D(V)=3, V is square since its
divisor sum is odd, its least prime is 3 by G(V)=3, and
L=2V/3−1. In both cases L is an integer congruent to −1 modulo 3.
Now

    L(S(H)−H)=H−1,     S(H)≡1 mod 3.

Write P=p^a, Q=q^b, T_p=(P−1)/(p−1), T_q=(Q−1)/(q−1).
Since S(H)−H≥H/p, we have L≤p−1. Expanding gives

    (p−1−L)T_p Q = (L S(P)−q+1) T_q.

If L=p−1 then q=p^(a+1), impossible. Thus L≤p−2, and
gcd(Q,T_q)=1 implies Q≤L S(P)−q+1<p^(a+1).
In particular b≤a.

If b=1, S(H)≡1 mod 3 forces q≡1 mod 3, S(P)≡2 mod 3,
then p≡1 mod 3 and a≡1 mod 3. Write J=p−1−L. The equation
becomes J(T_p q+S(P))=pP−q, or

    [p(p−1)−J(p+q)]P=Lq−J.

The first form implies q<p² because J≥1 and T_p≥P/p.
Thus 0<Lq−J<p³, forcing a≤2 and hence a=1. But then
(p−L)(p+q+1)=p²+p+1. The left side is divisible by 3
and p−L≡2 mod 3. More precisely, p−L cannot divide p²+p+1:
every prime factor of p²+p+1 except 3 is 1 mod 3 by the order
of p, whereas a positive divisor congruent to 2 mod 3 must have
a prime factor congruent to 2 mod 3.

Suppose b≥2. Put K=L(p+q−1)−(p−1)(q−1). Expanding (3),

    K P Q = L(pP+qQ−1)−(p−1)(q−1),
    0<K<(p/q)²+q/p^(a−1).

Positivity follows from qQ≥q³. If a≥3 and D(V)=2, K is
even since L is even. But q²≤Q<p^(a+1) makes the upper bound
strictly less than 2. If D(V)=3, then K>0 and L≤2p/3−1
give q<2p since (p−1−L)q<(L+1)(p−1). For a≥3 the upper bound is then at most
(p/(p+2))²+2/p<1. Thus a=b=2.

Set x=p+q and y=pq. Then S(H)−H=x²+xy−y+x+1 and
K=(x−1)(L+1)−y. Reducing (3) modulo x−1 gives

    x−1 divides 3L−K²+1.

But q<p^(3/2) implies K<1+√p, and L=(y+K)/(x−1)−1≥p/2−1.
Thus 3L−K²+1>p/2−2√p−3>0 for p≥43. Also y≤x²/4 and
K<3x/4−1 give L<x/4 and 3L−K²+1<3x/4+1<x−1. This contradiction finishes (3).

## No shared prime, and the surviving core

Now U=1. If p|v, the forbidden interval implies q,r>Vp.
In particular q/p tends to infinity, so V∼p and D(V)=2
as before. Saturating p leaves index at most
2−4/[V(p−1)]. The remaining q,r increase it by at most
4/(Vp)+O(p^−4), leaving a shortfall ≫p^−3, whereas
1/k≤1/(pqr)=O(p^−5). Thus p∤v.

If q|v, the charge p/q<δ gives q≫p² and the forbidden interval
gives r>Vq. Saturating p again implies q≤(1/2+o(1))p².
But pI(V)/q<δ≤(2+o(1))/p by the charges with t=qx, x|V.
This is impossible. Finally, if r|v then r≤H by the full-power
cap. Consecutive divisors l<r<z of H would have z/l≫p² by the
same argument as for external primes, contradicting the O(p) bound.
Thus v=V.

At V the step is D(V), strictly greater than d. When D(V)=2,
V and hence m are nonsquare, so d is even, impossible. When
D(V)=3 the least prime of V is 3, giving 3|S(V), 3|d, again
impossible. For D(V)=4 the same nonsquare argument gives d=2.
For D(V)=5, V is square, and 5|V would give 5|d, impossible.
Its least prime is at most 6 since G(V)=5, so 3|V.
Expanding S(m)=2m−d gives the two equations in the statement.
The lower bounds on V follow from I(V)>2−6/p. Both cases
require q=O(p) since q/p tending to infinity would force D(V)=2.
For 4, saturating p,q gives index at most
(2−4/(p−2))(p/(p−1))²=2−Ω(p^−2), forcing r=O(p²).
For 5 the analogous shortfall is Ω(1/p), forcing r=O(p).
These are restrictions only. No nonexistence assertion is made
for the remaining equations.
