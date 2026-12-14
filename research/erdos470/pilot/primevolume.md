# Counting excess-two solutions with prime squarefree part at every deficiency

Let A(X) count odd N≤X satisfying σ(N)=2N+2 with squarefree part
a prime. Then

    A(X) ≤ X^(349/1152+o(1)),     349/1152 = 0.30295138…

This improves the exponent 19/48 for this family in
[squaremesh](squaremesh.md). In particular the sum of N^(−s)
over these solutions converges for every real s>349/1152.
There is no bound on the deficiency, rank or prime exponents.
This counts integers by N, whereas [prefixpair](prefixpair.md)
counts primes by p with a deficiency ceiling. Neither result
implies that the set is empty. Every solution here would be
odd weird, since 2 is missing from distinct odd proper-divisor
sums and complementation would otherwise represent it.
Ordinary proof for review.

## Removing small primes and higher odd exponents

Work on X≤N<2X, write N=p^h m², p∤m, h odd, and take
p on dyadic scale X^b. Put

    θ=349/1152,   b₀=θ−3/16=133/1152,   w=(4θ−1)/3=61/864.

All counts allow factors X^o(1), including dyadic choices, and
scale exponents can incur O(1/log X) rounding. At b≤b₀ use the
prescribed squarefree part bound of squaremesh, section
“Saving more when the prescribed squarefree part grows”.
For each p it gives exponent max(3/16,(3−5b)/14), since the
full part on the prime of odd exponent is at least p. Adding b
costs at most θ by monotonicity and b₀>3/40.

For h≥3, multiplication of the equation by 1−p gives
p^h dividing σ(m²)+2(p−1). Also σ(m²)<2m² since N has
excess two and m² is a proper divisor (an abundant divisor
would scale to excess at least three, and a perfect one gives
a common factor of N and σ(N)). Hence p^h≪m² and b≤1/6+o(1).
For fixed p,h,

    p^h m² ≡ −1 modulo σ(p^h)/2.

The coefficient is invertible. Unit square roots give X^o(1)
classes by CRT, at most four at the power of two. Since the
modulus is ≥p^h/2 and m≪√(X/p^h), the count after summing p
costs at most

    X^o(1) ( X^b + X^(1/2−7b/2) ).

This suffices for b≥b₀. Only bounded h occur here.

## The linear prime and the product interval

Now h=1, b≥b₀, m on scale X^a with a=(1−b)/2. Since
(p+1)(2m²−σ(m²))=2(m²−1), each m determines p. We may assume
L=a−θ>0. We must save L in the counting exponent relative to a.

A power means a full exact prime power of m. A single is one
of exponent one. By the elimination in [productwindow](productwindow.md)
any power q^j≥X^L suffices. Indeed once u=m/q^j and j are fixed,
writing s=σ(u²), d=2u²−s, D=2m²−σ(m²), that argument gives

    D | u² [u²(s−2)]^(2j) − d^(2j).

Here u≥3 since two distinct odd prime bases alone have limiting
index at most (3/2)(5/4)<2. The integer on the right is positive.
For j≤√(log log X) the divisor bound gives X^o(1) choices,
then at most 2j polynomial roots per D. For larger j just
enumerate the X^o(1) possible bases. Thus assume all powers
have scale below L.

For any product V of powers on scale X^z put u=m/V. We have

    pV² ≡ −1/u² modulo σ(u²),

since σ(u²) is odd and gcd(N,σ(N))=1. The integer pV² has unique
prime-times-square decomposition. As σ(u²)≥u² the count at this
scale is at most

    X^o(1) ( X^(a−z) + X^(b+3z−a) ).                         (1)

It suffices to find z in [L,L+w] since L+w=(a+θ−b)/3.
A saving in the count of u multiplies both terms. We can now
assume that no such product exists.

## Keeping repeated powers out of the large jumps

We have L<2w and L<θ/2, with slack already at b=b₀. If the
singles have product below X^L then m has a powerful divisor
of size ≫X^θ. The count saves θ/2 by summing reciprocals of
powerful integers (there are O(√Y) through Y, by writing them
as squares times cubes). Otherwise some single has scale y>w
or greedily inserting singles reaches the interval.

If any repeated power has scale t>w then t+y>2w>L, hence
t+y>L+w. Eliminate that single as above, counting the remaining
factor of m only among multiples of powerful numbers at least
X^t up to dyadic constants. This saves y+t/2>w+L/2>L.
Consequently every repeated power may be taken of scale ≤w.

## When a single jumps across the interval

Visit products of powers in binary order, the smallest base
the least significant bit. At first reaching X^L the previous
product RW changes to V=R q^j, where W is the product of
all powers with base below q and R uses larger bases. We must
have j=1 since otherwise the jump factor is at most X^w.
Write q on scale X^x, W on scale X^s. Thus

    z>L+w,    z<L+x−s+o(1),    x≤L+o(1),    W divides u=m/V.

Deleting the bases ≥q and the prime p gives, by saturation,

    1/W² ≤ 2−I(W²) ≪ 1/p + (log X)/q,    I(n)=σ(n)/n.

Indeed W² is deficient and the loss in index from a prime r is
at most 2/r when all indices before deletion are ≤2, as here
after first deleting p (which costs O(1/p)). Hence
2s≥min(x,b)−o(1). If x≤b then x−s≤L/2+o(1)<w, impossible.
So x>b and

    b/2−o(1) ≤ s ≤ L−w+o(1) < 2b/3.

The last inequality has uniform slack since L decreases with b.
The positive integer d=2W²−σ(W²) is at most X^(2s−b+o(1)),
below (W²)^(1/4) with power slack. Moreover gcd(W,σ(W²))=1
by unitary divisibility. The uniform square estimate in
[prefixpair](prefixpair.md) therefore gives at most

    X^(3s/7+2s−b+o(1))

possible W after summing d. Counting u by multiples of these W
saves b−10s/7 in the exponent in (1). This covers the overshoot
because

    b−10s/7 − 3(z−L−w)
       ≥ b+11s/7−3L+3w−o(1)
       ≥ 2b/7−3(L−w−b/2)−o(1) ≥ −o(1).

The last affine expression increases with b and vanishes at b₀.
This proves the dyadic bound. Summation gives the asserted count
and the convergence claim.

## Verification scope

primevolume.py checks the rational extrema, a scale grid, binary
jumps and divisor-index inequalities on deficient odd squares,
and product congruences against direct filtering. See primevolume.log.
These are local controls. They do not verify the asymptotic proof
or the prior counting lemmas, and there is no Lean verification.
