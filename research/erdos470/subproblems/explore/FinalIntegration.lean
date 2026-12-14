import FormalConjectures.ErdosProblems.«470»
import SupportSplit
import NineFiveCertificate
import Mathlib.Tactic.IntervalCases

open OddWeirdSubproblems

theorem OddWeirdSubproblems.oddWeird_primeDivisorNcard_ge_six :
    type_of% @Erdos470.erdos_470.variants.odd_weird_prime_div := by
  apply atLeastSixOfPrimitive (noPrimitiveWeird_throughFiveOfNineRoots ?_)
  intro r hr
  interval_cases r
  · exact OddWeirdSubproblems.nineSmallComputed0
  · exact OddWeirdSubproblems.nineSmallComputed1
  · exact OddWeirdSubproblems.nineSmallComputed2
  · exact OddWeirdSubproblems.nineSmallComputed3
  · exact OddWeirdSubproblems.nineFiveRootClosed

theorem OddWeirdSubproblems.oddWeird_primeFactors_card_ge_six
    (n : ℕ) (ho : Odd n) (hw : n.Weird) : 6 ≤ n.primeFactors.card := by
  rw [← primeDivisorNcard]
  exact oddWeird_primeDivisorNcard_ge_six n ho hw

theorem OMA.solution : type_of% @Erdos470.erdos_470.variants.odd_weird_prime_div :=
  oddWeird_primeDivisorNcard_ge_six
