# Run 242 — Independent audit of Run 241

**Pass for (1), (2), the exceptional cases and the explicit threshold.**
One qualification is needed in the application to [Run 236](run236.md).
Assume **N is weird** when invoking its primitivity and excess
conclusions, including the target after successful continuation.
The standing assumption F>0 suffices for the index crossing and the
window construction. A window covering the excess gives a contradiction
only with nonrepresentability. Here E=F. I reviewed the written proofs
and read the local module, probe and existing log. I ran no computation
or build.

## Square classes

From 2Lσ(N)=4L²z²+2LF the square congruence follows for every
divisor v of σ(N). Nondivisibility by v of 2LF ensures the residue
is nonzero. These are precisely the two arithmetic checks in
[Core241](Core241.lean). The final theorem uses divisibility of the
geometric sum of length e+1 by the block of length l and coprimality
of the remaining cofactor. The Legendre-symbol application takes v
odd prime and v>W, excluding all divisors of F, including those
lost when removing square factors.

Let m=lcm(f,l). Reduction from units modulo m onto units modulo l
is surjective. By Dirichlet's theorem every unit class contains
primes. Hence identical value one on the progression away from
ramification means χ kills the kernel, equivalently χ is induced
from a character modulo l. This is also equivalent to some χψ
being principal. The only possibilities are the trivial character
and the Legendre character, whose fundamental discriminants are 1
and (−1)^((l−1)/2)l. Fundamental discriminants recover their signed
square classes uniquely. For F>0 the sign leaves only −l with
l≡3 mod 4. For L=1 parity of σ(N) forces F odd and Δ even,
excluding all exceptions for either sign. For Δ=1 the character
provides no exclusion. The three examples in the note agree with
the signed classes in the probe log. The probe uses the parity of
each trial prime's exponent to extract L and checks a positive
square quotient with zero remainder.

## Uniformity and mass

For each fixed nonexceptional l, the additional classes are the
l−1 distinct nonidentity roots of unity, disjoint from zero. They
occur only at v≥2l+1. On the chosen interval v>Z₀ there is no
ramification. Their reciprocal mass is exactly

    (l−1)/2 ∑_{Z₀<v≤Z, v≡1 mod l} 1/v
      − 1/2 ∑_{ψ mod l} Re ∑_{Z₀<v≤Z} χ(v)ψ(v)/v.

The first term gives half the difference of log logs up to O_l(1).
Each signed inner sum needs only an upper bound. The conductor
estimate f≤4|Δ| and m≤lf≤Z₀ give the uniform constant from
[Audit 241](audit241.md), since the logarithmic derivative upper
bound integrates over length at most 1/log Z₀. No dependence on
the varying character remains. If Z≤Z₀ the proposed extra lower
bound is nonpositive. Adding the zero classes and using
−log(1−h)≥h gives the displayed estimate for V in either case.

In [Run 240](run240.md) the Markov test follows from ρ≤l with
δ sufficiently small for all large X depending only on l. The
square of the weights has main term X/J in that note's notation
and error at most (∑_{d≤H}d²)²≤H⁶. Since log Z is a fixed
multiple of log X and log Z₀≪_l log W, the dyad bound follows.
The log-index cost per prime is ≤1/(p−1)≤2/X. Integral comparison
and a geometric series give total costs ≪_l √(log W/log Y) and
O(Y^(−1/4)), respectively. The latter and any bounded initial
range are absorbed since W≥2. Summing over the fixed list
overcounts only nonnegative terms.

Odd exponents contribute primes of L, with the stated count and
mass by taking logs of their product. For W≥Y, replacing 1/(p−1)
by 1/p costs O(1) in total. Mertens and log t≪√t for t≥1
give the elementary complement. At an exception L>1 gives W≥P,
so a bounded index suffices at Y=P, and W>N covers all primes
when |F|>N. For the product corollary choose a positive exponent
strictly below one and no larger than the square-case exponent.
For A<2 the square case is empty.

## First crossing and residual powers

Let K bound the implicit constant in (1) for every sublist of
odd primes through A+1. This is a finite maximum. Take C_A≥1
with √C_A>2K. Then Y>W and the controlled tail costs <1/(2a).
When covered, the prefix through Y has index >2 exp(−1/a)>H₀.
When q₀>Y the full tail has log-index greater than
−log(1−1/a)>1/a. Subtraction proves the claimed strict lower
bound for the uncovered part. Above W every e is even, so e+1
is odd and greater than one. With just one exceptional prime l
the uncovered values are exactly powers l^k with k≥1. The same
crossing argument uses only a fixed covering list if A is dropped.

When P>A+1 and Δ=−l as in the note, 2lL is squarefree and F
has its square class. Thus F=2lLh². Since l∤Lz, reduction of
σ(N)=2L(z²+lh²) modulo l shows l∤σ(N). The geometric block
excludes p≡1 mod l on exceptional powers. For l=3 and p odd
of odd exponent, the factor p+1 instead excludes p≡2 mod 3.
For l≡3 mod 8 the parenthesis is odd for even h and 4 mod 8
for odd h. Each odd exponent supplies at least one factor 2
to σ(N), giving the claimed cap of three. For l≡7 mod 8 and
odd h the parenthesis vanishes modulo 8, so the same argument
gives no upper bound. Divergence for exponent two refers to the
remaining congruence class 2 mod 3, without a realizability claim.

Substitution of the log W condition yields log q₀≤T and hence
I(m₀)≥H₀ in [Run 237](run237.md). Run 236 supplies B<q₀³
and persistence through exp(.027P²). Under weirdness and the
log Q cap its target applies directly. Beyond the guaranteed
range the target requires persistence for the radius constructed
in the target argument itself. Success for a different smaller
radius alone need not imply this.

## Numerical threshold

For F=−1 and exponent two the extra sieve primes satisfy v≡1
mod 3 and (2/v)=−1, giving 13 and 19 mod 24. These are forbidden
as divisors of the block. Their two extra classes give exactly
the stated character expansion for v>3. Summing the bound
θ(2n)−θ(n)≤2n log 2 at powers of two and rounding up yields
θ(x)≤4x. Splitting π at √x then gives the quoted 10x/log x.
Partial summation gives the log-weight bound, and
12+12 log Z≤32 log Z=(log H)/2 at the proposed scale.

For each of the three real characters the weight change, omitted
prime tail and higher powers cost at most 4+4/log Z, 20/e and 1.
The tail integral uses s≤2 and the lower endpoint term has
favorable sign. The total is below 20. The paired series for α
has positive pairs with first pair ≥1/2. For β and αβ a first
period costs at most 1+log 24 and subsequent terms at most one
by partial summation starting at the period boundary. The Euler
products are positive. Writing S_ξ for the prime reciprocal sum
with character ξ and S for the unsigned sum gives

    log V ≥ 1.5 S + (S_α−S_β−S_αβ)/2 − 2
          ≥ 1.5 log log Z − 1.5 − 2 − (60+log 2+2 log 6)/2.

Here S≥log log Z−1 follows by retaining all integers through Z
in the finite Euler product and bounding higher powers by one.
The displayed loss is below 40.

The interval error per class is ≤1, so the preceding H⁶ estimate
has coefficient one. With J≥V/2 the main coefficient after
dyadic summation is at most 16 exp(40)·512^(3/2)<exp(54),
using 1/log P+2/log 2<4 in the integral comparison. The error
coefficient is 2/(1−2^(−1/4))<13. At log P≥exp(120) the
main term is at most exp(−6) and the error smaller still.
This contradicts log(2−1/N)≥log(5/3)>0.1 and proves the strict
upper bound without ineffective progression constants.
