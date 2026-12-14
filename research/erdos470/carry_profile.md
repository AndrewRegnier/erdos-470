# An exact carry test for one free prime and an arbitrarily large auxiliary prime

Fix a positive integer $m$ and a prime $p$ coprime to $m$. The following conditions are equivalent.

1. For arbitrarily large primes $q$, some $mp^a q^b$ is pseudoperfect.
2. For every prime $q\ne p$ coprime to $m$, all sufficiently large $mp^Aq^A$ are pseudoperfect.
3. The target 1 is a sum of a finite or infinite subset of the distinct proper reciprocal weights $1/(dp^j)$, where $d\mid m$, $j\ge0$, and $(d,j)\ne(1,0)$.
4. A specified start in the finite carry graph below can reach a directed cycle.

These implications are ordinary mathematics. The graph uses the same digits as the [kernel-checked finite carry test](PrimePowerCarry.lean). It also yields an explicit upper bound on the possible auxiliary primes whenever the conditions fail.

## Constructing the finite graph

Let $S=\sigma(m)$, $B=\lfloor S/(p-1)\rfloor$, $T$ be the subset sums of the proper divisors of $m$, and $A$ the subset sums of all its divisors. Multiply the target and weights in condition 3 by $m$. At level zero the chosen digits have sum $x_0\in T$. At each positive level $j$ the chosen digits have sum $a_j/p^j$ with $a_j\in A$. Put $c_0=m-x_0$ and $c_j=pc_{j-1}-a_j$. An infinite representation has $0\le c_j\le B$ at every level, since its remaining tail is nonnegative and at most $S/(p-1)$ after scaling. Conversely such a path gives a representation by telescoping and $c_j/p^j\to0$.

Thus the graph has vertices $0,\ldots,B$, starts $c$ for which $m-c\in T$ and $c\le m$, and edges $c\to b$ when $pc-b\in A$. There is a path of indefinite length precisely when some start can reach a directed cycle. The graph is the reverse of the usual carry graph. A start can reach zero precisely when $mp^a$ is pseudoperfect at some finite exponent $a$, since zero can continue by choosing zero digits. All other reachable cycles represent infinite completions.

## The auxiliary prime

Given a representation in condition 3, fix any admissible $q$. In the [two-free-prime profile test](fixed_profile_interval.md), split its terms into coarse denominators at most $H$ and terms above $H$. The finite coarse subset sums to some $s\le1$. The deficit $1-s$ is at most the full one-prime reciprocal mass above $H$. This is strictly less than the limiting two-prime mass above $H$, since the latter includes $q^j$ for all large $j$. The fixed-profile criterion gives condition 2, which implies condition 1.

Conversely, if the graph has no cycle reachable from a start, let $L=B+1$. Consider the possible sums at levels zero through $L$ in the units where the target is $m$. Around each such finite sum put a closed interval extending right by $S/((p-1)p^L)$, to allow the largest possible tail. None contains $m$. If one did, the final residual would be in $[0,B]$. Each earlier residual would be nonnegative and within the same bound by extending it backwards through the chosen digits. This would give a path of length $L$ on $B+1$ vertices. Every interval endpoint lies on the grid of step $1/((p-1)p^L)$, so the union is separated from $m$ by at least that step. All available weights outside the $q$-free profile have total at most $Sp/((p-1)(q-1))$ in these units. Thus every $mp^a q^b$ fails to be pseudoperfect for
\[
                        q-1>S p^{L+1}.
\]
This proves condition 1 implies condition 4 and shows how any rejecting depth smaller than $L$ improves the bound.

## Boundary cases and replay

