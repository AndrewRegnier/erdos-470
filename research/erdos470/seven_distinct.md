# Checking seven distinct prime factors

An odd weird number with exactly seven distinct prime factors can be taken to have every proper divisor deficient, conditional on the exclusion through six distinct prime factors. Every multiple of a pseudoperfect number is pseudoperfect. If a proper divisor is abundant and an odd weird number is its multiple, that divisor itself must be weird. A perfect proper divisor is also pseudoperfect.

[seven_without_three.py](seven_without_three.py) handles the case coprime to 3. For numbers divisible by 3, [seven_distinct.py](seven_distinct.py) separates the second prime into 5, 7, 11, and at least 13. These runs skip multiples of 315 and 1155. The two anchor runs cover those multiples. They fix the exponents on the anchor primes because increasing any one produces a pseudoperfect divisor, which [anchors.py](anchors.py) checks. The fresh prime exponents remain open.

The seven-prime search uses the exponent boxes and interval bounds from [six_distinct.md](six_distinct.md). When a deficient prefix is fixed and exactly two prime slots remain, [two_prime_primitive.py](two_prime_primitive.py) enumerates the possible primitive completions above Fang's bound, including prime powers. The search first applies the box and upper abundancy bounds.

For an open odd prime \(q\) in a box with minimum prefix \(m\), let \(M=\gcd(2m,q+1)\). If the exponent of \(q\) eventually is odd, then \(q+1\mid\sigma(q^e)\). Thus \(M\) divides the deficiency after the prefix exponents have been fixed and throughout its extensions. If the interval test succeeds with the least common multiple of \(M\) and the usual fixed-exponent modulus, every such completion is excluded. When \(M>2\), the search can restrict every open prime congruent to \(-1\) modulo \(M\) to even exponents. This extends the six-prime test with modulus 6.

## The 315 anchor

[seven_anchor_315.py](seven_anchor_315.py) splits the first fresh prime \(p\) at 311. For \(p<311\), deficiency of the first proper prefix requires \(6p>624\), so \(p\ge107\). The finite anchor test certifies all powers of each eligible \(p\) with central interval endpoint \(C=3\), low sums 0 and 1, and maximum gap 2. Their deficiency is at least 18. The check uses \(d(315p)=6p-624\ge18\) and \(pd-624\ge d\) at this initial deficiency, so the lower bound persists.

A fresh prime \(t\) in a still-deficient prefix \(y\) that can reach abundance with three remaining primes satisfies \(2t<12y/d(y)\le12y/18\). Also \(T(y)/y>1-6/109\), and the finite interval loss is at most \(5/(315\cdot107)\) relative to \(y\). These bounds give both inequalities for the first interval lift. This lift handles every exponent of \(t\). At most two primes then remain. Every deficiency is a multiple of 6 because the exponent of 5 is fixed at one and 3 divides every extension. The ordinary interval test succeeds with that modulus, gap 2, least next prime 109, and minimum prefix \(315\cdot107\). The script checks these inequalities exactly and searches the remaining first-prime range starting at 311.

## Running and resuming

Use Python 3.9 or later with `python-flint` installed. From this directory, run a sector with its own checkpoint path. Repeating the same command resumes the saved stack. The checkpoint records the source digests, pending boxes, and counters. It is replaced atomically between whole boxes, so an interruption inside a two-prime scan may require replay from the previous checkpoint.

```sh
python seven_distinct.py 5 --checkpoint seven-5.json
python seven_distinct.py 7 --checkpoint seven-7.json
python seven_distinct.py 11
python seven_distinct.py 13
python seven_anchor_315.py
python seven_distinct.py 1155
```

For a manual pause, add `--max-nodes` with a positive number. Only a `complete` line with an empty stack certifies a finished sector.

Completed runs cover the second-prime-at-least-13 sector in 1,210 nodes and the 1155 anchor in 40,729 nodes. The 315 anchor used 36 first-prime lifts and 61,041 search nodes. The initial second-prime-11 run used 942,008 nodes with the modulus-6 parity rule and without the later order of pruning. The 5 and 7 sectors remain open.

## Isolating the missing small excesses

For a fully fixed prefix with precisely two fresh primes remaining, let $m$ be its value, $s$ its divisor sum, $T=s-m$, $D=2m-s$ and $g=\gcd(2m,s)$. Suppose its proper divisors attain $[c,T-c]$ and their sorted insertion deficits are at most $G$. Put $W=T-2c+1$. If $4Gm\le DW$, $2Gm\le gW$ and $m\le4T-2c+1$, a primitive weird completion must have excess in the finite set of uncertified positive multiples of $g$ below $c$.

Indeed the smaller new prime $p$ satisfies $p<4m/D$ by the abundance bound for two remaining primes, so $Gp\le W$. The interval therefore lifts through all powers of $p$ by appending layers of proper divisors, as in the prime-gap argument. Each new weight is at most the preceding total minus $2c-1$, so the sorted insertion bound is still at most $G$. If $m'$ is the resulting prefix, its deficiency is a positive multiple of $g$. The last prime $q$ must have $q<2m'/g$. Writing $T'=\sigma(m')-m'$, one has $(T'-2c+1)/m'\ge W/m$, which validates the second interval lift. At both stages inserting the omitted base divisor at the end of a layer is permitted by $m\le4T-2c+1$ and the same monotonicity. The completed interval contains every excess at least $c$, since the distance from the excess to the total of all proper divisors equals the number itself.

When $4\mid s$ an excess can only be 2 modulo 4. The checker sends the remaining small holes to the exact two-prime-power solver. At the prefix $3\cdot5^{12}\cdot7^4\cdot37\cdot641^2$, this leaves only 14, and the solver proves no two-prime-power completion has that excess. [Interval checker](seven_tail_gaps.py)
