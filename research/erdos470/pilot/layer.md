# Scaled digit layers

`Layer.lean` proves a generic subset-sum insertion lemma, using `OddWeird.extendMany` from `DivisorIntervals.lean`. For digits `d₁, …, dₙ`, `DigitFits G ds` requires each `dᵢ ≤ G + d₁ + ⋯ + dᵢ₋₁`. If `Covers xs L` and `u*G + 2*L ≤ xs.sum + 1`, then inserting the weights `u*dᵢ` in that order preserves `Covers` at `L`. The resulting list is `(ds.map (u * ·)).reverse ++ xs`, matching `extendMany`'s insertion order. The proof also handles zero values and repeated weights; it does not assert that weights are distinct divisors.

`coversLayers` extends this to any finite sequence of layers. `LayersFit` checks the same digit condition and initial inequality for each layer, updating the total by the sum of the preceding scaled digits. These are conditional, general coverage results; they do not establish the hypotheses for a particular core or prove the two-tail exclusion.

The three theorems were checked by Lean 4.33.1 with Mathlib at revision `0df444a360eaa60ab8c11dca51a86af692955474`. Their `#print axioms` reports are `[propext, Quot.sound]` for each, with no `sorryAx`. The source checkout at that revision had no changes in the Mathlib inputs checked by the harness. The build uses cached Mathlib oleans, as does the harness; it does not rebuild or independently audit those oleans.

Reproduce on this machine from the workspace root (the pinned Mathlib checkout is under `fc-subproblems`, while its cached Mathlib oleans are in the separate cache directory):

```sh
export PATH="$HOME/.elan/bin:$PATH"
project="$HOME/.cache/lefttosolve470/fc-subproblems"
mathlib="$HOME/.cache/lefttosolve470/mathlib4-0df444a360eaa60ab8c11dca51a86af692955474"
mkdir -p /tmp/erdos470-layer-check
cp research/erdos470/DivisorIntervals.lean research/erdos470/pilot/Layer.lean /tmp/erdos470-layer-check/
export LEAN_PATH="/tmp/erdos470-layer-check:$mathlib/.lake/build/lib/lean:$(cd "$project" && lake env printenv LEAN_PATH)"
leanbin="$HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin/lean"
cd /tmp/erdos470-layer-check
"$leanbin" -o DivisorIntervals.olean DivisorIntervals.lean
"$leanbin" Layer.lean
```
