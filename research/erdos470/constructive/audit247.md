# Run 247 — Independent audit of Run 246

**Pass.** The conclusions in [Run 246](run246.md) follow with a
sufficiently small absolute κ and for sufficiently large P. I use
the prior results as audited in [Audit 246](audit246.md). This is
a written proof review only. I ran no computations or builds.

I use the three scales T of Run 246, fixing the absolute c in
the second row strictly between 0 and .01 as permitted by
[Run 245](run245.md). All constants can be chosen uniformly by
taking minima over the three rows. The power bound involving q₀
uses the odd-exponent row, its Q cap **and** log n≤P^1.000001.
The absolute bound in terms of G needs primitivity but no Q cap.

## Two choices of divisor

A full-power divisor uses either zero or all copies of each prime.
First maximize its support size under the index, size and switched
radius conditions of [Run 245](squarefree245.md), adding B<Q³.
At the initial descent and every remote descent the retained dense
dyad has X≤Q, so L<X³≤Q³ strictly at the first inequality.
Its prime count also gives L≤(log v′)⁵ for the new divisor v′. The bounds
at the switch are increasing for large P and dominate this loss.
In particular both switches work for the initial candidate.

For any current maximizer w put H=log w and let b be a witnessing
radius, possibly improved. The original B and b are ≤w^.001
eventually, uniformly since H≥P²/2. As in Audit 246, successful
insertion at a fresh prime works through the entire power at the
same radius, without an ordering requirement. Thus if there is
any unused prime,

    w < 2bQ ≤ 2Qw^.001,    H < log(2Q)/.999,    w ≤ Q^1.01.

Only local extensions need this inference. In every nonempty
multiset start X≤Q and 1≤h≤2X, so the loss is bounded by

    O(bhX + X²H/h) ≪ Q²(Q^.00101 + log Q) = o(Q³).

For the low range take Y=min(Q,w^1.5), including Q if below
w^1.5. The least selected p>w/(2b) gives b=o(p), so the direct
start costs (1+p)b=O(Y²). In the paired case p≥(1−o(1))w,
the primes selected in pairs have sum O(Y²/w) and their number
is O(Y/w). Their baseline margins cost O(Y²), and the p-layer
costs O(p(b+Y/w))=O(Y²). Thus the strict cap survives rounding,
completion and the restart b≤P^1.05. The low-range contradiction
in Run 245 uses **all** primes of the range for the size gain,
including those outside the selected pairs.

These checks preserve the size proof of Run 245. In particular
the small-switch argument may use a subproduct V to give a lower
bound on the size of the maximizer v. V need not itself meet the
window conditions. For H>P^2.01 the second-row conclusion follows
from c<.01. We get log v≥c₀T for some absolute c₀>0.

Now maximize support among full-power multiples of v in N with
B≤w^.001 and B<Q³. This set contains v. All candidates inherit
the lower index bound, hence R≥.99w. Any unused p again satisfies
p>w/(2B), giving log Q>.999c₀T−log 2. For κ sufficiently small
this is impossible under the cap. Then w=N and E<B, since
E≥B would put E in [B,N+E−B] and complementation would represent
N. No primitivity has been used.

## Cofactors, including arbitrarily large powers

Take λ>0 with N/E>exp(λT) from Run 245 and require κ<λ/12.
Fix p^j exactly dividing N and C=N/p^j. Since E≥1, if
p^j≤exp(λT/2) then C>exp(λT/2). Otherwise multiplicativity
and the finite geometric sum give

    1 ≤ pσ(C)−2(p−1)C = (σ(C)+(p−1)E)/p^j
      ≤ C(3 exp(−λT/2)+Q exp(−λT)).

The middle expression is a positive integer, and I(C)≤I(N)<3.
The parenthesis is at most 4 exp(−λT/2). Thus in both branches
C≥exp(λT/2)/4>Q⁵ eventually, uniformly in p,j. The already
proved E<Q³ yields E<C and (p+2)E<2C. The deletion identity
pD(N/p)=σ(C)−E>0 proves primitivity by index monotonicity.
This also explains the [survival statement](Survive246.lean)
for a single p under E p^j<N alone.

