# A necessary gap in the prime factors beyond 315 or 1155

Let \(u\) be 315 or 1155, and suppose \(n=u\prod_{i=1}^r p_i^{a_i}\) where the \(p_i\) are distinct odd primes coprime to \(u\). They may be taken in any order. Put \(m_i=u\prod_{j<i}p_j^{a_j}\) and let \(S(m)=\sigma(m)-m\). If
\[
 p_i\le S(m_i)-5\quad\text{for every }i,
\]
then \(n\) is not weird. This allows arbitrary numbers of prime factors and arbitrary exponents. It also suffices to use the more conservative explicit bound \(p_i\le S(u)m_i/u-5\), since multiplying every proper divisor of \(u\) by \(m_i/u\) gives distinct proper divisors of \(m_i\).

## Proof

Call a prefix covered if the subset sums of its proper divisors contain every integer of \([3,S-3]\) and its increasing list of proper divisors \(y_i\) satisfies \(y_i\le 2+\sum_{j<i}y_j\). Both anchors are covered. This can be checked by starting with the bit for zero, and for each proper divisor \(d\) replacing the bitset \(b\) by \(b\mathbin{\mathrm{OR}}(b\ll d)\). The only missing sums for 315 are 2 and 307, and for 1155 they are 2 and 1147. For a multiple of an anchor, \(S/m\ge S(u)/u\ge309/315\) by scaling its proper divisors. Also \(6\mid \sigma(m)-2m\) throughout these coprime extensions. Thus any covered abundant prefix is pseudoperfect: its excess is at least six, its complementary target is \(m\ge3\), and both are in the covered interval. A perfect prefix is pseudoperfect directly. Pseudoperfectness passes to multiples.

It remains to lift from a covered *deficient* prefix \(m\) to \(mp^a\), with \(p\nmid m\) and \(p\le S-5\). Put \(D=m-S\). Our ratio bound gives \(D+5\le(S-5)/2\). Appending a weight \(w\) to proper divisors with total \(T\) and covered interval \([3,T-3]\) preserves interval coverage if \(w\le T-5\), by overlap with the shifted interval. At layer \(j\ge1\) the new proper divisors are \(p^jy_i\) and \(mp^{j-1}\), and the preceding total is at least \(p^{j-1}S\).

- If \(2p\le S-5\), insert the \(p^jy_i\) in order. Their insertion inequalities follow by multiplying \(y_i-\sum_{h<i}y_h\le2\) and using the preceding total. Then insert \(mp^{j-1}\), since \(m\le (1+p)S-5\).
- Otherwise \(D+5\le p\le S-5\). Insert \(p^j\) first, then \(mp^{j-1}\), using \(m\le S+p-5\). Insert the remaining \(p^j y_i\). Here \(2p\le S+m-5\), since \(m>S\) and \(p\le S-5\).

Each inequality continues to hold after multiplying through by \(p^{j-1}\), because the slack of five also scales. Every inserted weight has deficit at most zero relative to the total preceding it. Sorting the full list cannot increase its maximum insertion deficit: swapping adjacent inverted entries weakly reduces the maximum of their two deficits. Hence the sorted list still has maximum deficit at most two. Iteration proves coverage for arbitrary exponents, and induction on the list of primes proves the claim.

For example, every odd weird multiple of 315 whose exponents at 3, 5 and 7 agree with those of 315 must, in increasing prime order, have a first prime violating the displayed bound. Extra copies of an anchor prime also exclude weirdness: multiplying either anchor by any prime already dividing it gives a pseudoperfect divisor, as verified in the anchor checker.
