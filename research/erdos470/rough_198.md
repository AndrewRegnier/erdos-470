# First tail ranks for excess 198 at core 105

An odd weird integer \(105k\) of excess 198 with \(\gcd(105,k)=1\) must have at least 16 distinct primes in \(k\). If \(79\mid k\), it must have at least 21. The search excludes arbitrary positive exponents at the first rank where saturation allows each palette. [Checker](rough_198.py) · [Completed replay](rough_198.log)

Since \(\sigma(105)=192\), the excess equation is
\[
32\sigma(k)-35k=33.
\]
For positive excess, a representation of 198 by distinct proper divisors is equivalent, by taking the complementary subset, to a representation of \(105k\). A prime \(p\le198\) for which \(105p\) already represents 198 is therefore forbidden. Every remaining prime has \(3p>198\) and \(p^2>198\), and the product of any two remaining primes exceeds 198. Hence such a prime contributes only the single divisor \(p\) to the test, independently of its exponent. A subset-sum check on all of these primes yields the three maximal palettes below. Each palette allows all subsets of its listed primes and all primes greater than 198. [Palette check](rough_105_palette.py)

| Permitted primes at most 198 | First saturable rank | Upper bound for largest prime at that rank | Supports searched | Exponent boxes |
| --- | ---: | ---: | ---: | ---: |
| 79, 181 | 20 | 426 | 359 | 1,161 |
| 97, 103, 107, 109, 113, 181 | 15 | 1,367 | 109,615 | 139,965 |
| 101, 103, 107, 109, 113, 181 | 15 | 874 | 42,950 | 58,782 |

The saturated product \((32/35)\prod_{p\mid k}p/(p-1)\) is a strict upper bound for the normalized index \(32\sigma(k)/(35k)\). This product is highest at the first primes allowed by the palette. At each row's preceding rank the highest saturated value \(a/b\) is strictly below one. Removing the largest prime \(q\) from any support at the first saturable rank gives a saturated value at most \(a/b\). Hence \(aq>b(q-1)\), which gives the bounds in the table as \(\lfloor(b-1)/(b-a)\rfloor\). When choosing an increasing support, the smallest remaining permitted primes maximize its saturated completion, so one can stop increasing a prime as soon as that completion has saturated value at most one. Direct counting with the displayed prime bounds and a trial-division prime list independently confirmed the support counts.

The equation imposes \(\gcd(\sigma(k),1155\operatorname{rad}(k))=1\), where \(1155=3\cdot5\cdot7\cdot11\). For a supported prime \(p\), its residue on the right side of \(32\sigma(k)=35k+33\) is 33, nonzero because the palettes exclude 3 and 11. Modulo 5 and 7 the right side is again 33. Modulo 3 and 11 it is \(35k\), nonzero because both primes are absent from the support. Every local geometric sum must therefore be coprime to this obstacle. At a fixed support, skipping inadmissible exponents always terminates. For an obstacle prime different from the base prime, any exponent multiple of \(\ell(\ell-1)\) makes the geometric sum 1 modulo \(\ell\). The base prime itself always gives 1 modulo that prime.

In an exponent box, use the exact factors at fixed coordinates and saturation at the open ones to form \(U/V\), an upper bound on the normalized index. Discard the box if \(U\le V\). For an open prime \(p\) with actual power \(w=p^a\), replacing its saturated ratio by its actual ratio multiplies \(U/V\) by \(1-1/(pw)\). A solution thus requires
\[
pw(U-V)>U.
\]
This raises each open coordinate to its first admissible power above the resulting threshold. With \(K\) the product of the minimum powers after this step, put \(A=32\sigma(K)\) and \(B=35K\). If \(A\ge B\), only the actual minimum can solve the equation. Increasing an exponent once at \(p^a\parallel K\) replaces \(A-B\) by \(p(A-B)+32\sigma(K/p^a)\), and the added term exceeds 33 since the support contains several primes.

With one coordinate open at \(p\), let \(a,b\) be the contributions to \(A,B\) with that coordinate omitted. An exact solution must have \(w=(a+33(p-1))/(ap-b(p-1))\); test divisibility and whether this is an allowed power. Otherwise select the open coordinate with the smallest next power and branch over fixing it at the minimum or raising it to the next admissible power. On an infinite branch the set of fixed coordinates would eventually stabilize. Choosing the smallest next power forces every still-open minimum to tend to infinity. The normalized lower ratio then tends to the unchanged upper ratio \(U/V>1\), so it must eventually trigger the lower exclusion.

Run `python research/erdos470/rough_198.py` with `python-flint` installed. All three searches returned zero hits. The minimum ranks above are lower bounds on a possible witness and do not supply a witness at the next rank.
