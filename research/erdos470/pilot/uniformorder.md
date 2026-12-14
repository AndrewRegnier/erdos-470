# A uniform bound with growing excess, cofactor ratio and squarefree part

Write sf for squarefree part. There is an absolute c>0 such that, with
H=floor(c (log X)^(1/3)), the following set of primes p≤X has size O(X exp(−H)).

There exists an odd N=m p^a with a≥1, p∤m, such that

    0 < E=σ(N)−2N ≤ exp(H/2),   m/p^a ≤ exp(H/2),
    d=sf(m) ≤ exp(H/2),          D=sf(2d gcd(j,E)) > 1,
    j=(2m+Ep)/G_{a+1}(p),        G_k(b)=1+b+…+b^(k−1).

There is no upper bound on a and the parameters can vary with p. For odd E, both the d and D conditions are automatic. For E=2 only the d bound needs checking, and when m<p^a it too is automatic. In particular the result covers the single dominant prime at excess two. This is an ordinary analytic proof for review, with impractically small c. It bounds the union of possible bases, not the number of N or the size of any individual solution.

## Reduction

Multiplying σ(N)=2N+E by p modulo G=G_{a+1}(p) gives G | 2m+Ep. Algebra gives σ(m)=j p^a−E(p−1), so j is odd exactly when m is square. For odd E the numerator of j is odd, giving d=1 and D even. For E=2, an odd j gives D=2 and an even j gives D=d>1. If also m<p^a, for a≥2 the numerator lies strictly between 0 and 2G, giving j=1. For a=1, (p+1)(2m−σ(m))=2m−2 and m>1. The positive integer factor 2m−σ(m) is less than two, so p=2m−3 and j=3.

Put g=gcd(j,E), J=j/g and F=E/g. We have j≤2m/p^a+E≤exp(H) for large X. Writing m=d y² shows that

    D (J G_{a+1}(p) − Fp)

is an integer square, since its product with g² is D·2dg y². Below we sieve even integer bases as well, requiring just this square condition, for every triple of positive integers d,j,E≤exp(H) with D>1.

## A nonsquare for many orders

Choose one prime ℓ dividing D and one prime q ramifying in the imaginary quadratic field of square class −DF. Take all odd h from 5 to H coprime to ℓq. There are at least H/4 for large H by inclusion-exclusion, even if 3 and 5 are both removed. For each h take a primitive root of unity ζ of order h, K=Q(ζ), and let t be the residue of a+1 in [0,h−1]. Set G_0=0 and

    α=D (J G_t(ζ) − Fζ).

For t=0 this is nonsquare in K, since ζ is square in K and q is unramified there. For t>0, look above ℓ, unramified in K. The reduction z of ζ always has exact order h. If either J or F vanishes modulo ℓ, the other does not and G_t(z)≠0, so the parenthesis is a unit. Otherwise suppose the parenthesis vanished at all primes above ℓ. At one such prime we then have J G_t(z)=Fz and the same identity for z inverse, by conjugation. Since G_t(1/z)=z^(1−t)G_t(z), we get t≡3 modulo h. Thus every primitive h-th root in characteristic ℓ solves

    J Z² + (J−F) Z + J = 0.

Indeed all conjugates reduce at the chosen prime and are distinct. This contradicts φ(h)>2. At some prime α therefore has valuation one, proving the claim.

## Uniform supply of excluded classes

Let L=K(√α). The degree n of L is ≤2H and log |disc L|=O(H²) uniformly. Indeed |disc K|≤h^φ(h), every conjugate of α is bounded by D(Jh+F)≤exp(O(H)), and the relative discriminant divides (4α). In particular log |Norm α|=O(H²).

For a real s in (1,2] use the classical Dedekind zeta bound

    −ζ_L'(s)/ζ_L(s) ≤ 1/(s−1) + (log |disc L|)/2 + O(n).

For completeness the completed zeta multiplied by s(s−1) is entire of order one and symmetric about 1/2. Pairing zeros ρ,1−ρ in its centered Hadamard product gives real logarithmic derivative ∑ Re(1/(s−ρ))≥0 there, counting any central zero with multiplicity. Solving for the negative logarithmic derivative gives the inequality since the logarithmic derivatives of the archimedean gamma factors contribute O(n). This direction needs no lower bound on the distance of a real zero from 1.

Take V≥C H² for a sufficiently large absolute C, s=1+1/V. For rational primes in

    exp(V/100) < r ≤ exp(10V),    r≡1 mod h,

all primes of K above r have degree one, and none divides 2hα by the norm bound. Sum log(r)/r^s over these ideals of K. By Siegel–Walfisz in the progression 1 mod h and partial summation this equals

    V (exp(−1/100)−exp(−10)+o(1)) > 0.98 V.

Indeed the multiplicity φ(h) cancels the progression denominator, h≤log r throughout, and the main integral is ∫ u^(−1−1/V) du between the displayed endpoints. The error is uniform as H grows. Each ideal splitting in L contributes twice its weight to the nonnegative series for −ζ_L'/ζ_L, which is at most 1.1 V by increasing C. Thus inert ideals have total weight at least 0.4 V.

Such ideals yield distinct forbidden classes z modulo r for the base at this order h. They correspond to the distinct reductions of ζ, and α is nonsquare modulo each. As G_{a+1}(z)=G_t(z), the required square condition fails. Since log r≤10V, the sum of 1/r over these classes is at least 0.04. Classes from distinct orders cannot coincide by exact order.

## Paying for the union over parameters

Use 2000 disjoint windows V_i=C H²·2000^i for 0≤i<2000. All multipliers here are absolute constants. Fix d,j,E and one exponent class modulo lcm(1,…,H). Let ν(r) be the total number of forbidden classes at r across all orders and windows. We have

    ∑ ν(r)/r ≥ 2000·0.04·H/4 = 20H.

Also ν(r)≤H²<r at retained primes. For each order and window, ∑ν_h(r)log(r)/r≤20V_i by the same progression estimate without the damping factor. Thus ∑ν(r)log(r)/r ≤40H V_max. Choose c so small that this is ≤(log X)/16, possible since V_max is an absolute constant times H².

Use the Selberg bound in ../split_tail_sieve.md with z=X^(1/8), weights g_r=ν(r)/r and squarefree denominator sum over b≤z of ∏_{r|b} g_r/(1−g_r). In the full product the expected log b is ≤(log X)/16, so at least half the mass lies below or at z. The full product is ∏(1−g_r)^(−1)≥exp(20H). The count per choice is therefore ≤2X exp(−20H)+O(X^(1/2)). The absolute error follows directly from |λ_b|≤1 and the CRT error at each pair b,b'≤z bounded by lcm(b,b')≤z², regardless of how many classes vary.

There are at most exp(3H) parameter triples. The exponent classes cost at most exp(2H) by the prime number theorem for the Chebyshev ψ function. Summation proves the claimed bound with room to spare. The constants were chosen for ease of checking, not numerical use.

## Checks and limitations

uniformorder.py tests forbidden classes by direct enumeration of squares in the original equation for 3,206 prime-order and 2,620 composite-order cases, all with witnesses through 1,979. It also checks the reduction for 853 exact prime-power decompositions of odd abundant integers through 100,000. Of those, 28 have D=1, illustrating that this exception is real among abundant integers. See uniformorder.log. These checks do not verify the analytic estimates.

The proof leaves large cofactor ratios, large excess, large squarefree parts at even excess, and D=1 outside the bound. Even inside the bound a sparse set of primes could contain examples. In particular it does not resolve the odd almost-perfect problem.
