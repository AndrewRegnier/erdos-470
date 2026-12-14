# Canonical descent at prime reduced abundancy denominator

Suppose $n$ is weird and $I(n)=\sigma(n)/n$ has prime denominator $p$ in lowest terms. Then **$n/p$ is weird**. In particular a prime-denominator exclusion only needs to treat multiples $pm$ where $m$ is already weird. The statement applies without oddness or a primitivity assumption.

The first deletion is checked by [weirdDivPrimeDenominator](PrimeDenominatorDescent.lean). The remaining index calculations here are ordinary proofs.

The reduced fraction has the form $(2p+h)/p$ where $h$ is a positive integer. Since $p$ is the reduced denominator it divides $n$. If $h=1$ the excess $n/p$ is a proper divisor, and its complement among the proper divisors represents $n$. Thus $h\ge2$. Write $p^a\parallel n$ and $L=p+\dots+p^a\ge p$. The last-copy identity gives
\[
 I(n/p)=\left(2+\frac hp\right)\frac{L}{L+1}\ge2.
\]
A perfect or pseudoperfect divisor would make its multiple pseudoperfect. Therefore $n/p$ is abundant and weird. The borderline $h=2$, $a=1$ gives equality and is also excluded. The earlier multiplier construction produces examples of precisely this form from any hypothetical odd witness. [Multiplier theorem](Multipliers.lean) · [Deletion identity](anchor_descent_retention.md)

More generally let the reduced denominator be $k$, write $I(n)=2+h/k$, and let $p^a\parallel n$ be any coordinate. A weird $n$ has $h\ge2$ by the same proper-divisor obstruction when $k>1$, and its divisor $n/p$ is weird exactly when $h(p+\dots+p^a)>2k$. Equality is incompatible with weirdness. For primitive weird numbers this gives $p+\dots+p^a<k$ for every base, sharpening the checked inequality $p^a<k$. The proper-divisor obstruction for $h=1$ uses $k>1$. The stated sharpening for primitive weird numbers at $k=1$ follows already from the checked bound excluding that denominator. [Earlier bound](PrimitiveExcess.lean)

## What changes after deletion

If $p^a\parallel n$ and $p$ is the original reduced denominator, the new denominator is
\[
 \frac{G_{a+1}(p)}{\gcd(G_{a+1}(p),2p+h)}.
\]
Indeed $I(n/p)=(2p+h)G_a(p)/G_{a+1}(p)$ and consecutive geometric sums are coprime, since $G_{a+1}-pG_a=1$. At $a=1$ and odd $n$ this new denominator is at most $(p+1)/2<p$, as the numerator $2p+h$ is even by multiplicativity. At $a>1$ there is no such upper bound from this formula alone.

The same decrease applies to any odd weird $n$ with reduced index $T/k$ at a prime $p\parallel n$ dividing $k$. The integer $T$ is even since $p+1\mid\sigma(n)$ and $n$ is odd. Write $k=pt$. Then $I(n/p)=T/[t(p+1)]$ and its reduced denominator is at most $t(p+1)/2<k$. Consequently at an odd weird number with the *smallest possible reduced denominator* every such deletion is deficient. In particular $(T-2k)p<2k$ at every such base. This uses extremality of the denominator and does not assume the number itself is primitive. No argument presently forces a base meeting these conditions in every denominator-minimal witness.

For odd $n$ one can delete the whole $p$-power except possibly a single copy. With $m=n/p^a$,
\[
 I(m)=\frac{(2p+h)p^{a-1}}{G_{a+1}(p)},\qquad
 I(mp)=I(m)\frac{p+1}{p}.
\]
If $h\ge3$, then $h p^{a-1}\ge3p^{a-1}>2G_a(p)$ for $p\ge3$, so $I(m)>2$ and $m$ is weird. If $h=2$ then $a=1$ would give a perfect divisor $m$. Thus $a\ge2$ and $I(m)<2$. On the other hand $I(mp)>2$, since $2p^{a-2}G_2(p)>2G_{a-1}(p)$, giving a weird divisor $mp$ with $p$ to the first power. In this exceptional case the prime-free cofactor is deficient.
