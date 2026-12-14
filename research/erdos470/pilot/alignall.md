# A polynomial obstruction for any number of aligned prime powers

The parity step of fouralign.md extends to every multiplicity pattern.
Here is one consequence. Write U=mv odd, gcd(m,v)=1, v>1, and set

    s=σ(m),   D=2m−s positive and even,   0<d=2U−σ(U)≤√m.
    v=∏ c_i^e_i,    r=min c_i,    h=∑ e_i,

with distinct primes c_i. As m grows, suppose

    h=o(log m/log log m),    r>s+m^.6,    v/r^h≤m^.1.

Then **some c_i is at distance at least m^.37 from every multiple of r**.
In particular this covers any fixed h, with or without repeated factors.
It rules out one type of obstruction to extending the divisor-sum
intervals in fouralign.md. With more factors the uncovered gap can
itself exceed half a period, so this distance assertion alone does
not give coverage. This is an ordinary proof for review.

## An exact polynomial lemma

Let m and the c_i be odd positive integers, D positive even, and
k_i positive integers with k₁=1. Let W=∑1/k_i>D and λ=D/(2W).
Use z_i=c_i+k_i x and G_l(z)=1+z+…+z^(l−1). Put

    P=∏ z_i^e_i,   Q=∏ G_{e_i+1}(z_i).

Assume the c_i are distinct. Then the polynomial

    (m+λx)P − (m−D/2+λx)Q                                      (1)

cannot be constant. The proof concerns polynomials, so negative
and nonintegral test arguments are legitimate.

### All slopes would have to be odd

Assume (1) constant. The reduction of P−Q modulo two is nonzero.
If any exponent is odd, use x=0. Otherwise use x=1, since every
geometric sum of odd length at either residue is one and P(1) is even.
Thus λ has odd denominator, by the coefficients of x(P−Q).
Write parity for reduction of rationals with odd denominator.
If D/2 is odd, λ must be odd since otherwise (1) reduces to P,
nonconstant. If D/2 is even, λ must be even. Otherwise (1)
reduces to (1+x)(P−Q), nonconstant.

Suppose some slope is even, and let j≥1 be the smallest valuation
at 2 of an even slope. Substitute x=y/2^j. For each odd slope,
multiply both its local factors by 2^(j e_i), making both reduce
to y^e_i. For the first linear factors of (1), if λ/2^j has
negative valuation multiply both by the power of two clearing that
valuation. Both then reduce to y. Otherwise λ is even, hence D/2
even, and the two linear factors again have the same nonzero
reduction (their constant terms are odd). The right side, the
scaled constant, reduces to zero because k₁ is odd. Cancelling
the common nonzero factors leaves equality between the reduced
products over the even slopes. This is impossible. In the first
product at least one base is 1+y and the others are 1+y or 1.
In the second, a constant base either makes the product identically
zero or contributes one. In the latter case the second product
takes value one at y=1 while the first vanishes. Thus all slopes
are odd.

### The length test modulo four

Let t=∑ e_i plus one if λ is odd, with no increment if λ is even.
Set y=1+x. Modulo two the first product including its linear factor
is y^t. The second is (1+y)∏G_l(y) if λ is odd, and ∏G_l(y)
otherwise, where l runs through e_i+1. Evaluating at y=0 shows
the difference is odd. Thus the second product reduces to 1+y^t.

Write t=Hu with H a power of two and u odd. Each l divides t,
since G_l divides 1+y^t modulo two. To check this, for l=hv with
h a power of two and v odd, primitive v-th roots have multiplicity
h when v>1, and the root 1 has multiplicity h−1. For v=1 the
inequality h−1≤H gives h≤H when H≥2. When H=1 the exception
h=2 is possible, but t is odd and a primitive t-th root must
belong to some G_l, forcing l=t or larger. The other factors
then have total degree at most one. If λ is odd this allows only
one base. If λ is even this allows at most two, whereas W>D≥4.
Both are impossible. Hence H≥2, all l divide t, and no l=t
by the same degree argument.

