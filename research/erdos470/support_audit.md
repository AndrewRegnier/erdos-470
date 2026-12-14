# Lean audit of support lemmas

The checks use Lean 4.33.1, Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`, and FormalConjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The [subproblem handoff](subproblems/HANDOFF.md) describes the local caches and certificate provenance.

## Six distinct prime factors

The import check uses the existing local `ExactNineFive.olean` and its compiled literal-certificate dependencies. The [subproblem handoff](subproblems/HANDOFF.md) gives the separate wrapper and certificate recheck commands.

The fresh import exited successfully. Lean reported `propext`, `Classical.choice`, and `Quot.sound` for all three declarations. The prime-factors formulation gives `6 ≤ n.primeFactors.card` for every odd weird natural number.

```sh
(
  set -eu
  cache_root="$HOME/.cache/lefttosolve470"
  build="$cache_root/subproblem-build"
  audit_dir="$(mktemp -d)"
  trap 'rm -rf "$audit_dir"' EXIT
  cat > "$audit_dir/AuditExactNineFive.lean" <<'EOF'
import ExactNineFive

#check OMA.solution
#check OddWeirdSubproblems.oddWeird_primeDivisorNcard_ge_six
#check OddWeirdSubproblems.oddWeird_primeFactors_card_ge_six
#print axioms OMA.solution
#print axioms OddWeirdSubproblems.oddWeird_primeDivisorNcard_ge_six
#print axioms OddWeirdSubproblems.oddWeird_primeFactors_card_ge_six
EOF
  cd "$cache_root/fc-subproblems"
  LEAN_PATH="$build/literal-short-modules:$build" \
    "$cache_root/subproblem-bin/lake" env lean -j1 "$audit_dir/AuditExactNineFive.lean"
)
```

## Prime powers and the odd part of the divisor sum

Run from the repository root. The check builds both source modules and their local imports in a temporary directory, then imports the resulting modules in a fresh Lean file.

| Declaration | Axioms reported by Lean |
| --- | --- |
| `OddWeird.higherPowerProduct_le_oddPart_cube` | `propext`, `Classical.choice`, `Quot.sound` |
| `OddWeird.oddPartPrimeBoundOrExactOfModEq` | `propext`, `Quot.sound` |
| `OddWeird.oddPartPrimeBoundOrExact` | `propext`, `Classical.choice`, `Quot.sound` |

```sh
(
  set -eu
  src="$(pwd)/research/erdos470"
  mathlib="$HOME/.cache/lefttosolve470/mathlib4-0df444a360eaa60ab8c11dca51a86af692955474"
  audit_dir="$(mktemp -d)"
  trap 'rm -rf "$audit_dir"' EXIT
  cat > "$audit_dir/AuditOddPartSupport.lean" <<'EOF'
import HigherPowerProduct
import OddPartPrimeBudget

#check OddWeird.higherPowerProduct_le_oddPart_cube
#check OddWeird.oddPartPrimeBoundOrExactOfModEq
#check OddWeird.oddPartPrimeBoundOrExact
#print axioms OddWeird.higherPowerProduct_le_oddPart_cube
#print axioms OddWeird.oddPartPrimeBoundOrExactOfModEq
#print axioms OddWeird.oddPartPrimeBoundOrExact
EOF
  cd "$mathlib"
  export LEAN_PATH="$audit_dir"
  for module in HigherPowerOddPart HigherPowerProduct MersenneRotation OddPartPrimeBudget; do
    "$HOME/.elan/bin/lake" env lean -j1 --root="$src" \
      -o "$audit_dir/$module.olean" "$src/$module.lean"
  done
  "$HOME/.elan/bin/lake" env lean -j1 "$audit_dir/AuditOddPartSupport.lean"
)
```

## Same-length repunit spacing

`OddWeird.geomSum_lt_next_prime_of_same_length` gives `Gₗ(p) < r` when primes `p < r` have geometric sums of the same prime length `l` that are powers of one odd prime. The proof uses cyclicity of the units modulo the smaller geometric sum. Lean reported `propext`, `Classical.choice`, and `Quot.sound`. [Theorem](RepunitLengthSpacing.lean)

Run from the repository root.

```sh
python3 research/erdos470/harness.py check RepunitLengthSpacing
```

## Independent five-prime submission path

The optimized standalone replacement for the exact six-prime variant passed the unchanged pinned checker on Mac. Its size is 514,779 bytes and its SHA-256 is `3090f836b5d826640df5de724cd76b62a54451faa2fdf7f3c06e4244dcd4aed3`. The reported run took 797.58 seconds with 7.20 GB peak RSS and used only `propext`, `Classical.choice`, and `Quot.sound`. The proof covers all sizes independently of Fang. The same source passed the unchanged checker on DrewDesktop WSL, where Lean took about 17m53s with 5.49 GiB sampled peak anonymous RSS and zero swap. PR #15985 now has the replacement at head `a9c3707c695f9a16fd7a954934f976c8d6e79194`. The [hosted checker](https://github.com/GuillaumeBAUD-coder/open-math-agents/actions/runs/46103170061) accepted that exact head with only the permitted axioms. PR #15985 remains open and site credit is pending. [Pinned checker verdict](/Users/drewregnier/.cache/lefttosolve470/subproblem-build/RankedGrouped90Finalist.json) · [Checked source](/Users/drewregnier/.cache/lefttosolve470/subproblem-build/replay.Xksm6J/odd_weird_prime_div.replay-grouped90.lean) · [PR #15985](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/15985)

The earlier standalone artifact, SHA-256 `1f20355cb5c0bdeacd18743a9e56b2a4e1bf169e14cea6b19b9dd2d475622c61`, also passed the local official checker. Hosted run 46087950359 terminated after about 23m08s with exit 143 during compilation/audit, without a verdict artifact or Lean diagnostic. The cause is unknown. The independent split has merged. Each of three sector proofs has passed the official checker and been submitted: at most five distinct primes with $315\mid n$; the $63\mid n$, $5\nmid n$ sector; and the $45\mid n$, $7\nmid n$ sector with $11\mid n$ or $13\mid n$. A further submitted split separates the remaining cases at 17, 19, and at least 23. All five staged leaves of that further split passed the official checker locally. Their hosted submissions await the split merging, and the third-prime-17 leaves also await its nested reduction. These checks use no size cutoff. [Six-prime submission](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/15985) · [Merged split](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/12742) · [315](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/17181) · [63](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/17128) · [45](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/17190) · [Remaining split](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/17191)

Inside the 315 proof, the private lemma `abundantDivisorRetains315` assumes odd weird $n$, $315\mid n$, exactly five distinct primes, $d\mid n$, and abundance of $d$. It proves $315\mid d$. The public cross-module criterion `OddWeird.retain315_iff` instead applies to any weird multiple of 315 and identifies retention of all nondeficient divisors exactly with $6e\le n$, where $e=\sigma(n)-2n$. [Local five-prime helper](subproblems/explore/RankFive315Step.lean) · [Public criterion](AnchorRetention.lean)
