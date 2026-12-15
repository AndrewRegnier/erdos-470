# Run 245 — Nonprimitive weird squares near the minimum excess scale

Let N be an odd weird square, P its least prime, Q its greatest
prime, and E=σ(N)−2N. All asymptotics are as P tends to infinity.

Two tests delimit what can follow from the deletion equation. First,
take the square C formed with exponent two at every consecutive
prime starting at P, through the first prime for which I(C)>2.
The prime number theorem and Mertens give log C=(2+o(1))P².
For a prime q between P³ and 2P³, Cq² is a nonprimitive abundant
square with log E=(2+o(1))P². Thus square parity and nonprimitivity
alone cannot raise the leading excess constant below. Second, if
there exists any weird square C, then Cq² is weird for every fresh
prime q>σ(C)+1 by the [rough multiplier criterion](../density.md).
Such extensions are nonprimitive and have E≥qσ(C). The extension
also respects any fixed exponent cap of at least two on C.

## A deletion bound for every excess

Suppose N/p is abundant, write p^a∥N, and let C=N/p^a. For any
fixed nonnegative integer b, remove any b other full prime powers
from C, with product M. Then, uniformly in these choices,

    E > M exp((2−o(1))P²).                                      (1)

In particular log E≥(2−o(1))P² for any nonprimitive weird square.
This requires no exponent cap. Also, if E<exp((2−ε)P²)Q² with
fixed ε>0 and P sufficiently large, the only possible abundant
single-copy deletion is Q. Taking b=1 and M=Q^v_Q(N) proves
the last assertion whenever p≠Q.

More generally, if N/p^h is abundant with 1≤h≤a, and M is
any product of full prime powers in C whose primes have total
reciprocal mass o(1/log P), then

    E > σ(p^(h−1)) M exp((2−o(1))P²).

For the proof, the deletion identity gives

    E = p(σ(N/p)−2N/p)+σ(C) > σ(C),
    I(C/M) > 2(1−1/P)^(b+1).

The index inequality follows by removing the p-part of N/p and
the b full powers, each of index less than P/(P−1). For the more
general bound, remove the p-part of N/p^h and M at a total cost
o(1/log P) in log index, using log I(r^e)≤1/(r−1). Iterating
the deletion identity gives E>σ(C)σ(p^(h−1)). In both cases
the size argument below yields log(C/M)≥(2−o(1))P².
Every proper divisor of a weird number is either deficient or
weird, because exact proper-divisor representations scale. Thus
nonprimitivity in the sense of having a nondeficient proper divisor
does imply that some single-copy deletion is abundant.

## Stability at the minimum size

For any square V supported on primes ≥P with
log I(V)≥log 2−o(1/log P),
put Y=P², h(u)=−log(1−1/u), and λ=log Y/h(Y). Let T consist
of the primes in [P,Y] and U be the support of V. Subtract λ
times the difference between the saturated masses of U and T
from the difference between their logarithmic weights. Exactly,

    (log V)/2 − Σ_{p∈T} log p
    = λ(Σ_{p∈U} h(p) − Σ_{p∈T} h(p))
      + Σ_{p∈U\T}(log p−λh(p))
      + Σ_{p∈T\U}(λh(p)−log p)
      + Σ_{p^e∥V}(e/2−1)log p.

All three sums on the last three lines are nonnegative, since
log u/h(u) is increasing. The prime number theorem with its classical
error and partial summation give Σ_T h(p)=log 2+o(1/log P).
The saturated mass of U is at least log I(V), so the first line
on the right is bounded below by −o(P²). Also Σ_T log p∼P².
This proves the size bound. For the initial consecutive example,
the same Mertens expansion at (1±δ)P² puts its last prime between
these bounds for every fixed δ>0. Replacing saturation by exponent
two costs O(Σ_{n≥P} n⁻³), which is o(1/log P).

If log V≤(2+o(1))P², each nonnegative sum is o(P²).
For fixed δ>0, at p≥(1+δ)Y the extra-prime summand is
≫_δ log p, and at p≤(1−δ)Y the missing-prime summand is
≫_δ λh(p). The shells between these thresholds and Y have
logarithmic weight O(δP²) and reciprocal mass O(δ/log P),
respectively, by the prime number theorem. Taking δ arbitrarily
small gives

    Σ_{p∈U, p>Y} log p = o(P²),
    Σ_{p∈T\U} 1/p = o(1/log P),
    Σ_{p^e∥V}(e−2)log p = o(P²).                                (2)

In particular V has all but o(P/log P) primes in [P,2P) and
all but o(P^(3/2)/log P) primes in [P^(3/2),2P^(3/2)). Its
least prime is (1+o(1))P and its greatest prime has logarithm
o(P²). Its part through P² alone has log size (2+o(1))P².

## The near-threshold classification

[Run 245](run245.md) uses the argument through D<4B below without
an exponent cap. Its additional character obstruction then excludes
this whole asymptotic regime. The later conditional calculations
record what follows from deletion and interval coverage alone.