For $m=70$ and $p=149$ the graph rejects even infinite completion. For $m=243892=4\cdot11\cdot23\cdot241$ and $p=487873$, it accepts infinite completion and rejects finite completion. Here $S=487872=p-1$, the excess is 88, and the divisors at most 88 are $1,2,4,11,22,23,44,46$. Their subsets miss 88, whereas $22+23+44=89$. Thus the closest undershoot is one, and the graph has a start at 1 and the loop $1\to1$ using digit $p-1=S$. There is no edge $1\to0$ since it would require digit $p>S$. This verifies the genuine difference between the two existence questions even at a strictly abundant profile. [Even weird number list](https://oeis.org/A006037)

Run the graph checker using Python with python-flint.

~~~sh
python3 research/erdos470/carry_profile.py 70 149
python3 research/erdos470/carry_profile.py 243892 487873
~~~

Run `python3 research/erdos470/carry_profile.py --verify-ternary-range` to replay a direct subset-sum test of all 285 odd $m\le20000$ with $3\nmid m$ and $3\sigma(m)>4m$. All have a finite pseudoperfect $m3^a$. By first exponent, counts for $a=1,2,3,4,5,6,7$ were $35,102,123,15,8,1,1$. The last is $m=2915$, where abundance and pseudoperfectness both first occur at exponent seven. This test concerns those cofactors only. The graph criterion for ternary completion with arbitrary cofactors remains open.

## Testing the actual first abundance exponent

The first abundance exponent can be checked directly using the excess. Put $D=3\sigma(m)-4m$. When $D>0$, find the first exponent $a\ge0$ with $D3^a>\sigma(m)$. The excess at $m3^a$ is $(D3^a-\sigma(m))/2$. Test just this excess, since any earlier exponent fails abundance and any later exponent inherits a representation if this one succeeds. Bitsets can be truncated at the excess instead of the full target.

For example, $m=66521=7\cdot13\cdot17\cdot43$ has first abundance at $a=8$, where $n=436444281$ has excess $47502=1+27+1547+45927$. The four summands are distinct proper divisors. This is a genuine first crossing with eight ternary layers, beyond the seven-layer bound in the smaller sweep.

The full first-crossing sweep through $m=10^7$ finished with 146,708 eligible odd $3$-free cofactors and 146,708 excess certificates. The largest completion was $2,241,870,572,475=4218475\cdot3^{12}$, with excess $2,502,090=75+1425+30495+2470095$. The largest first-crossing exponent was twelve. Exponents at larger cofactors remain unrestricted. The program derives the exponent separately for each core.

~~~sh
python3 research/erdos470/carry_profile.py --first-ternary-through 10000000
~~~

The uppermost layer sometimes matters. For $m=2275$ the first abundant number is $6825$ of excess $238=1+3+39+195$. The unscaled divisors of $2275$ miss 238. A deeper example is $m=22435=5\cdot7\cdot641$, where the first exponent is three. The excess 21150 misses the layers at $1,3,9$ and is represented by $5+35+105+189+945+4487+5769+9615$ when the top layer at 27 is included. An exact below-top test found representations for all 1,720 qualifying cofactors through $10^6$ whose first exponent was at least four. This makes large crossing exponent an opportunity for a different proof. The bounded check alone gives no universal lower-layer representation bound.

At a first crossing after a deficient predecessor, the excess $e$ is at most $\sigma(m)-3$ by the recurrence $e_{a+1}=3e_a+\sigma(m)$. A top-layer term $d3^a$ also requires $2d3^a+\sigma(m)\le D3^a$, so only $d<D/2$ need be considered. [Checked bounds](TernaryCrossing.lean)

For a reproducible below-top check run the following command. The exponent filter retains only cofactors whose first crossing exponent is at least four.

~~~sh
python3 research/erdos470/carry_profile.py --first-ternary-through 1000000 --below-top-from 4
~~~

A universal first-crossing theorem for this radix would eliminate all odd weird multiples of 3 by scaling. The preexisting prescribed-multiplier reduction still permits an odd weird $w$ coprime to 3 with $3w$ pseudoperfect, so a proof in the radix-three sector leaves that complementary case.

## The below-top test fails at arbitrarily large size

The larger sweep found a failure at $m=8{,}560{,}175=325\cdot26339$. The first abundant exponent is five and the excess is $842{,}790$. Write $q=26339$ and split the lower-layer weights into divisors of $325\cdot3^4$ and $q$ times those divisors. Their unscaled total is $52{,}514$. Hence $842790=x+qy$ requires $0\le x\le52514$ and forces $y=31$, giving $x=26281$. The largest unscaled divisor is $26325$ and all the others sum to $26189$. This rules out the lower-layer representation. The full set represents the excess by using all divisors of $U=325\cdot3^5=78975$, of total $157976$, together with $q$ times $1,3,9,13$. These additional terms sum to $26q$. Equivalently $1+25$ represents the excess 26 of the proper divisor $U$, so the crossing is pseudoperfect by scaling.

There is a general explanation. Take any 3-free cofactor $m_0$ with a deficient predecessor $V=m_0 3^{a-1}$ and an abundant first crossing $U=m_0 3^a$, with positive excess $E_0=\sigma(U)-2U$. For any fresh prime $q>\sigma(U)$, the first crossing on $m_0q$ is again at exponent $a$. Indeed $Vq$ stays deficient since its excess is $q(\sigma(V)-2V)+\sigma(V)<0$, whereas $Uq$ is abundant. The new excess is $E_0 q+\sigma(U)$. Every lower-layer sum has the form $x+qy$ with $0\le x\le\sigma(V)<\sigma(U)<q$. Its residue cannot equal the target residue $\sigma(U)$. Thus even the exponent-twelve example above gives infinitely many counterexamples to the below-top test at exponent twelve, all pseudoperfect by scaling. The relevant question is the below-top test at primitive crossings, where every proper divisor is deficient.


Through $m=10^7$, the replay checked all 15,578 first crossings of exponent at least four. There were 15,575 below-top representations and three misses. Each miss has a nondeficient proper divisor obtained by deleting one prime of the 3-free cofactor. Thus the primitive below-top test passes throughout this bounded domain. The first abundance scan with the full top layer independently represents all three missed excesses. [Checked residue obstruction for large auxiliary primes](TernaryCrossing.lean)

~~~sh
python3 research/erdos470/carry_profile.py --first-ternary-through 10000000 --below-top-from 4 --primitive-below-top
~~~
