# A deficiency-one prefix followed by two factors

Let M be odd, s=σ(M)=2M−1, X the sums of distinct divisors of M
including M itself, and H(M)=|[0,s] ∖ X| in integers. If U=Mrt
for primes s<r≤t fresh to M and d=2U−σ(U) satisfies 0<d≤s/8, then

    H(U)/U ≪ (H(M)+1)/s + s^(−1/2) + d/s.                     (1)

The implied constant is absolute. This allows arbitrary spacing of
the two primes. Combined with centralmesh.md it increases both
logarithmic range coefficients from just below 6 to just below 8.
This is an ordinary proof for review and does not require assuming
that any odd almost-perfect M>1 exists.

## Integer separation

If r=t then d=r²−s(r+1)=(r−s−1)(r+1)+1>s/8 by oddness.
Otherwise

    rt−s(r+t+1)=d,    (r−s)(t−s)=s²+s+d.

Thus r≤2s+2, and t=s+(s²+s+d)/(r−s)≤rs since r−s≥2.
Write t=kr+b with k the nearest integer to t/r and δ=|b|≤r/2.
Then k≥1, t comparable to ks and r−s≪s/k (use t−s≥t/2
if t≥2s, and bounded k otherwise). The exact identity

    (k+1)²d+(b−k)(b+1)
       = (r+t+1) [k(k+1)r+b−k−(k+1)²s]

has strictly positive left side since (b−k)(b+1)≥−(k+1)²/4.
Thus the left side is at least r+t+1≥ks.
In the range k≤√s, 16kd<s we must have δ≥√(ks)/2 for
sufficiently large s. Otherwise the left side is at most
ks/4+δ²+(k+1)δ+k < ks for large s, uniformly since k/s≤s^(−1/2).

## Covering the sums

Write A=H(M). For full intervals of sizes T+1,V+1 missing a,b'
digits respectively, adjoining the second set at scale l costs
at most

    (3+2lV/(T+1))a + 2lb' + V max(0,l−T−1)

holes by holegrid.md. Thus for k>√s or 16kd≥s we can start with
X+rX. Its missing fraction is O(A/s+1/k) by the gap estimate.
Then tX fits since t≤rs. This suffices as 1/k≤s^(−1/2)+16d/s
in these cases.

In the remaining range set j=ceil((r−s)/δ). Then j≪√(s/k)
and tj=o(rs). Use the three shifts 0,j−1,j times t. Their cyclic
gaps modulo r are at most s+O(1). Indeed in one orientation
the starts are 0,(j−1)δ,jδ, with δ≤r/2≤s+1, (j−1)δ<r−s≤s+2
and jδ≥r−s. If jδ wraps past r the gap after (j−1)δ is at most δ.

All but 3A indices i in [0,s−j] have i,i+j−1,i+j in X.
First assume A≤rs/(1000t). Choose such indices near the endpoints
and on a mesh of step floor(rs/(4t)), moving by ≤3A+1 to a good
index. Their intervals

    [t(i+j),ti+rs]

overlap since tj=o(rs). There are O(1+t/r) intervals. For a given
index use the three corresponding translates of X+rX. With full
digits at 1,r the cyclic gap estimate loses O(s) values on the
displayed interval (each start is within rs below the target).
Restoring the holes of X costs O(sA) per index. Including the ends
gives O((1+t/r)s(A+1)+t(j+A+1)+s) holes through s(1+r+t).
Dividing by this length gives O((A+1)/s+s^(−1/2)).
If A>rs/(1000t), then 1/k≪A/s, and the earlier direct argument
already gives this estimate.

Finally s(1+r+t)=rt−d. Adjoining rtX by the same sparse translate
bound adds O(A/s+d/(rt)) in relative terms up to an absolute factor.
The four scales partition the divisors and σ(U)≤2U. This proves (1).

## Two final powers at arbitrary excess

Let B grow, A₀=2^.5577 and η>0 fixed. For odd U>1 take either range

* all prime factors of U are ≥B and log U≤(8A₀−η)B², or
* write U=wh₀ with w the entire part below B, h₀>1, w deficient,
  and maximum consecutive gap of its proper-divisor sums below
  2w−σ(w), using zero at 1. Put Y=B^(2w/σ(w))≥B(log B)³ and
  require log U≤(8−η)Y.

Then 0<2U−σ(U)≤2U^(1/18) implies H(U)=o(U^(14/15)).
Thus an odd weird N=U p^i q^j with all proper divisors deficient,
p,q distinct fresh primes and i,j positive must satisfy

    N≤10⁶ U^(26/3).

The last implication uses fourdigits.md and carryholes.md, which
force the deficiency range and H(U)>U^(14/15)/500 in a violation.

To prove the hole estimate, use the prefix construction from the
application in centralmesh.md. Take η small by weakening the ceiling
if needed. Compare through 13B² in the first case and (8−η/2)Y
in the second. These exceed the respective budgets and satisfy
log 13<2 log 8 and log(8−η/2)<(2w/σ(w)) log 8 with fixed slack.
The same auxiliary bands and small-part argument therefore apply.
If the prefix reaches U the estimate H(U)≤O(B)+d suffices. Otherwise
we get m with H(m)=O(B), B=m^o(1), bounded Ω(U/m), U≤m^8,
and all remaining primes ≫m/B. These use the same saturation and
shifted-prime estimates as centralmesh.md.

Run the block proof there up to the first prefix M of deficiency
one with least remaining prime >σ(M). Up to that point, including
at M, the missing fraction is ≤m^(−1+o(1)) since the number of
steps is bounded and H(m)=O(B). If no such step occurs we are done.
In the first range log M≥(2.944−o(1))B² by separated.md and
2.944>2A₀. In the second log M≥(2−o(1))Y since M is square and
contains the starting radical. Thus U≤M^4, and fewer than three
prime factors remain since each exceeds M. If one remains apply
the one-factor gap estimate of centralmesh.md with ε=1/3.
If two remain then d≤2M^(2/9)=o(s), so (1) applies. The resulting
fraction is O(m^(−1+o(1))+M^(−1/2)+U^(−1/3))=o(U^(−1/15)).
This proves the two assertions.

## Checks and limits

onegap.py checks exact positive integer identities, separations,
cyclic shifts and finite digit sets with holes. It uses synthetic
prefix parameters. It does not supply an almost-perfect number
or verify the analytic inputs. No Lean verification, effective
threshold or unrestricted solution of Erdős 470 is claimed.
