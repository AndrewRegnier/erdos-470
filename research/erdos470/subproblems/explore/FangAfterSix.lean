import ExactNineFive
import FangFiveSevenResult
import FangHighSupport
import FangFiveEightResult
import FangThreeFourteenPart017
import FangFiveFourteenPart011

/-! The unchecked roots of the (10^{21}) exclusion after the checked
at-least-six and seven-prime coprime-to-three theorems. -/

namespace OddWeirdSubproblems

theorem noOddWeird10Pow21_of_remainingRoots
    (h3 : ∀ r, 5 ≤ r → r ≤ 12 → (⟨[⟨3, 1, false⟩], 5, r⟩ : Box).ClosedBelow (10 ^ 21))
    (h5 : ∀ r, 8 ≤ r → r ≤ 12 → (⟨[⟨5, 1, false⟩], 7, r⟩ : Box).ClosedBelow (10 ^ 21)) :
    type_of% @Erdos470.erdos_470.variants.odd_weird_10_pow_21 := by
  apply noOddWeird10Pow21_of_support_and_fangRoots oddWeird_primeFactors_card_ge_six
  · intro r hlo hhi
    obtain hsmall | rfl | rfl | rfl : r ≤ 12 ∨ r = 13 ∨ r = 14 ∨ r = 15 := by omega
    · exact h3 r hlo hsmall
    · exact fangThreeFourteenRoot_closed
    · exact fangThreeFifteenRoot_closed
    · exact fangThreeSixteenRoot_closed
  · intro r hlo hhi
    obtain rfl | rfl | rfl | rfl | hmid : r = 6 ∨ r = 7 ∨ r = 13 ∨ r = 14 ∨ (8 ≤ r ∧ r ≤ 12) := by omega
    · exact fangFiveSevenRoot_closed
    · exact fangFiveEightRoot_closed
    · exact fangFiveFourteenRoot_closed
    · exact fangFiveFifteenRoot_closed
    · exact h5 r hmid.1 hmid.2

/-- Remaining support cases for a primitive odd weird number below the cutoff. -/
theorem primitiveOddWeirdBelow10Pow21_support {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (hw : n.Weird)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) :
    (3 ∣ n ∧ 6 ≤ n.primeFactors.card ∧ n.primeFactors.card ≤ 13) ∨
    (¬ 3 ∣ n ∧ 5 ∣ n ∧ 9 ≤ n.primeFactors.card ∧ n.primeFactors.card ≤ 13) := by
  obtain ⟨p, a, ys, hp, heq, hfit, ht, hlen⟩ := fangRoots_cover hn ho hw.1
  have hlow := oddWeird_primeFactors_card_ge_six n ho hw
  have hpair : (p, a) ∈ primeCoordinates n := by rw [heq]; simp
  have hmem : p ∈ n.primeFactors := (mem_primeCoordinates.mp hpair).1
  have hd := Nat.dvd_of_mem_primeFactors hmem
  have hnum : number ([(p, a)] ++ ys) = n := by
    rw [← heq]
    exact primeCoordinates_prod ho.pos.ne'
  have hcoords : PrimeCoordinates ([(p, a)] ++ ys) := by
    rw [← heq]
    exact ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise n⟩
  have impossible (hc : (⟨[⟨p, 1, false⟩], p + 2, ys.length⟩ : Box).ClosedBelow (10 ^ 21)) :
      False :=
    hc [(p, a)] ys ⟨.cons hfit .nil, ht, rfl⟩ hcoords
      (hnum.symm ▸ hn) (hnum.symm ▸ hw) (hnum.symm ▸ hproper)
  rcases hp with rfl | rfl
  · left
    refine ⟨hd, hlow, ?_⟩
    have hhi := oddBelow10Pow21_primeFactors_card_le_sixteen hn ho
    obtain he | hr | hr | hr : ys.length ≤ 12 ∨ ys.length = 13 ∨ ys.length = 14 ∨ ys.length = 15 :=
      by omega
    · omega
    · exact (impossible (hr.symm ▸ fangThreeFourteenRoot_closed)).elim
    · exact (impossible (hr.symm ▸ fangThreeFifteenRoot_closed)).elim
    · exact (impossible (hr.symm ▸ fangThreeSixteenRoot_closed)).elim
  · right
    have hnot3 : ¬ 3 ∣ n := by
      intro h3
      obtain ⟨zs, hz, _⟩ := primeCoordinates_three ho h3
      rw [hz] at heq
      simp at heq
    have hlo := coprimeThree_oddAbundant_primeFactors_card_ge_seven ho hw.1 hnot3
    have hhi := coprimeThreeOddBelow10Pow21_primeFactors_card_le_fifteen hn ho hnot3
    refine ⟨hnot3, hd, ?_⟩
    obtain hr | hr | hr | hr | hr : ys.length = 6 ∨ ys.length = 7 ∨ (8 ≤ ys.length ∧ ys.length ≤ 12) ∨
      ys.length = 13 ∨ ys.length = 14 := by omega
    · exact (impossible (hr.symm ▸ fangFiveSevenRoot_closed)).elim
    · exact (impossible (hr.symm ▸ fangFiveEightRoot_closed)).elim
    · omega
    · exact (impossible (hr.symm ▸ fangFiveFourteenRoot_closed)).elim
    · exact (impossible (hr.symm ▸ fangFiveFifteenRoot_closed)).elim

end OddWeirdSubproblems
