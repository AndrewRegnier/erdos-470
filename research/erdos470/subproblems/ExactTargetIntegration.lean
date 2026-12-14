import FormalConjectures.ErdosProblems.«470»
import SupportSplit
import BoundedSearch

namespace OddWeirdSubproblems

theorem atLeastSix_of_nineRoots
    (roots : ∀ r ≤ 4, (⟨[⟨3, 2, false⟩], 5, r⟩ : Box).Closed) :
    type_of% @Erdos470.erdos_470.variants.odd_weird_prime_div :=
  atLeastSixOfPrimitive (noPrimitiveWeird_throughFiveOfNineRoots roots)

theorem noOddWeird10Pow21_of_roots
    (roots : ∀ r ≤ 17, (⟨[], 3, r⟩ : Box).ClosedBelow (10 ^ 21)) :
    type_of% @Erdos470.erdos_470.variants.odd_weird_10_pow_21 := by
  intro n hn ho hw
  obtain ⟨d, hd, hdw, hproper⟩ := primitiveWeirdDivisor hw
  exact noPrimitiveWeirdBelow_of_roots (k := 17) (by decide +kernel) roots
    ((Nat.le_of_dvd hw.1.pos hd).trans_lt hn) (ho.of_dvd_nat hd) hdw hproper

end OddWeirdSubproblems
