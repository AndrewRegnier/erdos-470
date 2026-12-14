import ClosePrimeSpread
import Mathlib.Tactic.LinearCombination

namespace OddWeird

/-- Linear coefficient for four offsets `0, c₁, c₂, H` and exponent flags `bᵢ`. -/
def closeSpreadB (c₁ c₂ H b₀ b₁ b₂ b₃ : ℤ) : ℤ :=
  6 + b₀ + (b₁ - c₁) + (b₂ - c₂) + (b₃ - H)

/-- Quadratic coefficient, with `gᵢ` indicating exponents at least three. -/
def closeSpreadC (c₁ c₂ H b₀ b₁ b₂ b₃ g₀ g₁ g₂ g₃ : ℤ) : ℤ :=
  4 + 3 * (b₀ + (b₁ - c₁) + (b₂ - c₂) + (b₃ - H)) +
    g₀ + (c₁ ^ 2 - 2 * b₁ * c₁ + g₁) + (c₂ ^ 2 - 2 * b₂ * c₂ + g₂) +
    (H ^ 2 - 2 * b₃ * H + g₃)

private theorem flagSquare {b : ℤ} (h : 0 ≤ b ∧ b ≤ 1) : b ^ 2 = b := by
  have hb : b = 0 ∨ b = 1 := by omega
  rcases hb with rfl | rfl <;> decide

/-- The coefficient difference is the pairwise variance of the shifted
offsets, minus the flag correction and the constant twenty. -/
theorem closeSpreadVarianceIdentity {c₁ c₂ H b₀ b₁ b₂ b₃ g₀ g₁ g₂ g₃ : ℤ}
    (hb₀ : 0 ≤ b₀ ∧ b₀ ≤ 1) (hb₁ : 0 ≤ b₁ ∧ b₁ ≤ 1)
    (hb₂ : 0 ≤ b₂ ∧ b₂ ≤ 1) (hb₃ : 0 ≤ b₃ ∧ b₃ ≤ 1) :
    let d₀ := -b₀
    let d₁ := c₁ - b₁
    let d₂ := c₂ - b₂
    let d₃ := H - b₃
    4 * closeSpreadC c₁ c₂ H b₀ b₁ b₂ b₃ g₀ g₁ g₂ g₃ -
        closeSpreadB c₁ c₂ H b₀ b₁ b₂ b₃ ^ 2 =
      (d₁ - d₀) ^ 2 + (d₂ - d₀) ^ 2 + (d₃ - d₀) ^ 2 +
        (d₂ - d₁) ^ 2 + (d₃ - d₁) ^ 2 + (d₃ - d₂) ^ 2 -
        20 - 4 * ((b₀ - g₀) + (b₁ - g₁) + (b₂ - g₂) + (b₃ - g₃)) := by
  dsimp only [closeSpreadB, closeSpreadC]
  linear_combination -4 * flagSquare hb₀ - 4 * flagSquare hb₁ -
    4 * flagSquare hb₂ - 4 * flagSquare hb₃

/-- The integer variance bound needs only the endpoint width at least six.
Its denominator is cleared so the statement uses exact integer arithmetic. -/
theorem closeSpreadVarianceBoundOfWidth {c₁ c₂ H b₀ b₁ b₂ b₃ g₀ g₁ g₂ g₃ : ℤ}
    (hH : 6 ≤ H) (hb₀ : 0 ≤ b₀ ∧ b₀ ≤ 1) (hb₁ : 0 ≤ b₁ ∧ b₁ ≤ 1)
    (hb₂ : 0 ≤ b₂ ∧ b₂ ≤ 1) (hb₃ : 0 ≤ b₃ ∧ b₃ ≤ 1)
    (hg₀ : 0 ≤ g₀) (hg₁ : 0 ≤ g₁) (hg₂ : 0 ≤ g₂) (hg₃ : 0 ≤ g₃) :
    (H + 1) ^ 2 ≤ 4 * (4 * closeSpreadC c₁ c₂ H b₀ b₁ b₂ b₃ g₀ g₁ g₂ g₃ -
      closeSpreadB c₁ c₂ H b₀ b₁ b₂ b₃ ^ 2) := by
  have hdist : H - 1 ≤ (H - b₃) - (-b₀) := by omega
  have hsq : (H - 1) ^ 2 ≤ ((H - b₃) - (-b₀)) ^ 2 :=
    pow_le_pow_left₀ (by omega) hdist 2
  have hspread := fourOffsetsSpread (-b₀) (c₁ - b₁) (c₂ - b₂) (H - b₃)
  have hc : (b₀ - g₀) + (b₁ - g₁) + (b₂ - g₂) + (b₃ - g₃) ≤ 4 := by omega
  have hbase : (H + 1) ^ 2 ≤ 4 * (2 * (H - 1) ^ 2 - 36) := by
    nlinarith only [sq_nonneg (H - 6), show 0 ≤ H - 6 by omega]
  rw [closeSpreadVarianceIdentity hb₀ hb₁ hb₂ hb₃]
  nlinarith only [hspread, hsq, hc, hbase]

/-- Four increasing even offsets beginning at zero satisfy the variance bound. -/
theorem closeSpreadVarianceBound {c₁ c₂ H b₀ b₁ b₂ b₃ g₀ g₁ g₂ g₃ : ℤ}
    (h₁ : 0 < c₁) (h₂ : c₁ < c₂) (h₃ : c₂ < H)
    (he₁ : Even c₁) (he₂ : Even c₂) (he₃ : Even H)
    (hb₀ : 0 ≤ b₀ ∧ b₀ ≤ 1) (hb₁ : 0 ≤ b₁ ∧ b₁ ≤ 1)
    (hb₂ : 0 ≤ b₂ ∧ b₂ ≤ 1) (hb₃ : 0 ≤ b₃ ∧ b₃ ≤ 1)
    (hg₀ : 0 ≤ g₀) (hg₁ : 0 ≤ g₁) (hg₂ : 0 ≤ g₂) (hg₃ : 0 ≤ g₃) :
    (H + 1) ^ 2 ≤ 4 * (4 * closeSpreadC c₁ c₂ H b₀ b₁ b₂ b₃ g₀ g₁ g₂ g₃ -
      closeSpreadB c₁ c₂ H b₀ b₁ b₂ b₃ ^ 2) := by
  obtain ⟨j₁, hj₁⟩ := he₁
  obtain ⟨j₂, hj₂⟩ := he₂
  obtain ⟨j₃, hj₃⟩ := he₃
  exact closeSpreadVarianceBoundOfWidth (by omega) hb₀ hb₁ hb₂ hb₃ hg₀ hg₁ hg₂ hg₃

end OddWeird
