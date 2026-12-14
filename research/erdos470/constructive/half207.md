# What a proper gap above half the deficiency would require

Write D(n)=2n−σ(n) and I(n)=σ(n)/n. Let G*(n) be the largest
difference between consecutive subset sums of the proper divisors.
It equals the largest step b minus the sum of all smaller digits,
by inserting digits in increasing order. A positive step persists,
and adjoining a digit only adds a possible gap from the old total
to the digit. Put G*(1)=0.

Suppose V is odd deficient and minimal under divisibility with
G*(V)>D(V)/2. **No gap-free assumption is needed.** Choose any
witness b|V, b<V, with step g>D(V)/2 and put k=V/b.

1. Every t^a exactly dividing V, t prime, has C=V/t^a satisfying
   t=⌊2C/D(C)⌋ with nonzero remainder. Equivalently
   D(V)<2V/t^(a+1) for each such t.
2. Every such k exceeds every full prime power and has at least
   three distinct prime factors. This last conclusion uses two
   exact finite calculations for the small two-prime cases.

The conjectured bound 1/2 is sharp if true. For V=3q with q≥7
prime, the proper gap is q−4 and D(V)=2q−4. A violation is
unknown even without a lower bound on the number of primes.
The parity arguments require odd divisors. In particular the
proper digits 1,2,5 of the even base 10 give G*=2=D(10),
and 10 divides both 70 and 6071999710.

## Deleting a full prime power

Proper divisors L>1 of V satisfy G*(L)≤D(L)/2, so D(L)≥2,
and D(L)≥4 for composite L by the least odd prime step.
V cannot be a prime power. For t^a the largest proper step is
D(t^(a−1)), at most D(t^a)/2 since D(t^a)=tD(t^(a−1))−1.

Fix t^a and C as above. Put d=D(C), r=td−2C. Then
D(Ct^i)=d+r σ(t^(i−1)) for i≥1. If b>C then t divides b.
The scaled divisors below b contribute t times the total
below b/t in V/t and all C-divisors also contribute. Thus

    g ≤ t G*(V/t)−σ(C) ≤ (D(V)−σ(C))/2,

impossible. We show r<0. Suppose r≥0, so D(V)≥d+r.
If b<C and b|C the step on C already rules this out.
Otherwise with b<C take the next C-divisor u>b. If u<C
then g≤b−u+d/2, impossible. If u=C, the proper C-divisors
all occur below b. If t²|b, b/t is an additional digit. Hence

    C−b + [t²|b] b/t < (d−r)/2 ≤ C/t.

For t²|b the left side is at least C/t. Otherwise b=tC/j
with j|C and j≥t+2 by oddness. Again C−b≥2C/(t+2)≥C/t.

It remains to treat b=C. Put F=∑_{j|C,j>t}1/j. The additional
digits tC/j below C give g≤d−tCF. If some j lies in (t,t²],
then tCF≥C/t≥(d−r)/2. Otherwise the part L of C on primes
below t satisfies L<t, since a first product crossing t would
be below t². Thus I(C)=I(L)+F and 2−I(L)≥2/(t−1), including
L=1. This gives (d−r)/2=C−(t−1)d/2≤C(t−1)F/2.
Either way g≤D(V)/2, a contradiction.

So r<0, while D(Ct)>0 gives r>−d. These yield the floor
claim. Saturating the t exponent gives I(V)/(1−1/t^(a+1))>2,
equivalent to the stated bound on D(V).

## Why b=C is impossible even with r negative

Now I(C)>2−2/t. We claim F≥2/t². If F<2/t² no divisor lies
in (t,t²/2]. The part L on primes below t must exceed t.
Otherwise I(C)=I(L)+F≤2−2/(t−2)+F for L>1, impossible,
and L=1 fails too. Take the largest divisor u<t of L and
a prime h dividing L/u. Then uh>t²/2 by maximality and the
forbidden interval. Thus u,h>t/2. Any prime factor of C below
t/2 would pair with h to give a forbidden divisor. For t≥5
the divisors below t therefore comprise 1 and primes in (t/2,t).
Their reciprocal sum is less than 1.5 since there are at most
⌊(t−1)/4⌋ possible odd integers there. Adding F<2/t² cannot
give I(C)>2−2/t. For t=3 there are no primes below t in C.
This proves the claim, so at b=C the step is at most d−2C/t<0.
Consequently b<C and k>t^a, excluding all prime-power cutoffs.

## Two-prime cutoffs

Let k=p^i q^j with primes p<q. Define W=∑_{e|V,e>k} k/e.
Then g=b(1−W), so

    W<1,     I(V)>2−2(1−W)/k.

Write b′ for the p-free part of b, L for the lcm of its divisors
through p, δ=2−I(b). Reducing e/k to t/s gives the bijection
t|b, s|k, s<t, gcd(s,t)=1. The terms s=1 consume I(b)−1,
so ∑_{t|b′,t>p} p/t<δ. Saturation gives

    I(b′)>f=(2−2/(pq))(1−1/p)(1−1/q),
    I(L)≥T=∑_{t|b′,t≤p}1/t > f−(2−f)/p > 2−4/(p−1).

For the last bound take q=p+2, giving exactly
2−4/p−2(p−1)/(p³(p+2)²) for the middle expression.
For p≥43, δ<4.1/p. If L>p its least divisor above p exceeds
p²/4.1, so each prime factor of that divisor exceeds p/4.1.
No L-divisor lies in (4.1,p/4.1], by pairing with such a prime.
Thus the small part is at most 3, and at most three larger primes
occur since six pair products would cost more than 6/p. This gives
I(L)≤(4/3)(p/(p−4.1))³<2−4/(p−1). Otherwise L≤p−2
and the index forces L composite, so D(L)≥4 contradicts the
same lower bound.

For p≤41 [pair206.py](pair206.py) and [replay206.py](replay206.py)
use the [two-prime enumeration](rank200.md) with the new threshold.
All powers in L are below p. Require D(L)≥2 for L>1, T>2−4/(p−2),
the displayed f bound and the charge on L above p. Both [primary](pair206.log)
and [replay](replay206.log) give eight triples, all with p=3 or 5.
The primary additionally checks the full gap on L.

Clip the exponents at p,q in both k,V to the last powers through
200 or 160 respectively. For clipped cutoff Z, clipped p,q part Y
of V, and remaining coprime part U, list U-divisors through the
same limit. Let S be their reciprocal sum, B the subtotal of W
using these divisors, t extended by factors of Y/Z and s|Z.
Clipping cannot increase exponent differences. The replay computes
the same subtotal by summing Z/(du) for d|Y and listed u with du>Z.
Each unlisted u costs ≥J/u with J the sum of Z-divisors through
the limit. If H is the upper p,q index using saturation at caps,
a surviving box must satisfy

    H(S+(1−B)/J) > 2−2(1−B)/Z.

Neither traversal leaves a box. The constants bound the retained
lists only. The theorem gives no size bound on V and does not
settle the remaining cutoffs.
