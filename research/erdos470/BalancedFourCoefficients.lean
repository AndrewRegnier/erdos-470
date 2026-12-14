import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases

namespace OddWeird

private theorem consecutive_nonneg (w : ℤ) : 0 ≤ w * (w + 1) := by
  by_cases h : 0 ≤ w
  · exact mul_nonneg h (by omega)
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

private theorem far_offset_unit {w b : ℤ} (h : w * (w + 1) ≤ 84)
    (hb : 0 ≤ b ∧ b ≤ 1)
    (hr : ∀ d ∈ ([2, 3, 5, 7] : List ℤ), (w + b) % d ≠ 0) :
    w + b = -1 ∨ w + b = 1 := by
  have hlo : -9 ≤ w := by
    by_contra! hn
    nlinarith only [h, mul_nonneg (show 0 ≤ 9 - w by omega) (show 0 ≤ -10 - w by omega)]
  have hhi : w ≤ 8 := by
    by_contra! hn
    nlinarith only [h, mul_nonneg (show 0 ≤ w - 9 by omega) (show 0 ≤ w + 10 by omega)]
  obtain ⟨c, hc⟩ : ∃ c : ℤ, c = w + b := ⟨_, rfl⟩
  rw [← hc] at hr ⊢
  have l : -9 ≤ c := by omega
  have u : c ≤ 9 := by omega
  have h2 := hr 2 (by decide)
  have h3 := hr 3 (by decide)
  have h5 := hr 5 (by decide)
  have h7 := hr 7 (by decide)
  interval_cases c <;> norm_num at *

/-- At slopes (1,1,2,2), the normalized quadratic and cubic coefficients
cannot both vanish. The offsets at slope two avoid 2,3,5,7, and each
exponent equal to two costs at most its reciprocal-cube weight. -/
theorem balancedFourCoefficientsNonzero {v w x y b c penalty : ℤ}
    (hb : 0 ≤ b ∧ b ≤ 1) (hc : 0 ≤ c ∧ c ≤ 1)
    (hxy : x + b < y + c)
    (hx : ∀ d ∈ ([2, 3, 5, 7] : List ℤ), (x + b) % d ≠ 0)
    (hy : ∀ d ∈ ([2, 3, 5, 7] : List ℤ), (y + c) % d ≠ 0)
    (hp : penalty ≤ 18) :
    -(4*v + 4*w + x + y) ≠ 23 ∨
    8*(v*(v+1)) + 8*(w*(w+1)) + x*(x+1) + y*(y+1) - penalty ≠ 66 := by
  by_contra! h
  have hv := consecutive_nonneg v
  have hw := consecutive_nonneg w
  have hxn := consecutive_nonneg x
  have hyn := consecutive_nonneg y
  have hx' := far_offset_unit (w := x) (by omega) hb hx
  have hy' := far_offset_unit (w := y) (by omega) hc hy
  omega

end OddWeird