For clarity, put d=D(C). The excess at Cp is σ(C)−pd≤E
by equality for j=1 and deficiency otherwise. Hence
(p+1)d≥2C−E>(p+1)E. For j=1, σ(C)=pd+E gives the first
floor. For j≥2, deficiency at Cp gives 2C<(p+1)d, while
positive geometric saturation gives pd<2C. This gives the
second floor and checks the parameter j−1 in
[Rigid213.rigid](Rigid213.lean) simultaneously for every p.

## Proper maximizers and the gap tests

Assume N primitive and w<N. Write t=N/w, q=min supp(t),
k=ω(t), S=σ(w), R=S−w, D=w−R. Then D≥1. The first positive
proper sum after 1 is the least prime of w, at least P even if
P is absent. Together with the window and endpoints this gives
P−1≤G≤B.

For the second maximization repeat the dyadic estimate of Audit
246 at w itself. A dyad below w³ with h≥(1+BX/w)H³ has
wh²/X≥4BH⁶ and wh/(2X)≥2B. Its multiset start and completion
therefore work. The loss ≤w⁸ fits since log(wW)≫H⁴ for the
added product W, and the Q estimate above applies. Summing the
contrary counts from X=q when q<w³ costs O(BH⁴/w). The remote
argument below with B in place of G costs at most (21+2B)/w.
Consequently

    1 ≤ D < 2w log I(t) ≪ BH⁴,    D+10B=o(min(q,w)).

This step cannot be inferred just from the defect at v. The
same estimate holds at an original Run 245 maximizer by its
own dyadic proof, without imposing the extra Q ceiling there.

For any p dividing t, pG≤S−2B+1 would give p≤R−2B+1 and
p>D+2B. At copy i≥1 the [Run 238](run238.md) insertion of p^i
and wp^(i−1) fits by these two inequalities. The span plus one
is then at least p^(i−1)S+p^i−2B+1≥p^i(G+1). This pays the
remaining proper layer after deleting its unit coefficient.
The enlarged full-power divisor qualifies at the same B. Hence
pG>S−2B+1>w for every unused prime. The one-prime exclusion of
higher powers in Run 238 uses only deficiency of proper divisors,
qD<2w by saturation when k=1, and these size bounds.

For k≥2 the [Run 239](run239.md) argument orders just the
unused support. With l=floor(kG/(8k+G)), the assumption
D>k(G−l) gives k<D. In particular (q−1)/k>G+2B, and
(D+2B)/(2w)=o(1/G) is smaller than (k−l)/(100k) since
(k−l)/k≥8/(8+G). These are the uniform error checks in the
nearby-prime and integrality steps. The resulting first l+1
groups give a same-radius extension by the corrected composite
layer argument there. All scales are coprime to w, and the
extension still contains v in the second maximization. Thus
D≤k(G−l) in either maximization. The consecutive-gap test
there retains its hypothesis E≥B. The synthetic examples test
coarse inequalities only.

## Absolute loss at the second maximizer

In each band A denotes its reciprocal prime mass. In the low
band below w^1.5, wA>4000G forces more than 4000 primes by
p>w/G. The least p has p²>w^1.5. If p≤R−2B the direct start
has width (1+p)(R−2B) and pays GY=o(wp). Otherwise reserve p
and pair within dyads as in [Run 227](run227.md). The discarded
mass including p is ≤3/p=O(1/w), and 4000G tends to infinity.
At the first crossing of 10000/w the paired mass is O(1/w).
For pairs r<s<2r the cardinality surplus is at least wp/(400s)
since wp/Y tends to infinity. Summing gives at least
10000p/1200>p. The perturbations cost O(Y/w)=o(w) coefficients
at p and at most floor(w/100) at each end of each paired
layer. Thus the width exceeds half w times the processed scale
sum. Only B=o(w), GY=o(wp) and the displayed size estimates
are needed here, even though Run 227 states a subpower
hypothesis for its wider result. The loss O(Y²) fits both caps
since W>(w/G)^4000 gives (wW)^.001>w^3.99.

