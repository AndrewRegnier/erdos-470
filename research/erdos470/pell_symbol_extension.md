# Reciprocity for divisor lengths in the excess-seventeen Pell family

Use the [Pell reduction](excess17_pell_indices.md) with $x=3b$, $p=8+3c$, $c^2-2b^2=7$, and $S=\sigma(x^2)=p^2-17p+17$. Put $a=v_3(x)$ and $L=2a+1$. For each $m\mid L$, the repunit $R_m=(3^m-1)/2$ divides $\sigma(3^{2a})$ and hence $S$.

## All divisor lengths modulo sixteen

Every divisor $m$ of $L$ satisfies $m\equiv1,5,9\pmod{16}$. Thus $v_3(x)\equiv0,2,4\pmod8$. Also, $L$ has at most two prime factors in the class $5\pmod{16}$ counted with multiplicity, and any such factor excludes prime factors in the class $9\pmod{16}$.

For every odd prime $q\mid S$, the Pell identities make $-26$ and $-34$ squares modulo $q$. If $13\mid S$, then $-34\equiv5\pmod{13}$ would be a square, which is impossible. Also, $S\equiv p^2\pmod{17}$ and $p>17$ is prime. Thus every positive divisor $D$ of $S$ is coprime to $13\cdot17$. The two Jacobi symbols are $+1$ and quadratic reciprocity gives

\[
\left(\frac{D}{13}\right)=\left(\frac{D}{17}\right)=\left(\frac{-2}{D}\right).
\]

The order of $3$ modulo $13$ is three, so $3\nmid m$, and $R_m$ modulo $13$ is $1$ or $4$. For odd $m$, the geometric sum modulo eight is $1$ if $m\equiv1\pmod4$ and $5$ if $m\equiv3\pmod4$. Its $-2$ symbol must be $+1$, so $m\equiv1\pmod4$. The remaining possibilities are checked modulo $17$, where the order of $3$ is sixteen.

| $m\bmod16$ | $R_m\bmod17$ | $\left(\frac{R_m}{17}\right)$ |
| --- | --- | --- |
| 1 | 1 | $+1$ |
| 5 | 2 | $+1$ |
| 9 | 15 | $+1$ |
| 13 | 14 | $-1$ |

The products $5\cdot9$ and $5^3$ are both $13$ modulo sixteen, proving the restrictions on the prime factorization. Conversely, any factorization using only the three allowed classes and obeying these multiplicity restrictions has all its divisors in the allowed classes, since $9^2\equiv1$ and $5^2\equiv9\pmod{16}$.

For every $d>1$ dividing $L$, the cyclotomic factor $\Phi_d(3)$ also divides $S$. Its two Jacobi tests add no restriction to this classification. Indeed, for either character $\chi(D)=\left(\frac{-26}{D}\right)$ or $\left(\frac{-34}{D}\right)$, the identity $R_d=\prod_{e\mid d,\ e>1}\Phi_e(3)$ gives $\chi(\Phi_d(3))=\prod_{e\mid d}\chi(R_e)^{\mu(d/e)}$ by multiplicativity and Möbius inversion.

## Coprimality and a cross-factor identity

At any odd prime $r\mid x$, the congruences $c^2\equiv7$ and $S\equiv8-3c\pmod r$ give $2S\equiv(3-c)^2\pmod r$. Since $(8-3c)(8+3c)\equiv1\pmod r$, this is a nonzero square. Consequently

\[
\left(\frac{S}{x}\right)=\left(\frac{2}{x}\right).
\]

The recurrence $(c,b)\mapsto(3c+4b,2c+3b)$ modulo three shows that $3\mid b$ forces even index for the seed $(5,3)$ and odd index for $(3,1)$. The same parity classes give $c\equiv5\pmod8$ by the recurrence modulo eight. Thus $S\equiv3\pmod8$ and reciprocity gives $\left(\frac{x}{S}\right)=\left(\frac{-2}{x}\right)$.

Write $x=\prod_r r^{a_r}$ and $D_r=\sigma(r^{2a_r})$. For every prime $q\mid D_r$, the order of $r$ modulo $q$ divides the odd number $2a_r+1$. Therefore $\left(\frac{r}{q}\right)=1$. This gives the necessary identity

\[
\prod_{r\ne s}\left(\frac{r}{D_s}\right)^{a_r}=\left(\frac{-2}{x}\right).
\]

