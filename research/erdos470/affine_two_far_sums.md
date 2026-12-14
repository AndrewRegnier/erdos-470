# Recovering two distant primes from their sum

Fix a deficiency-six core $m$ divisible by 3 and choose three intrinsic center primes near $x=m+s$, with $12\mid s$, $s>4$. In this calculation all five tail exponents are one. The two last primes $q<r$ exceed $m+x$. Let $h$ be the center-prime product, $A=(m-3)\sigma(h)$, $D=mh-A$ and $t=(m+x)/2$. The exact half-excess equation is
\[
 Dqr=A(q+r+1)-t.
\]
If $D\le0$ the equation is impossible because $A>t$. Divide $A,D,t$ by $g=\gcd(A,D)$, discarding the case $g\nmid t$. Then $A$ is invertible modulo $D$ and
\[
 q+r\equiv tA^{-1}-1\pmod D,\qquad
 (Dq-A)(Dr-A)=H=A^2+D(A-t).
\]
Positivity also follows directly from $(Dq-A)r=A(q+1)-t>0$. Thus $A/D<q\le(A+\sqrt H)/D$.

Test the first few $q$ after $A/D$ by direct division, splitting at about $A/D+2+\sqrt{H/D^3}$. Above the split $u$, the function $q+r=q+(A(q+1)-t)/(Dq-A)$ is decreasing through the square-root endpoint. Every remaining sum lies between $2u+1$ and $u+\lfloor(A(u+1)-t)/(Du-A)\rfloor$. For each integer in that range in the single permitted residue class, the product is determined; a square discriminant recovers the two primes. This is an exact, factorization-free way to search **every** distant pair, including very unbalanced pairs.

For $m=815634435$, the [checker](affine_two_far_sums.py) scanned all admissible shifts, using $3/m<3/(x-2)+2/(m+x)$ to bound the centers. It found 255,281 prime triples and 79,183 eligible pair equations. Direct division at 50,261 small-denominator candidates and 62,941 possible sum residues yielded zero solutions. Independently, over 9,600 small input equations, all 227 prime-pair hits matched brute force, and the segmented center sieve matched direct primality testing at two cores. This extends the earlier [individual-shift factorizations](affine_gap_witness.md).

At the same core the four-center, one-distant-prime allocation was checked for **arbitrary positive exponents at all five primes**, using the same segmented center generator and the existing [exponent box search](affine_gap_free_tail.py). All 102,453 boxes closed with zero arithmetic hits. Replay with `python3 affine_two_far_sums.py 815634435` and its `--four-near` option.

At size five a shift of at least twelve makes one or zero center primes insufficient: $1/(x-2)+4/(m+x)<3/m$. The remaining allocations are two center primes and three far primes, or three center primes and two far primes with at least one exponent greater than one. Other cores and tail sizes remain separate.

For two centers and three squarefree far primes, the region in which each far prime is at most 5e/4 is now excluded at core 815634435. All 1,725,526 center supports were generated. Of 2,121,045 product residues, 606,888 passed the wheel and 348,993 required exact factorization. None factored as three distinct primes in the interval. The corrected wheel uses an explicit gcd comparison with one. An independent replay of 2,738 small triples retained all 132 planted hits. A larger far prime or a higher exponent remains open. [Product checker](affine_three_far_product.py) · [Derivation and independent audit](affine_three_far_audit.md)
