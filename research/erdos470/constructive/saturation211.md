# Run 211 — Exponent bounds for the separated (5,5) equation

In the separated (5,5) branch of [Run 208](run208.md), only

    (2,2,2), (2,2,4), (2,4,6)

can occur as the sorted exponents. No slope hypothesis is needed.
The last triple requires a second exact equation and congruences
given below. Existence for these three triples remains open.

## Inputs and reciprocal bounds

Write x=2V/5=10s² with s odd and divisible by 3, since V is an
odd square divisible by 15. We use V>10¹⁶ from Run 208. Suppose

    z=pᵃqᵇrᶜ,    (x−1)σ(z)=xz−1,

where p,q,r are distinct primes greater than V and a≤b≤c are
positive even integers. The labels follow exponent order, with no
prime ordering imposed. Set w_t=x/t. Every weight is below 0.4.
For I(z)=σ(z)/z, saturation of all three geometric sums gives

    ∑ w_t ≥ x(1−1/I(z)) = x(z−1)/(xz−1) > 0.9999.

Indeed 1−∏(1−1/t)≤∑1/t. Thus each weight exceeds 0.1999 and
each prime is below 6x. This argument uses V=5x/2 specifically.

## Successive integer bounds

For any nonempty subset J of the primes, let n be the product
of the powers outside J, H the sum of their exponents, k=|J|,
and m the minimum exponent in J. Put

    F = (x−1)σ(n)∏_{t∈J}t − xn∏_{t∈J}(t−1),
    L = ∏_{t∈J}(1−t^(−e_t−1)),   e_t the exponent of t.

The integer F is odd, since x is even and n is an odd square.
It is positive. In fact the original equation gives

    F = n∏_{t∈J}(t−1) [x(1−L)−1/z]/L.

For each t in J we have xz>t^(e_t+1), since the other two
powers each exceed (5x/2)² and t<6x. This proves positivity.
Also 1−L≤∑_{t∈J} t^(−e_t−1)≤3/x^(m+1), so L>0.9999 and

    1 ≤ F < 4·6^(H+k) x^(H+k−m).

Take J successively equal to all primes, then {q,r}, then {r}.
At each step m≤H+k, since otherwise the right side is at most
4·6⁷/x<1 (using the preceding bounds in order). Thus a≤3,
b≤2+2 and c≤2+b+1. Evenness leaves the three triples above
and (2,4,4).

## The middle integer when b=4

Write σ_j(t)=1+t+⋯+tʲ. With J={q,r} the odd positive integer is

    B = (x−1)σ₂(p)qr − xp²(q−1)(r−1).

Using 1−L≤q⁻⁵+r^(−c−1) in its formula gives

    B < [w_q⁴/(w_p² w_r) + r^(4−c) w_r⁴/(w_p² w_q)] / 0.9999.

Each weight quotient is below 1.61. Indeed w_p+w_r>0.5999,
so w_p²w_r>w_p²(0.5999−w_p). The cubic has its minimum on
[0.1999,0.4] at an endpoint, giving at least 0.1999²·0.4.
The same argument applies upon exchanging q,r.

Consequently B≤3 for c=4 and B=1 for c=6. Modulo 3 the original
equation gives σ(z)≡1, forcing p≡−1 and σ₂(p)≡1. Then B≡−qr
is nonzero, hence B=1 in both cases. In particular q,r have
opposite signs modulo 3. For c=4 this is impossible since
σ₄(t)≡−t modulo 3 and σ₄(q)σ₄(r) must be 1.

## Necessary conditions for (2,4,6)

Here B=1 gives the additional equation

    (x−1)σ₂(p)qr = xp²(q−1)(r−1)+1.

Since σ₆(r)≡1 modulo 3 we have q≡−1, r≡1 modulo 3.
Write p=−1+3u, q=−1+3v, r=1+3w. Modulo 9 the three
divisor sums reduce to 1−3u, 1−6v, 7, respectively. Since
9 divides x, the original equation gives u+2v≡2 modulo 3
and B=1 gives w≡u+v. Hence q≡p+3 and r≡3−p modulo 9.
The constant term of σ₆ at 1 is 7 even though it is 1 modulo 3.

Modulo 8, x≡2, z≡1 and 8 divides x(q−1)(r−1). Comparing the
two equations gives

    (p+2)qr ≡ 1,     qr ≡ (3+2q)(4+3r) ≡ 4+r+6qr.

Thus q≡−1 and r≡−p−2 modulo 8. In particular q≡23 modulo 24.
Modulo 5, σ₄(q) is nonzero and hence 1. The equations give
σ₆(r)≡−qr. For r≡1,2,3,4 the respective σ₆ values are 2,2,3,1,
and q≡1 is impossible. This leaves (q,r)≡(3,1),(4,2),(4,3).
In all three cases σ₂(p)≡1/σ₆(r) is a nonsquare modulo 5.

Finally 10 is a square modulo σ₂(p) by xz≡1 and xz=10(s√z)².
Quadratic reciprocity gives Jacobi symbol (2/σ₂(p))=−1 because
(5/σ₂(p))=−1. Thus σ₂(p)≡3 or 5 modulo 8, forcing p≡1 or 3
modulo 8. These are necessary restrictions only.

Modulo 7, since 7∤V, we have x in {3,5,6}. Enumerating the two
equations on the six units for each of p,q,r gives precisely

    (x,p,q,r) ≡ (3,5,3,5), (5,6,6,3), (6,1,5,6),
                (5,1,1,3), (3,1,1,6), (6,1,3,2).

The [residue verifier](check211.py) tests the original equation
and B=1 together. A preliminary hand table missed p≡1, where
σ₂(p)≡3 is nonzero. The corrected list retains all six tuples.
