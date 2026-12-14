import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Algebra.BigOperators.Associated

namespace OddWeird

/-- A saturated index cannot equal A/B if the largest free prime
divides neither the fixed core nor A. B may be arbitrary. -/
theorem mixedIndexNeRatio {m q A B : ℕ} {F : Finset ℕ} (hq : q.Prime)
    (hnum : ¬q ∣ A) (hcop : ¬q ∣ m) (hmem : q ∈ F)
    (hmax : ∀ p ∈ F, 1<p ∧ p≤q) :
    B*(∑ d ∈ m.divisors, d)*(∏ p ∈ F, p) ≠ A*m*(∏ p ∈ F, (p-1)) := by
  intro he
  have hd : q ∣ ∏ p ∈ F, p := Finset.dvd_prod_of_mem id hmem
  have ht : q ∣ A*m*(∏ p ∈ F, (p-1)) := he ▸ dvd_mul_of_dvd_right hd _
  rcases hq.dvd_mul.mp ht with h | h
  · exact (hq.dvd_mul.mp h).elim hnum hcop
  · obtain ⟨p,hp,hdiv⟩ := (hq.prime.dvd_finsetProd_iff (fun p : ℕ => p-1)).mp h
    obtain ⟨hlo,hhi⟩ := hmax p hp
    have := Nat.le_of_dvd (show 0<p-1 by omega) hdiv
    omega

/-- In particular a nonempty free box of odd prime exponents cannot
have saturated abundancy exactly two. -/
theorem mixedIndexNeTwo {m q : ℕ} {F : Finset ℕ} (hq : q.Prime) (hodd : 2<q)
    (hcop : ¬q ∣ m) (hmem : q ∈ F) (hmax : ∀ p ∈ F, 1<p ∧ p≤q) :
    (∑ d ∈ m.divisors, d) * (∏ p ∈ F, p) ≠ 2*m*(∏ p ∈ F, (p-1)) := by
  simpa using mixedIndexNeRatio (B:=1) hq
    (fun h => hodd.not_ge (Nat.le_of_dvd (by decide : 0<2) h)) hcop hmem hmax

end OddWeird
