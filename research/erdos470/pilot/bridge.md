# A batch of prime layers recovers coverage after a gap

Use the twelve-prime core $m$ of [rank.md](rank.md), with
$h=\gcd(2m,\sigma(m))=4\,426\,397\,269\,208\,420\,140\,782$.
For an odd weird multiple $n$ of $m$, write $k$ for the number of **distinct** primes outside this core and $E=\sigma(n)-2n$. Then

* $k\ge h/2+1=2\,213\,198\,634\,604\,210\,070\,392$.
* If $k\le\lfloor 9h/10\rfloor=3\,983\,757\,542\,287\,578\,126\,703$, then
  $E>m^{\lfloor9h/100\rfloor}=m^{398\,375\,754\,228\,757\,812\,670}$.
  There must also be a second failed width test described below.

There is no bound on exponents or size. The layer criteria below also work for arbitrarily many primes when their local hypotheses hold. This is an ordinary proof for multiples of a particular core. It does not settle odd weird existence.

## Prefix data and the two kinds of gap

By the exponent checks in [rank.py](rank.py), raising any exponent of $m$ introduces a pseudoperfect divisor, impossible by scaling. Process the remaining fresh primes in increasing order with their full powers. For a processed prefix $M$ including $m$, put
$$
 T=\sigma(M)-M,\qquad D=M-T,\qquad W=T-37.
$$
At deficient prefixes $T\ge .999M$ by monotonicity of the index, and $W>.998M$. Write $g=h/2$. The seed has $g\mid m$, $g$ odd and $8g\mid\sigma(m)$. Thus $D/h$ is an odd integer, and $E/g\equiv2\pmod4$ by the same argument. If $p$ is the next prime, abundance gives
$$
 D/(2M)<\sum_{q\ \mathrm{remaining}}1/q
$$
by bounding each remaining index strictly by $q/(q-1)$ and using the product lower bound $1-\sum1/q$ for the inverse saturated index.

Track an interval $[A,T-A]$ of proper-divisor subset sums and a bound $G$ on the maximum difference of successive sums, including 0 and $T$. Initially $(A,G)=(19,3)$ by the rank certificate. Inserting a weight at most the current interval length in integers extends the interval by that weight. More generally, adding all proper digits of $M$ at scale $z$ works if the length is at least $Gz$, by joining translates. In both operations the old gap bound persists when the translates of the central interval join. Below its lower endpoint the old sums persist, and reflection handles the high end.

A fresh prime power $p^a$ can be processed alone whenever
$$
 Gp\le T-2A+1.
$$
Insert the proper digits at scales $p^j$ successively. The preceding scale alone supplies length at least $(T-2A+1)p^{j-1}$. Finally add $Mv$ for $v\mid p^a$, $v<p^a$. They fit since $T p^a-2A+1\ge Mp^a/p$ ($p\ge3$ and throughout $A\le .001M$). These are exactly the missing proper divisors. Unique factorization guarantees distinct weights in every construction below.

## A regular batch for $W/3<p\le W$

While $(A,G)=(19,3)$, take a batch of $r\ge1024$ consecutive remaining primes starting at $p$, all at most $1.99M$. Write $t$ for their product with full exponents. All are greater than $.33M$. First insert the single weight $p$, then $M$, then all the other single primes in the batch. Each fits because $W+p>M$ and $W+p+M>1.99M$. This preserves $(19,3)$.

We give a common completion argument also used for the large gap below. Let $A'$ be the current radius, either 19 or $2M$. The interval already extends from $A'$ to the total used weight minus $A'$. For each single prime $q$ insert the rest of its proper $M$ digits at scale $q$. Removing 1 from the digit list increases the gap bound from 3 to at most 4. Indeed if consecutive sums without 1 are $a<b$, the old set has no point strictly between $a+1$ and $b$. The available length is at least $(.33r-4)M>4q$.

Process composite scales $z\mid t$ in increasing order using all proper $M$ digits. If $z$ has at least 64 distinct primes, deleting any one gives 64 earlier scales each at least $z/(1.99M)$. Otherwise remove two factors counted with multiplicity and insert any absent batch prime. There are at least 960 distinct earlier divisors of $t$, each greater than $z/(13M)$, since $.33/1.99^2>1/13$ and $1.99M<(.33M)^2$. Thus the available length exceeds $3z$ by summing $T$ times those scales and subtracting at most $4M$, since $z>M$. Finally insert all still missing $Mv$ with $v\mid t$, $v<t$. Each is at most $t/.33$, easily within $Tt-4M$. The final radius is $A'$ and the resulting weights are all proper divisors of $Mt$.

## A large gap for $p>W$ and $D=h$

Still start with $(19,3)$. Use a batch as above, now requiring that its largest and smallest primes differ by at least $h+38$. We will obtain $(A',G')=(2M,h)$ at $Mt$.

First consider all divisors of $M$ and just the $r$ individual primes. Write $S=M+T$ and $C$ for the sum of these primes. For $1\le j<r$, let $a_j,b_j$ be the least and greatest sums of exactly $j$ primes. Increasing one selected index by one at a time gives a chain from $a_j$ to $b_j$ with steps at most $1.99M-p<W$. Hence the core interval and its translate by $M$ give
$$
 [19+a_j,T-19+b_j],\qquad [M+19+a_j,S-19+b_j].
