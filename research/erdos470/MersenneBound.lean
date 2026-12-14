import Mathlib.Data.Nat.ModEq

namespace OddWeird

/-- A modulus of the form `2^b - 1` cannot divide the sum of two positive
binary blocks of total width less than `b`, even after shifting one block. -/
theorem mersenneExponentLe {h c A C b t : ℕ}
    (hh : 0 < h) (hc : 0 < c) (hb : 0 < b)
    (hA : h < 2 ^ A) (hC : c < 2 ^ C)
    (hdvd : 2 ^ b - 1 ∣ h * 2 ^ t + c) : b ≤ A + C := by
  by_contra! hlarge
  let r := t % b
  have hr : r < b := Nat.mod_lt _ hb
  have hperiod : 2 ^ b ≡ 1 [MOD 2 ^ b - 1] := Nat.modEq_sub (Nat.one_le_two_pow)
  have hshift : 2 ^ t ≡ 2 ^ r [MOD 2 ^ b - 1] := by
    have hcongr := (hperiod.pow (t / b)).mul_left (2 ^ r)
    rw [← pow_mul, ← pow_add, Nat.mod_add_div, one_pow, mul_one] at hcongr
    exact hcongr
  have hreduced : h * 2 ^ r + c ≡ 0 [MOD 2 ^ b - 1] :=
    ((hshift.mul_left h).add_right c).symm.trans (Nat.modEq_zero_iff_dvd.mpr hdvd)
  have hsmall {x y i j : ℕ} (hxi : x < 2 ^ i) (hyj : y < 2 ^ j)
      (hib : i < b) (hjb : j < b) (hpos : 0 < x + y)
      (hmod : x + y ≡ 0 [MOD 2 ^ b - 1]) : False := by
    have hx := hxi.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2)
      (show i ≤ b - 1 by omega))
    have hy := hyj.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2)
      (show j ≤ b - 1 by omega))
    have hdouble : 2 ^ b = 2 ^ (b - 1) * 2 := by
      conv => lhs; rw [show b = (b - 1) + 1 by omega]
      rw [pow_succ]
    have hle := Nat.le_of_dvd hpos (Nat.modEq_zero_iff_dvd.mp hmod)
    omega
  by_cases hfit : A + r < b
  · have hprod : h * 2 ^ r < 2 ^ (A + r) := by
      rw [pow_add]
      exact Nat.mul_lt_mul_of_pos_right hA (Nat.two_pow_pos _)
    exact hsmall hprod hC hfit (by omega) (by omega) hreduced
  · let s := b - r
    have hrs : r + s = b := by dsimp [s]; omega
    have hsfits : C + s < b := by dsimp [s]; omega
    have hrotated : h + c * 2 ^ s ≡ 0 [MOD 2 ^ b - 1] := by
      have hmul := hperiod.mul_left h
      have hcongr := hreduced.mul_right (2 ^ s)
      rw [Nat.add_mul, Nat.mul_assoc, ← pow_add, hrs, zero_mul] at hcongr
      simpa only [mul_one] using (hmul.add_right (c * 2 ^ s)).symm.trans hcongr
    have hprod : c * 2 ^ s < 2 ^ (C + s) := by
      rw [pow_add]
      exact Nat.mul_lt_mul_of_pos_right hC (Nat.two_pow_pos _)
    exact hsmall hA hprod (by omega) hsfits (by omega) hrotated

end OddWeird
