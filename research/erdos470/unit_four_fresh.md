# Four squarefree fresh primes above the unit solution 11

There is no unit solution $u=11pqrt$ with four distinct fresh primes. Thus this family gives no new covered core $105u$ of deficiency six. There is no cutoff on the last two primes. [Exact replay](unit_four_fresh.py)

Sort the fresh primes as $p<q<r<t$. Write $D(v)=35v-32\sigma(v)$ and $C(v)=32\sigma(v)$. Every prefix of a unit solution has positive deficiency because $\sigma(v)/v$ is nondecreasing under divisibility. In particular $D(11p)=p-384>0$, so the first possible prime is 389.

Suppose $v$ is a fixed prefix and $w$ is its remaining coprime product of $k$ distinct primes, the smallest being $\ell$. The unit equation gives
\[
\frac{D(v)}{35v}=1-\left(1-\frac1{35vw}\right)\prod_{a\mid w\,\text{prime}}\frac a{a+1}
<\frac{k}{\ell}+\frac1{35vw}.
\]
The strict inequality follows from the reciprocal-product bound, since $a/(a+1)>1-1/a$. Multiplying by $35v\ell$ and using $\ell/w\le1$ gives the integer bound $\ell D(v)\le35kv$. At $v=11$ it yields $p\le1540$. At $v=11p$ it gives $q\le1155p/(p-384)\le89859$. The positive deficiency of $11pq$ also requires $q>384(p+1)/(p-384)$.

Now take $v=11pq$, $D=D(v)$, and $C=C(v)$. If $\gcd(C,D)>1$, this common factor divides $D rt-C(r+t+1)$, which must equal one. For every remaining prefix the exact equation is equivalent to
\[
(Dr-C)(Dt-C)=C^2+D(C+1).
\]
Both factors on the left are positive because $vr$ and $vt$ are divisors of a unit solution. Factoring the integer on the right therefore gives all ordered candidates, by testing each smaller divisor and its complementary factor for the required residues modulo $D$. The replay verifies each factorization by multiplication and a primality test on every factor. It checks 40,588 positive prime prefixes and factors 11,716 norms after the gcd test.

Only four integer tail pairs remain before checking the two tail primes. All are at $(p,q)=(547,1291)$, where $v=7767947$ is the known unit solution, $D=1$, and the norm is $73917725456762881=283\cdot52807\cdot4946188501$.

| $r$ | $t$ | Composite entry | Proper factor |
| ---: | ---: | ---: | ---: |
| 271878145 | 73917725728641025 | 271878145 | 5 |
| 271878427 | 261193648050451 | 271878427 | 5077 |
| 271930951 | 1400043223927 | 1400043223927 | 727 |
| 286822525 | 5218066645 | 286822525 | 5 |

The replay checks the formal value $11pqrt$ and the exact formal equation for each row. It also verifies that the numerical relaxed width tests would all pass if these entries were primes. The rejection is from compositeness and does not use the width condition.

Run `python unit_four_fresh.py` in the existing python-flint environment. [Replay](unit_four_fresh.py) · [Relaxed covered-prefix condition](anchor105_three_gaps.md)
