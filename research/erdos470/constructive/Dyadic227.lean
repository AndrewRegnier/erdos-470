import Sieve226
import Mathlib.Tactic.FieldSimp
namespace Dyadic227

theorem budget (n : ℕ) (h : ℕ → ℚ) (U V : ℚ) (hu : 0 ≤ U) (hv : 0 ≤ V)
    (cap : ∀ i < n, h i ≤ U + 2^i * V) :
    (∑ i ∈ Finset.range n, h i / 4^i) ≤ 2*(U+V) := by
  have aux : (∑ i ∈ Finset.range n, h i / 4^i) + 2*(U+V)/2^n ≤ 2*(U+V) := by
    induction n with
    | zero => simp
    | succ n ih =>
      specialize ih (fun i hi => cap i (by omega))
      have hn : h n ≤ 2^n*(U+V) := by
        refine (cap n (by omega)).trans ?_
        rw [mul_add]
        gcongr
        exact le_mul_of_one_le_left hu (one_le_pow₀ (by norm_num))
      rw [Finset.sum_range_succ, pow_succ]
      calc
        _ ≤ (∑ i ∈ Finset.range n, h i / 4^i) + 2^n*(U+V)/4^n +
            2*(U+V)/(2^n*2) := by gcongr
        _ = (∑ i ∈ Finset.range n, h i / 4^i) + 2*(U+V)/2^n := by rw [show (4:ℚ)^n = (2^n)^2 by rw [←pow_mul, mul_comm, pow_mul]; norm_num]; field_simp; ring
        _ ≤ _ := ih
  exact (le_add_of_nonneg_right (by positivity)).trans aux

theorem charge {D m p Y k S A : ℚ} (hm : 0 < m) (hp : 0 < p) (hy : 0 < Y)
    (mass : D < 2*m*(S/p+k/Y)) (cap : S ≤ A) (large : 4*m*A ≤ D*p) :
    D*Y < 4*m*k := by
  field_simp at mass
  apply lt_of_mul_lt_mul_left _ hp.le
  nlinarith [mul_le_mul_of_nonneg_right (show 4*m*S ≤ D*p by
    exact le_trans (by gcongr) large) hy.le, mul_lt_mul_of_pos_right (show (0:ℚ) < 1 by norm_num) hp]
end Dyadic227
