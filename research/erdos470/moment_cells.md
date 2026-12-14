# Conditional tail bounds for the gap moment

For an integer cutoff $B\ge 3$, let $L$ be the least common multiple of the odd integers through $B$. The cell $C_g$ consists of the odd $n$ with $\gcd(n,L)=g$, for $g\mid L$. It has density $w_g=\varphi(L/g)/(2L)$. The reciprocal-divisor gap $F$ and its limiting mean $M$ are defined in the preceding argument. The conditional mean of $F$ exists on each cell by the same uniform tail estimate restricted to a positive-density periodic set. [Gap moment argument](gap_moment.md)

## Exact conditional tail

For an odd $d\ge 1$, the conditional density that $d\mid n$ is
\[
 q_g(d)=
 \begin{cases}
 \gcd(d,g)/d & \gcd(d,L)\mid g,\\
 0 & \text{otherwise}.
 \end{cases}
\]
Indeed write $n=gk$. The cell imposes $\gcd(k,L/g)=1$ and $k$ odd. The further condition $d\mid n$ is equivalent to $d/\gcd(d,g)\mid k$. This odd modulus is coprime to $L/g$ exactly when $\gcd(d,L)\mid g$, so its multiples occupy the claimed fraction by the Chinese remainder theorem.

For the cutoff tail $T=\sum_{d\mid n, d>B}1/d$, the conditional mean is
\[
 \mu_g=\sum_{\substack{d>B\\d\text{ odd}}}\frac{q_g(d)}d.
\]
Summing through any integer $D\ge B$ leaves a remainder at most $g/(2(D-1))$, since $q_g(d)\le g/d$ and the sum of odd reciprocal squares beyond $D$ is at most $1/(2(D-1))$. To justify averaging the infinite sum, the unconditional contribution of denominators past $D$ to the average at any finite $X$ is at most $\sum_{d>D}d^{-2}$. Dividing by the positive limiting cell density gives a tail tending to zero on each fixed cell.

## Lower bound from the undershoot

Suppose the fixed digits in a cell have total at least one. Let $a$ be the distance from one to the largest fixed subset sum at most one, and $b$ the distance to the smallest fixed subset sum at least one. Write $f=\min(a,b)$. If $a=0$, the fixed digits represent one and $F=0$ throughout the cell.

Every full subset sum starts at a fixed subset sum and adds a number between zero and the omitted total $t$. Hence
\[
 F(n)\ge \min\{(a-t)_+,b\}
 \ge f(1-t/a)_+\qquad(a>0).
\]
The second inequality holds because each argument of the minimum is at least $f(1-t/a)_+$. Jensen's inequality gives a conditional mean at least $f(1-\mathbb E_g[t]/a)_+$. This is the best lower bound on the expectation of the interval estimate given only a nonnegative tail with known mean. A random tail supported on $0,a$ attains it for means up to $a$, and a constant tail attains zero for means at least $a$. In particular, when $b<a$ the mean needs to be below $a$ for a positive certificate. The nearer overshoot $b$ can be smaller than the mean.

One can include every proper reciprocal-divisor digit of $g$ among the fixed digits, since $g\mid n$ throughout the cell. For this choice define
\[
 I(n)=\frac{\sigma(n)}n,\qquad R=I(n)-I(g).
\]
The remaining tail $R$ contains only digits with $d\nmid g$. If $g$ is pseudoperfect, the cell contributes zero to $M$. If $g$ is abundant with positive gap $f_g=\min(a_g,b_g)$, its contribution lies between $w_g f_g(1-\mathbb E_g[R]/a_g)_+$ and $w_g f_g$.

A positive lower bound from an abundant cutoff cell already implies that $g$ is weird. Its cutoff digits certify abundance, and a pseudoperfect $g$ would force the entire cell's contribution to vanish. Conversely, if a weird $w$ exists, take $g=w$ and $B$ large enough that every prime exponent in $w$ is below its exponent in $L$. The conditional tail mean is then $I(w)(\prod_{p>B}(1-p^{-2})^{-1}-1)$, over odd primes $p$. This tends to zero with $B$, whereas $a_w$ stays positive. Some finite cutoff therefore gives a positive cell certificate.

## Upper bound from a deficient core

If $g$ is deficient by $\delta=2-I(g)>0$, the largest fixed subset sum is $1-\delta$. As long as $R\le \delta$, the full number is deficient or perfect and $F=0$. When $R>\delta$, the old total and the full total are available subset sums at distances $\delta$ and $R-\delta$ from one. Consequently,
\[
 0\le F(n)\le \min\{\delta,(R-\delta)_+\},\qquad
 \mathbb E_g[F]\le
 \min\{\delta,\mathbb E_g[R]/2,\mathbb E_g[R^2]/(4\delta)\}.
\]
The clipped hinge is at most $R/2$ on both sides of $R=2\delta$. The square bound follows from $(R-2\delta)^2\ge 0$ when $R\ge\delta$.

