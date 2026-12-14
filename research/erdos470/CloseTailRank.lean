import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace OddWeird

/-- The arbitrary-length tail coefficient identity, with both factorial
denominators cleared before stating the hypotheses over the integers. -/
theorem closeTailVarianceIdentity {r a S₂ h B C : ℤ}
    (hB : 2 * B = r * (r - 1) - 2 * a)
    (hC : 6 * C = r * (r - 1) * (r - 2) - 6 * (r - 1) * a + 6 * S₂ - 6 * h) :
    12 * (r * C - B ^ 2) =
      12 * (r * S₂ - a ^ 2) - r ^ 2 * (r ^ 2 - 1) - 12 * r * h := by
  have hBsq : 4 * B ^ 2 = (r * (r - 1) - 2 * a) ^ 2 := by
    calc
      4 * B ^ 2 = (2 * B) ^ 2 := by ring
      _ = _ := by rw [hB]
  linear_combination 2 * r * hC - 3 * hBsq

/-- Sum of squared differences over all unordered pairs of list positions. -/
def closeTailPairwiseSpread : List ℤ → ℤ
  | [] => 0
  | x :: xs => (xs.map fun y => (x - y) ^ 2).sum + closeTailPairwiseSpread xs

private theorem closeTailCrossSpread (x : ℤ) (d : List ℤ) :
    (d.map fun y => (x - y) ^ 2).sum =
      (d.length : ℤ) * x ^ 2 - 2 * x * d.sum + (d.map fun y => y ^ 2).sum := by
  induction d with
  | nil => simp
  | cons y ys ih =>
      simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.cast_succ, ih]
      ring

/-- Pairwise spread in terms of the length and first two power sums. -/
theorem closeTailPairwiseSpreadEq (d : List ℤ) :
    closeTailPairwiseSpread d = (d.length : ℤ) * (d.map fun y => y ^ 2).sum - d.sum ^ 2 := by
  induction d with
  | nil => simp [closeTailPairwiseSpread]
  | cons x xs ih =>
      simp only [closeTailPairwiseSpread, closeTailCrossSpread, ih, List.map_cons,
        List.sum_cons, List.length_cons, Nat.cast_succ]
      ring

/-- The arbitrary-length coefficient identity expressed by pairwise spread. -/
theorem closeTailListVarianceIdentity (d : List ℤ) (h B C : ℤ) :
    let r : ℤ := d.length
    let a := d.sum
    let S₂ := (d.map fun y => y ^ 2).sum
    2 * B = r * (r - 1) - 2 * a →
    6 * C = r * (r - 1) * (r - 2) - 6 * (r - 1) * a + 6 * S₂ - 6 * h →
    12 * (r * C - B ^ 2) =
      12 * closeTailPairwiseSpread d - r ^ 2 * (r ^ 2 - 1) - 12 * r * h := by
  dsimp only
  intro hB hC
  rw [closeTailPairwiseSpreadEq]
  exact closeTailVarianceIdentity hB hC

/-- The spacing bound gives strictly positive scaled variance for at least
four prime factors, even when every factor contributes a flag correction. -/
theorem closeTailSpreadPositive {r spread h : ℤ}
    (hr : 4 ≤ r) (hh : h ≤ r)
    (hspacing : r * (r - 1) * (2 * r ^ 2 - 2 * r - 1) ≤ 6 * spread) :
    0 < 12 * spread - r ^ 2 * (r ^ 2 - 1) - 12 * r * h := by
  have hr0 : 0 < r := by omega
  have hs : 0 ≤ r - 4 := sub_nonneg.mpr hr
  have hflags := mul_le_mul_of_nonneg_left hh hr0.le
  have hpoly : 0 < 3 * r ^ 3 - 8 * r ^ 2 - 9 * r + 2 := by
    calc
      0 < 3 * (r - 4) ^ 3 + 28 * (r - 4) ^ 2 + 71 * (r - 4) + 30 := by
        nlinarith only [pow_nonneg hs 3, sq_nonneg (r - 4), hs]
      _ = _ := by ring
  have hgap := mul_pos hr0 hpoly
  nlinarith only [hspacing, hflags, hgap]

end OddWeird
