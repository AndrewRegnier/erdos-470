# A parity obstruction with four remaining factors

Let H(U) count missing subset sums in [0,σ(U)] using all divisors of
an odd integer U>1. Take B sufficiently large and A=2^.5577.
Consider either range below.

* U has all primes ≥B and log U≤5.04 A B².
* Write U=wh with w the entire part at primes below B and h>1.
  Require w deficient, and the largest successive gap between its
  proper-divisor subset sums strictly below 2w−σ(w), taking gap zero
  at w=1. Put Y=B^(2w/σ(w)). Require Y≥B(log B)³ and log U≤5.04Y.

Then for 0<d=2U−σ(U)≤2U^(1/18) we have H(U)=o(U^(14/15)).
Consequently if N=U p^i q^j is odd weird, all proper divisors are
deficient, p and q are distinct fresh primes and i,j positive, then

    N ≤ 10⁶ U^(26/3).

The consequence has no separate deficiency or excess restriction.
It follows by the contrary implications in fourdigits.md and
carryholes.md. This extends the two ranges in adaptivegap.md into
the first part of the four-factor regime. It does not cover the
whole regime. This is an asymptotic proof for review.

## Prefix and cases with fewer factors

Apply the prefix construction of adaptivegap.md. Its comparisons
use 8B² and 6Y, still strictly above the respective budgets.
If the prefix reaches U the previous proof suffices. Otherwise
U=mv with s=σ(m), D=2m−s positive, D,H(m)=O(B), B=m^o(1).
Every prime in v is ≫m/B and coprime to m. The lower bound on
log m there gives U≤m^5.05 eventually. Hence v has at most
four primes with multiplicity. Use throughout

    D=s(σ(v)/v−1)+d/v,    d≪m^.281.

One and two factors are handled exactly as in adaptivegap.md,
since 5.04A<3·2.944 and 5.04<6. With at least three factors D
is even. Otherwise m is square and the radical argument there
forces log U≥(8−o(1))B² or (8−o(1))Y, respectively.

For three factors r≤t≤l the proof there still works if l≤m^1.9.
All that is used of the former budget in the grid and alignment
steps is l≤m^(2−η/2), d=o(m) and D even. It gives missing
fraction O(m^(−.4)). If l>m^1.9 then t≤m^1.16 eventually.
Here r≤s+O(m^.1), by D≥2 and
D≤2s/r+s/l+O(B²/m)+d/v. Start with the grids at 1,r
as before. Add t if distinct, then rt. For distinct r,t,
(r−s)t≤sr so rt fits. For r=t the estimate improves to
D≤s/r+s/l+O(B²/m)+d/v, hence r<s. Insert l next since
l≤m^2.06=o(srt). Then rl fits by (r−s)l≤srt.
If t>r, tl fits since t=o(sr). Finally rtl fits since the
available preceding length is Dv−d. At each step use the
sparse-translate lemma of holegrid.md as in adaptivegap.md.

## Four factors and the only problematic gap

Let v have four prime factors counting multiplicity. Write its
distinct prime divisors as c₁=r<c₂<…<c_n with exponents e_i.
All are between m^(1−o(1)) and m^1.06. In fact the product
of c_i/r over distinct bases is at most v/r⁴≤m^.06 eventually.
Also r=O(m) by the index identity.

When r≤s+m^.6 the two grids at 1,r have missing fraction
O(m^(−.4)) as before. Suppose r>s+m^.6. Then

    D=s∑ 1/c_i+O(1/m)

forces D=2, n≥3 and r≤2s+O(1). We show some c_i has
distance at least m^.36 from the nearest multiple of r.

## Why close alignment would force a polynomial identity

Suppose instead c_i=k_i r+b_i with |b_i|<m^.36. We have
k₁=1, b₁=0. Put K=∏ k_i, w_i=1/k_i, W=∑ w_i, u_i=b_i/k_i
and M=max(1,max |u_i|). Since r>s, K=O(m^.05) by v/r⁴.
We have W>2 since 2=sW/r+O(m^(−.64)) and r−s>m^.6.

Let V(X)=∏(k_i X+b_i)^e_i. Define S(X) by replacing each
local power z^e by 1+z+…+z^e and taking the product.
Thus S(r)=σ(v). Expand at infinity:

    S(r)/V(r)−1 = W/r + C/r² + T/r³ + O(M³/r⁴),
    C = ∑_{i<j} w_i w_j + ∑_{e_i=2} w_i² − ∑ w_i u_i,
    T = ∑ w_i u_i² + O(M).

Indeed n≥3 leaves at most one square. These estimates follow
by expanding each 1/c_i=w_i/(r+u_i) through cubic order,
with boundedly many factors and w_i≤1. The index identity gives

    s = s₀(r) + 2(C²/W−T)/(W² r) + O(M³/r²+d/r³),
    s₀(X) = 2X/W − 2C/W².

