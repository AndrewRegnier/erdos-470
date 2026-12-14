# An effective Mersenne cutoff for a prescribed positive excess

Fix a positive odd cofactor $h$ and positive integer $e$. Let $n$ be $h$ times a product of distinct fresh Mersenne primes $2^a-1$, with exponent set $J$. The weird numbers in this family with excess $e$ can be found by a finite computation with an explicit stopping bound. If the tail is empty, test $h$ directly. Otherwise multiplicativity forces $e=2d$ with $d$ odd. Write $σ(h)=2^b t$ with $t$ odd. Put $K=∑_{a∈J}a$ and $B=K+b-1$. Then $n+d=t2^B$.

**Unequal odd parts.** If $t≠d$, every selected $R=2^a-1$ satisfies $t2^B≡d$ modulo $R$. Reduce the exponent modulo $a$. For $d<R$ the rotation bound gives $2^a≤td$. Otherwise $2^a≤d+1$. The rotation bound is kernel-checked. At $d=1$ there is also a deterministic recovery algorithm and at most one completion. [Rotation theorem](MersenneRotation.lean) · [Recovery](mersenne_prefix_bits.md)

**Equal odd parts.** If $t=d$, absorb into $h'$ all selected Mersenne primes dividing $d$. These choices can be enumerated among the divisors of $d$. Set $b'=v_2(σ(h'))$ and let $J'$ be the remaining exponents. Since $n=d(2^B-1)$, we have $d∣h'$, and every $2^a-1$ with $a∈J'$ divides $2^B-1$. The order of 2 modulo $2^a-1$ is exactly $a$. Thus all members of $J'$ are distinct primes dividing $B$, and $B=b'-1+∑_{a∈J'}a$.

If $J'$ is empty the choice was already finite. Otherwise $B>0$. The case $B=1$ has no prime divisor and is impossible. If $B$ is prime then $J'={B}$, whence $b'=1$. Cancelling $2^B-1$ gives $h'=d$. Therefore $σ(h')=2h'$. The perfect proper divisor $h'$ makes this entire potentially infinite family pseudoperfect.

For composite $B$, the sum of its distinct prime divisors is at most $2+B/2$. With only one prime divisor the inequality is immediate. Otherwise let $p$ be the least such prime. The sum of the others is at most their product, which divides $B/p$. Now $p+B/p≤2+B/2$ because $(p-2)(B/p-2)≥0$. The finite-set inequality is kernel-checked. [Order budget](MersenneOrderBudget.lean)

Consequently $B≤2b'+2$. This bounds every remaining exponent. The program bounds $b'$ by including all eligible Mersenne primes dividing $d$.

**A finite window with no prime-size cutoff.** Apply these bounds simultaneously for $1≤e≤10000$ to each of the nine distinct cofactors obtained by removing the exponent-one Mersenne primes from the four-exception examples. The checker found exactly the same nine completions in its finite pool and verified a distinct-proper-divisor certificate for each. Every possible completion beyond that pool would have a perfect divisor by the equal-odd-parts argument. Thus no choice of Mersenne primes, of any size or number, gives an odd weird number in this window for any of the nine cores. Varying the cofactor remains open. [Replay](fixed_core_excess_window.py) · [Input](four_exception_pairs.json)

From the repository root run `python3 research/erdos470/fixed_core_excess_window.py`. The computation uses integer arithmetic, Lucas–Lehmer for the finite Mersenne pool, and a subset sum for each completion. The finite-window and case-splitting argument is an ordinary proof.

At equal odd parts, $2^{B-1}n$ is 4-perfect. Indeed its divisor sum is $(2^B-1)σ(n)=4·2^{B-1}n$. Conversely the odd part of an even 4-perfect number has this relation, with $B$ one more than the exponent at two. For example $945=3^3·5·7$ gives $B=6$, $t=d=15$, and $2^5·945=30240$ is 4-perfect. Its excess 30 is represented by $3+27$. This instance shows why equality of the odd parts needs a separate argument.
