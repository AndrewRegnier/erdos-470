import FormalConjectures.ErdosProblems.«470»
import Mathlib.Tactic.IntervalCases
import NineDivisor
import BulkPilot

open OddWeirdSubproblems

private theorem threeOnceTiny (r : ℕ) (hr : r ≤ 2) :
    (⟨[⟨3, 1, true⟩], 5, r⟩ : Box).Closed := by
  interval_cases r
  all_goals
    apply close_of_upperNum_le (show 1 < 5 by decide)
    decide +kernel

theorem OMA.solution : type_of% @Erdos470.erdos_470.variants.odd_weird_prime_div := by
  apply atLeastSix_of_threeRoots
  · intro r hr
    by_cases hs : r ≤ 2
    · exact threeOnceTiny r hs
    · interval_cases r
      · exact oneFourRootClosed
      · exact oneFiveRootClosed
  · intro r hr
    by_cases hs : r ≤ 2
    · exact nineDivisible_throughThreeRoots r hs
    · interval_cases r
      · exact nineFourRootClosed
      · exact nineFiveRootClosed
