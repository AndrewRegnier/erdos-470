# Fixed-cofactor completion at 11 and 13

Let \(s\in\{11,13\}\) and let \(m\) be odd with \(s\nmid m\) and \(I(m)=\sigma(m)/m>2(s-1)/s\). Then for every real \(d\ge1\),
\[
  T_m(d):=\sum_{\substack{t\mid m,\ j\ge0\\ts^j>d}}\frac1{ts^j}\ \ge\ \frac1d.
\]
Consequently, for every prime \(q\ne s\) coprime to \(m\), all sufficiently large \(ms^Aq^A\) are pseudoperfect. The cofactor \(m\) stays fixed, and \(q\) is the only auxiliary prime. [Exact replay](prime_row_screen.py)

## Bounding the next divisor in a failing prefix

Put \(I_0=2(s-1)/s\). Each row \(t,ts,ts^2,\ldots\) with \(t\le d\) contributes at least \(1/((s-1)d)\), since the first denominator beyond \(d\) is at most \(sd\). A row with \(t>d\) contributes \(s/((s-1)t)\). In particular, if \(h=\#\{t\mid m:t\le d\}\), then
\[
 (s-1)dT_m(d)\ \ge\ h+sd\left(I(m)-\sum_{\substack{t\mid m\\t\le d}}\frac1t\right).
\]
Every failure has \(h\le s-2\).

The search starts from the first-divisor prefix \((1)\). At a prefix \((t_1,\ldots,t_k)\) of the actual divisor list, write \(U=\sum_{i=1}^k1/t_i\) and \(L=\operatorname{lcm}(t_1,\ldots,t_k)\). If no further divisor of \(m\) lies at or below \(d\), then \(I(m)\ge\max(I_0,I(L))\) and the preceding inequality already closes this case whenever
\[
s t_k\big(\max(I_0,I(L))-U\big)\ \ge\ s-1-k.
\]
The replay verifies this comparison at every visited prefix with \(U<I_0\), uniformly for \(d\ge t_k\).

If the next divisor is \(u\le d\) and there are \(b\) additional divisors at most \(d\), a failure would give
\[
 \begin{aligned}
 I_0 &< I(m)
 < U+\frac{b}{u}+\frac{s-1-k-b}{sd}\\
 &\le U+\frac{s-2-k+1/s}{u}.
 \end{aligned}
\]
Here \(b\le s-2-k\) and \(d\ge u\). Thus \(U<I_0\) gives a finite strict upper bound on \(u\). The next divisor also cannot exceed the next existing divisor of \(L\), when there is one. For every odd \(u\) in range coprime to \(s\), form \(L'=\operatorname{lcm}(L,u)\). The candidate survives only when the divisors of \(L'\) up to \(u\) equal the extended prefix exactly. This is necessary because \(L'\mid m\), and all recorded entries divide \(L'\). The tree has depth at most \(s-2\).

## Checking a prefix with enough reciprocal mass

At every prefix with \(U\ge I_0\), the replay uses all divisor rows of \(L\) directly. They are present in \(m\) for every continuation. If \(L\) has at least \(s-1\) divisors, the count bound handles every \(d\) at or beyond its \((s-1)\)-st divisor. Otherwise \(dT_L(d)\) is invariant under \(d\mapsto sd\) once \(d\ge L\), so it suffices to check \(t_k\le d<sL\).

On the finite remaining interval, \(T_L(d)\) is constant between consecutive denominators \(ts^j\). Hence the minimum of \(dT_L(d)\) occurs at the left endpoint or one of these denominators, evaluated with the strict convention \(ts^j>d\) in the tail. Each evaluation uses a geometric sum. If \(v\) is the first denominator beyond \(d\) in a row, that row contributes \(sd/((s-1)v)\) to the normalized tail.

| \(s\) | Consistent prefixes | Prefixes checked with all rows of \(L\) | Largest next-divisor ceiling |
| --- | ---: | ---: | ---: |
| 11 | 686 | 389 | 85 |
| 13 | 12,183 | 8,884 | 415 |

All comparisons pass using exact rational arithmetic. The finite ceilings are outputs of the failure inequalities and the forced next divisors, so the traversal covers \(m\) of arbitrary size. Run the replay with Python 3.9 or later.

~~~sh
python3 research/erdos470/prime_row_screen.py
~~~

For the completion consequence, the two-free-prime profile \(ms^Aq^A\) contains all the rows used above in its limiting divisor set. Thus its full tail beyond every coarse denominator is at least the weight of that denominator. Its limiting proper reciprocal mass is \(I(m)sq/((s-1)(q-1))-1>1\). The fixed-cofactor half-open interval criterion therefore represents the reciprocal target 1 at a finite exponent. Divisibility gives pseudoperfectness at every larger exponent. [Fixed-cofactor interval criterion](fixed_profile_interval.md)

## An obstruction at a larger prescribed prime

Take \(m=945=3^3\cdot5\cdot7\), \(s=2003\), and \(d=315s=630945\). The prime \(s\) is coprime to \(m\), and \(I(m)=128/63>2>2(s-1)/s\). Since \(s>m\), all rows at level zero lie below \(d\), only \(945s\) lies above \(d\) at level one, and every row at level two or later lies above \(d\). The exact tail is
\[
 dT_m(d)=\frac13+\frac{640}{s-1}=\frac{1961}{3003}<1.
\]
For any prime \(q>d\), every term of the limiting two-prime profile with a positive exponent at \(q\) is above \(d\). Its contribution to the normalized tail is \(d\,I(m)s/((s-1)(q-1))\). The gap persists when \(q-1>1925764320/521\), for example for every prime \(q>4\cdot10^6\). The open interval between the full reciprocal tail and \(1/d\) then contains no proper reciprocal subset sum of the limiting profile. This gap lies below \(1/d\), whereas the proper divisors \(7,9,15,27,35,45,63,105,135,189,315\) sum to \(945\). Every finite profile is pseudoperfect by scaling.

For a deficient cofactor, a row failure has an exact characterization. Write \(D=2m-\sigma(m)>0\) and
\[
 G(y)=y-\sum_{\substack{u\mid m\\u<y}}u\qquad(y\mid m).
\]
For a prime \(s\nmid m\) with \(I(m)>2(s-1)/s\), the inequality fails for some \(d\ge1\) if and only if a divisor \(y\) with \(G(y)>0\) satisfies
\[
       1+\frac{\sigma(m)}{G(y)}<s<\frac{2m}{D}.
\]
In particular \(G(y)>D\) is necessary. The interval has length \(\sigma(m)(G(y)-D)/(DG(y))\).

To prove the characterization, write \(A(x)=\sum_{t\mid m,\ t\le x}1/t\). For each \(d\ge1\), choose \(j\ge0\) with \(x=d/s^j\in[1,s)\). Using the remaining terms at level \(j\) and the full rows at higher levels gives
\[
 dT_m(d)\ \ge\ x\left(\frac{s}{s-1}I(m)-A(x)\right)
\]
The factor in parentheses is positive and constant between divisors of \(m\). If \(dT_m(d)<1\), replacing \(x\) by the largest divisor at most \(x\) preserves the strict inequality. At such a divisor \(x_0=m/y<s\), the same expression is exactly \(x_0T_m(x_0)\) because all terms from levels one and later exceed \(x_0\). By complementary divisors,
\[
 x_0T_m(x_0)
 =\frac{1}{y}\left(\frac{\sigma(m)}{s-1}+
       \sum_{\substack{u\mid m\\u<y}}u\right).
\]
This is less than one exactly when \(G(y)>0\) and \(s>1+\sigma(m)/G(y)\). Conversely this strict bound gives \(s>m/y\), since \(\sigma(m)\ge m\) and \(G(y)\le y\). Thus \(d=m/y\) witnesses the failure. The upper endpoint on \(s\) is precisely the abundancy hypothesis.

There is a deficient example if even cofactors are allowed. For \(m=884=4\cdot13\cdot17\) one has \(\sigma(m)=1764\), \(D=4\), and \(G(13)=6\), since the smaller divisors are \(1,2,4\). The prime \(s=307\) lies in the required interval \((295,442)\). At \(d=68\) the exact normalized tail is \(217/221<1\).

The gap produced at \(d=m/y<s\) by the deficient criterion does not directly obstruct the target one, even after adjoining an auxiliary prime \(q>d\). For the limiting two-prime profile write \(J=I(m)sq/((s-1)(q-1))\). Its tail at this \(d\) is exactly \(J-A(d)\), since all denominators at most \(d\) are divisors of \(m\). The excess target by complementing a proper subset is \(J-2\), at least \(D/m\) below the tail endpoint \(J-A(d)\). The omitted open interval above the endpoint therefore excludes neither the excess target nor, by reflection, the original target one.

The example at \(945\) disproves a universal row-overlap theorem under the original odd-cofactor index hypothesis. For odd deficient cofactors, the characterization reduces a counterexample to finding a divisor step and a prime in its explicit interval.
