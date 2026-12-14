# A cube-root count across squarefree parts

Write f(N) for the product of primes occurring to odd exponent.
For 1≤F≤X and any positive bound Z=X^o(1), the number of odd
weird N≤X with 0<E=σ(N)−2N≤Z and f(N)≤F is at most

    (F + X^(1/3)) X^o(1).                                      (1)

Without any cutoff on f the count with at most two primes occurring
to odd exponent is at most X^(1/3+o(1)). In particular this replaces
[5/14](smallkernel.md) by 1/3 at excess two. Every odd solution at
excess two is weird, since complementing a representation by proper
divisors would represent 2 as a sum of distinct odd positive integers.
The argument permits arbitrary numbers of primes of even exponent.
These are upper counts, compatible with isolated solutions and even
infinite families. Ordinary proof for review, outside Lean.

Work on X≤N<2X, renaming the dyadic scale X. In the original count,
numbers below the original cube root can be counted trivially, so Z
remains subpower at all scales used. Fix E, at subpower cost. Group
a bounded number of factors into dyadic intervals and write their
logarithms to base X as scales, ignoring o(1) in exponent comparisons.
We allow polylogarithmically many choices of scales and exponents.
Every unitary divisor V (one coprime to N/V) has gcd(V,σ(V))≤E
because σ(V)|σ(N). No divisor is perfect, by scaling.

## A count for prefixes using both sides of a crossing

Suppose M is a unitary divisor of N, with N/M>1 and every prime of
N/M at least P. In a bin M≤Y the number of possible M is at most

    X^o(1) Y / √P.                                              (2)

This counts distinct M. It suffices to consider P>Z, as otherwise
the trivial count works. Every unitary divisor V of M containing
all prime powers of N at bases below T, for 2≤T≤P, satisfies

    0 < 2−I(V) ≤ 2 log₂(2X)/T,       I(V)=σ(V)/V.

Indeed if V were abundant then E≥N/V≥P by scaling. Saturating the
omitted local indices and using ∏(1−1/p)≥1−∑1/p proves the upper
bound. In particular V≥T/(2 log₂(2X)).

Write J for the full part of M on primes of exponent at least two.
Let D be the product of the primes occurring once in M below P.
Then JD≥P/(2 log₂(2X)). For a product A of any subset of D,
put R=M/A. On dyadic bins J≈B, A≈U the number of R is
O(Y/(U√B)), since R is a multiple of J and there are O(√B)
powerful integers in the bin (write each as a square times a cube
of a squarefree number). For each R, I(A)=I(M)/I(R) is confined
to an interval of length O(log X/P). Distinct fractions with
denominators at most 2U are separated by at least 1/(4U²).
Each reduced denominator corresponds to at most E possibilities
for A by the gcd bound. Thus the cost is at most

    X^o(1) Y/√B (1/U + U/P).                                   (3)

If D<√P take A=D. Since D√J≥√(DJ), (3) gives (2).
Otherwise traverse the subsets of D in binary order, smallest prime
as low bit, until first crossing √P. Let the values before and after
be A₋, A₊. If prime q turns on and smaller linear primes w turn
off, A₊/A₋=q/w. The divisor Jw contains every prime power below
q in N because q<P. Thus q≤2Jw log₂(2X). Counting in joint bins,
we may use the smaller of the two bounds (3), hence at most

    X^o(1) Y/√J min(1/A₋, A₊/P)
      ≤ X^o(1) Y/√J √(A₊/(A₋P)) ≤ X^o(1) Y/√P.

This proves (2). Restricting the crossing to linear primes below
P ensures the required prefix really is present.

## Two choices of a divisor for the main count

Write N=H m² where H contains precisely the full powers on bases
dividing f. Let h,a be the scales of H,m, so h+2a=1 up to o(1).
There are at most min(F,X^h) X^o(1) choices for H. For each f the
exponent vectors number X^o(1) by compositions, since ω(f) is
O(log X/log log X) and the exponent sum is O(log X).

If N=U z² for a unitary U then 2Uz²≡−E modulo σ(U). This gives
X^o(1) classes for z modulo σ(U): divide by gcd(2U,σ(U))≤2E,
invert, and note that the resulting right side has gcd at most E
with the reduced modulus since z²|N. Prime-power root counts
and CRT suffice as in [nestedcount](nestedcount.md). Thus H alone
costs at most min(F,X^h) X^(max(0,a−h)+o(1)), which proves (1)
when a≤1/3. Assume a>1/3.

