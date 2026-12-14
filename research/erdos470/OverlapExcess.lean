import Mathlib.NumberTheory.ArithmeticFunction.Misc

namespace OddWeird

/-- Cross-multiply the two excess equations to cancel the divisor sum
of a common factor that is coprime to each remaining factor. -/
theorem overlapExcessBalance {a c d e₁ e₂ : ℕ} (hac : a.Coprime c) (hdc : d.Coprime c)
    (he₁ : ∑ x ∈ (a * c).divisors, x = 2 * (a * c) + e₁)
    (he₂ : ∑ x ∈ (d * c).divisors, x = 2 * (d * c) + e₂) :
    let sa := ∑ x ∈ a.divisors, x
    let sd := ∑ x ∈ d.divisors, x
    2 * c * (a * sd) + e₁ * sd = 2 * c * (d * sa) + e₂ * sa := by
  intro sa sd
  rw [hac.sum_divisors_mul] at he₁
  rw [hdc.sum_divisors_mul] at he₂
  change sa * (∑ x ∈ c.divisors, x) = _ at he₁
  change sd * (∑ x ∈ c.divisors, x) = _ at he₂
  calc
    _ = (2 * (a * c) + e₁) * sd := by rw [Nat.add_mul]; ac_rfl
    _ = (2 * (d * c) + e₂) * sa := by rw [← he₁, ← he₂]; ac_rfl
    _ = _ := by rw [Nat.add_mul]; ac_rfl

/-- Distinct cross-products of the inverse indices force at least one
scaled excess to be at least twice the full common factor. -/
theorem overlapExcessSeparation {a c d e₁ e₂ : ℕ} (hac : a.Coprime c) (hdc : d.Coprime c)
    (he₁ : ∑ x ∈ (a * c).divisors, x = 2 * (a * c) + e₁)
    (he₂ : ∑ x ∈ (d * c).divisors, x = 2 * (d * c) + e₂)
    (hindex : a * (∑ x ∈ d.divisors, x) ≠ d * (∑ x ∈ a.divisors, x)) :
    2 * c ≤ max (e₁ * (∑ x ∈ d.divisors, x)) (e₂ * (∑ x ∈ a.divisors, x)) := by
  let sa := ∑ x ∈ a.divisors, x
  let sd := ∑ x ∈ d.divisors, x
  change a * sd ≠ d * sa at hindex
  change 2 * c ≤ max (e₁ * sd) (e₂ * sa)
  have hbalance : 2 * c * (a * sd) + e₁ * sd = 2 * c * (d * sa) + e₂ * sa :=
    overlapExcessBalance hac hdc he₁ he₂
  rcases lt_or_gt_of_ne hindex with hlt | hgt
  · have hstep := Nat.mul_le_mul_left (2 * c) (Nat.succ_le_of_lt hlt)
    rw [Nat.succ_eq_add_one, Nat.mul_add, Nat.mul_one] at hstep
    exact (show 2 * c ≤ e₁ * sd by omega).trans (le_max_left _ _)
  · have hstep := Nat.mul_le_mul_left (2 * c) (Nat.succ_le_of_lt hgt)
    rw [Nat.succ_eq_add_one, Nat.mul_add, Nat.mul_one] at hstep
    exact (show 2 * c ≤ e₂ * sa by omega).trans (le_max_right _ _)

end OddWeird
