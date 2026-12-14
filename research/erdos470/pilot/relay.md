# A later gap from retaining only part of the divisor set

Use the notation and hypotheses of second.md, including k ≤ 0.9h, at the terminal deficient prefix B with D_B = h. Assume the group t has at least two distinct primes. For t=q with exponent one only the partial interval, failed width and deficiency conclusions extend. When v=1 this gives only r/q > (M−1)/h. The separate case t=qᵃ with a>1 is left open.

Write n=Bty, S=σ(B), R=M−h, A=2M. Among the distinct primes of y in increasing order there must be an r such that, with v the product of all earlier full powers in y,

    r > (M−1) t v / h,
    0 < 2Btv − σ(Btv) < 0.8 h² B / (M−1).

For a group with at least two distinct primes, this forces a pair of consecutive new prime factors with ratio greater than 2(M−1)B/h². Since B>M⁴ and M≥5m, the ratio exceeds 2(5m−1)(5m)⁴/h². These are adjacent factors of n outside m, with no requirement that they be consecutive in the list of all primes.

## Proof

The second-gap argument supplies a set C of distinct proper divisors of Bt. Use all weights zd with z a proper divisor of t and d any divisor of B, then append t times every proper divisor of M. The total is

    J = S(σ(t)−t) + Rt = Mt − D_{Bt}.

Its subset sums cover [A,J−A] and have maximum successive difference at most h. Indeed the lower layers join by second.md. They have total exceeding (h−1/5)t and hence supply the 3t length needed for the last insertion. For t=q the single-prime case in second.md has q≤0.33B. Start with the proper B digits, add q times the proper digits of M and finally B, which fits because Rq>B. Both constructions include every unscaled divisor of M. Since D_{Bt}<t/5 and t≥q>2B/h with B>M⁴, the width W=J−2A+1 exceeds (M−1)t.

Every prime of y exceeds RP, where P is the greatest prime of t, and fewer than 0.4h remain. Their reciprocal sum is less than 0.4h/(RP)<0.2h²/(RB)<h/(2B). Thus for every divisor u of y the reciprocal-index inequality gives σ(u)/u < 2B/S. In particular Bu is deficient. This addresses the entire later tail, irrespective of its exponents.

For any prefix v of y, only use c d with c in C and d dividing v. These are distinct proper divisors of Btv by coprimality. If every next prime r passes hr ≤ Wv, this family covers [A,Jσ(v)−A]. To see the induction, take each successive power r^i and for that power repeat the prior scale list, beginning at scale r^i. The scale v r^(i−1) already contributes Jv r^(i−1), enough after subtracting 2A−1 to join the translates at r^i. For every subsequent scale, multiply its previously sufficient predecessor scale by r^i. This supplies the required width by the same inequality. Joining works because the successive differences for C are at most h. Equivalently each later scale z has an earlier scale w with Ww ≥ hz, and the prior total alone gives length at least Ww.

This interval suffices at any nondeficient Btv. Perfectness is immediate. For positive excess e,

    e − Jσ(v) = t ((S−R)σ(v) − 2Bv) ≤ −t,

since Bv is deficient. Thus e ≤ Jσ(v)−A. Below A use the small excess argument of bridge.md, since the original unscaled M digits remain available and e/g ≡ 2 modulo 4. Otherwise the interval represents e. Complementation and scaling contradict weirdness of n.

There is therefore a first failed r with deficient preceding Btv. By the bound on remaining primes, its deficiency is strictly less than 0.8h Btv/r. Substitution proves both assertions. If v=1 the preceding prime is P, and t/P ≥ q in the multiple-prime case. If v>1 the preceding prime is at most v. Either gives a ratio greater than (M−1)q/h, which exceeds the claimed bound.

This ordinary proof relies on the previous two gap arguments. The replay only checks constants. The obstruction is now either a group consisting of a single higher prime power, or a further gap past the partial divisor set's width.
