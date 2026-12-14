# Full ternary carries from two weights differing by two

For a finite set of positive weights let $A$ be its subset sums and $S$ its total. A carry $c$ is reachable when some finite path from zero uses steps $b+a=3c$ with $a\in A$. Zero digits allow paths of different lengths to be padded. The strict carry interval is the integer interval $[0,\lfloor(S-1)/2\rfloor]$. It is the largest possible interval starting at zero, since any finite ternary lower layer contributes strictly less than $S/2$ after division by its top radix power.

## A seed with no size restriction

For the three weights $1,d,d+2$ with $d>1$, set $M=d+1$. Their digits contain $jM$ and $jM+1$ for $j=0,1,2$. For any $0<c<M$, choose $\varepsilon\in\{0,1\}$. There is a reverse step to the least nonnegative residue of $3c-\varepsilon$ modulo $M$: the chosen digit is $jM+\varepsilon$, with $j=\lfloor(3c-\varepsilon)/M\rfloor$ in $\{0,1,2\}$. A path that reaches zero early can stop.

Write $M=3^v u$ with $3\nmid u$. Take $k=v+u-1$. The powers of 3 at positions $v$ through $k-1$ are generators of the additive group of multiples of $3^v$ modulo $M$. Including or excluding one such power increases the subset sum set by at least one element until it is the whole group, since no proper nonempty set is invariant under translation by a generator. Hence the $u-1$ positions suffice. For $u=1$ the empty choice suffices. Since $k\ge v$, the initial term $3^kc$ is a multiple of $3^v$. Thus one can choose the successive binary digits of the reverse steps so that the final residue $3^kc-\sum_{i=0}^{k-1}\varepsilon_i3^i$ is zero. Also $c=M$ can move to $M-1$ using digit $2M+1$. This proves reachability throughout the strict interval, since the total is $2M+1$.

The seed's maximum difference between consecutive subset sums is at most $d-1\le M$. Indeed its subsets include $0,1,d,d+1,d+2,d+3,2d+2,2d+3$. These claims allow the following iteration.

## A weight less than three times the old total preserves coverage

Suppose the strict interval $[0,B]$, $B=\lfloor(S-1)/2\rfloor$, is reachable and the maximum difference between consecutive members of $A$ is at most $B$. Let $x$ be a new weight with $0<x<3S$. The new digits are $A'=A\cup(x+A)$. Put $B'=\lfloor(S+x-1)/2\rfloor$.

