# Carries in a pseudoperfect square

An odd primitive abundant \(w\) can have a shorter proper-divisor representation at \(w^2\) than at \(w\). At \(w=2205\), the minimum lengths are 11 for \(w^2\) and 13 for \(w\). A shortest square representation uses exactly two divisors outside the multiples of \(w\). Keeping its other terms forces a replacement by at least four proper divisors at \(w\).

## Splitting a representation at the multiples of the root

For a positive integer \(w\), let \(\mathcal S(w)\) be the set of sums of distinct proper divisors, including zero. In a representation of \(w^2\), the terms divisible by \(w\) sum to \(ws\) for some \(s\in\mathcal S(w)\). The remaining terms sum to \(wh\), where \(h=w-s\). Conversely, every subset of divisors of \(w^2\) outside the multiples of \(w\) summing to \(wh\), with \(w-h\in\mathcal S(w)\), can be joined to the disjoint \(w\)-multiple representation of \(w(w-h)\).

The same decomposition works for a multiple \(kw\), using the divisors divisible by \(k\) and dividing their sum by \(k\). Thus if \(g=\min\{w-s:s\in\mathcal S(w),\,s\le w\}>0\), a sufficient condition for \(kw\) to fail pseudoperfectness is
\[
                 I(kw)-I(w)<g/w,\qquad I(n)=\sigma(n)/n.
\]
The sum of all available terms outside the multiples of \(k\) is \(\sigma(kw)-k\sigma(w)\), below the required \(kg\) under this inequality. For coprime \(w,k\), the difference on the left is \(I(w)(I(k)-1)\), the usual top-layer threshold. [Coprime threshold and sharpness](sharp_flip.md)

If \(w\) is odd and primitive abundant, the terms divisible by \(w\) must occur in any square representation. In fact \(I(w)<8/3\) because \(I(w/p)<2\) at every supporting prime \(p\ge3\) and \(I(w)/I(w/p)\le1+1/p\). Also
\[
 \frac{I(w^2)}{I(w)}
 <\prod_{p\mid w}(1-p^{-2})^{-1}<\frac43,
\]
using \(I(p^{2a})/I(p^a)=(1-p^{-(2a+1)})/(1-p^{-(a+1)})\) and \(\sum_{j\ge1}(2j+1)^{-2}<\sum_{j\ge1}[4j(j+1)]^{-1}=1/4\). The total mass outside the multiples of \(w\) is therefore less than \(w^2\). If \(w\) is also weird, any square representation must use both kinds of terms, since using only multiples of \(w\) would represent \(w\) after division.

## An odd pair cannot become a single proper divisor

For odd \(w\), a subset of \(k\) terms outside the multiples of \(w\) with sum \(wh\) has \(k\equiv h\pmod2\). One such term is impossible, and exactly two give an even \(h\), which cannot be a divisor of \(w\). Thus even the smallest nonzero carry cannot be replaced by one divisor while keeping the other terms.

There is also a valuation constraint. In a nonempty selection of terms outside the multiples of \(w\) with sum divisible by \(w\), take \(p^a\parallel w\). If the minimum \(p\)-valuation among the selected terms is less than \(a\), it occurs at least twice. After dividing by the minimum power of \(p\), the terms attaining the minimum must sum to zero modulo \(p\). If the other support primes generate an odd-order subgroup modulo \(p\), the minimum occurs at least three times, since two terms would require their unit-part ratio to equal \(-1\).

In particular, for exactly two terms \(d_1,d_2\), comparison at each prime gives \(\gcd(d_1,w)=\gcd(d_2,w)=b\). Let \(m\) be the product of the full prime powers \(p^a\parallel w\) for which \(p^a\mid b\). Then \(d_i=b u_i\) with distinct \(u_i\mid m\), and \(2w/b\mid u_1+u_2\). Thus \(m>1\), and writing \(p_0\) for its least prime gives \(2w/b\le m+m/p_0\).

For a weird \(w\) minimal under divisibility among weird numbers with pseudoperfect square, any abundant deletion \(w/p^j\) forces a term of valuation less than \(2j\) in every square representation. Otherwise every term can be divided by \(p^{2j}\), making \((w/p^j)^2\) pseudoperfect. An abundant divisor \(w/p^j\) of a weird \(w\) is itself weird, contradicting minimality. The minimum-valuation constraint applies at once when that minimum is also below \(v_p(w)\). [Adjacent-exponent reduction](CarryBoundary.lean)

## A two-term carry at 2205

Take \(w=2205=3^2\cdot5\cdot7^2\). Its divisor sum is \(4446\), and the divisor sums of \(w/3,w/5,w/7\) are \(1368,741,624\), each below twice the corresponding integer. Thus \(w\) is primitive abundant. Its 11 largest proper divisors sum to \(2201\). As all divisors are odd, a representation cannot have 12 terms and needs at least 13.

The set
\[
   \{7,9,15,27,35,45,63,105,135,189,315\}
\]
sums to 945 and consists of proper divisors of 945. Scaling by \(w^2/945=5145\) gives 11 terms at \(w^2\). These are shortest. The seven largest proper divisors of \(w^2\) sum to \(4578021<w^2\). The nine largest sum to \(4897011=w^2+34986\). Replacing two or more of those nine decreases the sum by at least \(2(138915-108045)=61740\), since 138915 and 108045 are the ninth and tenth largest proper divisors. For a single replacement, any removed value must be at most \(108045+34986=143031\), forcing removal of 138915. The required replacement \(103929\) does not divide \(w^2\). Odd parity excludes the intervening even counts.

Of the scaled terms only 36015 and 180075 are outside the multiples of \(w\), and their sum is \(98w\). The other nine terms, divided by \(w\), are
\[
        21,\ 35,\ 63,\ 105,\ 147,\ 245,\ 315,\ 441,\ 735.
\]
Their sum is 2107. Among the proper divisors of \(w\) outside this set the two largest are 49 and 45, whose sum is 94. The required replacement sum 98 is even, so at least four unused terms are necessary. The choice \(1+3+45+49=98\) reaches it and gives a 13-term representation of \(w\). Any general square descent that keeps or reduces the number of terms fails even for odd primitive abundant roots.
