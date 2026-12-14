# A parity obstruction to small crossing deficits

Let $w>1$ be odd and weird. For $p\in\{2,3,5,7\}$ write $m_p=w/p^{v_p(w)}$. In the notation of [the multiplier calculation](multipliers.md), a representation of $pw$ has a deficit $h>0$ with $w-h$ a sum of distinct proper divisors of $w$ and $ph$ a sum of distinct divisors of $m_p$. Then **$h\ge2$**. More precisely, $h=2$ is possible exactly when $w-2$ is such a proper-divisor sum and the corresponding condition in the table holds:

| Multiplier $p$ | Additional condition on $w$ for $h=2$ |
|---|---|
| 2 | $3\mid w$ |
| 3 | $5\mid w$ |
| 5 | $9\mid w$ or $21\mid w$ |
| 7 | $13\mid w$ or $33\mid w$ or $45\mid w$ |

These are conditions on a **particular representation**, not claims that all crossings have deficit 2. For a simultaneous crossing, the deficits can differ. If, however, all four happen to be 2, then $15\mid w$ and the conditions in the last two rows both hold.

## Proof

All divisors of each $m_p$ are distinct odd numbers and, for $p=3,5,7$, none is divisible by $p$. A sum equal to odd $p$ has an odd number of terms. It cannot have one term, and three distinct positive odd terms sum to at least $1+3+5=9>p$. For $p=2$, the least positive even sum of distinct odd numbers is $1+3=4$. Thus $p$ is absent from the divisor subset sums of $m_p$, ruling out $h=1$. Weirdness ensures $h>0$ by the layer decomposition; it is needed here to exclude the zero-deficit representation.

For $h=2$, the lower-layer sum $2p\le14$ is even, so it has a positive even number of odd terms. Four distinct positive odd terms sum to at least $1+3+5+7=16$. Hence there are exactly two terms. Enumerating odd pairs gives respectively $4=1+3$, $6=1+5$, $10=1+9=3+7$, and $14=1+13=3+11=5+9$. Each pair consists of divisors of $m_p$ exactly under the corresponding table condition: all its terms are coprime to $p$, and the lcm of each pair must divide $w$. The old-layer condition $w-2$ completes the necessary and sufficient criterion, by the disjoint layer decomposition in [multipliers.md](multipliers.md).

## Adversarial scope check

The four table conditions and the old-layer condition do **not** themselves contradict one another, even for genuine odd divisor sets. At $w=945$, the proper divisors sum to both $943$ and $945$: take $1,3,7,9,15,21,35,45,63,105,135,189,315$ for 943, and replace 3 by 5 for 945. The four lower sums are $4=1+3$, $6=1+5$, $10=1+9$, and $14=5+9$, with each pair in the relevant $p$-free divisor set. Thus all four layers allow deficit 2 simultaneously. But 945 is pseudoperfect, so it is **not** an odd weird number; this example specifically shows that any contradiction must also use the missing target $w$.

Run `python3 research/erdos470/pilot/crossing.py` from the project root. It exhaustively checks the lower-layer statements and old-layer criterion for all 2,500 odd $w$ from 3 through 5,001, including prime powers and multipliers that divide $w$. It also reports the first finite examples. This is a check of the proof, not a search establishing anything about odd weird existence; no odd weird number is exhibited or excluded.
