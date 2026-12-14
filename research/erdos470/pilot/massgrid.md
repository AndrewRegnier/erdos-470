# At most 0.156031 per million odd integers in upper density

For A(X), the odd abundant integers whose divisors through X are all
deficient, the [calculation](massgrid.log) gives

    upper natural density of A(10²¹) ≤ 780151424839678756 / 10²⁵

among all integers. Double this for the relative density among odds.
By [Fang](https://arxiv.org/abs/2207.12906) and scaling representations,
the same bound applies to odd weird integers. We rely on that external
finite exclusion for the inclusion only. This improves [firstmass](firstmass.md)
by a factor exceeding 21.75. See [false positives](massfloor.md)
for an obstruction to interpreting this as progress toward a proof.

## Uniform conditional bound

Use the valuation law and ordered moments in firstmass. Freeze a
deficient prefix m and let z=2m/(2m−σ(m)). For any subset of remaining
prime bases ≥g[j], bound the event that the completed number is abundant
and every extension mt with t dividing the remaining part and t≤2^k
is deficient. F[k,h,j]/10¹² is an upper bound whenever z≤g[h].
The grid starts at 3 and ends at 1000001. Use increasing k, increasing
h and decreasing j. No conditioning on future deficiency is needed.

Work first in the single bin l<z≤u=g[h], l the preceding endpoint or 1.
At the sentinel use the moment bound with δ=1/u. At each earlier
prime bin [a,b]=[g[j],g[j+1]−1] the case of no prime in the bin
costs at most the preceding backwards cost for this same z bin.
If b≤l−1 and b≤2^k, no prime r in the bin can occur, since r≤z−1
makes mr nondeficient. Otherwise add the following union bound for
the first occupied prime in this bin, dropping absence factors.

At k=0 we can charge probability one. For k>0 the mass at exponent
at least e is bounded by w_e, initially the sum of 1/r over the bin,
then divided by a at each step. For exact exponent e the updated z
is bounded by

    ua/(a+1−u) for e=1,     u(a−1)/(a−u) for e≥2,

by multiplicativity and saturation. If the denominator is nonpositive
or the result exceeds the grid, charge one. Otherwise the new prefix
is deficient. Round z up, keep threshold a (the used prime is removed
from the available subset), and use the child table at
max(0,k−ceil(log₂(b^e))). This decreases k and retains only required
tests. If b^e exceeds the budget, the k=0 test is already guaranteed
by deficiency. Multiply the child bound by w_e. When the price is one
or w_e is at most one grid unit, charge w_e for the entire remaining
tail of exponents and stop.

Cap each backwards cost by the moment bound at a and by one. Store
the maximum of this cost and the preceding h cell to allow smaller
z, keeping the single-bin cost for the next backwards step. These
inequalities prove the recurrence by induction. All probability
rounding is upward. In this run moment products fit signed 128 bits
(each of four factors bounded respectively by 10¹², 10¹², 1000001,
1000001), denominators fit signed 64 bits, and powers are capped
at 2^(k+1) before multiplying by b with k≤69.

[firstmass.py](firstmass.py) takes the minimum with this bound at
ordinary nodes using budget floor(X/m), rounded down to a power of
two with minimum one. For exponent one in a group with endpoints
a,b it uses upper index σ(m)(a+1)/(ma), budget floor(X/(mb)) and
the group's existing next-prime bound. Higher exponents retain the
old estimate. Prime thresholds round down.

## Reproduction on macOS

    c++ -std=c++17 -O3 -dynamiclib massgrid.cpp -o /tmp/massgrid470.dylib
    export GRIDLIB=/tmp/massgrid470.dylib
    python3 -B massgrid.py 1000000000000000000000 2000000 96
    python3 -B gridaudit.py

[Python controls](gridaudit.log) replayed all 157300 reduced cells
and 1020118 cells in 979 selected rows out of 76003480 full cells.
They use the same inputs and compiled child values. The complete
traversal has no independent end-to-end or Lean verification.