Since KW is integral and K²C integral, (KW)² clears the
denominators of s₀. But |s−s₀(r)|≪M²/r and K²M²/r=o(1).
Consequently s=s₀(r) exactly.

The next coefficient gives

    ∑ w_i u_i² − (∑ w_i u_i)²/W = O(M+M³/r+d/r²)=O(M).

The left side equals ∑_{i<j} w_i w_j (u_i−u_j)²/W.
Since u₁=0 and w₁=1, if M>1 it is at least M²/(4K).
Thus M=O(K) and |b_i|=O(K²).

Consider the polynomial

    f(X)=2V(X)−s₀(X)(S(X)−V(X)).

The leading two terms cancel, so its degree is at most two.
Its value at r is d. The coefficients of V are O(K⁸),
those of S−V are O(K⁶) since at most three linear factors
remain in each term, and those of s₀ are O(K). Thus (KW)² f
has integer coefficients of size O(K^10)=O(m^.5). Its value
at r is O(m^.1 d)=o(m). A nonconstant integer polynomial of
degree at most two with these coefficient bounds has absolute
value at r at least r−o(r), by the leading term. Hence f is constant.

## A parity contradiction

Translate the variable to r+x and write P=V(r+x), Q=S(r+x).
The constant f(r+x)/2 is

    mP−(m−1)Q + (x/W)(P−Q).

At x=0, P is odd and Q even, since at least one exponent is one.
The linear coefficient therefore forces 1/W to have odd denominator
in lowest terms. Reduce the identity modulo two. Since m is odd,
if 1/W reduces to zero then P must be constant modulo two, which
is impossible because k₁=1 and every factor has odd constant term.

Thus 1/W reduces to one. The linear coefficient now forces the
number of odd k_i counted with multiplicity to be odd. If three,
there is exactly one even k_i. The sum W of the reciprocals over
distinct bases then has negative 2-adic valuation, impossible.
If one, only k₁ is odd and e₁=1. With n=3 this gives W≤2.
With n=4 the other three k_i are even, and W>2 requires at least
two of them to equal two. Hence W=2+1/k for an even k, again
of negative 2-adic valuation. This proves the distance claim.

## Filling the grids

Take c with distance δ≥m^.36 as proved. Put j=floor(r/(2δ)),
h=jδ, so r/4<h≤r/2. Use indices i,i+j,…,i+Jj where
J=floor(r/h)≤4. Their translates at scale c have residues
modulo r with gaps at most h in cyclic order, since the step
is ±h. As r≤2s+O(1), gaps exceed s by at most O(1).

Write X for the full sum set of m. Choose i in [0,s−Jj] with all
these indices in X. Only O(B) choices fail. As in threebridge.md,
take such indices near the endpoints and on a mesh of step
floor(rs/(4c)), moving by O(B). This is possible because j=O(m^.64)
and c≤m^1.06. On [c(i+Jj),ci+rs] the ideal grids with full [0,s]
digits at 1,r miss O(m) points by their cyclic spacing. Restoring
the actual digits loses O(mB) points per group of grids. These
intervals overlap since cJj=o(rs). The end losses are O(c(j+B)+s)
and the internal losses O((1+c/r)mB). The resulting fraction of
holes in X+rX+cX is O(m^(−.36)).

## The larger scales

Append the remaining distinct prime scales first, then the products
of two, three and four prime factors of v in order, using each
divisor scale exactly once. Within each degree after the first scale
the others fit, since scale ratios at that degree are at most
m^(.24+o(1))=o(s). The first prime scales fit after 1,r.
For the first two-factor or three-factor scale write it as rT,
where T is the product of the next one or two smallest factors
counting multiplicity. If n≥3 there are at least two distinct
scales of the preceding degree at least T. For degree one use
the two largest primes. For degree two use the two largest
products, which dominate T since among four factors at most
one pair is repeated. Thus there is room when r≤2s, and
even r≤2s+O(1) suffices since a third scale of that degree
contributes at least s m^(degree−o(1)) where degree denotes
the preceding degree. If n=2 we have r≤s+m^.6, and the extra
preceding scale beyond T contributes at least s m^(degree−o(1)),
more than m^.6 T. If n=1 then D≥2 forces r<s directly.
The top scale fits by Dv−d≥v.

The sparse-translate estimate in holegrid.md preserves the bound
O(m^(−.36)) on the fraction of holes through boundedly many
insertions. Thus H(U)≪U m^(−.36)=o(U^(14/15)), since
5.05/15<.36. This completes the proof.

## Checks and limitations

fouralign.py checks 1,536 exact polynomial cancellations, 128
parity patterns, 79,800 cyclic spacings and 210 ordered layer
examples. See fouralign.log. These finite controls do not certify
the asymptotic proof, which depends on the earlier interval and
shifted-prime estimates. No effective starting threshold or Lean
verification is claimed.
