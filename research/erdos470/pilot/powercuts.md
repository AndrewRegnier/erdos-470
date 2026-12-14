# Three parity tests for large repeated factors at excess two

Suppose N=p m² is odd, p prime, p∤m and σ(N)=2N+2. Then every
exact prime power q^j in m satisfies

    q^j < (5/2) m^(66/95).

There is no least-prime, deficiency, support or size restriction.
The exponent improves [16/23](powerparity.md) by 2/2185. The new constant
5/2 also improves 384^(4/23). This is
an individual exclusion, but leaves all cases with smaller powers.
It concerns the linear prime p, not higher odd powers of p.

## Odd integers that must stay away from zero

Use [the earlier identities](powerparity.md). Write m=u q^j,
s=σ(u²), d=2u²−s, C=dq−2u², D=2m²−σ(m²). Then u≥5, d,C odd,
D,d positive. If C<0 then q^(2j)<2u². For j=1 the earlier bound
is q<(1+√2)u² when C>0. If j≥5 and C>0 we have
q^(2j−1)<u⁴, hence q^j<u^(20/9). These bounds all imply the
claim by substitution of u=m/q^j. Take C>0 and j in {2,3,4}.

Put K=(C+u²s)/D, a positive even integer, H=KC, Q=q(q−1), and

    P=∑_{i=0}^{2j−3} (i+1) q^(2j−3−i),
    A=d²−2HP,  T=(C−2K)d+C²+2C−2H,
    X=2Cdq+2(2j−1)Hq−T,   Y=X−2T(q−1).

As in the earlier proof, X=QA and q divides T. Thus B=Y/Q=A−2T/q
and Z=CB−2KA are odd, as is A. In particular the d coefficient
of QZ is C²−4K², independent of q. The following additional
integers are odd by inspection.

* At j=2 use A²+(4H+20K²−8K)B−8K²A. The 4H term cancels the
  large contribution of C² in A² via B. The remaining coefficients
  reduce the terms containing d and the terms independent of d.
* At j=3 use the two tests fA²+gB²−2H(Uq+4U+V) from the earlier
  proof, with (f,g)=(1,0),(2,5), U=4fC²+16gK² and
  V=2(2K−C)(2fC−4gK).
* At j=4 use Z²−2H(C²−4K²)²(q+4). The subtraction cancels the
  first two terms of 2HP(C²−4K²)²/Q².

## Explicit contradiction

Suppose q^j≥(5/2)m^(66/95). This gives u⁴≤q^(58j/33)/(5/2)^(190/33).
From D=C(1+q+⋯+q^(2j−1))+d and KD=C+u²s we get

    H(q^(2j−1)−1)<2u⁴,   H<3u⁴/q^(2j−1).

As H≥2 the second inequality first forces q>100. The first then
gives H<q^γ/2^(13/2) with γ=1−8j/33, since (5/2)^(190/33)>2.01·2^(13/2).
In particular H≤q. At j=2 the proof in powerparity also gives
H>√q/48. Indeed substituting 48 for 128 in its two j=2 tests
gives 36/48+248/48²<1 and 724/48²<1. Thus q^(1/66)>2^(13/2)/48
and H>(2^(13/2)/48)^33/48>2^20 in this case.

Use first d≤9√H q^(j−3/2) from that proof. As |T|≤3Hd+5H²,
the formula for X gives

    |A|≤(3Hd+19H)/(q−1)≤100 H^(3/2) q^(j−5/2).

Indeed 5H²/q≤5H and 2(2j−1)≤14. Now
P≤q^(2j−3)/(1−1/q)² and |A|/(H q^(2j−3))≤100/q. Thus
d²=2HP+A implies d≤2√H q^(j−3/2).

For clarity the finite polynomial comparison below uses only
the last two bounds, with constants 100 and 2 respectively.
For each odd test substitute X/Q,Y/Q for A,B and clear Q^n,
n=1 or 2. In the expanded numerator replace d² by 2HP+A once,
retaining A as a variable. Each monomial now has the form

    v q^i d^l C^r K^s A^t,   l+t≤1.

Dividing by Q^n and using q>100 bounds its absolute value by
z times the square root of q^a C^b K^c, where

    z=1.03 |v| 2^l 100^t,
    a=2(i−2n)+(2j−3)l+(2j−5)t,  b=2r+l+3t,  c=2s+l+3t.

Set x=γ log C/log H, so C=H^(x/γ), K=H^(1−x/γ). For each
range below take W=max(a+bx+c(γ−x)) over its two endpoints.
The [exact comparison](powercuts.py) checks a<0 and W≤0 in every
term. Hence q≥(2^(13/2)H)^(1/γ) bounds that term by

    z · 2^ceil((13a/2+eW)/(2γ)),    e=20 for j=2 and 1 otherwise.

The table gives upward-rounded bounds for the sum, in thousandths.
Each row contradicts oddness on its closed interval.

| j | x range | test | thousandths |
|---|---|---|---:|
| 2 | 0 to 1/5 | A | 33 |
| 2 | 1/5 to 1/3 | Z | 1 |
| 2 | 1/3 to 1/2 | B | 33 |
| 2 | 1/2 to 17/33 | additional j=2 test | 25 |
| 3 | 0 to 1/11 | (1,0) | 41 |
| 3 | 1/11 to 2/11 | Z | 6 |
| 3 | 2/11 to 3/11 | (2,5) | 644 |
| 4 | 0 to 1/33 | additional j=4 test | 1 |

This covers [0,γ] for each j. Run python3 -B powercuts.py with
python-flint and assertions enabled. The [output](powercuts.log)
also checks the homogeneous weight ranges for γ=5/9,3/11,1/11
respectively. This polynomial check is not a Lean verification
of the full proof.