Suppose now that the exponents of N are bounded by a fixed A,
N is nonprimitive, and log E≤(2+o(1))P². Then for sufficiently
large P,

    N=CQ²,    C deficient,    CQ abundant,
    log C=(2+o(1))P²,    log Q=(2+o(1))P².

Only N/Q is abundant among the single-copy deletions. Write
p₀=min supp(C), D=2C−σ(C), and x=σ(C)−QD, the excess of CQ.
The support and exponents of C obey (2), and for some c(A)>0,

    P^c(A) < D ≤ p₀−2,     1≤x<P².

In this regime there is an exact test using only C. Write F for
the subset sums of all divisors of C, including C. At the values
of Q,D,x specified above, the criterion is

    N weird  ⟺  F ∩ [x,x+D−1] is empty.                         (3)

To prove the classification, choose a prime p with N/p abundant.
The inequality E>σ(C), with C=N/p^v_p(N), forces log C≤(2+o(1))P²,
so (2) applies. If p≠Q, all primes of N are at most the greatest
prime of C, whose log is o(P²). [Run 236](run236.md) would make
N primitive. Hence p=Q, only this deletion is abundant, and
log Q>P²/2000 by the same result. If C were abundant, then
E≥σ(C)(1+Q), since v_Q(N)≥2, contradicting log E−log C=o(P²).
C cannot be perfect, since perfect divisors scale to a proper
representation. Thus C is deficient.

There is a proper window on C of radius B<P². The two bands in
(2) meet the second [Run 236 band test](bands236.md) on the part
of C through P², using P as the starting lower bound. The seed
and continuation inequalities there use only that lower bound.
The part through P² has log size (2+o(1))P² and index 2−o(1),
whereas the largest prime of C has log o(P²). The successive
test of [Run 236](run236.md) therefore extends that window to C.
That same test must fail at Q, since otherwise the window would
extend to N and represent E≥B. Since I(C)>2(1−1/P), this gives
Q>C/(2B). Saturation of the Q-part gives QD<2C and hence D<4B.
The [signed-excess sieve](run240.md) on the bounded-exponent
square C gives D>P^c(A), so in particular D≥5 eventually.
All these estimates give Q≫B and Q≤2C/5.

Let j≥1 be the first exponent for which CQ^j is abundant. If
j≥2, then c=2C−QD is a positive integer and

    E(CQ²)=c(Q+1)−D > B.

Therefore j=2 and deficiency at CQ gives E(CQ²)≤σ(C)−Q.
The proper C-window translated by 0,Q,C covers [B,σ(C)−B]
because the gap between adjacent shifts is at most C−D−2B+1 when
Q≤2C/5 and Q≥D+2B. The selected proper C-digits and the added
digits Q,C are distinct proper divisors of CQ². This would make
CQ² semiperfect and contradict weirdness of N. Thus j=1. The
same interval contains x if x≥B, since x=σ(C)−QD<σ(C)−B.
Consequently 1≤x<B. If v_Q(N)=a≥4, propagating the excess
from CQ gives E≥σ(C)Q^(a−2), again contradicting
log E−log C=o(P²). Since a is even, a=2. Finally
Q=(2C−D−x)/D and D<4P² give log Q=(2+o(1))P².

The maximum consecutive gap among proper C-sums is exactly
p₀−1. The digits 1 and the primes of C in [P,2P) start with
that gap. The second included prime is <2P≤2p₀, and the
first two prime digits together pay every further prime in this
band without increasing the gap. Their total mass is ≫P²/log P.
The second-band primes in (2) can then be added without raising
the gap, and their total mass exceeds B. This fills the bottom
fringe with gaps at most p₀−1. Complementation fills the top
fringe with the same gap bound, and the central window fills
the rest. The gap from 1 to p₀ attains the bound.

For (3), E=σ(C)+Qx=Q(D+x)+x<Q², so only the unscaled and the
Q-scaled layers can contribute. The unscaled sum must be x+jQ
for 0≤j≤D. If x belongs to F, j=D gives a representation by
taking all unscaled divisors and the scaled coefficient x. If
x is missing, j=0 fails because it needs x in the unscaled
layer and j=D fails because it needs x in the scaled layer. At every
1≤j≤D−1 the unscaled sum is attainable. It lies at least Q
from either endpoint 0,σ(C), and its distance from C is at
least (Q−|x−D|)/2, using oddness of D in

    x+jQ−C = (j−D/2)Q+(x−D)/2.

Thus it lies in the proper window or that window translated by
C. The necessary scaled coefficients at these middle choices
range from x+1 to x+D−1. This proves (3) by complementation
at N. The interval in (3) lies within the proper C-sum range,
so its D consecutive missing integers force D+1≤p₀−1. This
proves the stated upper bound on D.

These are written deductions. The examples test the bounds or
are conditional on an existing weird square.
