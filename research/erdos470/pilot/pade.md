# A uniform bound for the square branch of a near-dominant power

Let n=pm be odd with σ(n)=2n+2, p prime, p>m>1. Suppose q^(2k)
exactly divides m and 3q^(4k)≥2m. In the branch where (q+1)/2
is a square, **q≤2^512, independently of k**. Consequently there are
only finitely many n in this branch. This is an ordinary proof, without
a Lean verification or a claim of priority.

By [oneprime](oneprime.md) and [oddnew](oddnew.md), 24 divides k and
m=q^(2k)(q+1)G(q)/2 is a square, where

    G(x)=1+x+x³+⋯+x^(2k−1).

Thus G(q)=u² with u a positive integer. This is the only place where
the square hypothesis on (q+1)/2 enters. We prove the bound using
only G(q)=u², q an odd prime and k a positive multiple of 24.

## Simultaneous approximation

Write L=2k, s=k/4, J=k/24, U=1+x−x², V=1−x² and f=U/V.
For F=√f with constant term 1, write a_i=[x^i]F. We have
4^i a_i integral and |a_i|≤2^(i+1). Indeed, expand the binomial
series in x/(1−x²). The coefficients of (1+y)^(±1/2) have absolute
value ≤1 and denominators dividing 4^j in degree j by the central
binomial and Catalan formulas. At x=1/2 the absolute binomial
majorant for the positive half power sums to 2−√(1−2/3)<2.

Choose B=4^L C, with C a nonzero integer polynomial of degree ≤k−s
and coefficient magnitudes ≤2^(4k), such that the truncation A of BF
through degree L−1 has degree <L−s. To see existence, first allow C
coefficients from 0 through 2^(4k). The top s coefficients of the
truncation are integers of absolute value at most (k+1)2^(10k),
so each has fewer than 2^(11k) possible values. Since
4k(k−s+1)>11ks, subtract two inputs with matching top coefficients.
A is nonzero since its initial nonzero term agrees with B's.

Use the sum of absolute coefficients as norm. Then

    ||B|| ≤ (k+1)2^(8k),     ||A|| ≤ 2^(2k+1)||B||.

## Forcing high multiplicity

Assume q>2^512. In the integers modulo q^L, the truncation of F
evaluated at q squares to G(q), since f agrees with G below degree L.
As q is odd and u is a unit, the truncation equals w=±u for one
fixed choice of sign. Write

    R(x,z)=√(f(x+z)/f(x)),   R(x,0)=1,
    A_i=(4UV)^i [z^i]A(x+z),
    B_i=(4UV)^i [z^i](B(x+z)R(x,z)).

These are integer polynomials of degrees ≤deg A+3i and ≤deg B+3i.
Indeed expand R in powers a,b of ΔU/U and ΔV/V respectively,
where ΔP=P(x+z)−P(x). Only a+b≤i matter. The clearing factor handles
all denominators, and each degree in z costs at least one degree
in x from the total possible degree. In particular

    ||A_i|| ≤ ||A|| 2^(2k) 24^i,
    ||B_i|| ≤ ||B|| 2^k (i+1)² 48^i.

For the latter use ||ΔU||=4, ||ΔV||=3 in two variables, and
||U||=3, ||V||=2. For each pair a,b the cleared product contributes
at most 4^i 4^i 3^i besides the translated B.

Since A−BF vanishes to order at least L at zero and F(x)R(x,z)=F(x+z),
A_i−B_i F vanishes to order at least L−i there. All series coefficients
are integral away from 2. Thus q^(L−i) divides A_i(q)−w B_i(q).
For 0≤i≤J, using |w|<2q^k, the absolute value is bounded by

    2^(16k) q^(L−s+3i) < q^(L−i),

by the displayed norms for k≥24 and s−4i≥k/12. Hence all these
differences vanish exactly. Since U(q)V(q)≠0 we have

    A(q+z)=w B(q+z)R(q,z) modulo z^(J+1).

