# A fifth prime divisor above seven

**Every odd weird number has at least five distinct prime divisors above 7**, using the six-distinct-prime and cutoff-43 exclusions and their stated inputs. A counterexample would have exactly seven distinct prime divisors, containing all of $3,5,7$ and four larger primes. The anchor checks and the exact-excess traversal below exclude every valuation of this support. [Six-prime input](six_distinct.md) · [Cutoff-43 input](symbolic_prime.md) · [Replay](fifth_largest7.py)

Suppose a weird member exists and choose the least one in the class with at most four distinct primes above seven. Any nondeficient proper divisor would either be pseudoperfect, giving a representation by scaling, or itself a smaller weird member of the same class. Thus every proper divisor of the least candidate is deficient.

## Closed valuations

- If $v_3\ge2$, the number contains 315. Increasing any of the three valuations of 315 gives a pseudoperfect divisor, as checked in the anchor replay. For the exact valuations $(2,1,1)$ and four fresh primes, the 315 replay closes 36 first-prime lifts and the remaining 61,041 search nodes. [315 anchor](seven_distinct.md) · [Replay](seven_anchor_315.py)
- If $v_3=v_5=v_7=1$, the prefix is 105. A first tail prime at most 30 establishes the covered seed, and the three remaining primes are settled by the three-tail theorem. At first prime at least 31 the empty-prefix computation covers all supports and exponents. This uses the fully enumerated empty-prefix case. [Three-tail theorem](anchor105_three_gaps.md) · [Empty-prefix computation](balanced_four_small.py)
- If $v_3=v_5=1$ and $v_7\ge2$, a tail prime 11 would give the certified pseudoperfect increment $7\cdot1155$. For first tail prime at least 13, the replay starts with exact 3 and 5, an open 7-exponent from two, and four unfilled prime slots. This traversal closes in 456 nodes, with 204 palette certificates and three parity refinements. [Anchor increments](anchors.py) · [Replay](fifth_largest7.py)

## The last valuation branch

Let $v_3=1$ and $v_5\ge2$, with $v_7\ge1$. The prime 11 is excluded by the pseudoperfect divisor $5\cdot1155$. The proper divisors $525\cdot13$ and $525\cdot17$ are abundant since $\sigma(525)=992$ and $992(p+1)>1050p$ for $p=13,17$. Hence the smallest tail prime is at least 19. The core index is strictly below $(4/3)(5/4)(7/6)=35/18$. Even saturating the four tail factors at $137,139,149,151$ leaves the full index below two, so the smallest tail prime is at most 131. The cutoff at 43 also gives $p_3\ge47$ for the third tail prime in increasing order. The third-largest-prime bound at 17 is automatic here. [Third-largest bound](third_largest17.md)

The general replay available with `--checkpoint` partitions this branch into 29 disjoint starting boxes by choosing zero, one, or two tail primes below 47 and leaving their exponents open. The completed computation uses the narrower exact-excess replay below.

### Removing the stride-six subcase

Write the core as $3\cdot5^b7^c$ with $b\ge2$ and $c\ge1$. Its proper digit set misses at most $2,14,17$ and their reflections in $T=\sigma(m)-m$. The six seeds with $(b,c)=(1,1),(2,1),(3,1),(2,2),(3,2),(4,2)$ are certified by bitsets. At $c=1$ and $b\ge4$, split the proper divisors into the full divisors of $525$ and $125$ times the proper divisors of $3\cdot5^{b-3}7$. The groups are disjoint by the exact 5-valuation. The lower interval has width $432\ge2\cdot125$, and the upper proper total is at least 87, so the lower optional divisor 525 can also be included without a gap. Induct on $b$. At $c=2$ use the full divisors of 3675 and the same scale 125 for $b\ge5$, with upper core exponent $b-3\ge2$. For $c\ge3$ at fixed $b\ge2$, use the full divisors of $3\cdot5^b7$ and scale 49 on the proper divisors from exponent $c-2$. In each case the central intervals at consecutive attained upper digits overlap because upper gaps are at most two. The low fringe persists and the upper fringe follows by complementation. [Underlying layer argument](anchor105_two_gaps.md)

At any deficient multiple of 525, $T/m\ge467/525$ and $m\ge525$, so $W=T-35>2m/3$ and $D+35\le W/2$ for $D=m-T$. These inequalities allow a fresh prime $p\le W$ to preserve the same digit property through every exponent. For $2p\le W$ use the unshifted consecutive intervals. Otherwise $m-p\le W$, and the shifted intervals using the optional full divisor bridge a missing digit. This is the adjacent-layer lift with endpoint 18. In particular $p_1\le131$ fits the original core. The first-layer checker certifies in 45 boxes that all deficient prefixes $3\cdot5^b7^c p_1^{a_1}$ in the stated prime range have $D\ge18$. It discards nondeficient minimum corners, and a deficient corner with minimum $m_0$ and upper ratio $U$ closes once $m_0(2-U)\ge18$. All other boxes split one free exponent at its minimum. With three primes remaining, $p_2D<6m$ gives $p_2<m/3$, so the second layer fits as well.

