# The unit quotient at a prime power

Let $n=mp^a$, $(m,p)=1$, $S=\sigma(p^a)$ and $e=\sigma(n)-2n>0$. The positive integer $j=(2m+ep)/S$ satisfies

$$p\sigma(m)+2m=2mp+j,\qquad \sigma(m)+e(p-1)=jp^a.$$

Both identities use multiplicativity and $(p-1)S=p^{a+1}-1$. At excess three, if $m<p^a$, $a\ge2$ and $p$ is odd, then $2m+3p$ is an odd multiple of $S$ smaller than $3S$, so $j=1$. [Lean proofs](SquareSuccessorSemiprime.lean)

For $j=1$ write $D=2m-\sigma(m)$. Then $pD=2m-1$. For odd $m$, its divisor sum is odd, so $m=x^2$. Conversely, if $x$ is odd and $p=(2x^2-1)/D$ is a prime, it is coprime to $x$ and its first nondeficient extension occurs at the least $a$ with $p^a\ge\sigma(x^2)$. Its excess equals $(p^a-\sigma(x^2))/(p-1)$.

The segmented sieve checked all 499,999,999 odd $x$ in $[3,10^9]$. No positive $D$ divided $2x^2-1$ with quotient greater than one. It factors the roots and obtains $\sigma(x^2)$ from the prime powers. All sums fit in 64 bits since $x\le10^9$ can have at most eight distinct odd prime factors and the product of the first eight odd-prime factors $r/(r-1)$ is less than four. The code also has a small-$j$ mode. At $1\le j\le200001$ it found 168 fresh prime prefixes. Every first nondeficient extension had a divisor subset representing its excess, and the largest extension was 1,545,732,725,625. [Sieve](unit_deficiency_square.cpp) · [Subset checker](square_prefix_candidates.py)

## An unbounded prime-power factor in the root

Put $x=br^c$, where $r$ is a fresh odd prime, $c\ge1$, $h=2b^2$, $s=\sigma(b^2)$ and $A=h-s$. A unit quotient forces $A>0$ and $\gcd(b,s)=1$. With $v=r^{2c}$ and $d=Ap-h$ the equation becomes

$$dv=sp(1+r+\cdots+r^{2c-1})-1,\qquad (sp-d(r-1))v=sp+r-1.$$

Hence $d>0$ and $sp/d<r<sp/d+1$. Every $p$ determines at most one $r$. The least allowed odd prime $p_0>h/A$ coprime to $b$ gives $r\le1+\lfloor sp_0/(Ap_0-h)\rfloor$ because the upper bound decreases with $p$. For $Ar>h$ we also have $p<h(r-1)/(Ar-h)$, decreasing in $r$. The checker splits the range and enumerates the smaller primes $r$ directly, then the remaining possible $p$. In the direct branch $Ar<h$ forces $v<s/(h-Ar)$ by positivity of $D$. If $Ar>h$, use $v\le sp+r-1$ and the upper bound on $p$. Equality $Ar=h$ would make the odd prime $r$ divide $b$.

For $c=1$, all odd $b\le10,000,001$ were excluded, at every prime $r$. The range above the direct root cutoff took 472,719 root visits and 591,891 quotient visits, yielding no integral candidate. For arbitrary $c\ge1$, all odd $3\le b\le1,000,001$ were excluded in 4,252,728 power visits and 251,522 quotient visits. For $b=1$, $r\ge5$ gives $1<\sigma(r^{2c})/r^{2c}<5/4$, so $(2r^{2c}-1)/D<8/3$. At $r=3$ the quotient is below 4 and a fresh odd prime would have to be 3, which divides the root. Thus $b=1$ also gives no prime quotient. [First-power checker](unit_square_lift.py) · [Arbitrary-power checker](unit_square_powers.py)

Reproduce from this directory. The intermediate TSV files contain candidates for the second stage.

```sh
clang++ -O3 -std=c++17 unit_deficiency_square.cpp -o /tmp/unit-square
/tmp/unit-square 1000000000 1
/tmp/unit-square 10000001 1000000000 lift > /tmp/unit-lifts.tsv
python3 unit_square_lift.py /tmp/unit-lifts.tsv 1000000000
/tmp/unit-square 1000001 1000000000 liftpowers > /tmp/unit-powers.tsv
python3 unit_square_powers.py /tmp/unit-powers.tsv 1000000000
```
