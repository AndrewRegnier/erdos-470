# Returns to deficiency six after a prime gap

Let M be 15, 315 or 1155, each with deficiency six. Suppose B=Mv,
v>1, every prime of v exceeds M and D(B)=6. Then v has at least
**eight distinct prime factors for M=15**, and at least **six for 315** and **five for 1155**. There is no exponent limit. This excludes starting
pairs for the [single-center construction](onecenter.md). Such
pairs would exhibit a permanent gap of length six at M in the
proper sums of B. Neither this computation nor the construction
covers all odd weird numbers.

## Arithmetic search

Write A=M/3, so σ(M)=6(A−1). The equation is exactly

    A v − (A−1) σ(v) = 1.

The [search](wideunit.py) adapts the [105 method](../prefix_six_tree.md)
to general odd A>1 with a lower prime cutoff at least A. For an
exact prefix w of full powers set C=A w, b=(A−1)σ(w).
We must have b<C by monotonicity and gcd(C,b)=1 since any
common factor divides the final difference. For j>0 bases
remaining and q the next prime, the prefix extended by q must
still have positive difference. Thus q>b/(C−b). Conversely
for the remaining product t, comparison with saturated factors
gives b/C>(1−1/(Ct))(1−j/q) when j<q. Therefore
q(C−b)<jC+q/t≤jC+1, hence q≤jC/(C−b). This last inequality
is automatic when j≥q.

Open exponents start at a positive floor. With all open exponents
at that floor write the normalized index as s/a, and with them
saturated write it as V/U. These bound b/C for the actual prefix.
A lower bound ≥1 excludes the box. When V<U the next prime
is between floor(a/(a−s)) and floor(jU/(U−V)) inclusive,
also respecting increasing order. With no bases left, if
a(1−V/U)>1 the final difference cannot be one.

When the upper bound is too large, the last prime interval is
wide, or the completed support remains undecided, fix one open
power or raise its floor by one, splitting at the smallest next
power. Only fixed factors are used for gcd rejection against
known bases. The largest free prime cannot divide the fixed
product, A, or any saturated denominator p−1, so saturation
cannot equal one. Along any infinite sequence of raises with no
fixes the two index endpoints would converge to that same
saturation. In the terminal prime interval their floors would
then differ by at most one, and on a complete support either the
lower index crosses one or the minimum product grows past the
difference bound. The computation stops at any minimum already
solving the equation. This suffices for testing existence and
never occurred in the exclusion runs.

[Output](wideunit.log) records the original ranks through 7, 4 and 4 respectively.
Two positive controls with weaker cutoffs recovered 7·11 at A=5
and 547·1291 at A=385. A [fresh run](wideunit5.log) above 315 at rank five completed
5,506,307 boxes with no solution after raising the original cap.
Use arguments 105 315 5 60000000 for this calculation. Python-flint with assertions
enabled is required. Run the script with A, cutoff M and exact
rank as integer arguments, e.g. python3 -B wideunit.py 5 15 7.
These finite exclusions have no Lean verification.

## Second traversal

The [refinement](returntree.py) also [completed rank five above
315](returntree5.log) without solutions in 2,636,505 boxes. It
raises each pending exponent floor until its geometric sum is
coprime to A and all selected bases. This is necessary since
gcd(Av,(A−1)σ(v))=1. The loop terminates since an exponent one
less than a sufficiently large prime avoids all the finite orders
and tester primes. Whenever another base is added these floors
are recomputed. This explains why there is no separate gcd test
on fixing a power. New primes dividing b are still rejected.

With j≥2 primes left beginning at p, let m be the product of the
first j primes starting at p, and t the product of their predecessors
r−1. Then a completion has normalized index at most Vm/(Ut) and
A times its product at least am. If am(Ut−Vm)>Ut the difference
must exceed one. This failure persists for all larger p by monotonicity
of both bounds. The final prime range is split until its width
is at most two. The two implementations share the prime iterator,
FLINT and the mathematical index bounds. Their agreement is not an
independent proof of those ingredients.

## Restricting the new exponents to odd values

When every new exponent is odd, v must have at least **ten**
distinct prime factors for M=15. The [parity traversal](oddreturn.py)
excludes ranks eight and nine in addition to the general results.
It derives the same traversal with floors raised in steps of two
and checks gcd(p+1,A times all earlier bases)=1 at each selection.
That gcd condition is necessary because p+1 divides σ(p^e)
for odd e. Later bases cannot divide p+1, being larger odd primes.
To see that adjusting an odd exponent floor terminates, take
e+1 twice a sufficiently large prime. Any odd tester dividing the
geometric sum would have order one, two or a multiple of that
large prime. The first case requires divisibility of e+1, the
second was already ruled out and the last is impossible for
sufficiently large choices. A tester equal to the base never divides
the geometric sum.

After the last base is selected let R be A times all selected
bases, each base used once, and let m be (A−1) times the divisor
sums of the fixed powers times p+1 for each unfixed base. Then
m divides (A−1)σ(v), so R times a square is one modulo m.
We check coprimality, the necessary residue one modulo eight
when applicable and quadratic residuosity at trial-divided odd
primes. Omitting a remaining composite factor only weakens the
test. The [output](oddreturn.log) includes a successful control
for A=385 and cutoff 385 with new primes 547 and 1291.

Separate exploratory runs hit the work limits of 200,000,000 boxes
at rank eight above 15 with unrestricted exponents and 30,000,000
boxes at rank five above 1155 with odd exponents. Neither incomplete
run is used as an exclusion. The three complete parity rows can be
replayed with oddreturn.py and arguments 385 385 2, 5 15 8 and
5 15 9 respectively.
