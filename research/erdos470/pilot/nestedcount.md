# Counting balanced factorizations by reusing a smaller prefix

Put θ*=(11−√105)/4=0.1882623085… . For each fixed nonzero
integer e and each prescribed squarefree f, the number of odd n≤X
with σ(n)=2n+e and squarefree part f is at most

    X^(θ*+o(1)),

uniformly in f. This improves [3/14](squaremesh.md) and covers
balanced factorizations with any number of prime powers. For odd e
the only possible f is 1, by parity. In particular the estimate
counts all odd weird numbers of any one fixed odd excess and all
odd almost-perfect numbers (e=−1). For the [dominant linear prime](oneprime.md)
construction N=n(2n−3) of excess two, the count up to X is therefore
at most X^(θ*/2+o(1)), with θ*/2≈0.0941312.

For e=2 the bound is per squarefree part. Summing over f≤X^δ gives
X^(δ+θ*+o(1)), useful for small δ. It does not imply a bound of
this strength for the union of all f. Nor does it rule out a single
solution. Ordinary proof for review, outside Lean.

## Statement used recursively

On Y≤n<2Y prescribe f and an integer e with |e|≤Y^(1/4), and
require gcd(n,σ(n))≤C for any fixed C≥1. We prove the count
Y^(θ*+o(1)) uniformly in e,f. This implies the assertion above
since the gcd divides any fixed nonzero e. Use dyadic scales, with
sizes expressed as powers of Y, allowing Y^o(1) for logarithmic
factors and boundedly many scale or exponent choices. In the scale
inequalities below o(1) errors are implicit. Equivalently take limits
of the exponents along any convergent subsequence of scale tuples.

Write H for the product of the exact powers at bases dividing f.
There are Y^o(1) choices for H since f has O(log Y/log log Y)
primes and the sum of the exponents is O(log Y), by counting
compositions. The remaining powers all have even exponents.

Whenever U is H times a product of remaining full powers, n=Uz²
with gcd(U,z)=1, and 2Uz²≡−e modulo σ(U). There are Y^o(1)
possible residue classes for z. Indeed g=gcd(2U,σ(U))≤2C.
Divide by g and invert the coefficient. For any solution the resulting
right hand side has gcd with σ(U)/g at most C since z²|n and
σ(U)|σ(n). At a prime power modulus the number of roots is at most
four times the square root of this local gcd, by removing common
prime powers and counting unit roots. CRT and the divisor bound,
then lifting by g, prove the claim. Thus for U of scale u the
number of completions per U costs exponent

    max(0, 1/2−3u/2).                                            (1)

## Selecting the full powers

Take θ*≤θ≤1/5 and L=1/2−θ. Any such U with L≤u≤2θ
suffices for a total exponent θ: U/H is square, so the cost
including (1) is at most max(u/2,1/2−u). Also H alone suffices
if H≥Y^L, since it costs exponent zero.

Every even full power Q=p^a satisfies Q≤2n/Q+|e|p: the divisor
sum σ(Q) divides 2n/Q+ep by multiplying the equation by p, and
the expression cannot be zero since p∤2n/Q. As p≤√Q this gives
Q≪√Y. Call an exact square p² large if p²>Y^(2θ).

### Two large squares

If two occur, write n=m q²r² with q<r and scales b,c for q,r.
There are Y^((1−2b−2c)/2+o(1)) possible m since its squarefree
part is prescribed. Set P=qr, s=q+r, A=σ(q²r²), d=2m−σ(m)
and h=2m(s−1)−dP. The [two-square identities](squaresdet.md)
are polynomial identities for both signs of e:

    hA=2m(q³+r³−1)+eP,
    2m((3d+h)s−h)=d²(s²+s+1)−hd(s−1)+h²+ed.

Here d≠0, since d=0 gives e=2m(A−P²)>Y^(1/4) for large Y
by A−P²≥q²r. The first identity gives

    |h| ≪ m r/q² + |e|/P ≪ Y^(1−4b−c)+1.