Suppose H≥4. Expand about a complex primitive u-th root ζ (use
1 when u=1), with variable Y=y−ζ. Coefficient divisibility below
is in the ring of cyclotomic integers with odd denominators allowed.
For a length l=hv with u|l we have v=u and h≤H/2.
When u>1 its factor G_l(c_i+k_i(y−1)) reduces modulo two to
a polynomial divisible by Y^h. Modulo four it is divisible by
Y^(h/2) for h≥2, with the exponent rounded down for h=1.
Indeed at y=ζ the base is ζ modulo two, so its l-th power is
one modulo four for even l. The binomial coefficients at
0<j<h/2 are divisible by four, using
j·binom(l,j)=l·binom(l−1,j−1). The denominator in the geometric
formula is invertible at ζ modulo four since ζ−1 has odd norm.
For u=1 the corresponding exponents are h−1 and at least h/2−1:
expand G_h(1+Z) with coefficients binom(h,j+1), then substitute
Z=k_i Y plus an even integer. In this substitution two or more
drops in degree vanish modulo four and a one-degree drop from a
term with even coefficient also vanishes.

The total multiplicity modulo two at ζ is H, including the possible
linear factor at u=1. This follows by reducing at any prime above
two, where ζ has exact order u. A product modulo four can lose
multiplicity from at most one factor at a time, since two even
coefficients multiply to zero modulo four. Each loss is ≤H/4,
including loss one at a linear factor. Hence the second product
has zero coefficients modulo four through degree H/2 in Y.

But the first product modulo four has the form

    a y^t + 2b y^(t−1) + 2c y^(t+1),   a odd.

The extra last term is possible only for even λ. In that case
the leading coefficient at degree t+1 of both products is the
same and can affect this comparison. The coefficient of Y forces
b+cζ²=0 modulo two. If u>1 then both b,c are even since ζ²
is not 1 modulo a prime above two. If u=1 the two have the same
parity. For u=1 and H≥8 the coefficient of Y² forces b even, since
binom(H−1,2) is odd and binom(H+1,2) even, while binom(H,2)
is divisible by four. At u=1,H=4 the even λ case is impossible
because t=4 would require at least five bases, and for odd λ
we already have c=0. Thus b,c are even throughout. Now the
coefficient of Y^(H/2) is nonzero modulo four because
binom(t,H/2) has valuation one (use the same binomial identity
and the odd coefficient of degree H/2−1 in (1+Y)^(t−1)).
This contradiction leaves H=2.

Here u>1 since t≥3. To give multiplicity two at a primitive
u-th root we need two lengths u, as length 2u is excluded.
Only two degrees remain. Even λ would allow at most four bases,
impossible. Odd λ leaves one length two after its linear factor.
Thus the exponents are 1,u−1,u−1. Necessarily D=2 and W>2.
At least two slopes are 1 since otherwise W≤1+2/3.

### Removing the last pattern

If the third slope k>1, choose an odd prime l dividing k. Put
x=y/k and multiply (1) by k to the sum of the exponents of the
two unit slopes. Their local terms on both sides reduce to matching
powers of y modulo l. Since λ=k/(2k+1), after cancellation the
remaining identity modulo l, with z=c_i+y for the slope k, is

    (m+y)z^e = (m−1+y) G_{e+1}(z).

Evaluating at z=0 forces m−1+y=z identically modulo l, hence
(z+1)z^e=z G_{e+1}(z), impossible for e≥2 by the coefficient of z.
Thus the two repeated powers have slope one. This holds also
when all slopes are one. Denote the single slope by k, w=1/k,
W=2+w.

Translate x to a variable X so the two repeated bases are
X±a+1/2 and the single base is k(X+z)−1/2. Here a is a
positive integer because the two constants are distinct odd
integers. Let W(m+λx−1/2)=X+μ. By (1), at positive infinity

    log((X+μ+W/2)/(X+μ−W/2)) = log(Q/P) + O(X^(−2u)).

The three contributions to log(Q/P) have the form
log((X+b+v/2)/(X+b−v/2)) for (b,v)=(±a,1),(z,w),
with the additional terms log(1−(X±a+1/2)^(−u)) at the
two repeated bases. The coefficient of X^(−2) gives μ=wz/W.
Expand next in inverse powers of X+μ. The cubic term gives

    2a² + 2w z²/W = (1+w)²/2 + 2 [u=3].

