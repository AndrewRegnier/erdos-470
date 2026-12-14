import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.ModEq

namespace OddWeird

/-- At a divisor base where the pure local cost is j, the other part of the
divisor sum and the excess have the same j-th power modulo that base. -/
theorem pureCost_modEq {p c r e B j : ℕ}
    (hlocal : (r : ZMod p) ^ j = 1)
    (hglobal : (c : ZMod p) * (r : ZMod p) ^ B = (e : ZMod p)) :
    (c : ZMod p) ^ j = (e : ZMod p) ^ j := by
  rw [← hglobal, mul_pow, pow_right_comm (r : ZMod p) B j, hlocal, one_pow, mul_one]

/-- This form provides the integer factor used to count distinct bases at a cost. -/
theorem pureCost_dvd {p c r e B j : ℕ}
    (hlocal : (r : ZMod p) ^ j = 1)
    (hglobal : (c : ZMod p) * (r : ZMod p) ^ B = (e : ZMod p)) :
    (p : ℤ) ∣ (c : ℤ)^j - (e : ℤ)^j := by
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  push_cast
  exact sub_eq_zero.mpr (pureCost_modEq hlocal hglobal)

/-- If the product of the smaller-prime bases consists solely of cost-one
bases, it divides half the predecessor. The mixed local equation then forces
the smaller divisor-sum prime to be five. -/
theorem mixedCheapProduct_forces_five {P q : ℕ} (hP : 0 < P) (hq : 2 < q)
    (hsize : 2 * P ∣ q - 1) (hproduct : q ∣ 3 * P + 2) : q = 5 := by
  have hle : 2 * P ≤ q - 1 := Nat.le_of_dvd (by omega) hsize
  obtain ⟨k, hk⟩ := hproduct
  have hkpos : k ≠ 0 := by rintro rfl; simp at hk
  have hklt : k < 2 := by
    by_contra! h
    have := Nat.mul_le_mul_left q h
    omega
  have hkone : k = 1 := by omega
  rw [hkone, Nat.mul_one] at hk
  have hd : P ∣ q - 1 := (dvd_mul_left P 2).trans hsize
  have hd' : P ∣ 3 * P + 1 := by convert hd using 1 <;> omega
  have hdiv : P ∣ 1 := (Nat.dvd_add_right (dvd_mul_left P 3)).mp hd'
  have := Nat.dvd_one.mp hdiv
  omega

end OddWeird