If the divisor sum of this prefix through $p_2$ is divisible by 3, each subsequent deficiency is a positive multiple of six. The bounds $p_3D<4m$ and $p_4D<2m$ at their respective prefixes put both below their widths. The completed proper digits attain the actual excess because it is divisible by six, while every possible hole is nonzero modulo 3. The remaining cases therefore satisfy $3\nmid\sigma(3\cdot5^b7^c p_1^{a_1}p_2^{a_2})$. In particular $b$ is even and $c\not\equiv2\pmod3$.

The remaining branch has a further case split. Since every divisor sum here contains the factor $\sigma(3)=4$, every positive deficiency is 2 modulo 4. With at most two prime slots left, a covered proper prefix of deficiency at least six gives $p<4m/D\le2m/3<W$, so the next prime fits. A first failure must therefore occur at a prefix of deficiency two, after the second or third tail prime. If every lift fits, the completed excess is at distance $n$ from the upper end of the proper-digit set. It is 2 modulo 4, so the only potentially unrepresented positive excesses are 2 and 14.

### Eliminating late width failures

The same 45 first-layer boxes give $p_2\le3888$ from the bound $p_2<6/(2-U)$ at each deficient box with saturated upper index $U$. To test deficiency two after $p_2$, enumerate every $19\le p_1\le131$ and $p_1<p_2\le3888$. For each support discard boxes with a nondeficient minimum, or with a certified lower deficiency $m_0(2-U)>2$. Exhausting 12,950 supports and 27,726 exponent boxes gives no deficiency-two prefix after $p_2$.

For the same test after $p_3$, let $m$ be the exact prefix through $p_2$ and $D=2m-\sigma(m)>2$. If $mp_3^a$ has deficiency two, multiplicativity gives
\[
(2m-Dp_3)\sigma(p_3^{a-1})=D-2.
\]
The factor $2m-Dp_3$ is between 1 and $D-2$, so $p_3=\lfloor2m/D\rfloor$. For an open prefix box, the index at the minimum and the saturated upper index bound this quotient from below and above. Split wide intervals at an open exponent until the range of possible primes has length at most 24. Test the primes in that range by the same deficiency-two exponent boxes, imposing $p_3>p_2$ and $p_3\ge47$. For a fully fixed prefix test the geometric relation directly. After 93,110 quotient boxes, 35,417 third-prime tests, and 221,367 completion boxes, there are zero deficiency-two prefixes after $p_3$.

Consequently all four tails preserve the interval property in the remaining valuation branch. Only an actual excess of 2 or 14 can escape the digit certificate.

### Exact excess traversal

The default replay tests only $e\in\{2,14\}$ after the width reductions. Because $3\mid n$ and $5\mid n$, each geometric divisor-sum factor must be coprime to 15. In particular a prime congruent to $-1\pmod3$ needs even exponent, and one congruent to $1\pmod3$ cannot have exponent $2\pmod3$. A frozen part of the divisor sum can share with the minimum product only a divisor of 14. The shared odd divisor 7 is allowed only at excess 14.

For an exact deficient prefix $m$ with divisor sum $S$ and deficiency $D$, a last prime $q$ at exponent one is $(S-e)/D$. At exponent $b\ge2$, the exponent-one excess is negative since an initially nonnegative excess would grow by at least $S>14$ at the next power. Thus $S/D<q<2m/D$, and the identity
\[
(2m-Dq)q^b=S+e(q-1)
\]
determines its prime power by one division. With open exponents and positive $D\ge6$, all terminal primes for either target lie within four integers below $\lfloor2m/D\rfloor$. A wide interval between the minimum and saturated upper quotients can therefore be refined by splitting exponents. Once a prefix with two primes left is fixed, the usual primitive two-prime upper bound and a segmented prime sieve give the possible next prime. At its powers the one-prime identity applies, with the [stabilization procedure](two_prime_powers.py) covering any indefinite power ray. These checks preserve arbitrary exponents. Only a completed traversal rules out the two targets. [Exact replay](fifth_largest7.py)

All exact-excess shards completed with no hits. The two largest runs, $p_1=37$ and $p_1=41$, closed after 592,438,594 and 73,918,877 exponent and prime boxes respectively. Each run exited successfully with its empty-stack result. Run `python fifth_largest7.py` from this directory with the python-flint interpreter, or add `--first-prime 37` or `--first-prime 41` to replay those shards separately. Add `--original-order` to use the same split ordering as the completed runs. This gives an exact-arithmetic computational exclusion outside the Lean kernel.
