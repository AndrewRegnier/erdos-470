# Run 215 — A large common divisor blocks absolute precision

Let P,Q be the least and greatest prime factors of N, and E=σ(N)−2N.
All constants below are absolute and the conclusions hold for large P.
The mechanism uses odd exponents. It does not need primitivity.

* Retain every prime in [P,P²/100) with an odd positive exponent.
  Then log gcd(N,σ(N)) ≫ P^1.1 log P. In particular **no choice of
  switches** in [Run 214](cubes214.md), or even arbitrary changes
  outside this fixed interval with Q polynomial in P, can achieve
  0<E<Q. This holds independently of the construction's target.
* There are constants c,ρ>0 such that if N is abundant with
  0<E≤Q and Q≤P^(2+c), then

      ∑_{P^1.9/2 < q ≤ P², q prime, 2|v_q(N), v_q(N)>0} 1/q ≥ ρ.

  In particular **every squarefree abundant example with E≤Q
  requires Q>P^(2+c)**. Even exponents on just a set of vanishing
  reciprocal mass cannot evade this conclusion.

## Shifted primes with a middle-sized factor

For some fixed δ>0 and all large real x, there are ≫x/log x primes
q in (x/2,x] with a prime p satisfying

    p | q+1,    x^0.55 < p ≤ x^(1−δ).                         (1)

Here are details using the prime number theorem, Bombieri–Vinogradov,
Brun–Titchmarsh on intervals and the Selberg upper-bound sieve. The
total ∑ log(q+1) over these interval primes is x/2+o(x). Expand the
logarithm as ∑_{p^j | q+1} log p. Terms j≥2 cost o(x). Indeed for
p^j≤√x use Brun–Titchmarsh and convergence of
∑_{p,j≥2} log p/φ(p^j). For p^j>√x bound the count by (x+1)/p^j
and use the convergent tail of ∑_{p,j≥2} log p/p^j.

The terms j=1, p≤x^0.45 contribute (0.225+o(1))x by
Bombieri–Vinogradov at x and x/2. The summed prime-count errors
allow the extra weight log x, and ∑_{p≤y} log p/(p−1)=log y+O(1).
For x^0.45<p≤x^0.55 the progression −1 modulo p on the interval
of length x/2 contains at most

    x / ((p−1) log(x/(2p)))

primes by Brun–Titchmarsh. This costs at most (0.10/0.45+o(1))x.
Since 0.225+0.10/0.45<0.45, at least 0.05x of logarithmic weight
remains for large x. Such a factor is unique for each q.

For p>x^(1−δ), write q=kp−1 with even k≤2x^δ. The uniform
[two-prime Selberg bound](seedless211.md) is
O(x/(φ(k)log² x)) pairs for each k, with absolute constant for
0<δ<1/4. Summing costs O(δ x/log x) pairs for every fixed δ and
large x. Choose δ sufficiently small. This proves (1).

## Fixed interval

Take x=P²/200. Both p and q in (1) belong to the fixed interval
since x^0.55>P eventually and p<q. For an odd exponent on q,
q+1 divides σ(q^v_q(N)), so every such p divides gcd(N,σ(N)).
By Brun–Titchmarsh each p occurs with O(x^0.45/log x) choices
of q, hence there are ≫x^0.55 distinct p. Multiplying them proves
the log bound. Their product divides E.

## Reciprocal cost of escaping collisions

Use all x=2^j in [P^1.9,P²]. The intervals (x/2,x] are disjoint.
For each q supplied by (1) draw its edge to p. The edge weight 1/q
has sum at least some fixed κ>0 over these dyads, since each dyad
contributes ≫1/log x and there are ≫log P dyads. Every endpoint
lies in [P,P²], and every receiving p is >P^1.045.

The total incoming weight at a given p is at most C/p for a fixed
constant C. Indeed a dyad contributing to p has p≤x^(1−δ), so
Brun–Titchmarsh bounds the incoming weight there by O(1/(p log x)).
Summing over the O(log P) dyads gives the assertion. Write

    U = ∑_{P≤t≤P², t prime, t∤N} 1/t,
    V = ∑_{P^1.9/2<q≤P², q prime, v_q(N) positive even} 1/q,
    W = ∑_{p>P^1.045, p prime, p | gcd(N,σ(N))} 1/p.

Each edge has either q missing, q present with even exponent,
p missing, or p dividing the common divisor. Therefore

    κ ≤ (1+C)U + V + CW.

If 0<E≤Q≤P^(2+c) with c≤1 then W=o(1) since gcd(N,σ(N)) divides
E and at most two distinct primes larger than P^1.045 can divide
an integer ≤P³. Abundance and geometric saturation give

    log 2 < log I(N) ≤ ∑_{p|N} 1/p + O(1/P)
                     ≤ log(2+c) − U + o(1)

by Mertens over the full interval [P,P^(2+c)]. Choose c>0 so
small that (1+C)log(1+c/2)<κ/4. Then V≥κ/2 for large P,
as claimed.

No numerical c is asserted. The proof does not forbid supports
with substantial even-exponent mass or sufficiently large Q.
The [greedy construction](seedless211.md) already illustrates
why sparse squarefree supports can avoid every edge.
