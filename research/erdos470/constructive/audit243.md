# Run 243 — Independent audit of Run 242

**Pass under the stated hypotheses.** The first-crossing estimate uses
a fixed exponent cap A. The two-prime deductions need no such cap.
The D=2 examples concern prescribed divisor sums only. I reviewed
[Run 242](run242.md), the cited estimates, the local Lean statements
and the probe with its existing log. I ran no computations or builds.

## Parity and the first crossing

Since L is odd, the valuation of −2LF is 1+v₂(F). When odd this
leaves a factor 2 in the signed squarefree part, excluding both
exceptional classes. For an odd square all local sums are odd,
so F is odd. The statements in [Parity242](Parity242.lean) match
these local tests. The linear exclusion takes the block of length
two in the earlier geometric-sum argument.

Take K from [Audit 242](audit242.md) for the odd primes through
A+1, and choose C_A≥1 with √C_A>2K. With log Y=C_A a² log W
one has Y>W≥L. Every exponent above Y is even, so its successor
has a prime factor on the list. The tail costs <1/(2a) in log
index. Thus the prefix through Y has index >2 exp(−1/a)>H and
q₀≤Y. The little-oh hypothesis gives log q₀≤T eventually for
fixed A. The crossing and continuation through exp(.027P²) use
only abundance and the indicated start. The conclusions about
primitivity and E use weirdness and the additional cap on log Q
in [Run 236](run236.md). There is no conclusion about all later
jumps from the crossing alone.

For positive F the signed class is negative, hence χ is
nonprincipal even when Δ=−l. At v>4W the extra class −1 is
disjoint from zero and forbidden when χ(v)=−1 by the p+1
factor. The period bound is ≤4W, and the signed reciprocal sum
enters with negative sign, so the same one-sided upper bound
suffices. The sieve has at most two classes per prime, with two
only above 4W. The dyadic estimate and summation therefore apply.
Independently the odd-exponent mass bound follows by Mertens up
to W and exact absence above W. At an exception, powers of l
as successors are the only possible uncovered values above Y.

## D=2

Put m=w−1. Unscaled sums lie in [0,m−1] or [m+1,2m].
Deficiency of wq gives q>m. Thus m is the only candidate in
[0,2m] in its residue class and is missing. For E<r only the
unscaled and q-scaled layers can contribute. With q=m+3 the
excess is 2m(1+q)−6r, giving nq+m on substitution. Integral h
is odd for even n. The stated condition on r gives E<r, and
n≥B+1 gives E>(q+1)B. Both single-tail cofactors are deficient.
For a base prime the deletion identity gives positive deficiency
since σ(N/p^e)≥qr>E. Deficiency descends to all smaller divisors.

The [probe](probe242.py) calls the coefficient n by the name i
and h by the name n. Its [saved rows](probe242.log) use semiprime
bases, whose index is at most (1+1/5)², too small for 2−2/w.
For the progression construction take P prime, q odd and 2 mod P,
and q equal to 1 modulo every smaller odd prime. This is a unit
class, and w=q−2 avoids all smaller primes. Three consecutive even
choices suffice to make h integral. The resulting quadratic r
need only be a formal digit.

For the exponent bounds, saturation gives
δ=w(q+r−1)−qr>0, an even integer. Since w is composite and
q>w−1, q≥w+2, whence r<w+w(w−1)/2<w². For C=wq^i the
coefficient 2C−rD(C) must be positive by abundance and is even
since w is nonsquare and coprime to q. At j≥2, deficiency one
step earlier gives

    2r^(j−2) < D(C) < 2C/r.

Hence r^(j−1)<wq^i<r^(i+1), giving j≤i+1. With the groups
interchanged and j=1, q^(i−1)<wr<w³<q³ gives i≤3 for i≥2.
Multiplying out the two geometric sums gives the stated exact
identity with leading coefficient δ. At (3,2) each of
(w−1)q/r² and (w−1)r/q³ is below one, using q<r and r<w²,
respectively. Thus wq³r² is abundant and can divide N only as
N itself. For j≥2 this leaves i=1 with j=2, i=2 with j=2,3,
or (3,2). Together these give exactly the seven listed candidates.

## The joined window

Write L₀=R−2B. Before the scale q^b the available span is
L₀(1+…+q^(b−1))≥q^b−1. This proves overlap for every scale.
The resulting span ≥L₀q^i covers the largest omitted proper top
wq^(i−1), so inserting all such tops gives radius M. Here
d=Dq^i−S(1+…+q^(i−1)) is positive even, d+2M≤6Bq^i,
and B(d+2M)<C/2. The room, parity and fresh-prime hypotheses
of [Last215](Last215.lean) hold in the large-r branch.

Otherwise 1<β<q^i since r>6B. The rounded coefficient is at
most max(B,q)≤R−B, and its ratio to β/q^b is at most B since
β/q^b≥1 and B≥2. Thus d+2M≤ry<C/2. The proper C-window
has span C−d−2M, covering each gap ry,C−ry,ry. Its digits,
the top C and the r-scaled proper digits are disjoint. The final
endpoint σ(C)−M+ry exceeds E by the deletion bound
E=σ(C)−rD(N/r)≤σ(C)−r. This proves E<M for all j.
For the lower exclusion, q fits, then w fits since q>D+2B,
then r fits exactly under the stated span test. For D≥6,
D(q−1)<2S gives q<1+2w/3, in the joined range.

## D=4 near w

The strict inequality 4(q−1)<2S gives q<w−1. The failed fit
and parity give 2≤c≤2B+2. Expanding Sqr−2w(q−1)(r−1)
gives (4c−2−2h)q+2c(h−1), decreasing with h and negative
at 2c since q>c(2c−1). Hence h≤2c−2. Direct expansion of
S(q+r+1)−4qr gives Kq+J as printed.

When h≤2c−4 one has K≥2, forcing i=j=1. If E≥(q+1)B,
then J<q forces K≥B. Also K≤4c−10≤3(2c−4)≤J.
Both coefficients fit the proper w-window and use disjoint
layers. This proves the strict upper cutoff without requiring
the digit q to join the initial window.

At h=2c−2, c=2 gives r=w, so c≥4. Here J=(2c−4)(2c−1),
E₁₁=−2q+J<0. The recurrences

    E₂₁=qE₁₁+S(r+1),     E₁₂=rE₁₁+S(q+1)

give exactly the two displayed expansions. Both are positive
since J≥c²>h. Thus one of these two divisors equals N.
All coefficients are below both q and R−B since c≤2B+2,
h≤2c−2 and w>10⁶B⁶. For E₁₂≥(q+1)B the leading coefficient
J−h is at least B and the constant exceeds it. For E₂₁ with
J≥B both coefficients fit directly. In the remaining case
J<B one has c<√B, giving the advertised upper bound, below
B(1+q+q²) since Bq>6√B. This confirms the repeated-tail
conclusion. No analogous lower cutoff is needed here.
