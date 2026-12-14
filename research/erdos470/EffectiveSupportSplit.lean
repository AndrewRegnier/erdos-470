import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace OddWeird

private theorem rationalListProd_mem_unitInterval (factors : List ℚ)
    (h : ∀ a ∈ factors, 0 ≤ a ∧ a ≤ 1) : 0 ≤ factors.prod ∧ factors.prod ≤ 1 := by
  induction factors with
  | nil => simp
  | cons a factors ih =>
    obtain ⟨ha₀, ha₁⟩ := h a (by simp)
    obtain ⟨hf₀, hf₁⟩ := ih (fun b hb => h b (by simp [hb]))
    rw [List.prod_cons]
    exact ⟨mul_nonneg ha₀ hf₀, (mul_le_mul_of_nonneg_left hf₁ ha₀).trans (by simpa)⟩

/-- Paired rational factors in the unit interval have product error at most
the sum of the coordinate errors. -/
theorem abs_prod_sub_prod_le_sum_abs_sub (factors : List (ℚ × ℚ))
    (h : ∀ p ∈ factors, (0 ≤ p.1 ∧ p.1 ≤ 1) ∧ (0 ≤ p.2 ∧ p.2 ≤ 1)) :
    |(factors.map Prod.fst).prod - (factors.map Prod.snd).prod| ≤
      (factors.map fun p => |p.1 - p.2|).sum := by
  induction factors with
  | nil => simp
  | cons p factors ih =>
    obtain ⟨⟨hp₀, hp₁⟩, _⟩ := h p (by simp)
    have htail : ∀ q ∈ factors, (0 ≤ q.1 ∧ q.1 ≤ 1) ∧ (0 ≤ q.2 ∧ q.2 ≤ 1) :=
      fun q hq => h q (by simp [hq])
    obtain ⟨hg₀, hg₁⟩ := rationalListProd_mem_unitInterval (factors.map Prod.snd) (by
      intro b hb
      obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hb
      exact (htail q hq).2)
    simp only [List.map_cons, List.prod_cons, List.sum_cons]
    let f := (factors.map Prod.fst).prod
    let g := (factors.map Prod.snd).prod
    change |p.1 * f - p.2 * g| ≤ _
    have hsplit : p.1 * f - p.2 * g = (p.1 - p.2) * g + p.1 * (f - g) := by ring
    rw [hsplit]
    calc
      _ ≤ |(p.1 - p.2) * g| + |p.1 * (f - g)| := abs_add_le _ _
      _ = |p.1 - p.2| * g + p.1 * |f - g| := by
        rw [abs_mul, abs_mul, abs_of_nonneg hg₀, abs_of_nonneg hp₀]
      _ ≤ |p.1 - p.2| + (factors.map fun q => |q.1 - q.2|).sum := by
        apply add_le_add
        · simpa only [mul_one] using mul_le_mul_of_nonneg_left hg₁ (abs_nonneg (p.1 - p.2))
        · calc
            p.1 * |f - g| ≤ |f - g| := by
              simpa only [one_mul] using mul_le_mul_of_nonneg_right hp₁ (abs_nonneg (f - g))
            _ ≤ _ := ih htail

/-- A rational baseline with positive denominator is separated from one half
by at least the reciprocal of twice that denominator, unless it equals one half. -/
theorem rational_half_gap_of_cross_ne {Bnum Bden : ℕ} (hden : 0 < Bden)
    (hne : 2 * Bnum ≠ Bden) :
    1 / (2 * (Bden : ℚ)) ≤ |(Bnum : ℚ) / Bden - 1 / 2| := by
  have hdenQ : 0 < (Bden : ℚ) := by exact_mod_cast hden
  have hpos : 0 < 2 * (Bden : ℚ) := mul_pos (by norm_num) hdenQ
  have hcross : (2 : ℤ) * Bnum - Bden ≠ 0 := by
    intro he
    apply hne
    exact_mod_cast (sub_eq_zero.mp he)
  have habs : (1 : ℚ) ≤ |2 * (Bnum : ℚ) - Bden| := by
    exact_mod_cast Int.one_le_abs hcross
  have hrearrange :
      (Bnum : ℚ) / Bden - 1 / 2 = (2 * (Bnum : ℚ) - Bden) / (2 * (Bden : ℚ)) := by
    field_simp
  rw [hrearrange, abs_div, abs_of_pos hpos]
  exact (div_le_div_iff_of_pos_right hpos).mpr habs

/-- A baseline distinct from one half and within `(r+1)/T` of one half
bounds the positive branch parameter `T` by `2 Bden (r+1)`. -/
theorem support_split_bound {Bnum Bden r T : ℕ} (hden : 0 < Bden) (hT : 0 < T)
    (hne : 2 * Bnum ≠ Bden)
    (hclose : |(Bnum : ℚ) / Bden - 1 / 2| ≤ ((r : ℚ) + 1) / T) :
    T ≤ 2 * Bden * (r + 1) := by
  have hdenQ : 0 < (Bden : ℚ) := by exact_mod_cast hden
  have hTQ : 0 < (T : ℚ) := by exact_mod_cast hT
  have hbound := (div_le_div_iff₀ (mul_pos (by norm_num) hdenQ) hTQ).mp
    ((rational_half_gap_of_cross_ne hden hne).trans hclose)
  rw [one_mul, mul_comm ((r : ℚ) + 1)] at hbound
  exact_mod_cast hbound

/-- The actual inverse index may mediate between the baseline and one half.
The factor approximation and its final error contribute `r/T` and `1/T`. -/
theorem support_split_bound_of_inverse_index {Bnum Bden r T : ℕ} {actual : ℚ}
    (hden : 0 < Bden) (hT : 0 < T) (hne : 2 * Bnum ≠ Bden)
    (hbaseline : |(Bnum : ℚ) / Bden - actual| ≤ (r : ℚ) / T)
    (hactual : |actual - 1 / 2| ≤ 1 / (T : ℚ)) :
    T ≤ 2 * Bden * (r + 1) := by
  apply support_split_bound hden hT hne
  rw [show (Bnum : ℚ) / Bden - 1 / 2 =
    ((Bnum : ℚ) / Bden - actual) + (actual - 1 / 2) by ring]
  exact (abs_add_le _ _).trans (by simpa only [add_div] using add_le_add hbaseline hactual)

end OddWeird