Call an exact prime power of m a block. Each block has scale at most
1/4+o(1). Indeed for its square Q=q^(2i), multiplying the equation
by q modulo σ(Q) gives Q≤2N/Q+Eq, and q≤√Q.

For h≤1/9 take a product V of blocks with scale z in

    (a−1/3)/2 ≤ z ≤ 1/3−h.

Such a product exists. With endpoints l,u one has 2l≤u and 2u≥a,
so at most one block exceeds the upper endpoint (boundary ties
within o(1) are acceptable). Removing one leaves scale at least
a−1/4>l. Use any one block in the window or adjoin smaller ones
up to the first crossing of l. Prescribing U=HV² costs at most
h+z in the exponent. Applying the root count above to m/V costs
max(0,a−z−h−2z) more, giving max(h+z,a−2z)≤1/3.

Now h>1/9, so L=a−1/3≤1/9. For a product V of blocks of scale z
prescribe u=m/V instead. Since σ(u²) divides σ(N), the integer
HV² satisfies 2u²HV²≡−E modulo σ(u²). Thus it has O(1+EX/u⁴)
possibilities for each u. Counting u gives exponent

    max(a−z,1−3(a−z)) ≤ 1/3   if   L≤z≤L+1/9.

If the blocks of scale at most 1/9 sum to at least L, use a first
crossing. Otherwise every remaining block must exceed L+1/9 or
one block suffices. Their total scale exceeds 1/3, so at least
two remain. Three would exceed a=1/3+L. These comparisons can
equivalently be made using actual logarithms, with endpoint errors
of O(1/log X) absorbed by the counts.

## The last two blocks

Write N=MAB, A=q^i, B=r^j where i,j are even. Let x≤y be the
scales of √A,√B, put s=x+y, and t=1−2s the scale of M.
Let b be the scale of the smaller of the prime bases q,r, which
need not be ordered like the powers. We know

    s>1/3,    x>L+1/9,    y≤a−x<2/9<2x.

By (2) the cost of prescribing M is t−b/2 in the exponent.
The square-root count for √(AB) adds max(0,s−t). Since s≥t
this gives s−b/2. Thus b≥2(s−1/3) suffices.

For smaller b put S=σ(A), T=σ(B) and
J=qrσ(M)−2M(q−1)(r−1). Direct expansion gives

    JST=2M(rB+qA−1)+Eqr.

In particular J is positive and J≤X^(t+o(1)), since r/A, q/B
are both ≤X^o(1) by y≤2x. Guess the smaller prime base and J.
They determine at most X^o(1) solutions by the [mixed-power
resultant](mixedresultant.md), which is symmetric in the two
powers. Its proof applies uniformly: the coefficients are polynomial
in X even with E≤Z, the no-common-root argument uses only positivity
of E, and for degree above √log log X the other base can just be
enumerated. Hence the total exponent satisfies

    b+t ≤ 2(s−1/3)+1−2s = 1/3.

This proves (1).

## At most two primes of odd exponent

It remains to consider f>X^(1/3). For f prime, prescribe the
complementary square ≤2X/f and the odd exponent. The missing
base solves a nonzero polynomial of degree O(log X), as the
complement is not perfect. For f=pq write N=V p^i q^j with V
square. If i≥3, on scales p≈P, q≈Q enumerate p and V in
O(P√(X/(P³Q))) choices and recover q by the same polynomial
argument. Interchange if j≥3. If i=j=1 set d=2V−σ(V), S=σ(V).
Then

    (dp−S)(dq−S)=2VS−Ed.

Here d≠0 and a zero factor would give I(Vp)=2 or I(Vq)=2.
Both are excluded. The divisor bound gives X^o(1) pairs per V.
Thus in each case the count is at most X^(1/2+o(1))/√(PQ)
on the bin, as required.

[Finite controls](cubeaggregate.py) · [Output](cubeaggregate.log).
Run `python3 -B cubeaggregate.py`. These check scale choices, both
sides of prefix crossings, spacing in bins of actual deficient
integers, and the mixed identities at signed offsets. They do not
certify the asymptotics or constitute a Lean verification.
