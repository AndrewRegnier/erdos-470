# Review of the unrestricted rank-eight argument in Run 260

The [argument](run260.md) passes this written review. Subject to its
computer checks, every odd weird number with at most eight distinct prime
factors is divisible by 3. The proof covers arbitrary exponents and
arbitrary final prime. I checked the mathematical reduction, Python
sources and recorded outputs, and verified all 15 [digests](run260.sha256).
I did not rerun the traversals or check a Lean proof. This review excludes
the separate C++ sample and the least-prime-3 support survey.

## Coverage of supports and seed assertions

The maximal saturated index for at most six primes starting at 5 is
1616615/829440. For at most eight starting at 7 it is
6685349671/3832012800. Both are below 2. For the remaining ranks,
a seven-prime prefix is necessary. If abundant itself, padding it by
the next prime retains saturated index above 2. If extended to eight,
the next prime maximizes that index among possible extensions. Thus
the greedy suffix bound in [seed260.py](seed260.py) is necessary at
every step. Its length assertion guards against prime-table exhaustion.
The independent combination loop in [replay260.py](replay260.py)
bounds the seventh prime using the first six and two consecutive
primes, including a check that the table reaches failure.

The [seed output](seed260.log) has 34 rows. Three facts are printed
for inspection in the first implementation. Every row has G=4, B≤51
and ceil(2rG/W)≤11, the last giving 11W≥8r. The bitset covers the
central interval for its actual processed sum (bit length minus one).
After switching to translations the running total grows and the test
x≤t−399 is sufficient even at B=200. The replay instead checks the
central interval directly at B=51, with W=R−101. Its interval endpoint
differences measure consecutive attained sums across gaps. For the
six-prime checks both implementations use the maximum of digit minus
preceding sum. Indeed, a positive jump survives all later digits by
sorting, and adding one translated copy creates at most that jump
when disjoint and no larger spacing when overlapping.

## Lifts and payment

For a digit set of sum T with central interval [B,T−B], copies translated
by sums of a disjoint digit set have touching or overlapping central
intervals if successive shifts differ by at most T−2B+1. The whole union
then preserves the old spacing bound as well. Its two outer tails are
covered up to the old spacing by the first and last copies. Scaling
proper divisors by an integer k gives distinct proper divisors of the
multiple, hence R(km)≥kR(m) and W(km)≥kW(m) at fixed B≥1.

For c with radical c₀, the scaled c₀ digits total more than c/5,
while every remaining proper divisor is at most c/5. This proves
the claimed spacing estimate even without any central interval for c.
In raising p in m=p^a c, the new digits partition as m and the proper
c digits scaled by p^(a+1). Their latter spacing is at most
(m/r)p²G(c₀)≤W(m), and their sum exceeds pm/5≥m. The enlarged
width therefore admits the singleton. This proves both invariants
inductively.

The signed test below gives D≥11 for a deficient prefix m. If mq^b
is abundant then q<2m/D, hence 4q<8m/11≤W(m). At each j≥0 the
new block has spacing at most 4q^(j+1)≤W(mq^j), and its sum exceeds
mq^j since R(m)≥8m/11 and q≥5. This admits the singleton mq^j.
At either rank, if abundant then E≥200≥B and R−E equals the number
itself, larger than B. Thus E lies in the central interval. Taking
the complement pays the number, and scaling that payment handles
every multiple of an already abundant prefix.

## Coverage of signed tests

An open block with minimum power x and local sum h contributes p/(p−1)
to the upper index. Fixing it replaces this by h/x. Raising the lower
endpoint changes (x,h) to (px,ph+1) and leaves the upper bound intact.
Both branches together partition the original cone. For minimum n
and upper index u/v, any completion on this support has deficiency
at least n(2v−u)/v when 2v−u>0. The strict cutoff above 10 is safe.
At a nondeficient minimum, a single increase adds at least the divisor
sum of the other factors by the excess recurrence. This exceeds 199,
including when the increase adds a fresh prime.

With q pending, write D=2n−s>0 and g=2v−u>0. Saturation requires
qg<2v even for equality, since the final finite geometric sum falls
strictly below saturation. The minimum at nq has excess s−Dq.
If above 199 it stays above 199. Therefore the inclusive endpoints
are ceil((s−199)/D) and floor((2v−1)/g), subject to ordering.
The replay uses floor((s−200)/D)+1 and floor((u−1)/g)+1, respectively,
which agree exactly.

[close260.py](close260.py) checks seven separately, uses odd slots
and exact trial division for q, and has no near endpoint in its
[log](close260.log). A near payable endpoint would be printed even
if the assertion accepted it. In the [replay](replay260.py), the
early g≥0 return applies only after q is inserted. There a deficient
minimum cannot reach equality at g=0, since an open factor gives a
strict bound and a fully fixed deficient box has g>0. While q is
pending the code can discard a deficient prefix or insert q only
after proving gn>10v. A fully fixed prefix with 1≤D≤10 would instead
fail at the empty split selection. Completion of the traversal thus
also checks the deficiency floor. Formal geometric sums for composite
q include every prime case. The sole [formal equality](replay260.log)
has even q=5909760 and cannot represent the required prime.

Both logs reach DONE with 34 supports as counted from the rows or
summary. No depth cutoff is used. The peak q in these tests gives
no bound for general abundant completions. The result leaves the
least-prime-3 case and higher ranks unresolved.