First $A+[0,B]=[0,S+B]$, since consecutive translated intervals touch or overlap. Using the shifted copy $x+A$ in one carry step gives the reached interval
\[
 [h,u_0]=[\lceil x/3\rceil,\lfloor(x+S+B)/3\rfloor].
\]
Its endpoint difference is at least $B-1$, using $S+B\ge3B+1$ and checking $x$ modulo three. In particular $A+[h,u_0]=[h,u_0+S]$. Also $u_0\le B'$, as $B\le B'$ and $\lfloor(S+x+B')/3\rfloor=B'$. From any reached interval $[h,u]$ with $u_0\le u\le B'$, the unshifted digit sums together with the two reached intervals give $A+([0,B]\cup[h,u])=[0,S+\max(B,u)]$, because $h\le S$ and the two resulting intervals meet. Adding $x$ and taking multiples of three therefore reaches $[h,\lfloor(x+S+\max(B,u))/3\rfloor]$.

While $u<B'$, one has $S+x\ge2u+3$, and the new upper endpoint is at least $u+1$. It is at most $B'$. Thus the reached intervals eventually include $[h,B']$. Together with the low interval they supply $A+([0,B]\cup[h,B'])=[0,S+B']$. The shifted copy now joins it as $x\le S+B'+1$, which follows from $x<3S$. Taking multiples of three proves reachability throughout $[0,B']$ in one more step. The new maximum digit gap is at most $\max(B,x-S)$ by the two translates, and $x-S\le B'$ again follows from $x<3S$. Both hypotheses therefore persist. The kernel checks this carry lift when the old digits fill after adding the interval $[0,B-1]$, as the gap hypothesis ensures. [Checked optional-weight lift](TernaryCarryInterval.lean)

## Application to an odd cofactor

Let $m$ be odd, $3\nmid m$, and $3\sigma(m)>4m$. Suppose its divisors contain $1,d,d+2$ with $d>1$, and after using those three as the seed each remaining divisor is smaller than three times the total of the previously included weights when appended in increasing order. The two preceding proofs give every strict ternary carry. If $m$ is deficient, the sum of all its proper divisors supplies the required upper digit with residual $2m-\sigma(m)<\sigma(m)/2$. If $m$ is nondeficient, take proper divisors until their sum first reaches or exceeds $m$. The immediately preceding sum has residual at most the last divisor used, which is at most $m/5$ by oddness and the exclusion of 3. In both cases the upper digit pairs with a strict carry, giving a pseudoperfect $m3^a$ at some finite exponent. [Checked finite carry equivalence](PrimePowerCarry.lean) · [Checked deficient completion implication](CarryDescent.lean)

In the bounded range $m\le20000$, 131 of 285 eligible odd cofactors satisfy the seed and growth hypotheses. The [direct replay](carry_profile.py) verifies completion on the entire bounded range. This criterion reduces the unbounded problem to cofactors with no such seed, failed growth at a later divisor, or inadequate upper digits. [Checked general strict-descent criterion](CarryDescent.lean) · [Checked wide digit interval criterion](TernaryCarryInterval.lean)


## A prime-by-prime criterion for cofactors divisible by 35

Every divisor of $5^a7^b$ for $a,b\ge1$ can be appended by the growth rule, starting at $35$. The weights $1,5,7,35$ qualify since $35<3(1+5+7)$. To raise the exponent at $p=5$ or 7, write the other prime as $r$ and its exponent as $j\ge1$. If the old exponent at $p$ is $i\ge1$, the new layer is $p^{i+1}r^h$ for $0\le h\le j$. The growth inequality holds throughout this layer if
\[
 r^h-3\sum_{z<h}r^z <3(1/p+1/p^2)\sigma(r^j).
\]
Indeed $\sigma(p^i)/p^{i+1}\ge1/p+1/p^2$. For $r=7$ the left side is $(7^h+1)/2$ and the right side is at least $(18/25)(7^j+1)$. For $r=5$ the left side is $(5^h+3)/4\le(2/5)5^j$, and the right side is at least $(24/49)5^j$. This proves the assertion for both directions of exponent increase.

Suppose the divisor weights of a prefix $v$ have been ordered with $1,5,7$ first and all remaining weights following the growth rule. For a fresh prime $q$ with $2q<3\sigma(v)$, append each successive $q$-power layer in the same divisor order, scaled by $q^h$. Let $d$ be the unscaled current entry and $E$ the total strictly before it within that copy. The old layers have sum at least $q^{h-1}\sigma(v)$, so $q(d-3E)<3\sigma(v)$ suffices. For the seed entries $1,5,7$ the largest value of $d-3E$ is 2. All other entries have $d-3E<0$. Therefore every exponent at $q$ preserves the required ordering.

It follows that for any odd cofactor $m$ coprime to 3 and divisible by 35, start at its full $5$- and $7$-part and process the other exact powers in increasing prime order. If every next prime satisfies $2q<3\sigma(v)$ for its current prefix, then every strict ternary carry is reachable. The eventual finite pseudoperfect completion follows whenever $3\sigma(m)>4m$. This restriction on successive primes has no exponent or support-size cutoff. It leaves the first failed inequality and the least exponent of pseudoperfect completion open.

## Scaling a seed fills all carries for multiples of 35

The modular seed argument uses only the six digits $jM,jM+1$ for $j=0,1,2$. For $m=35k$, $k>1$, begin with the four distinct divisors $1,k,5k,7k$. Their digits contain $jM,jM+1$ with $M=6k$, since the scaled three weights attain $0,6k,12k$. Thus the reached carries include $[0,6k]$. The new total is $S_0=13k+1$, and consecutive digits differ by at most $4k$, by scaling the gap bound for $1,5,7$ and adjoining the unit.

Whenever $[0,b]$ is reached for $6k\le b<\lfloor(S_0-1)/2\rfloor$, adding the digits to that interval covers $[0,S_0+b]$ by the gap bound. One carry step then reaches $[0,\lfloor(S_0+b)/3\rfloor]$. The upper endpoint strictly increases until it reaches $\lfloor(S_0-1)/2\rfloor$. All remaining divisors of $m$ are at most $35k<3S_0$. The weight growth rule now gives every strict carry. For $k=1$, the original seed and the weight 35 suffice. Thus the carry conclusion for multiples of 35 needs no hypothesis on the sizes or exponents of further prime factors. For a ternary completion itself one can also use the explicit pseudoperfect divisor $945=35\cdot3^3$ after three copies of 3 are present. The additional conclusion is full reachability throughout the carry interval.

The same scaling argument applies to a core $b$ having two disjoint sets of proper divisors, each excluding 1 and with identical sum $M>b/6$. On a multiple $m=bk$, scale each set by $k$ and retain 1. The seed total $2kM+1$ exceeds $m/3$, and each seed weight is at most $kM$. The modular argument and the weight growth rule give all strict carries. For example $b=3575$ has $5+11+25+715=13+143+275+325=756$. This gives full ternary carry coverage for every multiple of 3575, independently of any further prime factors. Furthermore $9\cdot3575=32175$ has excess $3354=429+2925$, so all its positive multiples are pseudoperfect.