Differentiate and use 2f(q+z)∂R/∂z=f'(q+z)R. Substitution gives a
zero of multiplicity at least J at q for

    W=2UV(A'B−AB')−(U'V−UV')AB.

This substitution does not require dividing by B(q). The polynomial
is nonzero, since otherwise (A/B)²/f has derivative zero and f would
be a constant times a rational square despite its simple poles.
By the norm bounds,

    ||W|| ≤ (36k+24)||A|| ||B|| < 2^(21k).

But (x−q)^J divides W in the integer polynomial ring, so its lowest
nonzero coefficient is divisible by q^J>2^(512k/24)>2^(21k).
This contradiction proves the bound.

## Finiteness

For each fixed q write 2k+1=3h+r, 0≤r<3. Then

    (q²−1)u²=q^r (q^h)³+q²−q−1.

For each r the cubic has no repeated roots, so Siegel's integral
point theorem gives finitely many integral pairs (q^h,u). Each fixes
k and hence m and p=2m−3. No enumeration of those points is claimed.

## Small exponents by short identities

For **both** branches in the opening hypotheses, k≥360 and
n>10^25919. Indeed, [oddnew](oddnew.md) already gives k≥19224 for
the nonsquare branch. In the square branch, the multiples of 24
below 360 with all prime factors of (k−1)(2k+1) congruent to ±1
modulo 8 are 24,48,120,168,264,288. The earlier [small-base
exclusion](excessfresh.md) gives q>10^9.

For each of these six k, [padecheck.py](padecheck.py) reads three
pairs of integer polynomials A,B in ascending order from the
corresponding pade{k}.json. For each pair it verifies that
H=A²−G B² is nonzero and divisible by x^L, L the length of the A
array. It checks at R=2^28 that

    ∑ |A_i| R^i + 2^15 R^(k−1) ∑ |B_i| R^i < R^L,

where subscripts here mean coefficients. Since deg B≤L−k−1, dividing
by R^L shows the inequality persists for larger arguments with the
factor 2^15 replaced by twice their square root. This bounds
|A(q)±u B(q)| strictly below q^L. In the certificates B need not be
a unit at q. To infer one sign vanishes, we use the formal identity
A ≡ BF modulo x^L (or its negative), which is checked separately
below. Thus H(q)=0, forcing q to divide the lowest nonzero coefficient
of H. The odd parts of the gcds across each triple in the order above
are 5,1,5,5,3,1. Finally m>q^(4k)/2 and n>m²>10^(72k)/4.

Replay with python3 -B padecheck.py 359. The generator padefind.py
uses python-flint and lattice reduction to find short pairs. The
checker uses only integer arithmetic and the trial division function
in oddnew.py. The generator can be run in a scratch directory with
arguments 24 48 120 168 264 288. Its choice of short vectors can vary.

### Independent k=24 control

[rootlift.py](rootlift.py) uses the first 24 coefficients of F with
common denominator D=2^42. Put P=D times this truncation. For q=2t²−1
prime above 10^9, one sign w=±u gives the integer h=(Dw−P(q))/q^24.
It is odd since the leading coefficient of P is odd and all lower
coefficients are even. Also |h|<D/t since

    |h|/D ≤ 1/√(q−1) + 300/(q−1) < 1/t

by summing the geometric series for G and using the checked coefficient
bound (t≥22361). Thus t<D. The script checks odd t coprime to 3 as
q≡1 modulo 24. Below D/2^18 it tests the residue for h directly.
Above that threshold |h|<2^18. For each signed odd h the reciprocal
polynomial x^24 P(1/x)+h has exactly one odd root modulo D by its
odd derivative and reduction modulo 2. Invert that root to recover
q modulo D. Then t² is known modulo D/2. The odd roots form two
classes modulo D/4, negatives of each other, since for two odd roots
one of their sum and difference has 2-adic valuation exactly one.
The script lifts the root 1 modulo 4 bit by bit and includes its
negative. Only 11 exact integer square tests remained, all negative.
This control is unnecessary for the polynomial certificates.
