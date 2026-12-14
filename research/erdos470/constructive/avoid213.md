# Run 213 — Abundance cannot force a first pair

Let m be a fixed deficient seed, S=σ(m), and W=S−m−2L+1 the
initial width in [Pairs212](Pairs212.lean). Fix any integer M>W,
M≥2. Use only primes p>2m with p≡1 modulo M. Then every divisor
of every such tail T is 1 modulo M. Even allowing arbitrary composite
scales, no two distinct divisors of T have difference at most W.
Thus there is no nontrivial first pair.

Nevertheless both ∏p/(p−1) and ∏(1+1/p) over such primes are
unbounded, by divergence of prime reciprocals in a reduced residue
class. This proves that the requested supremum is infinite.
By starting above any chosen threshold and stopping the squarefree
product at first abundance we even get primitive abundant examples.
No nonempty prefix gives equality, since its largest prime cannot
divide S or any preceding prime plus one. Deleting the largest tail
prime Q gives the largest remaining index among tail deletions.
Deleting a copy of a seed prime l with l^a exactly dividing m
loses the index factor 1+1/(lσ(l^(a−1)))>1+1/(2m)>1+1/Q.
Every proper divisor is therefore deficient.

## Serial desktop tests

[Program](avoid213.py) and [log](avoid213.log) use exact integer
comparisons, with trial division of all primes in the two explicit
progression witnesses. For M=0 in the output the rule is greedy
prime separation alone, starting above 2m. For a fixed length it
maximizes either product under this separation rule by induction
on the ordered primes. Composite scales remain possible there.

| m | W | M | First saturated crossing | First squarefree crossing | Q at squarefree crossing |
|---|---:|---:|---:|---:|---:|
| 315 | 304 | 0 | 29 | 30 | 9661 |
| 315 | 304 | 330 | 322 | 324 | 299311 |
| 1155 | 1144 | 0 | 29 | 30 | 35753 |
| 1155 | 1144 | 1170 | 430 | 431 | 1712881 |

For 11385 and 1301375075, the greedy saturated products after
4096 primes are about 1.00071147 and 1.00000000622, below the
targets 1.01362179 and 1.01478235. These finite checks give no
upper bound on longer tails. The examples refute a forced pair,
without showing that a number is weird. A different unconditional
window in a large-prime range is given in [dense213](dense213.md).
