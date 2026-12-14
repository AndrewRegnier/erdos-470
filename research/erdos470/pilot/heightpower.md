# An explicit restriction at every exponent from three onward

Write an odd integer N as mQ, with Q=q^a an exact prime power,
a≥3, and put E=σ(N)−2N. Write m=K y² with K squarefree. Set

    S=1+q+⋯+q^a,   j=(2m+Eq)/S,   H=max(2K, |j|, |j−E|).

Then

    log max(q,y) ≤ (4a)^(212 a⁴) H^(50 a⁴).                       (1)

There is no sign or parity restriction on E and no square-cofactor
assumption. The useful range is small H. The argument is an ordinary
proof for review, using a published hyperelliptic height estimate.

## Consequences for odd weird candidates

Let L=log log N. For fixed C>0, as N grows, if H≤L^C then

    a ≫_C (L/log L)^(1/4).                                       (2)

For any fixed 0<δ<1 the weaker assumption H≤exp(L^δ) still forces
a ≫_δ L^((1−δ)/4). These apply in particular in two settings.

* **Odd excess or deficiency.** For fixed odd E (including −1, 7
  and 11), N is a square by parity, so K=1. Any Q²≥N/L^C with
  a≥3 satisfies (2), since |j|≤2N/Q²+|E|. This includes odd
  squares where every exponent is at least four, provided one full
  power reaches the stated size. It complements the [exact exponent
  two analysis](normsupport.md).
* **A dominant power at positive excess.** If Q>m and
  0<E≤2N^(1/6), then j=K=1. Indeed Q>√N gives
  q^(a−2)≥Q^(1/3)>N^(1/6). Thus 0<2m+Eq<2Q+2q^(a−1)<2S.
  The identity for σ(m) below makes m square. In particular for
  0<E≤L^C, (2) holds eventually without assuming anything about
  the complementary factor. This includes excess two, for which
  every odd solution is weird. In that case H=2 exactly.

Quantitatively, on X≤N<2X set L_X=log log X. The number of
integers having any such power with H≤L^C is at most

    exp(O_C(log X (log L_X/L_X)^(1/4))).                           (3)

This gives a rate in the higher-power cases of [excessfresh](excessfresh.md),
even with growing parameter bounds. It allows isolated solutions.
The bound does not settle balanced factorizations with small full
powers, unrestricted H or the linear and quadratic cases.

## A polynomial with no multiple zeros

For every integer a≥3 and every rational λ, the polynomial

    F(x)=1+x+⋯+x^a−λx

has no repeated root. To see this, suppose z is one. Then z≠0 and

    0=zF′(z)−F(z)=−1+∑_{i=2}^a (i−1) z^i.

Hence t=1/z is an algebraic integer by the monic reversed equation.
Every conjugate of t has modulus strictly less than two, since
∑_{i=2}^a (i−1)/2^i < 1. If t is rational it is therefore ±1.
Neither works: the displayed sum at 1 is a(a−1)/2 and at −1 it
is a/2 for even a and −(a−1)/2 for odd a.

With P=(x−1)F, also (a+1)P(z)−zP′(z)=0, giving

    (a+1)t²−aλt+(a−1)λ=0.

Thus t is quadratic. Its trace and norm are aλ/(a+1) and
(a−1)λ/(a+1). Their difference λ/(a+1) is an integer h.
It cannot be zero, and |ah|<4 forces a=3 and h=±1.
For h=1 the roots are 1 and 2. For h=−1 the polynomial
t²+3t−2 has a root below −3. Both contradict the conjugate bound.
This proves the claim. The degree cutoff matters: at a=2 and λ=3
the polynomial is (x−1)².

## Applying the height theorem

Multiplicativity gives S|2mQ+E. Multiply by q and use qQ≡1 mod S
to see j is integral. Since j≡2m mod q it is nonzero. Substitution
and (q−1)S=qQ−1 give

    σ(m)=jQ−E(q−1),    2K y²=j(1+q+⋯+q^a)−Eq.

Apply [Bérczes, Evertse and Győry, Theorem 2.2, (2.6)](https://arxiv.org/pdf/1301.7168)
over the rationals, with only the infinite place, polynomial jF
for λ=E/j and scalar 2K. The degree is a≥3 and the preceding
argument verifies the simple-root hypothesis. Their parameters
d,s,|D_K|,Q_S are all one (the field is ℚ), and the combined
logarithmic height is log H. This proves (1).

Since N=K y² q^a, (1) yields

    L ≤ log(a+3) + a⁴ (212 log(4a) + 50 log H),

using log K≤log H≤the right side of (1). If a>L then both lower
bounds are immediate. Otherwise log(4a)≤log(4L), proving (2)
and the version for exp(L^δ).

Finally a≤log(2X)/log 3. On the dyadic interval the choices of
j,E are polynomial in L_X and those for q are at most (2X)^(1/a).
Each tuple a,j,E,q determines m exactly. Summing and using (2)
gives (3). The count remains valid as an upper bound for the
corresponding subset of odd weird numbers.

## Checks

Run `python3 -B heightpower.py` with python-flint.
[Code](heightpower.py) · [log](heightpower.log).
Polynomial gcds cover a=3 through 40, j=1 through 9 and E=−16
through 32. Direct divisor sums check 4,973 exact powers through
200,000. Of 21 abundant dominant cases none met the small-excess
cut. Separate synthetic identities exercise that cut on both sides.
Those identities are not asserted to come from divisor sums. The
checks do not independently verify the published theorem or give
a Lean certificate.
