# Prime-power odd parts through exponent twenty

There is no odd integer $n$ with $\sigma(n)=2(n+1)$ and $\operatorname{oddpart}(n+1)=q^h$ for an odd prime $q$ and $1\le h\le20$. In a putative solution, the Nagell–Ljunggren bound forces the two smallest exceptional prime powers to have divisor sums equal to $q$. [Exact replay](local_fifth_cost.py)

The known small-prime exclusion allows $q>10{,}000$. Every exceptional prime power uses at least one of the $h$ copies of $q$ in the odd part of $\sigma(n)$. By the five-exception lower bound there are at least two exceptional bases. If $p<r$ are the first two, at most twenty slots give $p<87$ and $r<2123$. The index bound including the largest available factors at distinct later bases keeps 445 pairs. These bounds allow any smaller slot count, since all factors used to fill additional slots exceed one. [Small-prime exclusion](smooth_divisor_sums.md) · [Five-exception lower bound](excess_two_four_complete.md) · [Saturation bounds](power_cost_pairs.py)

An odd local exponent at either base is one or three, and exponent three requires a Mersenne base. The largest possible odd part of the local sum at exponent one is at most 1050, and at exponent three it is at most 8065. Hence both local exponents are even. The local length classification gives an odd prime length $\ell$ and a divisor sum $G_\ell(b)=q^j$ at each base $b$. [Local length classification](prime_oddpart_lengths.md)

Bugeaud and Mihăilescu, Lemma 3, give $x\ge10^6$ for every solution of $(x^m-1)/(x-1)=y^j$ with $x,y>1$, $m>2$, $j\ge2$, outside the three classical solutions. Their tuples $(x,m,y,j)$ are $(3,5,11,2)$, $(7,4,20,2)$ and $(18,3,7,3)$. All have $y\le20$, and the bounded exceptional bases are below $10^6$. Consequently $j=1$ at both bases, even when all other local costs vary. [Bugeaud and Mihăilescu, Lemma 3](https://doi.org/10.7146/math.scand.a-15038)

The common-repunit wheel checks the resulting equation $G_u(p)=G_v(r)$ at all 445 pairs. The first seven periods leave 42 pairs. Nineteen further periods exclude all of them. At each period prime lengths dividing the period, and prime lengths within the preperiod at a nonunit base, are checked directly. The remaining lengths are covered by periodic residue sets. [Wheel and proof](pure_prime_frontier.md)

Run the exact replay with

```sh
python3 research/erdos470/local_fifth_cost.py
```

## A second argument for the local fifth cost in the nine-slot case

With exactly five exceptional powers and one cost of five copies of $q$, all other costs are one. If the two smallest bases both have cost one, use the ordinary common-repunit wheel. If one has cost five, the mixed wheel applied to both cost assignments leaves 19 pairs. Every survivor has the form $(p,r)=(5,r)$ with $r\equiv1\pmod5$, and the cost five is at $r$. Thus $q=G_u(5)\equiv1\pmod5$, and $q^5=G_v(r)\equiv v\pmod5$, forcing $v=5k+1$.

The identity $r(r^k)^5-(r-1)q^5=1$ then contradicts Bennett's uniqueness theorem for $|aX^m-bY^m|=1$ with positive integers $a,b,m$ and $m\ge3$. The solution $(X,Y)=(1,1)$ already exists at $a=r$, $b=r-1$, $m=5$. [Mixed wheel](mixed_repunit_wheel.py) · [Bennett's paper](https://doi.org/10.1515/crll.2001.044)
