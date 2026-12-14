# A unit-fraction transfer with prescribed prime factors

Shisheng Li's [Every natural number is a sum of distinct semiprime unit fractions](https://arxiv.org/abs/2606.15159), particularly Proposition 4.3 and Theorem 4.5, uses small representatives of residue classes to pass to a new prime denominator. The author credits Claude with substantial work on formalization, experiments and writing. For Erdős 470 we need a sum of 1 in distinct unit fractions whose denominators all divide the given number. The freedom to introduce arbitrary new denominators would lose this condition.

Here is a transfer for prescribed divisors. It is compatible with the earlier [carry layers](../carry_layers.md), and can be used even when the next prime divides the starting integer.

Let S(m) be the subset sums of distinct proper divisors of m, including 0. Write N=mQ with Q=q₁⋯q_k any ordered list of primes, allowing repeats, and Q_i=q₁⋯q_i with Q₀=1. At step i take a set of distinct divisors of N/Q_{i−1} that are coprime to q_i. Suppose their subset sums give every residue mod q_i with representatives in [0,L_i]. A sufficient condition by Olson is more than √(4q_i−3) distinct nonzero residues among the divisors, with L_i at most their sum. One may instead compute the minimal cost separately for each residue. Put L=∑ Q_{i−1}L_i.

For every integer interval [a,b] contained in S(m),

    [Q(a−1)+L+1, Q(b+1)−1] ⊆ S(N).

Indeed start with any target t in the displayed interval. Choose the representative for t mod q₁, subtract it, divide by q₁ and repeat. The total subtracted in original units is some R in [0,L] congruent to t mod Q. Hence a−1<(t−R)/Q<b+1. Use a representation in S(m) scaled by Q. At step i all divisors used are divisible by Q_{i−1} but not by Q_i, so no layers overlap and all divisors are proper. This also proves a necessary condition for weirdness. For t=σ(N)−2N, every such descent must land outside S(m). If a descent hits S(m), complement its representation among all proper divisors to obtain a representation of N.

### Test with a genuine gap

N=25935=1995·13 is primitive abundant, with excess 1890. Even allowing **all** divisors of 1995 does not attain 1890. For the 13-step, divisors 1,3,5,7,15,19,21,35 suffice with L=15. Just the two adjacent attainable values 144,145 for the proper divisors of 1995 now supply every target from 1875 to 1897. In particular

    1890 = 5 + 13·(5+7+133).

[Direct check](residuefeed.py) · [Output](residuefeed.log). This tests the mechanism on a pseudoperfect number. The method cannot by itself resolve excess two for odd N as even the initial residue representatives may already exceed 2.

### Other recent work screened

Li and Zhuang's [coprime pairs with equal sum of divisors](https://arxiv.org/abs/2610.15674) discuss an adaptation of OpenAI's smooth shifted primes method to p+1. Their result is explicitly conditional. The proposed use here would be to control which small primes divide σ(N) through p+1 when p has odd exponent. A large absolute number of smooth successors does not force their bases to occur in a given N, and equal divisor sums do not fix the distance from 2N. None of the bounds here assumes that preprint.

Hisamoto's [high abundancy result](https://arxiv.org/abs/2607.25278) concerns σ(N)/N>633. At the first abundant multiple in a divisibility chain with all proper divisors deficient, deleting any prime q gives σ(N)/N<2(1+1/q), at most 8/3 in the odd case. Thus that threshold does not address the first crossing.