The first two moments are computable with Euler products. For an odd prime put $x=1/p$, $e=v_p(L)$, $h=v_p(g)$, and $A_h=1+x+\cdots+x^h$. If $h<e$ the conditional local factors for $\mathbb E_g[I]$ and $\mathbb E_g[I^2]$ are $A_h,A_h^2$. For $h=e$ they are
\[
 A_h+\frac{x^{h+2}}{1-x^2},\qquad
 A_h^2+2A_h\frac{x^{h+2}}{1-x^2}+x^{2h+3}S_p,
 \quad S_p=\frac{1+x^2}{(1-x^2)(1-x^3)}.
\]
For the first moment, the local weight of $x^i$ for $i>h$ is multiplied by the conditional probability $x^{i-h}$. For the second moment the multiplier for $x^{i+j}$ is $x^{(\max(i,j)-h)_+}$. The terms with both indices above $h$ give $x^{2h+3}S_p$ after subtracting $h+1$ from both. In the unrestricted sum defining $S_p$, the diagonal contributes $1/(1-x^3)$ and each off-diagonal half contributes $x^2/((1-x^3)(1-x^2))$.

The Chinese remainder theorem gives the product for finite prime sets. The products and the corresponding denominator sums converge. For the second moment the unconditional upper bound uses $1/\operatorname{lcm}(d_1,d_2)$ for the density of simultaneous divisibility, and the resulting positive double sum for odd denominators is $\prod_{p\text{ odd}}S_p<\infty$. This also bounds the finite-$X$ tails of that sum uniformly before dividing by the cell density. Outside $L$, the product factors are $1/(1-x^2)$ and $S_p$, so the conditional moments are the two unrestricted odd products multiplied by the finitely many correction ratios at $p\mid L$. Those unrestricted products equal $\pi^2/8$ and $21\zeta(3)/16$. The latter equality follows from $S_p=(1-x^4)/((1-x^2)^2(1-x^3))$. Subtract $I(g)$ for the first moment of $R$, and use $\mathbb E_g[R^2]=\mathbb E_g[I^2]-2I(g)\mathbb E_g[I]+I(g)^2$.

## Exact small-cutoff checks

For $B=9$, $L=315$. Counting odd residues in periods $2\operatorname{lcm}(d,L)$ gives 192 checks of $q_g(d)$ across the 12 cells and all 16 odd $d\le 31$. Some boundary values are

| $g$ | $d=9$ | $d=11$ | $d=15$ | $d=21$ | $d=25$ | $d=27$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $15$ | $0$ | $1/11$ | $1$ | $0$ | $1/5$ | $0$ |
| $45$ | $1$ | $1/11$ | $1$ | $0$ | $1/5$ | $1/3$ |

Thus an omitted denominator can be forced, as at $d=15$, or impossible, as at $d=21$. The prime-power boundary at $d=27$ separates an exact 3-adic exponent from a saturated one.

For $B=15$, the sole abundant cutoff cell is $g=L=45045$. Its fixed weights in units $1/45045$ sum to $46027$. Dropping the smallest weight, $3003$, gives the largest sum below $45045$, namely $43024$. Thus $a=2021/45045$ and $b=982/45045$. Adding only the available omitted weights $819,143,77$ reaches the breakpoint $t=a-b$, where the distance is still $b$. Adding only $715,495,385,231,195$ reaches $t=a$ and gives an exact representation from the nearest undershoot.

Using all digits of each core at $B=15$ gives 43 deficient cores and the five abundant cores below. Every row lists distinct proper divisors summing to the core, so all five cells contribute zero.

| Core | Proper divisor subset |
| ---: | --- |
| 3465 | 1155, 693, 495, 385, 315, 231, 99, 77, 15 |
| 4095 | 1365, 819, 585, 455, 315, 195, 117, 105, 65, 39, 35 |
| 6435 | 2145, 1287, 715, 585, 495, 429, 195, 165, 143, 117, 65, 55, 39 |
| 15015 | 5005, 3003, 2145, 1365, 1155, 1001, 455, 385, 231, 165, 105 |
| 45045 | 15015, 9009, 6435, 5005, 4095, 3003, 1287, 1001, 195 |

For the remaining cells, multiplying the deficient-core bound by $w_g$ and summing gives $0\le M<442/10^6$. This improves the global cutoff certificate $M\le M_{15}+1/56$. The bound $442/10^6$ uses rational interval arithmetic. One way to reproduce it is to bound $\pi$ by Machin's formula using each indicated partial sum and the next term of the alternating arctangent series, with 12 terms at $1/5$ and 5 terms at $1/239$. For $\zeta(3)$, the lower endpoint is $10^{-18}\sum_{j=1}^{10000}\lfloor10^{18}/j^3\rfloor$. Add $10000/10^{18}+1/(2\cdot 10000^2)$ for the upper endpoint. In $\mathbb E_g[R^2]$, use the lower endpoint for $\mathbb E_g[I]$ and the upper endpoint for $\mathbb E_g[I^2]$. The resulting weighted upper sum is between $441/10^6$ and $442/10^6$.
