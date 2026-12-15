# The large eight-prime core with arbitrary closing powers

Let m be the [Run 262 core](chord262.py), S=σ(m), d=2m−S and R=2m/d.
There is no completion by larger primes p<q and positive powers a,b
with E(mp^a q^b)=10. This is a single computer-assisted check.
Run 262 found that 10 was the only possible missing target through
57 here. The [linear test](chord262.log) used the sum of shifted
factors. This check includes the higher powers and also repeats the
linear case by a different method.

    m = 193374834477783793689015387934532825
    S = 386749668953951135021999747604485580

The [code](hard263.cpp) adapts [the Euclidean enumeration](euclid.cpp)
to this one core. All candidate prime trials and power inversions use
integer arithmetic. [Output](hard263.log) records 5,884,027 primes
in the initial segmented sieve, 288,178,967 chord blocks, 300,659,524
visits including the sieve, 75,437 probable-prime passes after the
integer enclosure, and 528,059 tests of first powers. The [small
control](control263.log) checks the modular enumerator on all lengths
and moduli through 32 and all residues of its three parameters.
The counts include overlapping tests.

## Necessary interval

Every proper divisor containing m is deficient, since a nonnegative
excess on it would grow by at least S on the first extra copy.
Consequently p>R−1. The first two odd integers there are composite
as checked in the [power bounds](high263.md), so p>R. Saturation
gives p<2R. Put X=p+1 for a=1 and X=p otherwise, and similarly
Y=q+1 for b=1 and Y=q otherwise. Write

    F(t,X) = t(X−1)/(X−t).

Then Y≤F(R,X). Indeed after adjoining p the radius
2mp^a/D(mp^a) is at most F(R,X), by equality at a=1 and
saturation for a≥2. A linear final prime gives Y equal to
this radius minus 10/D(mp^a), while saturation bounds q itself
for b≥2. The least radius after adjoining p is bounded below by

    L = R(X−1)/(X−R+1/p).

For a≥2 use a=2 and the exact denominator correction (R−1)/p².
For a=1 the correction is zero. In either case D(mp^a)≥d
by p≥239258316225. For b≥2, writing M=mp^a and u=D(M),
the excess at Mq² is at most 10, so

    (2M−uq)(q+1) ≤ u+10.

Thus Y≥L−11/p, also valid in the linear case since d>p.
The code rounds R outwards to lower and upper endpoints A,B
on a grid of step 2⁻⁴⁴. The individual test uses the integer
part of F(B,X), replacing 1/p in the lower denominator by its
upward grid neighbor. The allowance 12 in the cross-product
suffices since X−A+ceil_grid(1/p)≤p. A possible overflow in
that last multiplication retains the slot.

## Finding integer ordinates

For a block beginning at x beyond the initial sieve, put
T=A−ceil_grid(1/(x−1)). Every feasible Y is at least
F(T,X)−12/(x−1). The difference F(B,X)−F(T,X)
decreases in X. The upper chord on [x,x+n] differs from the
upper curve by at most B(B−1)n²/(x−B)³≤1/n, by the second
derivative and the chosen length n≤(x−ceil(B))/c with c³>B².

In units M=2³⁰ the floored endpoint heights are left and right.
Use intercept left+1 and subtract floor((left−right−1)/n)
per step. This is above the chord by at most n+2 units. The
code therefore accepts fractional residues through the rounded
curve separation at x plus n+4, ceil(M/n) and ceil(12M/(x−1)).
The modular enumerator solves (a i+b) mod M≤w for 0≤i<n.
After reversal if needed, a≤M/2. When w<a each positive wrap j
admits only i=ceil((jM−b)/a), whose residue is (b−jM) mod a.
Recurse on those wraps and handle wrap zero separately. For
w≥a enumerate each wrap directly. Lengths are at most 10,000.
With B<2³⁸, X≤2³⁹+1 and grid scale 2⁴⁴, endpoint products and
scaled remainders fit in unsigned 128 bits. The modular recursion
uses at most 10,000 times 2³⁰ plus a modulus in 64 bits.

## Exact test

Recover p by parity of X. For C=Spq−2m(p−1)(q−1)>0,
q<2m(p−1)/(dp−2m). The [determinant](run262.md) bounds
p^a≤Sq+(p−1)(2Sm+10), since both divided factors are positive
integers. For each retained power, M=mp^a and u=D(M),
try every integer q>p from ceil((σ(M)−10)/u) through
floor((2M−1)/u). The only possible power is

    q^b = 1 + (q−1)(u+10)/(2M−uq).

Test exact division and remove all copies of q. No positive
power survived, even without requiring q prime at this stage.
