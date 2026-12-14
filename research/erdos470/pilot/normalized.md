# Prime-power extensions with normalized excess two

Take any odd deficient m, put g=gcd(m,σ(m)), and suppose m/g=y²
and σ(m)/g is even. Let p be an odd prime not dividing m, a≥1,
S=1+p+⋯+p^a. Suppose

    n=m p^a,     σ(n)−2n=2g,     y²+p<2S.

If n is weird then **100000<p≤2^320 and a≥129 is odd**. In
particular the reduced denominators n/g in this construction belong
to a finite set. This permits unbounded g and has no restriction on
the number of prime factors. It does not bound the number of n for
each reduced denominator or apply to every normalized excess two
solution. In particular the even numerator hypothesis excludes m
itself being a square.

Write A=σ(m)/(2g). Then AS=y²p^a+1. Multiply by p to obtain
S | y²+p. By size,

    y²=S−p,    A=p^a−p+1.

Parity forces a=2k−1. At k=1, y=1 and A=1 contradict deficiency.
Also n/g=y²p^a and gcd(n,2g)=g. We first solve the small-prime
part of the square equation, independently of the arithmetic of m.

## Small bases at every exponent

[normalized.py](normalized.py) adapts the existing [period
masks](openroute.cpp) and [prime lifts](cyclelift.cpp) in a temporary
directory. For each odd prime p≤100000 it keeps a superset of possible
k modulo L=720720. At each successive period dividing L it lifts all
current classes before imposing the square test on S−p modulo 16
and small primes whose individual periods divide that period. Masks
track (S,p^(2k)) from (0,1) and are checked by geometric summation.
The modulus p is skipped. This left 12319 classes over 9591 primes.

For a class k=b+Lh use odd primes r=1+dt, d dividing 2L and t a
prime from 17 through 307 coprime to L. Skip p≡0,1 modulo r. Then

    4(S−p) ≡ 4(p^(2b)(p^(2L))^h−1)/(p−1) − 4p mod r

depends only on h modulo t. For each b other than 1 and the two
special classes below, some t rejects every h by nonsquare tests.
For b=1 retain t for which every nonzero h is rejected. Their product
times 2L exceeds 10^83 for every p. But [the exponent
bound](pellheight.md) applies with j=E=2, so a<10^83. Thus a=1.

At p=3, b=3 the same argument forces a=5. At p=3, b=360361 use
the larger class 2k=2+Lh and d dividing L. The product times L
again exceeds 10^83, forcing k=1 which is outside that original class.
The lift uses 64-bit products of residues below 2L·307+1, well within
range. [Replay output](normalized.log).

The exceptional square is genuine. At p=3 and a=5, y²=361 and
σ(m)=482g with m=361g. In particular 3∤σ(m) and 4∤σ(m). If 19
has exponent two in m then σ(19²) is divisible by 3. At exponent
three σ(19³) is divisible by 4. Thus 19⁴ divides m and 361 divides g.
Now

    2·361 = 1+9+27+81+243+361.

Multiplying by g/361 gives distinct proper divisors of n summing to
its excess. Complementation gives pseudoperfectness.

## Larger bases at small exponents

For 2≤k≤64, put G=1+x²+x³+⋯+x^(2k−1), T=2k. The
[integer checker](normshort.py) generates short polynomial pairs
by lattice reduction, then verifies the following purely integer
conditions. Write A,B here for polynomials, with degree bounds
T−1,k−1 respectively. At R=2^16,

    A ≡ B√G mod x^T,     |A|_R + 2√R R^(k−1) |B|_R < R^T,

where |P|_R sums the absolute coefficients weighted by R to their
degrees. The series uses constant term 1 and is computed after replacing
x by 2x to clear denominators. Dividing by R^T shows the inequality
persists for all larger R. Since y<2p^(k−1/2), one of A(p)±y B(p)
is divisible by p^T and smaller than it in absolute value. Here and
below the series at p is truncated modulo the indicated prime power.
The two square roots modulo an odd prime power of a unit square are
opposites. Hence p divides the lowest nonzero coefficient of
A²−GB². For each k the odd part of the gcd across the tested pairs
is ≤100000, excluding p>100000. [Values](normshort.log).

## All remaining exponents

We give the changes to the [Taylor argument](pade.md) explicitly.
Assume k≥65 and p>2^320. Set T=2k, s=⌊k/4⌋, J=⌊k/18⌋,
U=1−x+x², V=1−x, F=√(U/V) with constant 1. Thus F² agrees with
G below degree T. Its coefficients f_i satisfy 2^i f_i integral,
since the jth binomial term in x²/(1−x) starts at 2j with
denominator dividing 4^j. Also |f_i|≤2^(i+1) by absolute summation
at 1/2.

Choose B=2^T C, degree ≤k−s, with C nonzero integral of height
≤2^(3k), making the truncation A of BF below T have degree <T−s.
Indeed start with C coefficients from 0 through 2^(3k). In coefficient
sum norm, ||B||≤2^(5.1k), ||A||≤2^(7.2k). Thus there are fewer
than 2^(8ks) possible strings of the top s coefficients, versus
more than 2^(3k(k−s+1)) inputs. Subtract a colliding pair, retaining
the same bounds. Both polynomials are nonzero.

Use exactly the cleared Taylor coefficients A_i,B_i of [pade](pade.md)
with this U,V. Their degrees increase by at most 2i as deg(UV)=3.
The same norm bounds 2^(2k)24^i ||A|| and
2^k(i+1)²48^i ||B|| still hold since the individual coefficient
norms of U,V and their differences are no larger. For a single
choice w=±y the differences A_i(p)−wB_i(p) are divisible by
p^(T−i). For 0≤i≤J their absolute values are at most

    2^(12k) p^(T−s+2i) < p^(T−i),

since s−3J≥k/12−1 and p>2^320. Thus they vanish. As in the
linked argument, (x−p)^J divides the nonzero polynomial

    2UV(A'B−AB')−(U'V−UV')AB.

Nonvanishing uses the simple pole at 1. Its norm is at most
(36k+24)||A|| ||B|| <2^(13k). The lowest nonzero coefficient is
divisible by p^J>2^(320k/24) since J≥k/24, a contradiction.

Finally (p−1)y²=p^(2k)−(p²−p+1). At each fixed p, taking
2k modulo 3 produces three nonsingular cubic curves in p^⌊2k/3⌋
and y. Siegel's theorem gives finiteness of the integral points.
This last step is qualitative. The bounds themselves do not need it.

Run python3 -B normalized.py and python -B normshort.py from this
directory with assertions enabled, a C++17 compiler for the former
and python-flint for the latter. These are ordinary mathematical
and computational arguments, without Lean verification.
