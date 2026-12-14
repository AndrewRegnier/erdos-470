# Run 216 — Audit and a polynomial-size obstruction to the collision argument

## Review of the squarefree exclusion

The [Run 215 proof](cubes215.md) passes this independent written
review. Here Q is the greatest prime factor, P the least, I=σ(N)/N
and E=σ(N)−2N. The conclusions concern sufficiently large P.

* Expanding log(q+1) over primes q in (x/2,x] gives total weight
  x/2+o(x) by the prime number theorem. On prime powers of exponent
  at least two the convergent series for log p / φ(p^j) gives
  O(x/log x) below √x by Brun–Titchmarsh. Above √x the convergent
  tail for log p / p^j gives o(x), counting multiples up to x+1.
* For the first powers, Bombieri–Vinogradov at both endpoints applies
  through x^0.45, including a factor log x on the error. The main
  term is (0.225+o(1))x. Brun–Titchmarsh on an interval of length
  x/2 gives the quoted upper bound (0.10/0.45+o(1))x between exponents
  0.45 and 0.55. This leaves at least (0.05277…−o(1))x of weight.
  The [two-prime upper bound](seedless211.md) for q=kp−1 with k
  even, k≤2x^δ, has an absolute constant for δ<1/4 since log(x/k)
  is comparable to log x. It costs O(δx) weight for large x. Thus
  some fixed δ gives the required positive proportion with a unique
  prime factor p of q+1 between x^0.55 and x^(1−δ).
* That upper endpoint gives log(x/(2p))≫δ log x, so the incoming
  reciprocal weight on each dyad is Oδ(1/(p log x)). Summing over
  the stated dyads gives Oδ(1/p). The dyads are disjoint for q,
  receivers exceed P^1.045, and three receiver primes would already
  exceed P³ in product. A common divisor divides E. These facts
  justify the weighted covering inequality including the even-exponent
  escape term. The fixed-interval multiplicity bound follows from
  the same Brun–Titchmarsh inequality with x=P²/200.
* The final saturation bound uses all primes up to P^(2+c), so
  subtracting the missing mass just through P² is conservative.
  The choice of small positive c is valid. For a weird number in
  that range, [Run 213](dense213.md) with m=1 and a=1 gives E<Q,
  with no primitivity assumption. Hence the squarefree weird
  exclusion Q>P^(2+c) follows.

## What the common divisor and simultaneous floors cannot force

There is an absolute finite A such that for **every sufficiently
large prime P** there is a primitive squarefree odd abundant N with

    least prime P,    largest prime Q≤P^A,    gcd(N,σ(N))=1,
    0<E/N=exp(−Θ(log Q log log Q)),    E>Q.

It satisfies the [simultaneous floor tests](Rigid213.lean) at every
prime. These examples are pseudoperfect by [Run 213](dense213.md).
Consequently even the combination of perfect avoidance of all
q+1 collisions, superpolynomial relative precision and the floor
tests cannot by itself force Q above every power of P. The absolute
condition E<Q remains separate.

### Polynomial range for the greedy support

Process the primes q≥P in increasing order. Accept q unless some
previously accepted prime p divides q+1. We claim the accepted
primes through P^A have total log index at least 0.8 for a suitable
absolute A. This strengthens the divergence argument of
[Run 211](seedless211.md) in the bounded-index regime.

Suppose instead this sum of log(1+1/p) is below 0.8. Over the accepted
set S through P^A we then have

    ∑_{p∈S} 1/(p−1) ≤ 0.8 + O(1/P),

since the termwise differences are O(1/p²). On each dyad (x/2,x]
with x=2^j, 2P≤x≤P^A, count rejected primes by their blockers.

1. For accepted p≤x^0.45, summing the counts of primes q≡−1 mod p
   by Bombieri–Vinogradov at x and x/2 gives an upper bound
   (0.8+o(1))x/(2 log x). The errors are uniform for x≥2P and
   the estimate permits an arbitrary subset of these moduli.
2. Blockers p>x^(1−δ) cost O(δx/log x) primes for each fixed
   δ in (0,1/4), by the same uniform two-prime bound as above.
   Fix δ small enough that this is at most 0.02x/log x for all
   sufficiently large P.
3. For the middle range x^0.45<p≤x^(1−δ), Brun–Titchmarsh gives
   an upper bound

       Cδ x/log x · ∑_{p∈S, x^0.45<p≤x^(1−δ)} 1/p

   with Cδ depending only on δ.

Subtracting from the prime number theorem lower bound and weighting
each surviving prime by at least 1/x yields

    ∑_{q∈S, x/2<q≤x} 1/q
      ≥ 0.05/log x − Cδ/log x · ∑_{p∈S, x^0.45<p≤x^(1−δ)} 1/p.

The weighted middle-range cost sums to Oδ(1) over **all** these
dyads, independently of A. Each p occurs only for

    log p/(1−δ) ≤ j log 2 < log p/0.45,

where ∑ 1/(j log 2) is absolutely bounded. Interchange the two
sums and use ∑_{p∈S}1/p≤0.8+o(1). In contrast, the positive terms
sum to (0.05/log 2) log A+o(1) for fixed A as P grows. Taking A
sufficiently large contradicts the assumed upper bound. No numerical
A is needed.

### Tuning within the support

All primes in (P,2P−1) are accepted, since q+1<2P cannot be an
even multiple of any prime ≥P. Reserve P itself and omit 2P−1.
Set X=P and use the disjoint prime cubes from the [Run 214
construction](cubes214.md) inside (P,2P−1). Removing the two
endpoints does not affect any prime-count lower bound there.
For clarity, with D=⌊log log P/(2 log 2)⌋, each dimension 1≤d≤D
has P^(1−o(1)) disjoint cubes. Changing from odd to even vertices
of a d-cube increases the log index by P^(−1−d/2+o(1)) uniformly.
The proof uses repeated intersections within bins of length ⌊√P⌋
and the mixed finite difference of log(1+1/t), independently of
the rest of the support.

Start with P and the odd vertices of all cubes. Target log 2+τ
for τ=P^(−D/2). The entire first dyad has log index O(1/log P).
Consequently using the remaining accepted primes above 2P, through
P^A, more than suffices to cross the target, since 0.8>log 2.
Add them in increasing order up to just before a strict overshoot.
The residual deficit is at most 1/(2P). In increasing dimension,
switch cubes until just before the next overshoot at that dimension.
The available mass P^(−d/2+o(1)) exceeds each incoming deficit,
including at d=1. The final deficit is at most P^(−1−D/2+o(1))=o(τ).
Hence E/N=2τ(1+o(1)), with the claimed order since P≤Q≤P^A.
The one-dimensional cubes alone contribute P^(1−o(1)) selected
primes, so log N dominates log Q log log Q and E>Q.

Every selected prime belongs to S. If p,q are selected and p|q+1,
then p<q by oddness, contradicting greedy acceptance. Thus no
selected p divides σ(N)=∏(q+1). Since E/N=o(Q⁻²), deleting any
prime lowers the index below 2 and (p+2)E<2N/p at every p.
The result is primitive and all simultaneous linear floor equalities
follow. This construction does not rule out improving the squarefree
exclusion by using the exact small absolute excess or further structure.
