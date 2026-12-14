import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Nat.ModEq

namespace OddWeird

private theorem modEqSmallOrLarge {m x y : ℕ} (hy : 0 < y) (hym : y < m)
    (hmod : x ≡ y [MOD m]) (hne : x ≠ y) : m + 1 ≤ x := by
  by_contra! hx
  change x % m = y % m at hmod
  rw [Nat.mod_eq_of_lt hym] at hmod
  by_cases hxm : x < m
  · exact hne ((Nat.mod_eq_of_lt hxm).symm.trans hmod)
  · have heq : x = m := by omega
    rw [heq, Nat.mod_self] at hmod
    omega

private theorem mulTwoPowNeOdd {x y j : ℕ} (hj : 0 < j) (hy : Odd y) :
    x * 2 ^ j ≠ y := by
  intro he
  have hpow : (2 : ℕ) ^ j = 2 ^ (j - 1) * 2 := by
    conv => lhs; rw [show j = (j - 1) + 1 by omega]
    rw [pow_succ]
  rw [hpow, ← Nat.mul_assoc] at he
  obtain ⟨k, hk⟩ := hy
  omega

/-- The complementary shift inverts a binary rotation modulo the Mersenne modulus. -/
theorem mersenneInverseRotation {a j t u : ℕ} (hj : j ≤ a)
    (hmod : t * 2 ^ j ≡ u [MOD 2 ^ a - 1]) :
    u * 2 ^ (a - j) ≡ t [MOD 2 ^ a - 1] := by
  have hperiod : 2 ^ a ≡ 1 [MOD 2 ^ a - 1] :=
    Nat.modEq_sub Nat.one_le_two_pow
  have hshift := hmod.mul_right (2 ^ (a - j))
  rw [Nat.mul_assoc, ← pow_add, Nat.add_sub_of_le hj] at hshift
  exact hshift.symm.trans (by simpa only [mul_one] using hperiod.mul_left t)

/-- Distinct odd values related by a binary rotation modulo the Mersenne
modulus have product at least the power of two if the output is reduced. -/
theorem twoPowLeMulOfMersenneRotation {a j t u : ℕ} (hj : j < a)
    (ht : Odd t) (hu : Odd u) (hul : u < 2 ^ a - 1) (hne : t ≠ u)
    (hmod : t * 2 ^ j ≡ u [MOD 2 ^ a - 1]) : 2 ^ a ≤ t * u := by
  have hup : 0 < u := by
    obtain ⟨k, hk⟩ := hu
    omega
  have hp := Nat.two_pow_pos a
  by_cases htl : t < 2 ^ a - 1
  · have htp : 0 < t := by
      obtain ⟨k, hk⟩ := ht
      omega
    have hjp : 0 < j := by
      by_contra! h
      have hz : j = 0 := by omega
      have hc : t ≡ u [MOD 2 ^ a - 1] := by simpa [hz] using hmod
      change t % (2 ^ a - 1) = u % (2 ^ a - 1) at hc
      rw [Nat.mod_eq_of_lt htl, Nat.mod_eq_of_lt hul] at hc
      exact hne hc
    have hleft := modEqSmallOrLarge hup hul hmod (mulTwoPowNeOdd hjp hu)
    have hright := modEqSmallOrLarge htp htl (mersenneInverseRotation hj.le hmod)
      (mulTwoPowNeOdd (by omega : 0 < a - j) ht)
    have hmargin : 2 ^ a ≤ 2 ^ a - 1 + 1 := by omega
    have hmul : 2 ^ a * 2 ^ a ≤ (t * u) * 2 ^ a := calc
      _ ≤ (t * 2 ^ j) * (u * 2 ^ (a - j)) :=
        Nat.mul_le_mul (hmargin.trans hleft) (hmargin.trans hright)
      _ = (t * u) * (2 ^ j * 2 ^ (a - j)) := by ac_rfl
      _ = _ := by rw [← pow_add, Nat.add_sub_of_le hj.le]
    exact Nat.le_of_mul_le_mul_right hmul hp
  · have htm : t ≠ 2 ^ a - 1 := by
      intro he
      have hdvd : 2 ^ a - 1 ∣ t * 2 ^ j := by
        rw [he]
        exact dvd_mul_right _ _
      have hu0 := (Nat.modEq_zero_iff_dvd.mpr hdvd).symm.trans hmod
      have hle := Nat.le_of_dvd hup (Nat.modEq_zero_iff_dvd.mp hu0.symm)
      omega
    calc
      2 ^ a ≤ t := by omega
      _ ≤ t * u := by simpa using Nat.mul_le_mul_left t (show 1 ≤ u by omega)

/-- Multiplying by the remaining power of two and the scale inverts the shift. -/
theorem scaledMersenneInverseRotation {a c j t u : ℕ} (hc : 0 < c) (hj : j ≤ a)
    (hmod : t * 2 ^ j ≡ u [MOD c * 2 ^ a - 1]) :
    u * c * 2 ^ (a - j) ≡ t [MOD c * 2 ^ a - 1] := by
  have hperiod : c * 2 ^ a ≡ 1 [MOD c * 2 ^ a - 1] :=
    Nat.modEq_sub (Nat.mul_pos hc (Nat.two_pow_pos a))
  have hshift := hmod.mul_right (c * 2 ^ (a - j))
  have hweight : (t * 2 ^ j) * (c * 2 ^ (a - j)) = t * (c * 2 ^ a) := calc
    _ = t * (c * (2 ^ j * 2 ^ (a - j))) := by ac_rfl
    _ = _ := by rw [← pow_add, Nat.add_sub_of_le hj]
  rw [hweight] at hshift
  simpa only [Nat.mul_assoc, mul_one] using hshift.symm.trans (hperiod.mul_left t)

/-- Two odd reduced residues related by a nonzero shift before the endpoint
have product at least the scaled power of two. -/
theorem scaledTwoPowLeMulOfMersenneRotation {a c j t u : ℕ}
    (hc : 0 < c) (hjp : 0 < j) (hj : j < a) (ht : Odd t) (hu : Odd u)
    (htl : t < c * 2 ^ a - 1) (hul : u < c * 2 ^ a - 1)
    (hmod : t * 2 ^ j ≡ u [MOD c * 2 ^ a - 1]) : c * 2 ^ a ≤ t * u := by
  have htp : 0 < t := by
    obtain ⟨k, hk⟩ := ht
    omega
  have hup : 0 < u := by
    obtain ⟨k, hk⟩ := hu
    omega
  have hp := Nat.mul_pos hc (Nat.two_pow_pos a)
  have hleft := modEqSmallOrLarge hup hul hmod (mulTwoPowNeOdd hjp hu)
  have hright := modEqSmallOrLarge htp htl (scaledMersenneInverseRotation hc hj.le hmod)
    (mulTwoPowNeOdd (by omega : 0 < a - j) ht)
  have hmargin : c * 2 ^ a ≤ c * 2 ^ a - 1 + 1 := by omega
  have hmul : (c * 2 ^ a) * (c * 2 ^ a) ≤ (t * u) * (c * 2 ^ a) := calc
    _ ≤ (t * 2 ^ j) * (u * c * 2 ^ (a - j)) :=
      Nat.mul_le_mul (hmargin.trans hleft) (hmargin.trans hright)
    _ = (t * u) * (c * (2 ^ j * 2 ^ (a - j))) := by ac_rfl
    _ = _ := by rw [← pow_add, Nat.add_sub_of_le hj.le]
  exact Nat.le_of_mul_le_mul_right hmul hp

end OddWeird
