# Restoring the lower layers at a second width failure

Use the core $m$, $h=4\,426\,397\,269\,208\,420\,140\,782$ and $g=h/2$ from [bridge.md](bridge.md). Write $D_X=2X-\sigma(X)$ and $T_X=X-D_X$. An odd weird multiple $n$ of $m$ needs at least
$$
 g+4=2\,213\,198\,634\,604\,210\,070\,395
$$
distinct primes outside $m$. If their number $k$ is at most $.9h$, its excess satisfies
$$
 E=\sigma(n)-2n>(4m)^{g+2}.
$$

More particularly, under that cap, there must be two deficient prefixes $M\mid B$ with $D_M=D_B=h$. At $B$ the next prime $q$ satisfies
$$
 2B/h<q<.8B.
$$
Starting at $q$, group consecutive fresh primes as long as each is at most $R=M-h$ times its predecessor. Let $P$ be the last grouped prime and $t$ the product with full exponents. There must be a **further prime** $s>RP$, and
$$
 0<D_{Bt}<t/5.
$$
Here $B$ may be a later failure if the second one was repaired. The proof covers arbitrary exponents. It leaves this separated case open.

## Counting before the failure

Assume $k\le .9h$. By the bridge proof there is a first large gap at $M$, with $D_M=h$, followed by a batch of more than $.095h$ primes above $.998M$. As $D_m\ne h$ and core exponents are locked, $M\ge5m$, so $R>2h^2$. After the batch, every prefix $B$ considered below exceeds $M^4$. Start with the bridge invariant for proper divisor sums at $B$ given by
$$
 [A,T_B-A]\text{ covered},\qquad A=2M,\qquad
 \text{successive differences at most } h.
$$
Admissible smaller excesses are covered by the full $M$ digits as in the bridge proof. Any nondeficient prefix with this invariant is pseudoperfect by complementation, impossible for a divisor of $n$.

Continue the single prime power lifts from the bridge until a failure
$$
 hq>T_B-2A+1>.998B
$$
at a deficient $B$. The same estimates will apply whenever we return to this invariant. In particular $D_B<2h^2$ by the reciprocal bound at $B$.

More than $g$ distinct primes have already been processed between $M$ and $B$. Indeed, if at most $g$, upper bound their reciprocal sum using the bridge wheel, padding to $g$ terms $1/(M+x_i)$ with $x_i=17i/4-h-247$, $0\le i<g$. For paired indices $i+j=g-1$ the saving from $2/M$ is
$$
 \frac{M(x_i+x_j)+2x_i x_j}{M(M+x_i)(M+x_j)}
 >\frac{h}{80M^2},
$$
since $x_i+x_j>h/10$, $|x_i|,|x_j|<2h$, and $M>160h$. Sum over $i$ and halve, including the middle index. The saving exceeds $h^2/(320M^2)$, while the primes from $q$ onward contribute at most $.9h/q<h^2/B$. This contradicts the strict lower bound $h/(2M)$ at $M$.

Thus fewer than $.4h$ primes remain. Applying the reciprocal bound at $B$ gives $q<.8B$ since $D_B\ge h$. If $q>.33B$, at least 64 remaining primes are at most $.9B$, since
$$
 64/.33+.4h/.9<h/2.
$$
They are all in the group defining $t$.

## Lower layers for a group with at least two distinct primes

Write $S=\sigma(B)$. We claim that all the weights
$$
 zd,\qquad z\mid t,\quad z<t,\quad d\mid B
$$
together give the interval $[A,L-A]$ for $L=S(\sigma(t)-t)$, retaining gap bound $h$. A layer at $z$ uses **all** divisors of $B$. The unscaled full digit gap is at most $D_B$, because the two copies of the proper sums are separated by $D_B\ge h$. After removing weights of total $U$ from any digit set of gap $G$, the remaining gap is at most $G+U$, since between consecutive remaining sums $a<b$, the original set misses the open interval $(a+U,b)$. Thus a partly used layer can be completed when the current interval length is at least $(G+U)z$, with $U$ measured before scaling. As in the bridge proof, every joining insertion preserves the old gap bound by persistence below $A$ and reflection. Distinct layers are disjoint by coprimality.

Start with proper digits of $B$. If $q\le .33B$, insert the proper $M$ digits at $q$ (cost $3q$ in interval length), then $B$, which fits since $Rq>B$. This starts scale $q$ and finishes scale 1. If $q>.33B$, insert all single primes up to $.9B$, then $B$. At each such prime scale add the other proper $M$ digits, costing at most four times the scale. The 64 singles already give enough length. Each of these prime layers can now be completed because the contribution $R$ times the sum of the primes is at least $(D_B+R)$ times the largest, as $D_B<R$. These are consecutive initial scales because $q^2>.9B$.

