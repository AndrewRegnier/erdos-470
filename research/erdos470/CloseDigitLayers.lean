import DivisorIntervals
import Mathlib.Tactic.Ring

namespace OddWeird

private theorem closeDigitLayer {P H W t z : ℕ} (hH : H ≤ W + 1) (ht : t ≤ W)
    (hzlo : P * t ≤ z) (hzhi : z ≤ (P + H) * t + W) :
    ∃ u v w : ℕ, u ≤ W ∧ v ≤ W ∧ w ≤ W ∧ z = u + P * v + (P + H) * w := by
  rw [Nat.add_mul] at hzhi
  obtain ⟨u, w, _, hu, _, hw, he⟩ :=
    intervalPlusMultiple (lo := 0) (hi := W) (a := 0) (b := t) (q := H)
      (e := z - P * t) (Nat.zero_le t) (by omega) (by simp) (by omega)
  have hv : t - w ≤ W := by omega
  have hcombine : P * (t - w) + P * w = P * t := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hw]
  refine ⟨u, t - w, w, hu, hv, hw.trans ht, ?_⟩
  rw [Nat.add_mul]
  omega

private theorem closeDigitLower {P H W J t z : ℕ} (hH : H ≤ W + 1)
    (hP : P ≤ W + 1 + H * J) (hJt : J ≤ t) (ht : t ≤ W)
    (hzlo : P * J ≤ z) (hzhi : z ≤ (P + H) * t + W) :
    ∃ u v w : ℕ, u ≤ W ∧ v ≤ W ∧ w ≤ W ∧ z = u + P * v + (P + H) * w := by
  induction t, hJt using Nat.le_induction with
  | base => exact closeDigitLayer hH ht hzlo hzhi
  | succ t hJt ih =>
    by_cases h : z ≤ (P + H) * t + W
    · exact ih (by omega) h
    · have hconnect := Nat.mul_le_mul_left H hJt
      rw [Nat.add_mul] at h
      apply closeDigitLayer hH ht _ hzhi
      rw [Nat.mul_succ]
      omega

/-- Two nearby weights and a unit digit cover the interval obtained by removing
`P * J` from both ends of the full sum, when the layers from total digit `J`
onward overlap. -/
theorem closeDigitLayersCover {P H W J z : ℕ} (hH : H ≤ W + 1) (hJ : J ≤ W)
    (hP : P ≤ W + 1 + H * J) (hzlo : P * J ≤ z)
    (hzhi : z ≤ W * (1 + 2 * P + H) - P * J) :
    ∃ u v w : ℕ, u ≤ W ∧ v ≤ W ∧ w ≤ W ∧ z = u + P * v + (P + H) * w := by
  by_cases h : z ≤ (P + H) * W + W
  · exact closeDigitLower hH hP hJ le_rfl hzlo h
  · let T := W * (1 + 2 * P + H)
    have hT : T = W + P * W + (P + H) * W := by dsimp [T]; ring
    have hJW := Nat.mul_le_mul_left P hJ
    have hPW : P * W ≤ (P + H) * W := Nat.mul_le_mul_right W (by omega)
    have hzhi' : z ≤ T - P * J := hzhi
    have hrlo : P * J ≤ T - z := by omega
    have hrhi : T - z ≤ (P + H) * W + W := by omega
    obtain ⟨u, v, w, hu, hv, hw, he⟩ := closeDigitLower hH hP hJ le_rfl hrlo hrhi
    have hv' : P * (W - v) + P * v = P * W := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hv]
    have hw' : (P + H) * (W - w) + (P + H) * w = (P + H) * W := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hw]
    exact ⟨W - u, W - v, W - w, by omega, by omega, by omega, by omega⟩

/-- The same interval decomposition for an integer target. The three digits
are natural numbers. -/
theorem closeDigitLayersCoverInt {P H W J : ℕ} {z : ℤ} (hH : H ≤ W + 1)
    (hJ : J ≤ W) (hP : P ≤ W + 1 + H * J) (hzlo : (P : ℤ) * J ≤ z)
    (hzhi : z ≤ (W : ℤ) * (1 + 2 * P + H) - (P : ℤ) * J) :
    ∃ u v w : ℕ, u ≤ W ∧ v ≤ W ∧ w ≤ W ∧
      z = (u : ℤ) + (P : ℤ) * v + ((P : ℤ) + H) * w := by
  have hz : 0 ≤ z := (mul_nonneg (Int.natCast_nonneg P) (Int.natCast_nonneg J)).trans hzlo
  lift z to ℕ using hz
  have hzlo' : P * J ≤ z := by exact_mod_cast hzlo
  have hzhi' : z + P * J ≤ W * (1 + 2 * P + H) := by
    exact_mod_cast (show (z : ℤ) + (P : ℤ) * J ≤ (W : ℤ) * (1 + 2 * P + H) by omega)
  obtain ⟨u, v, w, hu, hv, hw, he⟩ := closeDigitLayersCover hH hJ hP hzlo' (by omega)
  exact ⟨u, v, w, hu, hv, hw, by exact_mod_cast he⟩

end OddWeird
