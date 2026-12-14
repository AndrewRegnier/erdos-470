# Bounded intervals with two fresh primes

Let \(u\) be the odd deficient minimum of a box with two fresh primes left. Write \(S=\sigma(u)\), \(D=2u-S>0\), and \(T=S-u\). The proposed check rules out primitive weird completions below a supplied bound \(B\). The measurements use \(B=10^{21}\).

## Force the exponents and bound the smaller prime

For a primitive abundant completion with fresh primes \(p<q\), the divisor \(up\) is proper and deficient, even when some old exponent exceeds its minimum. Thus \(Dp>S\). Let \(L\) be the least odd integer at least both the box cutoff and \(\lfloor S/D\rfloor+1\). Then \(q\ge L+2\) and the completion is at least \(W=uL(L+2)\). Every open old prime \(v\) with \(Wv\ge B\) is forced to its minimum exponent. If \(WL\ge B\), both fresh exponents are one. Applying the whole-box check requires every old exponent to be fixed or forced and both fresh exponents to be forced.

For the resulting product \(n=upq\), let \(E=\sigma(n)-2n>0\). The abundance equation and its factorization are

\[
E=S(p+q+1)-Dpq,\qquad (Dp-S)(Dq-S)=2uS-DE.
\]

The two factors are positive and strictly increasing in the prime. Their product is at most \(2uS-1\), so the smaller factor is at most \(\lfloor\sqrt{2uS-1}\rfloor\). The size test also gives \(p(p+2)\le\lfloor(B-1)/u\rfloor\). Consequently

\[
H=\min\!\left(
\left\lfloor\frac{S+\lfloor\sqrt{2uS-1}\rfloor}{D}\right\rfloor,
\left\lfloor\sqrt{\left\lfloor (B-1)/u\right\rfloor+1}\right\rfloor-1
\right)
\]

is an upper bound for \(p\). The box closes if \(H<L\) after the exponent checks.

## Cover the excess on a head interval

Take any interval \([\ell,h]\subseteq[L,H]\). The size and abundance bounds both decrease with the smaller prime, giving

\[
q\le Q=\min\!\left(
\left\lfloor\frac{B-1}{u\ell}\right\rfloor,
\left\lfloor\frac{S(\ell+1)}{D\ell-S}\right\rfloor
\right).
\]

For the second bound, cross multiplication in \(S(p+1)/(Dp-S)\le S(\ell+1)/(D\ell-S)\) leaves the nonnegative difference \(S(D+S)(p-\ell)\).

Use the existing central subset-sum certificate for the proper divisors of \(u\), with interval \([C,T-C]\), \(0<C\le u\), and low density parameter \(G\). A prefix of the core coordinates can supply this certificate, which is then lifted through the other known coordinates. Set \(k=2C-1\). A single endpoint test suffices for each first-lift inequality involving the unknown primes,

\[
hG+k\le T,\qquad u+k\le(\ell+1)T,\qquad QG+k\le \ell T+S.
\]

After lifting through \(p\), the proper-divisor sum is \(T_p=pT+S\). The old low witnesses remain available, so the same \(G\) works using the new central interval and reflection. The third test supplies \(qG+k\le T_p\). The other inequality for lifting through \(q\) follows from \(up+k\le p(u+k)\le p(p+1)T\le(q+1)T_p\). These are instances of the first prime-power lift and the density-to-gap argument already used by `FreshIntervalLift.lean` and `CentralDensity.lean`.

The final central interval represents every possible excess \(E\ge C\), since \(E=T_n-n\le T_n-C\) for \(T_n=\sigma(n)-n\). Taking the complement of an excess witness gives a proper-divisor representation of \(n\). For smaller excesses, let \(M=\gcd(D,S)\). The abundance equation implies \(M\mid E\), and oddness gives \(E\equiv2\pmod4\) since \((p+1)(q+1)\) is a multiple of four. A bitset of proper divisors of \(u\) certifies any attainable values. It suffices to use the same short-prefix seed as the density certificate.

For each remaining excess \(e\), the band closes when the following exact test succeeds for all odd \(p\in[\ell,h]\).

```text
(S * (p + 1) - e) % (D * p - S) != 0
```

The numerator is positive because \(e<C\le u<S\), and the denominator is positive by construction. This test requires no primality certificates. If a remainder vanishes, the quotient is the only possible \(q\) for that \(p,e\) and can be checked separately. For a much wider band one can instead use the existing affine factor method and certify a complete factorization of \((2u/M)(S/M)-(D/M)(e/M)\). A factor pair with smaller factor \(x\) is eligible only if \((D\ell-S)/M\le x\le(Dh-S)/M\) and \(x\equiv -S/M\pmod{D/M}\). The corresponding constraint on the larger factor reconstructs \(q\). A band within \([L,H]\) applies only to its own head interval.

## Trace measurements

The Python probe read the support-9 raised parity and support-14 parity traces, using each row's post-freeze coordinates when available. It counted live eligible nodes and stopped at the first eligible ancestor in the actual trace tree to count replacements and omitted descendants. The two starting traces contained 109,799 and 7,535 rows, respectively. Every tested remainder at a replacement node was nonzero.

| Trace | Live eligible nonempty rows | Nonempty replacement nodes | Empty replacement nodes | Residual seed holes | Remainder tests | Omitted descendant rows | Omitted one-prime sweep actions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Support 9 raised parity | 1,035 | 66 | 3 | 76 | 2,205 | 1,889 | 228 |
| Support 14 parity | 170 | 33 | 21 | 36 | 283 | 356 | 115 |

Five nonempty support-9 replacement nodes closed by the endpoint tests and low sums alone. In the widest band, \(u=166799223716125\), \(S=333299590041600\), \([L,H]=[1117,2230]\), and \(Q=5367\). The prefix \(5^3 7^3 11^2\) gives \(C=71\), \(G=4\), and the full core gives \(M=86450\). The band has 145 prime head candidates and no positive multiple of \(M\) below \(C\).

The widest band with residual holes has

\[
\begin{aligned}
u&=5^2 7^4 11\,13^4 17\,19^2 23=2661841688030525,\\
S&=5306389403073984,\qquad D=17293972987066,\\
[L,H]&=[307,611],\quad Q=1223,\quad C=28,\quad G=4,\quad M=2.
\end{aligned}
\]

All old exponents are already fixed in the trace row with cutoff 277. The first five coordinates supply the central seed. Among the seven positive values below \(C\) with the required congruences, the seed represents \(6,14,18,22,26\). The holes 2 and 10 are missing even from the full core, since its positive divisors at most 10 are \(1,5,7\). Over the 153 odd head values the minimum remainders are \(1497590484556\) for \(e=2\) and \(1497590484548\) for \(e=10\). This band contains 49 prime head candidates with 9,991 odd pairs after the head primality, size, and abundance filters and before the larger prime's primality filter.

These counts are projected substitutions in existing traces. The Python probe checked the integer inequalities and remainders. No generated trace or Lean verifier was changed.
