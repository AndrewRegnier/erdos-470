# Two entire quotients excluded by a forced divisor sum and a Pell cycle

For an odd n=pm with σ(n)=2n+2 and prime p>m>1, let q² divide m
exactly, with q prime. Then either **2m>99q⁴** or the
[330 trillion prime bound](pellfilter.md) holds, including
n>10^21600000000000000. In particular the quotients 51 and 75
are impossible at every size and rank. Ordinary proof for review,
outside Lean.

By [the quotient reduction](pellthree.md), m=q²y² is coprime to 3,
p=2m−3, j≡3 modulo 24 and

    2y²=j(q²+q+1)+q,      σ(y²)=jq²+q−1,
    (2jq+j+1)²−8jy²=−(j−1)(3j+1).

The earlier argument eliminates 27 and gives the large bound at 3.
At 75 the right side has valuation one at 37 but 8·75≡8 is a
nonsquare there, forcing both variables divisible by 37, impossible.
At j≥99 the stated inequality is immediate.

## Why 51 forces 31

Here 2y²=51(q+1)²−50q. Since 2 is a nonsquare modulo 5,
both y and q+1 vanish modulo 5. Put y=5z, q+1=5w. Then
2z²=51w²−2q≡w²+2 modulo 5, so 5∤z. Thus 5² occurs exactly
in y² and **31=σ(5²) divides 51q²+q−1**.

Put X=(51q+26)/5. Then X²−102z²=−77. Write U=101+10√102,
a unit of norm one. Multiplying X+z√102 by a power of U puts
its value t between √(77/U) and √(77U). The new coefficient of
√102 is (t+77/t)/(2√102), at most √(77·102/204)<7.
Testing 1 through 6 gives just (±5,1) and (±29,3).
The rational coordinate changes sign modulo 51 at each step since
101≡−1 and 51|1020. The required 5X≡26 modulo 51 excludes ±29.

Define A_i+B_i√102=(−5+√102)U^i. The positive seed 5+√102 is
minus the conjugate of the other, so reversing i preserves B_i and
negates A_i when changing seeds. Thus z=B_i and X=(−1)^i A_i
for some integer i, the sign fixed by X≡−5 modulo 51.

## A 30-step contradiction

Modulo 3, 29, 31 respectively, U raised to 6, 3, 15 is one.
Hence the following table covers all signed indices. Iterate
(A,B) ↦ (101A+1020B,10A+101B) from (−5,1), recovering q as
(5(−1)^i A−26)/51 modulo 29 and 31. Only four indices modulo
30 give q≡23 or 25 modulo 31, the roots forced above.

| i | z mod 3 | q mod 29 | (50z²q²−3) mod 29 |
|---|---|---|---|
| 7 | 0 | 7 | 16 |
| 13 | 0 | 7 | 16 |
| 23 | 1 | 4 | 0 |
| 29 | 1 | 4 | 0 |

The first two contradict 3∤m. The last two give 29|p, impossible
since p>m≥5²q²>29. This closes the quotient.

[Replay](quotient51.py) · [checks](quotient51.log). Run
`python3 -B quotient51.py`. A second traversal uses U inverse
from all four seeds, testing the congruence on X directly. The
rational coordinate modulo 51 only needs its own previous residue.
No primality search or bound on the Pell index is involved.
