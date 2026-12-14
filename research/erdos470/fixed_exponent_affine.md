# Fixed powers in the three-center affine fringe

In the late four-prime sector above a covered 105 core, suppose an actual missing excess is in the affine fringe with three center primes. Write $e=m+x$ and $s=x-m=e-2m$, where $m$ is the deficiency-six core. The three center primes are $x+c_i$ with distinct $c_i$ in $\{-14,-2,2,4,8,20\}$. The fourth prime $q$ exceeds $x$ because it exceeds $e$ or equals $e-17$. The earlier fringe reductions give $s\ge48$ and $12\mid s$. See the [affine fringe](anchor105_four_fringe.md) and the [reduction with three near primes](far_four.md).

Fix the three positive near exponents $a_1,a_2,a_3$, and set $N=\sum_i a_i$. Only finitely many such missing excesses are possible at fourth exponent $b=1$, including $N=3$. More generally the same finiteness holds at any fixed $b$ with $N\ge2b+2$. For fixed near exponents, fourth exponents $b\ge N+1$ cannot occur along an unbounded sequence either, even if $b$ varies with the sequence.

## Two integral identities

Use the integer polynomials
\[
h(x)=\prod_i(x+c_i)^{a_i},
\qquad
S(x)=\prod_i\sum_{\ell=0}^{a_i}(x+c_i)^\ell .
\]
They are coprime over $\mathbb Q$. At any root $x=-c_i$ of $h$, its own factor in $S$ is 1. For a different center, the corresponding offset difference is a nonzero even integer, which cannot be a root of a geometric sum. Thus there are integer polynomials $R,T$ and an integer $K>0$ satisfying
\[
S R=K+hT,\qquad \deg R<N.
\]
The representative $R$ is obtained by first inverting $S$ modulo $h$ over $\mathbb Q$ and then clearing denominators.

The degree $r=\deg R$ is at least 2. Indeed, let $S/h=1+3/x+B/x^2+C/x^3+O(x^{-4})$. For $\beta_i=\mathbf1_{a_i\ge2}$ and $\gamma_i=\mathbf1_{a_i\ge3}$, the coefficients satisfy
\[
B=3+\sum_i(\beta_i-c_i),
\qquad
C=1+2\sum_i(\beta_i-c_i)+\sum_i(c_i^2-2\beta_i c_i+\gamma_i).
\]
Hence
\[
3C-B^2=\sum_{i<j}\big[(c_i-\beta_i)-(c_j-\beta_j)\big]^2
         -6-3\#\{i:a_i=2\}>0.
\]
The extreme offsets differ by at least 6 for any three of the six allowed offsets. After subtracting $\beta_i$, their difference is at least 5, whose square alone exceeds $6+3\cdot3$. A constant $R$ would give a nonzero $1/x$ coefficient in $R(S/h-1)=(T-R)+K/h$, which is impossible for $N\ge3$. If $R=a x+d$, the vanishing of the $1/x$ and $1/x^2$ coefficients would give $aB+3d=aC+dB=0$, contrary to $3C-B^2>0$.

For the actual tail, put $Y=2(m-3)\sigma(q^b)$. The excess identity is $e=YS-2mhq^b$, so both equations
\[
KY=eR+jh,\qquad eT+jS=2Km q^b
\]
hold with the integer $j=2m q^bR-TY$. The second equation follows by multiplying the first by $S$ and using $SR=K+hT$ and the original excess identity.

## Reduction to finitely many affine slopes

Suppose there is an unbounded sequence of solutions, fixing the near profile and fixing $b$ for this section. The fixed-shift theorem allows us to pass to $s\to\infty$ along the sequence. Indeed, a bounded set of shifts contains finitely many values, and each fixed shift bounds $m$. The abundance reciprocal bound gives $m\gg x$, because all four tail primes are at least $x-14$. For $A=(m-3)S$, $B_*=mh$ and $D=B_*-A$, the normalized deficiency satisfies
\[
\frac{D}{B_*}
   =1-(1-3/m)\frac{S}{h}
   =\frac{3s}{mx}+O(x^{-2}).
\]
In particular $D>0$ on the sequence, and abundance gives $q<B_*/D=O(x^2/s)$. Therefore
\[
Y=O(x^{2b+1}/s^b).
\]
Under $N\ge2b+1$, the quotient $j=(KY-eR)/h$ is bounded. If $r\le N-2$, it tends to zero and hence eventually vanishes. In that case $eT=2Km q^b$. Here $e=m+x$ is even, and $0<e\le2x<2q$ with $q$ odd, so $q\nmid e$. Thus $T/q^b$ is an integer, and
\[
T/q^b=2Km/e\in(0,K].
\]
Fixing one of these finitely many integers forces $m=\lambda x$ with $\lambda$ rational in $(0,1]$. The endpoint $\lambda=1$ contradicts $s\to\infty$.