Indeed the centered reciprocal terms contribute the weighted
variance on the left, and the remaining cubic difference is
(W³−2−w³)/12, with two corrections when u=3.

If u≥5 then a=1, w=1, z=0. The three uncorrected ratios
telescope exactly, whereas the two additional logs have sum
asymptotic to −2X^(−u), a contradiction. For u=3 necessarily
a=1 and 4w z²=W(1+w)². Write b₁=−1−μ, b₂=1−μ, b₃=z−μ.
The fourth coefficient gives

    b₁³+b₂³+w b₃³ + (−11(b₁+b₂)+w³ b₃)/4 = 3.

Here each correction contributes 3(b_i+1/2) at fourth order.
Using the cubic relation, the left side simplifies to z(1+w)/W.
Thus (1+w)^4=36w(2+w). This monic integer polynomial in w has
constant term one, so its only possible positive rational root
is 1, which fails. This proves the polynomial lemma.

## Applying the lemma to integers

Suppose every c_i=k_i r+b_i has |b_i|<m^.37, taking c₁=r.
Since s≥m, r>m. The identity D=s(σ(v)/v−1)+d/v gives
r=O(hm) by saturation and hence r=m^(1+o(1)). Put
K=∏ k_i^e_i ≤ (1+o(1))m^.1, w_i=1/k_i, u_i=b_i/k_i,
M=max(1,max |u_i|). Then W>D by r>s+m^.6 and
D=sW/r+O(m^(−.63+o(1))). In particular h≥3.

Use the expansion of fouralign.md, now with any exponents:

    σ(v)/v−1 = W/r+C/r²+T/r³+O(m^o(1) M³/r⁴),
    C=∑_{i<j}w_i w_j+∑_{e_i≥2}w_i²−∑w_i u_i,
    T=∑w_i u_i²+O(h³(1+∑w_i |u_i|)).

These follow by multiplying the geometric sums, keeping total
degree at most three in the reciprocals of the bases. Higher
terms are bounded by a geometric tail with ratio O(h/r), and
expanding each reciprocal introduces at most the stated M³ loss.
As in fouralign.md, the linear approximation s₀(X)=D X/W−DC/W²
has denominator dividing (KW)². Its error at r is
O(m^o(1)(M²/r+d/r^(h−1))), smaller than 1/(KW)².
Thus s=s₀(r). Keeping the next term gives
T−C²/W=O(m^o(1)(M³/r+d/r^(h−2))).

Write V=∑w_i u_i². Since u₁=0, w₁=1, Cauchy gives
V−(∑w_i u_i)²/W ≥ V/W. The preceding formulas therefore give

    V ≤ m^o(1)(1+√V+M³/r).

For M>1 we have M²≤K V, so M³/r≤m^(−.53+o(1))V.
Hence V≤m^o(1), |b_i|≤m^o(1) k_i^(3/2). More precisely
the factors here can be taken polynomial in h, because the
coefficient estimates through cubic order are polynomial in h
and the remainder in V is absorbed. Consequently the polynomials
formed from k_i X+b_i by the products P,Q have coefficients
bounded by exp(O(h log(2h))) K^(3/2), by multiplying coefficient
norms. The exponential factor is m^o(1) under the growth assumption.

Now form f=D P−s₀(X)(Q−P) with these untranslated bases.
The integer polynomial (KW)² f has coefficients ≤m^(.35+o(1))
in absolute value and value at r at most m^(.7+o(1)) since f(r)=d.
It must be constant, by the leading term bound at r>m.
Translating X=r+x gives precisely twice (1), a contradiction.

## Replays and limitations

alignall.py tests 177,930 exponent partitions through t=40 in
the odd λ branch. Of the 121 passing the modulo-two product
test, the modulo-four obstruction removes 112, leaving nine
three-base patterns. The even λ branch checks 207,922 partitions,
with all 107 modulo-two survivors excluded at modulo four.
The script also checks binomial coefficients and the
last two weighted moment identities symbolically. These controls
do not verify the full argument. The conclusion requires even D,
a small final deficiency, and a bound on the product of the size
ratios. It is not a general exclusion of odd weird numbers.