Proceed at the least unfinished scale $z<t$. If an earlier scale $y\ge z/R$ exists, its full weight alone, less $2A$, supplies more than $D_B z$ since $B>M^4$. Complete $z$ directly. The partially started $q$ cannot be in this case since $q>R$.

Otherwise write $z$ by its exponents on the grouped primes. No prime with spare exponent can immediately precede a prime used in $z$, since exchanging the latter for the former gives just such a $y$. Thus $z$ consists of an initial string of full powers, possibly one partial power, then zeros. In particular $q\mid z$. There is a next scale $x$ with
$$
 z<x\le Rz,\qquad x<t.
$$
Indeed exchange one copy of the last used prime for its successor if there is one. If the last prime of the group is used, it is partial, so exchange one copy of its predecessor for it. Both exchanges leave a proper divisor. Take the least scale above $z$.

We can start $z$ with the proper $M$ digits if not already started. For $q\le .33B$, scale $z/q$ gives $S z/q-2A>3z$. For $q>.33B$, the remaining $z$ is composite (an unprocessed single prime would have a spare predecessor). If it contains at least four distinct primes up to $.9B$, deleting one at a time supplies four earlier scales at least $z/(.9B)$. Otherwise all its factors are at most $.9B$ by the initial string property. Remove two factors with multiplicity and insert any of at least 60 absent small primes. These distinct scales are earlier since $.9B<(.33B)^2$, and each is at least $.33z/(.9^2 B)$. In either case their full weights less $2A$ supply more than $3z$.

Now the length includes $Rz$. If $3x\le Rz$, start $x$ with proper $M$ digits too. Otherwise insert just $x$. Either addition contributes at least $hz$, since $R>3h$ and $x>z$. The length is now at least $(R+h)z$, so complete the **proper** $B$ digits at $z$ by the removal bound with $U=R$. The completed proper digits at $z$ give length at least $T_B z>(D_B+R)x$, enough to finish the entire $x$ layer. Finally $Bz$ fits. This finishes two consecutive layers and proves the claim by induction.

## When the top layer is needed

Keep $S=\sigma(B)$ and $L=S(\sigma(t)-t)$ for groups of any size. For a group with at least two primes, if $Bt$ is nondeficient its excess is $L-D_Bt$. Zero gives perfectness. A positive excess is at most $L-A$ since $t\ge q>A$, and the small excess check covers values below $A$. Thus $Bt$ is deficient. For a group consisting of just $q^a$, necessarily $q\le .33B$. At a first nondeficient $Bq^j$ the excess is
$$
 \sigma(B)-qD_{Bq^{j-1}}<\sigma(B).
$$
The initial proper $B$ digits and the proper $M$ digits at $q$ already cover through $T_B+Rq-A>\sigma(B)$, with the same small excess check. Thus $Bt$ is deficient in this case too.

There must now be a next prime $s>RP$. The reciprocal bound at $Bt$ gives
$$
 0<D_{Bt}/t=D_B-L/t<.8hB/s<.8h^2/(.998R)<1.
$$
For a single prime power $L/t<S/(q-1)<2.1h$, forcing $D_B=h$ since $D_B/h$ is positive and odd. For multiple primes, if $D_B\ge3h$ then $L>(3h-1)t$. Hence $L-2A+1>ht$, and the entire top layer of **proper** $B$ digits joins at scale $t$. All proper divisors of $Bt$ are now used and the invariant is restored. Resume the single lifts and grouping. This process consumes primes and cannot end at a nondeficient covered prefix. It must therefore reach a failure with $D_B=h$.

At that failure $Bq$ is deficient by monotonicity, so $h(q+1)-2B\ge h$. Equality $q=2B/h=B/g$ is impossible since $m/g$ is a proper nonunit divisor of $B/g$. Hence $q>2B/h$, giving $D_{Bt}/t<.4h^2/R<1/5$. The bound on $k$ counts at least one prime before the first large gap, at least $g+1$ from $M$ to $B$, and at least two after $B$. It is automatic above the cap. Under the cap $E>T_B-A>.998B$ by the covered sums at $B$, and $B\ge M(.998M)^{g+1}$ proves the claimed power bound.

For a group with at least two primes, $L>(h-1/5)t$ still lets us insert the proper $M$ digits at $t$. Thus $E>L+Rt-A=Mt-D_{Bt}-A$, since smaller admissible excesses are covered. For a single prime power the initial insertion instead gives $E>T_B+Rq-A$. The unresolved issue is that $L=ht-D_{Bt}$ falls short of the full top layer gap test. The later prime $s$ need not fit the available interval.

Run `python3 -B research/erdos470/pilot/second.py` from the workspace root. This replays the bridge certificate and checks the numerical inequalities. The layer argument is an ordinary proof.
