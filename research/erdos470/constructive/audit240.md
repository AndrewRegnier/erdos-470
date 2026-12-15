# Run 240 — Independent audit of Run 239

**Pass with a local proof correction.** The bound on D survives.
The second divisor proposed for a pure power in [Run 239](run239.md)
can be too small. The correction is given below. The finite gap test
also needs an existential reading. I assumed [Run 238](audit239.md),
read the cited Lean statements and the synthetic probe and saved log,
and ran no computations or builds.

## Synthetic rows and unbounded family

For t=qr, every non-base digit other than q,r is at least Pq,
including qr. The base can supply at most S. This proves the open
gap and works for the proposed symmetric set too, since adding w
introduces no new positive coefficient below P. Its endpoint gaps
after 1 and before R−1 have size P−1. The [probe](probe239.py)
tests both primes, the target inequalities and S<qD, and checks
the stated congruences. Its [log](probe239.log) contains three
small illustrative rows.

For fixed P>7 the residue q modulo 4P exists uniquely since b is
a unit there. It is odd and reduces to −7/4 modulo P. Either lift
modulo 8P works. At each smaller odd prime dividing b there is no
root to avoid, and elsewhere there is at most one excluded unit.
With the enlarged fixed modulus, consecutive progression primes
in [X,2X] have average spacing O_P(log X). The shared residue
makes h/2 zero modulo 4P and each added prime. Consequently
S+D≡2P modulo 4P, w is odd with least prime P, and 4 divides S.

Writing m=(q+r)/2 gives qr=m²−h²/4 and S=bm+1, proving the
excess identity. As q grows, Dq−S=b(q−h/2)−1>0, and Dr−S is
larger. Also Pq−E=2q−O_P(1+h²)>0 and qG−S=3q−O_P(1+h).
With w asymptotic to bq/2 all size bounds follow for fixed P.
Then varying P makes D/(2G) tend to one. The model prescribes S
and cannot be used as an arithmetic example.

## Simultaneous insertion

The floor has 1≤l<k, l≤G/8 and 8kl≤(k−l)G. The condition for
l=k−1 is exactly 8k(k−1)≤G. Set δ=(D+2B)/(2w). The size bounds
give δ<31w^(−.332)<8/(100(8+G))≤(k−l)/(100k). If D>k(G−l),
the terminal lower bound gives

    qD/(2w) > k−kl/G−kδ > k−(1/8+1/100)(k−l).

This contradicts the reciprocal estimate when p_j>1.2q.
Integrality gives D≥k(G−l)+1, so telescoping gives
q(G−l)<S+G−l−(q−1)/k. Since k<D and q>w/(2B), the last
subtraction exceeds G+2B. This yields both qG<8S/7 and
p_j G<2.75w.

Thus q fits the initial window, q>D+2B pays w, and each other
prime fits already at mass S+q. The mass after these insertions
is at least S+(l+1)q, enough for gap q(G+1) since
q(G−l)<S−2B. After completing the proper q-layer, qR pays
p_j(G+1)+2B. Each pair of successive primes e<p pays we
from the two proper layers since (e+p)R−we≥e(2R−w)>2B.
All composites exceed p_j.

**Correction for d=p^i.** If p=p_j and s<p, the printed
s p^(i−2) is strictly below d/p_j. Keep p^(i−1) and choose
any other selected prime s. Use the following second divisor.

* For s<p take s p^(i−1). It lies between p^(i−1) and d.
* For s>p take s p^(i−2). It exceeds p^(i−1) and lies below
  d since s≤1.2q<p².

Both choices divide u and p^(i−1)≥d/p_j. For a mixed d the
two distinct prime quotients work directly. Only one earlier
layer lacks its top, giving margin at least
(R+S−p_j G)d/p_j>2B over dG. After the proper layer, the same
two-layer inequality pays the pending top. Thus wu has the
required window and qualifies by monotonicity. As in Run 238,
maximality includes the possible endpoint wu=N even if E<B.

## Exact layers and the two-prime cutoff

Read the consecutive-pair condition as **there exist** consecutive
y<z in Y satisfying both inequalities. It concerns the pair
straddling E−B. The selected digits preserve the interval by the
span-plus-one rule, with w paid by q>D+2B when q is selected.
The bound U≤S+t<N and the total N+E guarantee a successor to
y=max{v in Y with v≤E−B}. Missing the selected interval forces
E>y+U−B, and z>E−B gives the other strict inequality. Integer
endpoints then give z−y>U−2B+1. Conversely this pair excludes
every central hit by monotonicity. Checking actual attainable
fringe values for every v completes the test.

For t=qr and D≥6, telescoping gives q<1+2w/3, so q fits.
The chosen mass therefore gives the claimed lower bound. For
nonsquare w, d=Dq−S is positive even by deficiency and parity.
The scaled translates join since q≤R−2B+1. Their diameter is
(q+1)(R−2B)>w, so w fits, giving the full radius L for C'=wq.
Now d+2L<6Bq<C'/(16B), using D≤2G−2 and w>1000B².
This checks the size hypotheses of [Last215](Last215.lean)
in the large-r branch, with r fresh and exponent one.

Otherwise a=8Br lies between d+2L and C'/2. The proper w-sum
8B exists and its r-scaled digits are disjoint from all C'-digits.
The successive shift gaps a,C'−a,a are at most C'−d−2L.
Coverage reaches σ(C')−L+a, above E=σ(C')−rd. Hence E<L.
Since q,r>2B, L<qr and E/q<B+1. No positive qr-layer term
fits and both remaining coefficients are at most B. Their
independent full sets are F, proving the finite equivalence.

## Parity and sieve

The odd-base parity implications follow factor by factor. For
a nonsquare, q>S with k=2 would force D<2. The statements of
[Tail239](Tail239.lean) give the claimed single-prime conclusions
under the displayed size hypotheses. For D=1 the square w=z²
gives S≡1 modulo 16 and 2 is a square modulo each prime of S.
Products of residues ±1 modulo 8 remain ±1. Substitution into
1+a(p+1) gives the four rows. Modulo 3, p≡1 forces 2a+1
nonzero, yielding exactly 5,23 modulo 24 for a=1. Their prime
density is 2/8. Mertens through P^A₀ log P gives the stated
quarter-log contribution, with correction from replacing 1/p
by 1/(p−1) of order O(1/P). The rank bound controls the rest.
The threshold follows from (log 16)/4=log 2.

For fixed odd prime l, the order-l classes number l−1 in the
cyclic unit group at each receiving prime. The two mod-8 classes
and the mod-l condition give density 1/(2(l−1)). Mertens thus
gives a negative half-log-log term in the logarithm of the allowed
fraction. Even the product of all primes through Z is at most √P
eventually. All candidate primes ≥P are units, and
log(2X/M)≥(log X)/2, so Brun–Titchmarsh gives the stated uniform
dyadic bound. Summing 1/log X over dyads gives the displayed
logarithmic ratio with its endpoint term. A finite union costs
only a list-dependent constant. For polynomial rank the tail
above P^(A₀+1) costs O(1/P). For the larger Y the bound becomes
C_L(c_L+o(1)), so choosing c_L small leaves a fixed positive
log-index above Y, forcing rank ≫Y. This covers fixed exponent
caps and leaves rough unbounded 2a+1 unresolved.

Finally w≡1 modulo 3 and 8, hence S≡1 modulo 3 as well.
The offsets and the mod-16 residual follow by substitution,
and S divides σ(N) by coprimality. No existence claim is needed.
