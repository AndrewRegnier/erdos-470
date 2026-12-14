# Equal repunits at the retained odd prime pairs

For each base pair in the table, there are no odd prime lengths $u,v$ such that $G_u(p)=G_v(r)>1$, where $G_a(b)=1+b+\cdots+b^{a-1}$.

| $p$ | Values of $r$ |
|---:|---|
| 3 | 5, 7, 11, 13, 17, 19, 23 |
| 5 | Every prime from 7 through 439 |
| 7 | 11, 13 |
| 11 | 13, 17, 19 |
| 13 | 17, 19 |

As $p<r$, equality forces $u>v$. When $v=3$, the value $(p-1)(1+r+r^2)+1$ must be an exact power of $p$ with prime exponent greater than three. This direct test fails for all 96 pairs.

Otherwise $u,v\ge5$ and neither length is divisible by three. With $i=u\bmod 3$ and $j=v\bmod 3$, put $X=p^{(u-i)/3}$ and $Y=r^{(v-j)/3}$. The repunit identity becomes
\[
 (r-1)p^iX^3-(p-1)r^jY^3=r-p.
\]
Here $i,j$ each range over $\{1,2\}$. If the coefficients $A=(r-1)p^i$ and $B=(p-1)r^j$ have common divisor $g$, the right side must be divisible by $g$, after which the solver divides all three terms by $g$. The polynomial $Ax^3-B$ is irreducible both before and after this normalization. Its rational root would have cube $B/A$, whose $r$-adic valuation is $j$ because $p<r$.

The modular screen uses the original equation modulo each opposite base to force $u\equiv1\pmod{\operatorname{ord}_r(p)}$ and $v\equiv1\pmod{\operatorname{ord}_p(r)}$. At each further modulus, a unit base is represented by its power cycle. The screen retains every cycle residue compatible with these order congruences and the required residue modulo six. A prime length sharing a factor with the cycle period must equal one of the prime divisors of that period, and those lengths are checked explicitly. For a nonunit base the modulus is a power of the base with exponent at most five, so the residue is zero. If the sets of equation residues are disjoint at any modulus, the cubic is impossible.

The screen excludes 317 of the 384 cubic cases. For every remaining case the checker calls PARI/GP `thue(thueinit(A*x^3-B, 1), C)`. The flag `1` certifies the computation unconditionally. All 67 cases return exactly $(X,Y)=(1,1)$ in the residue $(i,j)=(1,1)$, hence both corresponding lengths are one. For each of $(11,13)$ and $(11,19)$, a separate certified replay ran PARI/GP on all four cubics and returned the single point $(1,1)$ across the four cases. [PARI Thue documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Polynomials_and_power_series.html#thueinit) · [Checker](repunit_pair_thue.py)

Reproduce with PARI/GP 2.17.4 and Python 3.9 or later.

```sh
python3 research/erdos470/repunit_pair_thue.py --gp /path/to/gp
```

The official source archive used was `pari-2.17.4.tar.gz` with SHA-256 `02651d99c391007d384b3fadbc20abc6916b77036f9e496c99e9ce8688ca4b53`. In the extracted directory, `./Configure --with-gmp=no` followed by `make -j 6 gp` builds the executable. Use repeated `--pair P R` options to replay selected pairs. A solver error, invalid output, or timeout aborts the run. [PARI release archive](https://pari.math.u-bordeaux.fr/pub/pari/unix/)
