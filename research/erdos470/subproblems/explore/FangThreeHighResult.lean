import FangIntegration
import FangHighSupport
import FangThreeFourteenPart017

namespace OddWeirdSubproblems

theorem noPrimitiveWeird10Pow21_threeDvd_atLeastFourteen {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (hthree : 3 ∣ n)
    (hc : 14 ≤ n.primeFactors.card)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) : ¬ n.Weird := by
  intro hw
  have hupper := oddBelow10Pow21_primeFactors_card_le_sixteen hn ho
  obtain ⟨p, a, ys, hp, heq, hfit, ht, hlen⟩ := fangRoots_cover hn ho hw.1
  have hp3 : p = 3 := by
    rcases hp with h | rfl
    · exact h
    · obtain ⟨zs, hz, _⟩ := primeCoordinates_three ho hthree
      rw [hz] at heq
      simp at heq
  subst p
  have hr : (⟨[⟨3, 1, false⟩], 5, ys.length⟩ : Box).ClosedBelow (10 ^ 21) := by
    obtain h | h | h : ys.length = 13 ∨ ys.length = 14 ∨ ys.length = 15 := by omega
    · exact h.symm ▸ fangThreeFourteenRoot_closed
    · exact h.symm ▸ fangThreeFifteenRoot_closed
    · exact h.symm ▸ fangThreeSixteenRoot_closed
  have hnum : number ([(3, a)] ++ ys) = n := by
    rw [← heq]
    exact primeCoordinates_prod ho.pos.ne'
  have hcoords : PrimeCoordinates ([(3, a)] ++ ys) := by
    rw [← heq]
    exact ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise n⟩
  exact hr [(3, a)] ys ⟨.cons hfit .nil, ht, rfl⟩ hcoords
    (hnum.symm ▸ hn) (hnum.symm ▸ hw) (hnum.symm ▸ hproper)

#print axioms noPrimitiveWeird10Pow21_threeDvd_atLeastFourteen

end OddWeirdSubproblems
