import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace OddWeird

private theorem fourTimesLeOfSquareBudget {S B K : ℕ} (hK : 0 < K)
    (hs : S ^ 2 ≤ K * S + B * K) : 4 * S ≤ B + 8 * K := by
  have hsInt : (S : ℤ) ^ 2 ≤ (K : ℤ) * S + (B : ℤ) * K := by
    exact_mod_cast hs
  have hmulInt : (4 * (S : ℤ)) * K ≤ ((B : ℤ) + 8 * K) * K := by
    nlinarith only [hsInt, sq_nonneg (2 * (S : ℤ) - 5 * K), sq_nonneg (K : ℤ)]
  have hmul : (4 * S) * K ≤ (B + 8 * K) * K := by
    exact_mod_cast hmulInt
  exact Nat.le_of_mul_le_mul_right hmul hK

/-- The local square bounds, the number of indices, and their total weight
bound the total exponent. -/
theorem fourSumLeOfLocalSquareBudget {ι : Type*} (s : Finset ι) (a w : ι → ℕ)
    {L B : ℕ} (hL : 0 < L) (hcard : s.card ≤ L) (hw : (∑ i ∈ s, w i) ≤ L)
    (hlocal : ∀ i ∈ s, a i ^ 2 ≤ L * a i + B * w i) :
    4 * (∑ i ∈ s, a i) ≤ B + 8 * L ^ 2 := by
  let S := ∑ i ∈ s, a i
  have hterms : (∑ i ∈ s, a i ^ 2) ≤ L * S + B * L := calc
    _ ≤ ∑ i ∈ s, (L * a i + B * w i) := Finset.sum_le_sum hlocal
    _ = L * S + B * ∑ i ∈ s, w i := by
      dsimp [S]
      rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
    _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_left B hw) _
  have hquad : S ^ 2 ≤ L ^ 2 * S + B * L ^ 2 := calc
    _ ≤ s.card * ∑ i ∈ s, a i ^ 2 := by
      simpa [S] using Finset.sum_mul_sq_le_sq_mul_sq s (fun _ : ι => (1 : ℕ)) a
    _ ≤ L * (L * S + B * L) := Nat.mul_le_mul hcard hterms
    _ = _ := by ring
  exact fourTimesLeOfSquareBudget (Nat.pow_pos hL) hquad

/-- The total and exceptional exponent budgets imply the final bound. -/
theorem oddPartSizeBudgetOfSumBound {L B S exceptional : ℕ}
    (hS : 4 * S ≤ B + 8 * L ^ 2) (hB : B ≤ 6 * L + S + exceptional)
    (hexceptional : 2 * exceptional ≤ B + 2 * L ^ 2 + 4 * L + 4) :
    B ≤ 12 * L ^ 2 + 32 * L + 8 := by
  omega

/-- The combined budget in terms of the local exponent inequalities. -/
theorem oddPartSizeBudget {ι : Type*} (s : Finset ι) (a w : ι → ℕ)
    {L B exceptional : ℕ} (hL : 0 < L) (hcard : s.card ≤ L)
    (hw : (∑ i ∈ s, w i) ≤ L)
    (hlocal : ∀ i ∈ s, a i ^ 2 ≤ L * a i + B * w i)
    (hB : B ≤ 6 * L + (∑ i ∈ s, a i) + exceptional)
    (hexceptional : 2 * exceptional ≤ B + 2 * L ^ 2 + 4 * L + 4) :
    B ≤ 12 * L ^ 2 + 32 * L + 8 :=
  oddPartSizeBudgetOfSumBound (fourSumLeOfLocalSquareBudget s a w hL hcard hw hlocal)
    hB hexceptional

end OddWeird