Given m,h the second identity is a nonzero quadratic in s, and
P then follows from dP=2m(s−1)−h. The total exponent is at most

    1/2−2θ+max(0,1−5θ) = 3/2−7θ ≤ θ.

### At most one large square

Set aside that square if present. At least a constant times √Y
remains. If a retained even power Q has HQ≥Y^L, take U=HQ.
Above scale 2θ there is no completion cost. The number of possible
bases costs at most θ for squares by retention, or 1/8 for a≥4
by Q≪√Y. This disposes of the single-factor crossings.

Visit products of retained even powers in binary order with the
smallest base as the least significant bit, always including H.
At the first crossing of Y^L let the entering power be p^a and
let R be the unchanged product outside H. Put W equal to H times
all the retained even powers with base smaller than p. Then

    RW < Y^L ≤ HRp^a.

Write r,t,b for the scales of R,W,p respectively. Since a single
factor does not suffice, R contains at least one larger base with
exponent ≥2. Thus r≥2b. Also W contains every smaller prime power
of n, since a discarded square has larger base than p (the retained
Q has HQ<Y^L and L<2θ).

To see that b≤t, put D=2W−σ(W). The other factors start at p
and include p^a and R, so n/W≥p⁴. More directly n/W≫Y^(1−L)
since W<Y^L. If W were abundant, e≥n/W would be too large.
If W were perfect, e=2W(σ(n/W)−n/W)≥2n/p, again impossible
since p≪Y^(1/4). Saturating the remaining local ratios gives

    1 ≤ D ≪ W ( |e|/n + (log Y)/p ) ≪ W (log Y)/p.              (2)

Indeed the reciprocal of the remaining index is at least the
product of 1−1/q over its prime bases q, hence at least one minus
the sum of their reciprocals.

If the crossing product has scale at most 2θ we are done. Above
this it has no completion cost. Prescribing R,p,a,H costs exponent
r/2+b. Thus only the following region requires a new estimate:

    r+2b ≥ 2θ,   r≥2b,   t≥b,   r+t≤L.                           (3)

At θ=1/5 the direct cost always suffices since r+2b≤4L/3=2θ
by r≥2b and r+b≤L. This proves the starting bound.

## Counting the previous product instead

Suppose the uniform assertion has been proved with exponent γ,
where θ*<γ≤1/5. Take θ=1/(11/2−γ). In (3), r≥θ and hence
t≤L−θ. Also b≥2θ−L>0. We have

    t ≤ L−max(2b,2θ−2b),    b/t ≥ (θ/2)/(L−θ) > 3/4.

For the middle inequality the ratio using the upper bound for t
decreases up to b=θ/2 and increases thereafter. The strict final
inequality holds because θ≥θ*>3/16. By (2) the deficiency
D≪Y^(t−b) log Y is within the fourth-root range on the dyadic
scale of W, with uniform slack. W has the same squarefree part f
and gcd(W,σ(W))≤C by unitary divisibility. For each D the
previously proved estimate thus costs γt for W. Summing over
D costs an additional t−b.

Prescribe RW instead of HRp^a. This costs r/2+γt+t−b.
The completion cost is 1/2−3(r+t)/2 since r+t≤L<1/3.
The total is at most θ exactly when the saving

    r+b+(1/2−γ)t ≥ L

holds, up to the allowed o(1). Since t≥b, the left side is at least

    max(2b,2θ−2b)+(3/2−γ)b ≥ (7/2−γ)θ/2 = L.

The minimum occurs at b=θ/2. This completes the iteration. Starting
at 1/5 the exponents decrease to the smaller root of 2θ²−11θ+2=0.
For each desired accuracy only finitely many iterations are used
before passing to the limsup, so no uniformity in the iteration
number is required.

## Controls

Run `python3 -B nestedcount.py` in this directory.
[Code](nestedcount.py) · [Output](nestedcount.log). The checks cover
rational exponent margins and iterations, 570 crossing endpoints on
a finite grid, 108,162 congruences and 21,145 pairs of exact squares.
The examples use their own signed offsets to test identities, even
when those offsets exceed the theorem's range. The finite checks
do not certify the asymptotic argument.
