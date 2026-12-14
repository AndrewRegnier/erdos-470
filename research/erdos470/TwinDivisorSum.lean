import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Zify
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Nat.ModEq

namespace OddWeird

/-- Two necessary arithmetic identities for a twin-prime core force a
square root of the second discriminant modulo every divisor of its sum. -/
theorem twinDivisorSumSquare {k p x S : ℕ}
    (hroot : 6 * x ^ 2 + k = k * (p + 2) ^ 2 + 4 * (p + 2) + 2)
    (hsum : 3 * S + 8 + k * (2 * p + 3) = 6 * x ^ 2) :
    (k * (p + 1) + 2) ^ 2 = 3 * k * S + (k ^ 2 + 2 * k + 4) := by
  zify at hroot hsum ⊢
  linear_combination -(k : ℤ) * hroot - (k : ℤ) * hsum

theorem twinDivisorSumMod {k p x S t : ℕ}
    (hroot : 6 * x ^ 2 + k = k * (p + 2) ^ 2 + 4 * (p + 2) + 2)
    (hsum : 3 * S + 8 + k * (2 * p + 3) = 6 * x ^ 2) (ht : t ∣ S) :
    (k * (p + 1) + 2) ^ 2 ≡ k ^ 2 + 2 * k + 4 [MOD t] := by
  rw [twinDivisorSumSquare hroot hsum]
  simpa using (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_right ht (3 * k))).add_right
    (k ^ 2 + 2 * k + 4)

/-- At a divisor of S one can keep the square variable x, giving a quartic
residue condition even at primes that split the quadratic discriminant. -/
theorem twinDivisorSumQuarticMod {k p x S t : ℕ}
    (hroot : 6 * x ^ 2 + k = k * (p + 2) ^ 2 + 4 * (p + 2) + 2)
    (hsum : 3 * S + 8 + k * (2 * p + 3) = 6 * x ^ 2) (ht : t ∣ S) :
    (6 * (x : ℤ) ^ 2 - (k + 4)) ^ 2 ≡ 4 * ((k : ℤ) ^ 2 + 2 * k + 4) [ZMOD t] := by
  have hdisc := twinDivisorSumSquare hroot hsum
  zify at hsum hdisc
  have hlin : 6 * (x : ℤ) ^ 2 - (k + 4) = 3 * S + 2 * (k * ((p : ℤ) + 1) + 2) := by
    linear_combination -hsum
  rw [hlin, Int.modEq_iff_dvd]
  obtain ⟨b, hb⟩ := ht
  refine ⟨-3 * (b : ℤ) * (3 * S + 4 * (k * ((p : ℤ) + 1) + 2) + 4 * k), ?_⟩
  have hsb : (S : ℤ) = t * (b : ℤ) := by exact_mod_cast hb
  linear_combination -4 * hdisc -
    (3 * (3 * (S : ℤ) + 4 * (k * ((p : ℤ) + 1) + 2) + 4 * k)) * hsb

end OddWeird