In each band [w^α,w^(α+.25)) for α=1.5,1.75,…,2.75,
wA>100G gives a possibly truncated dyad with h≫GX/(wH).
Hence h≫G√w/H and wh²/X≫G²√w/H². These dominate both
multiset tests of Audit 246. Relative loss is
O(B/w+XH/(wh²))=o(1), so the width is at least half w times
the sum of starting scales and dominates GXw^.25. This pays
scale 1 and all other prime layers of the band. Here log(wW)≫hH
pays w⁸ and the earlier Q estimate applies.

In both constructions take W on the whole band. All primes lie
below the least prime squared, and wA>2G. Therefore
[Block225.pay](Block225.lean) gives w times the sum of earlier
scales at least 2Gz for each composite z dividing W. The width
increases by Rz at insertion and pays Gz throughout, including
at W. Tops below wW fit since each is ≤wW/p. The resulting
window contradicts maximality in both cases.

For the remote part at or above w³ the descent of
[Run 237](run237.md) costs <21/w. A larger initial log index
than (21+2G)/w leaves a nonempty tail r with log I(r)>2G/w.
At a small-complement failure the processed outside mass
K=S(σ(r)−r)>2Gr. If J is the processed mass **after scaling**
inside the r-layer, the remaining gaps are ≤rG+J by rounding
down and removing used digits. Since r>2L the span K+J−2L
pays them. The retained block pays L under both budgets,
contradicting maximality again.

Uniformly log I(p^j)≤1/(p−1). Thus the finite bands cost at
most (4600+o(1))G/w, and the remote cost is (2+o(1))G/w
since G≥P−1. In particular log I(t)<4700G/w eventually.
Now D<2w log I(t) and

    E/N = I(N)(1−1/I(t))−D/w < (2+o(1)) log I(t),

using Run 245 for I(N). This proves both strict 10000 bounds,
including E<10000Gt. The low-band count alone need not pay
the switched Run 245 budget at an original maximizer. The fixed
exponent .001 in the second maximization is used here.

## The first-crossing bound and common receivers

Assume all exponents odd, log Q≤κT and log n≤P^1.000001.
The suffix starting at q₀ has log index >−log(1−1/a)>1/a
and ≤n/(q₀−1), so log q₀≤P^1.000002 eventually. In particular
log q₀≤P²/100000. Under E≥q₀^(1−1/(2a)) the target construction
in [Run 236](run236.md) applies to that prefix. For log q₀≤P
the exponent exceeds .8 eventually, and otherwise the target
logarithm exceeds 100a log a. The direct representation is
impossible. In the remaining case b≤E and log b≤3 log q₀.
Only this starting construction uses the small cap on q₀.

Successful successive insertions through N would represent E.
At the first failure the current prefix u has log u>.029P²
and p>u/(2b). Primitivity and saturation give

    0<D(u)<2un/p<4nb,    log gcd(u,σ(u))≤log(4nb)≤P^1.000003.

Thus I(u)=2−o(1). Put Z=P^1.000004. The reciprocal mass M
of primes dividing this gcd is at most

    log(1.000004)+o(1) + P^1.000003/(Z log Z),

by Mertens below Z and the log product above Z.

Write K,C for the edge lower bound and incoming coefficient
of [Audit 221](audit221.md), and U for missing reciprocal mass
in [P,P^(161/80)]. A present source q has q+1 dividing σ(u)
because its exponent is odd. Every present receiver of such
an edge divides the gcd. Charging absent sources, absent
receivers and these common receivers gives

    K ≤ (1+C)U + CM + o(1).

The loss CM/(1+C) is at most .000004+o(1), against the
certified surplus greater than .00001 over log((161/80)/2).
Mertens and log I(u)=log 2−o(1) therefore force positive
absolute reciprocal mass above P^(161/80), giving ≫P^(161/80)
such primes and log u≫T. Since log(2b)=o(T), the inequality
log Q≥log p>log u−log(2b) contradicts a sufficiently small
absolute κ. This final reduction of κ is independent of n
within the stated range. The argument gives no unconditional
upper bound on log n and does not transfer the defect of a
later maximizer to this earlier prefix.