$$
These join since $b_j-a_j\ge h+38$ by exchanging the extreme primes with the same $j-1$ interior choices. Successive rows join since $a_{j+1}\le b_j+1.99M$ and $S-37>1.99M$. As $p+19<2M$, reflection now gives coverage of $[2M,S+C-2M]$.

The maximum gap is at most $h$. Adding $M$ to the proper digits leaves a central gap of exactly $D=h$ between $T$ and $M$ in the ordered subset sums. Each single prime is smaller than $S$, so the spans of the two copies overlap and the maximum gap cannot grow. Complete the batch as above. The unscaled digits used for each new layer are still those of the original $M$ with gap at most 3. The cumulative set keeps gap at most $h$.

**The small excess check.** Every positive $e<2M$ with $e/g\equiv2\pmod4$ integral is a full core sum. Indeed $D=h$ and $8g\mid\sigma(M)$ give $M/g\equiv1\pmod4$. The progression has step $4g$, with the nearest points on either side of $M$ at $M-3g$ and $M+g$. The least positive point is $2g$ and the last below $2M$ is $2M-4g$. Thus the intervals $[19,T-19]$ and $[M+19,S-19]$ suffice. These weights stay proper in every subsequent prefix.

At every completed prefix, perfectness immediately gives pseudoperfectness. For abundance its excess is in the tracked interval if at least the radius, since the upper slack from the total proper weight equals the prefix itself. Smaller positive excess is impossible at radius 19 by divisibility, and is covered at radius $2M$ by the preceding check. Complementing represents the prefix, contradicting weirdness of any multiple. Thus the procedure can only stop at a failed test.

## Forcing the batches by counting

Assume $k\le .9h$. Before a large gap, if $p>W/3$, there must be at least 1024 remaining primes at most $1.99M$. Otherwise the reciprocal sum times $M$ is at most $1024/.33+.9h/1.99<h/2$. Take all remaining primes up to that cutoff. If $p>W$, then $D<1.8h/.998<2h$, forcing $D=h$. Moreover the batch size $r$ exceeds $.095h$, since
$$
 h/2 < r/.998+(.9h-r)/1.99
$$
fails for $r\le .095h$.

For the diameter, any $h+38$ consecutive integers above 541 contain fewer than $.089h$ primes. Use the first 100 primes and write $c_j$ for the coefficient of $x^j$ in $\prod_{\ell\le541,\ \ell\ \mathrm{prime}}(1-x/\ell)$. Inclusion-exclusion through the even order 12 gives the upper bound
$$
 (h+38)\sum_{j=0}^{12}c_j+\sum_{j=0}^{12}\binom{100}{j}<.089h .
$$
Each intersection count differs from length divided by its modulus by at most one. The even truncation majorizes the indicator of no divisibility by the alternating binomial identity. This proves the required spread.

If $k\le h/2$, even the first large gap is impossible. Its primes would start above $M-h-37$. Every 210 consecutive integers have just 48 residues coprime to 210. Thus prime number $i$ starting at zero is at least $M+x_i$ with $x_i=17i/4-h-247$, using $210\lfloor i/48\rfloor\ge17i/4-210$. Extend the reciprocal upper sum to $h/2$ terms. Pair $i$ with $j=h/2-1-i$. Then $x_i+x_j>h/10$, both absolute values are below $2h$, and
$$
 M(x_i+x_j)+2x_ix_j>0 .
$$
Consequently $1/(M+x_i)+1/(M+x_j)<2/M$, also valid for a middle term paired with itself. The sum is below $h/(2M)$, a contradiction.

## What an escape after the first large gap costs

For $k\le .9h$, weirdness therefore forces a large gap, followed by a deficient completed batch $Mt$. Continue single powers with $(2M,h)$ until a later deficient prefix $B$ fails at prime $q$. Necessarily
$$
 hq>\sigma(B)-B-4M+1,\qquad 0<2B-\sigma(B)<2h^2 .
$$
Indeed the right side of the width test exceeds $.998B$ because $B\ge Mt$ and the index is nondecreasing. Apply the reciprocal bound with at most $.9h$ remaining primes. This also forces $\gcd(2B,\sigma(B))<2h^2$.

All admissible positive excesses through $\sigma(B)-B-2M$ are already proper-divisor sums, including below the radius. Therefore $E>.998B$. Since $r>.095h$ and $.998m>m^{42/43}$, we get
$$
 .998B\ge .998M(.998M)^r>m^{.09h}.
$$
This proves the second bound. The interval alone does not forbid larger excess at the next failure. When $p>M$ the old sums really do have consecutive values $T,M$ even after adding the new prime layers, since every new weight exceeds $M$. Thus a uniform continuation with gap 3 would be false. The argument leaves arbitrary later gaps and integers avoiding $m$ open.

Run `python3 -B research/erdos470/pilot/bridge.py` from the workspace root to replay the rank seed, wheel, rational constants and truncated sieve. No enumeration of the hypothetical large primes or Lean verification is claimed.