The diagonal factors are always $+1$. The off-diagonal factors depend on the prime factorization of $x$.

## A prime divisor compatible with both index conditions

At length $\ell=1013$, both full-repunit Jacobi symbols are $+1$. The prime $q=2027$ has $3^{1013}\equiv1\pmod q$, hence divides $R_{1013}$. In the quadratic algebra modulo $q$, the unit $\varepsilon=3+2\sqrt2$ satisfies $\varepsilon^{676}=1$ and

\[
(3+\sqrt2)\varepsilon^{577}=730+1228\sqrt2\pmod q.
\]

Here $9\cdot730^2-3\cdot730-55\equiv0\pmod q$, so every index $k\equiv577\pmod{676}$ in the first orbit gives $q\mid S$ for the formal Pell value $S=9c^2-3c-55$.

This progression contains indices with $v_3(b)=505$, as required for $L=1013$. Modulo three start at $k\equiv1\pmod4$. For each $h\ge1$, write $\varepsilon^{4\cdot3^{h-1}}=A_h+B_h\sqrt2$. Then $A_h\equiv1\pmod{3^{h+1}}$ and $v_3(B_h)=h$. For $h=1$, $\varepsilon^4=577+408\sqrt2$ gives the claim. Cubing gives $B_{h+1}=B_h(3A_h^2+2B_h^2)$, with the parenthesis of valuation one. The norm identity $(A_{h+1}-1)(A_{h+1}+1)=2B_{h+1}^2$ gives the claimed congruence on $A_{h+1}$. At each lift, the three shifts by $4\cdot3^{h-1}$ change $b/3^h$ by a unit modulo three if $3^h\mid b$, so one lift has valuation at least $h+1$ and the other two have valuation exactly $h$. Choose a lift with valuation $505$ modulo $4\cdot3^{505}$. Its index is $1$ modulo four, as is $577$. Since $\gcd(676,4\cdot3^{505})=4$, the two congruences combine by the Chinese remainder theorem.

The certificate concerns this one divisor of $R_{1013}$. A different prime divisor of $R_{1013}$ may still exclude the length, and neither the primality of the Pell value $p$ nor the global equality $S=\sigma(x^2)$ follows from these congruences.

## Joint small-prime tests at the three-adic anchor

The [anchor checker](pell_anchor_sieve.py) starts at the known necessary condition $3^{427}\mid b$. For each prime $r\le479$ other than three, it visits every residue modulo the period $r-\left(\frac2r\right)$ of $\varepsilon$ compatible with each anchored index. The only possible prime divisors of $b$ in that range are $37,47,103,109,149,167,233,277,281,283,311,373,383,419,421,479$. For an actual solution none can have valuation two, and only $479$ can have valuation one. The same test forces $37^5\mid b$ whenever $37\mid b$, and $47^8\mid b$ whenever $47\mid b$. For each prohibited valuation $e$, either $\sigma(r^{2e})$ has a divisor seven or thirteen, or one of its divisors has a negative Jacobi symbol. The anchor gives $S\equiv6\pmod7$, and the $-34$ symbol excludes thirteen.

All four index classes modulo $P=4\cdot3^{426}$ admit a subprogression passing the following joint tests.

- The Pell value $p$ is coprime to every prime through $997$.
- Among the primes through $479$, the non-three prime divisors of $b$ consist of $479$ alone, with $v_{479}(b)=1$.
- The full divisor sum $\sigma(479^2)=43\cdot5347$ divides the formal Pell value $S$.

The checker selects the unique anchored residue $a$ with the given seed and $a\bmod36$ in each row. It verifies the tests at $k=a+Pt$.

| Seed $(c_0,b_0)$ | $a\bmod36$ | $t$ |
| --- | --- | --- |
| $(3,1)$ | 25 | 5757434 |
| $(3,1)$ | 7 | 4312320 |
| $(5,3)$ | 28 | 2717625 |
| $(5,3)$ | 10 | 15332403 |

All tests persist after shifting $k$ by the least common multiple of $P$ and the checked periods modulo the screening primes, $479^2$, and $5347$. This period has three-adic valuation $426$. The three-adic lifting argument therefore gives indices in each subprogression with $v_3(b)=h$ for every $h\ge427$. The test at $479$ uses its exact valuation and the entire corresponding divisor sum. The divisibility $R_{2v_3(b)+3}\mid S$ at the base three and the contributions from other prime divisors of $b$ remain to be checked.