If $r=N-1$, pass to a fixed integer $j$, write $a$ for the leading coefficient of $R$, and divide
\[
h=(x/a+d)R+U,\qquad d\in\mathbb Q,\quad \deg U\le N-2.
\]
Consequently
\[
e+j(x/a+d)=(KY-jU)/R.
\]
Under $N\ge2b+2$, the right-hand side is $O(x^{2b+2-N}/s^b)+O(x^{-1})=o(1)$. The left-hand side lies in a fixed rational lattice because $x,e$ and $j$ are integers. It is therefore exactly zero for all sufficiently large members of the subsequence. This again makes $m$ a fixed rational affine function of $x$. Its slope is positive since $m\gg x$ and at most 1 since $m\le x$. A slope of 1 would leave $s$ constant, so the slope is in $(0,1)$.

The [affine-slope obstruction](affine_gap_slopes.md) excludes each of these lines. It applies to all six offsets, with any choice of distinct three, and arbitrary exponents. In that argument the first-order expansion fixes the far slope on every affine core line with slope in $(0,1)$, and the intercept is likewise fixed after passing to one of finitely many exponent profiles. The inverse-power coefficient then contradicts exact affinity. An independent check by direct integer polynomial arithmetic reproduced coefficient positivity over all $20\cdot3^4=1620$ profiles. The least coefficient after the substitution used there is 224.

## The squarefree case at fourth exponent one

If $N=3$ all three near exponents are one, and the degree bound above gives $r=2$. In this case the leading coefficient $a$ of $R$ is positive. The Lagrange interpolation formula for $R/K$ at the three roots of $h$ gives
\[
\frac{a}{K}
=\sum_i \frac{1}{S(-c_i)\prod_{k\ne i}(c_k-c_i)}
=\sum_i\prod_{k\ne i}\frac{1}{(c_k-c_i)(1+c_k-c_i)}.
\]
Every denominator factor is positive because $c_k-c_i$ is a nonzero even integer.

At $b=1$, $N=3$ still gives bounded $j$. Fix $j$ and pass to the limit in $j=(KY-eR)/h$ to obtain $m/x\to\lambda=-j/a-1$. If $\lambda=1$, then $j=-2a$ and
\[
KY=eR-2ah=-a s x^2+O(x^2)<0,
\]
contradicting $KY>0$ as $s\to\infty$. The $O(x^2)$ bound follows from $e\le2x$ and the degrees of $R-a x^2$ and $h-x^3$.

If $0<\lambda<1$, the normalized deficiency expansion above gives $A/D\sim \rho x$, where $\rho=\lambda/[3(1-\lambda)]$. At exponent one the exact identity is $q=A/D-e/(2D)$, so $q/x\to\rho$. In the division equation of the previous section, the right-hand side now tends to $2K\lambda\rho/a$, a rational constant, rather than zero. The same fixed rational lattice forces the left-hand side to be exactly equal to that constant eventually. Thus $m$ is again exactly affine, which is impossible on an unbounded sequence.

## Very large fourth exponents

The geometric identity for $b\ge2$ is
\[
Z q^b=A+(e/2)(q-1),\qquad Z=B_*-Dq=A-D(q-1).
\]
In particular $Z$ is a positive integer. With $s\to\infty$ we still have $q=O(x^2/s)$, regardless of $b$. Pass to a subsequence with $m/x\to\lambda\in(0,1]$. If $b\ge N+1$, then $q>x$ gives a left-hand side greater than $x^{N+1}$, whereas the right-hand side divided by $x^{N+1}$ tends to $\lambda$. This is impossible when $\lambda<1$. When $\lambda=1$, the normalized deficiency is $o(1/x)$, so $A/D\gg x$ in the sense that $(A/D)/x\to\infty$. Also $q>A/D$, since otherwise
\[
e/2=(A-Dq)q^{b-1}+A\sum_{\ell=0}^{b-2}q^\ell\ge A,
\]
although $A\gg e$. It follows that $q/x\to\infty$, and the left-hand side divided by $x^{N+1}$ diverges, again impossible.

## Remaining exponent ranges

The preceding arguments also cover the boundary $N=2b+1$ when $r\le N-2$. For $r=N-1$ and $b\ge2$, a limiting slope $\lambda<1$ makes $q=O(x)$, hence $Y/R=O(x^{1-b})\to0$. This yields an affine line as before. Thus any still possible unbounded boundary sequence has $\lambda=1$, $j=-2a$, and $a<0$, since a positive $a$ would make $eR+jh$ negative. The division equation then gives $s^{b+1}=O(x)$. The [fixed-shift growth bound](affine_gap_asymptotic.md) gives $m=O((1+s)^{79})$, so this boundary is impossible for $b\ge79$. For smaller $b$ the sign $a<0$ can occur and the displayed growth comparison does not settle it.

For each fixed near vector, the bounded-shift and affine-line inputs used here are the [fixed-shift theorem](affine_gap_asymptotic.md) and the [affine-slope obstruction](affine_gap_slopes.md). Bounded $x$ also bounds the admissible cores and near supports. At any fixed such deficient three-prime prefix the saturation bound $q<B_*/D$ leaves finitely many $q$. If $b$ varies, the positive-integer identity for $Zq^b$ also bounds $b$ at each fixed $q$. A nondeficient three-prime prefix already has a representation by the [three-tail theorem](anchor105_three_audit.md), which scales to the completion. Thus the finiteness claims concern actual missing excesses throughout.
