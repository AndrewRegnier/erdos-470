# Prime cubes at the small seventh-power bases

For every odd prime $p\le800$, there is no odd prime length $u$ and prime $q>10{,}000$ with
\[
 G_u(p)=q^3,\qquad G_u(p)=1+p+\cdots+p^{u-1}.
\]
This covers the two smallest exceptional bases in the seventh-power saturation, which are at most 653. The result applies when a local odd part costs three factors of $q$ and its local exponent is even. [Exact checker](seventh_power_cubes.py)

At length three, $p^2+p+1<10001^3$ throughout the range. For a prime length $u\ge5$ the only residues modulo six are one and five. The modular screen checks $p^u=1+(p-1)q^3$ modulo primes below 1000 and selected prime powers $\ell^e\le10{,}000$, $e\le5$. As $q$ is prime and larger than every modulus, its cube is a unit cube. At any modulus where $p$ is a unit, let $d$ denote its multiplicative order. The search includes all exponent residues modulo $d$ compatible with the chosen residue modulo six and coprime to $d$. A prime exponent sharing a factor with $d$ equals a prime divisor of $d$, so those exponents are checked individually. Where $p$ is a nonunit, the modulus is a power of $p$ of exponent at most five, and $p^u$ vanishes. A disjoint pair of residue sets excludes the equation.

For all 138 odd prime bases through 800, the screen closes the residue-five case. The largest first excluding modulus is 409. It also closes residue one at $p=3$. Residue one at all other bases follows independently from Theorem NL(iv), which gives only $G_3(18)=7^3$ for a cube repunit at a length other than five modulo six. [Bugeaud and Mihăilescu, Theorem NL(iv)](https://doi.org/10.7146/math.scand.a-15038)

The certified computational cross-check puts $i=u\bmod3$ and $X=p^{(u-i)/3}$, obtaining
\[
 p^i X^3-(p-1)Y^3=1,\qquad Y=q.
\]
For $i=1,2$ the cubic $p^ix^3-(p-1)$ is irreducible because the $p$-adic valuation of a prospective rational root cubed is $-i$. PARI/GP's `thueinit` flag `1` gives unconditional results. All 137 cases left by the modular screen have $i=1$, and each returns only $(X,Y)=(1,1)$, which has length one. [PARI Thue documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Polynomials_and_power_series.html#thueinit)

Run the modular replay and use Theorem NL(iv) for its survivors.

```sh
python3 research/erdos470/seventh_power_cubes.py
```

For the certified PARI/GP replay of the survivors, run with `--gp /path/to/gp`. The checked version was 2.17.4. The checker gives GP a 128 MB stack and aborts on solver errors or timeouts. Add `--through 653` to restrict to the bases used in the seventh-power saturation. [PARI build details](repunit_pair_thue.md)
