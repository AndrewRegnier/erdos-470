# Excess two with three odd factors and nine dividing the base

Suppose $n$ is odd, $\sigma(n)=2(n+1)$, and $\Omega(\operatorname{oddpart}(n+1))\le3$. Then $v_3(n)=1$. The preceding result forces $15\mid n$, and the argument here eliminates $45\mid n$ for all exponents. [Missing-prime branches](omega_three_branch.md) · [Exact replay](omega_three_nine.py)

Assume $45\mid n$, and write $a=v_3(n)\ge2$ and $b=v_5(n)\ge1$. Since $\gcd(n,\sigma(n))=1$, the exponent $b$ is even. For odd $b$ the geometric sum at five is zero modulo three. Hence $b\ge2$. If $7\mid n$, then $m=3^2\cdot5^2\cdot7$ divides $n$, and
\[
 I(n)\ge I(m)=\frac{13\cdot31\cdot8}{m}>2+\frac2m\ge2+\frac2n,
\]
which is impossible. Thus seven cannot divide $n$.

An exception is an exact prime power whose divisor sum has odd part greater than one. Both $3^a$ and $5^b$ are exceptions, since an exact prime power with power-of-two divisor sum must have exponent one. All nonexceptional prime factors are Mersenne primes at exponent one. The bound $M_1$ from the preceding note, with the factors for three and seven removed, bounds their combined index. Including the saturated factors at three and five gives
\[
 C=M_1\frac34\frac78\frac32\frac54=\frac{515396075520}{264143097697},
 \qquad C\frac{41}{40}<2.
\]
Consequently there must be a third exception, whose base $r$ is below 41. The possible bases are $11,13,17,19,23,29,31,37$. Each exception uses exactly one odd factor, so each corresponding divisor sum has prime odd part. The odd-exponent classification allows only exponents one and three in that case. At base three, exponent one is excluded by $a\ge2$ and exponent three is excluded because $5\mid\sigma(27)$. Therefore $a$ is also even.

The checker uses the exponent boxes from the preceding note. It tests exponents 1, 2, 3, 4, and 6 individually when the corresponding geometric sum has prime odd part and covers the even exponents at least 10 by a single box. It imposes even exponents at three and five. For each $r$ it enumerates every eligible subset of the Mersenne primes up to successor $2^{19}$. Any prime dividing a fixed exceptional divisor sum is unavailable as a base. For each remaining box, the minimum exponents and chosen small Mersenne factors give $n_{\min}$ and a lower bound on $I(n)$. Saturating the open exponents and allowing the reciprocal tail factor $1/(1-2^{-19})$ gives an upper bound.

Of the 3,712 boxes, the exact upper bound is at most two in 2,096 and the exact lower bound is greater than $2+2/n_{\min}$ in the remaining 1,616. Thus the $45\mid n$ branch is empty. The remaining case has $v_3(n)=1$ and positive even $v_5(n)$.
