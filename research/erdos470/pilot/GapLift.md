# Gap preservation in a divisor layer

GapLift.lean proves a step used in sector.md. For each integer cut t below the total, Brackets demands two attainable sums a ≤ t < b with b−a ≤ g. This states an upper bound on consecutive gaps without requiring the individual weights to be sorted.

Given an interval [c,S−c] of subset sums and a second digit list with gaps at most g, a scale u>0 with ug≤S−2c+1 lets us append the scaled list. For a desired sum e, use the whole new layer if e≥c plus its total. Otherwise take the lower bracket of floor((e−c)/u). The remainder lies in the original interval. Near the lower endpoint all old sums remain, and near the upper endpoint use complements of the old brackets. Thus the original gap bound persists. The theorem gapLiftInvariant proves all three conclusions.

The theorem notWeirdOfLowMultiples handles an excess divisible by h, including those below c, given their small representations, the sum identity and distinct proper divisor hypotheses. The theorem cofactorBrackets shows how to transport the gap to scaled old digits with additional weights no larger than their total.

## Uniform exponent bounds

Let the minimum prefix be n, with width W, gap G, low endpoint L. For each open p with minimum power p^a let C=n/p^a, T=σ(C)−C, and J a certified gap bound for proper C digits. Check

    2T ≥ C,    p^(a+1) J ≤ W,    W + p^(a+1) T ≥ n.

For a later prefix n'=n·v, write the power of p as p^(a+b), v=p^b z. The proper divisors of Cz contain z times the original proper C divisors. All others are at most Cz/2 ≤ zT. Consequently their full gap is at most zJ. At the next increase insert these digits at scale p^(a+b+1). Their cost is at most vW, and their sum adds at least v p^(a+1) T. The old n' then fits as the last new weight. These weights are distinct by their p valuations. The new width is at least the old width times the enlargement factor because σ(n')/n' is nondecreasing and L≥1. The low representations and G persist by gapLiftInvariant.

night/uniform.py applies this argument to the variable boxes whose ordinary seed exceeded 150,000 divisors. Rows 51056, 51058 and 51064 passed in 58,364, 66,098 and 53,867 nodes. night/validate_uniform.py checked 48 sample corners by direct sorted divisor insertion. The argument covers all exponent increases. The direct comparison alone is finite.

## Scope and replay

Run bash lean_gap.sh from night. The script builds DivisorIntervals.lean from source and checks GapLift.lean using Lean 4.33.1 and cached pinned Mathlib dependencies. The seven axiom reports contain only propext, Quot.sound and (for the non-weirdness theorem) Classical.choice. List insertion, gap preservation and the conditional excess criterion are checked. The enumeration, cofactor identities, numeric seed checks, and full seven-prime exclusion are ordinary arguments.

The follow-up night/extras.py also covered rows 51343, 51017 and 51010 in 180,411, 248,854 and 955,750 nodes respectively. The method left 50009 open. Even replacing the half-size test by the largest proper divisor bound in night/minimum.py did not resolve that row within 25 million nodes.
