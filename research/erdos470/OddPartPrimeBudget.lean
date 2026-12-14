import MersenneRotation

namespace OddWeird

/-- Reduce a shift modulo the dyadic length of the modulus. A small odd
residue can avoid the product bound only at an exact zero shift. -/
theorem oddPartPrimeBoundOrExactOfModEq {p c a t d B : ℕ}
    (hp : p + 1 = c * 2 ^ a) (ha : 0 < a) (hc : Odd c) (ht : Odd t) (hd : Odd d)
    (hmod : t * 2 ^ B ≡ d [MOD p]) :
    p ≤ t * d * c ^ (B / a) ∨ B % a = 0 ∧ t = d * c ^ (B / a) := by
  let q := B / a
  let j := B % a
  let u := d * c ^ q
  have hj : j < a := Nat.mod_lt _ ha
  have hrepr : j + a * q = B := Nat.mod_add_div B a
  have hperiod : c * 2 ^ a ≡ 1 [MOD p] := by
    rw [← hp]
    simp [Nat.ModEq]
  have hperiodPow : (c * 2 ^ a) ^ q ≡ 1 [MOD p] := by
    simpa using hperiod.pow q
  have hweight : (t * 2 ^ B) * c ^ q = (t * 2 ^ j) * (c * 2 ^ a) ^ q := calc
    _ = (t * 2 ^ j * 2 ^ (a * q)) * c ^ q := by
      rw [← hrepr, pow_add]
      simp only [Nat.mul_assoc]
    _ = _ := by
      rw [pow_mul, mul_pow]
      simp only [Nat.mul_assoc]
      rw [Nat.mul_comm (((2 : ℕ) ^ a) ^ q) (c ^ q)]
  have hshift := hmod.mul_right (c ^ q)
  rw [hweight] at hshift
  have hsmall : t * 2 ^ j ≡ u [MOD p] := by
    simpa only [mul_one, u] using (hperiodPow.mul_left (t * 2 ^ j)).symm.trans hshift
  have hu : Odd u := hd.mul (hc.pow)
  have htpos : 0 < t := by
    obtain ⟨k, hk⟩ := ht
    omega
  have hupos : 0 < u := by
    obtain ⟨k, hk⟩ := hu
    omega
  rw [Nat.mul_assoc]
  change p ≤ t * u ∨ j = 0 ∧ t = u
  by_cases htl : t < p
  · by_cases hul : u < p
    · by_cases hj0 : j = 0
      · refine Or.inr ⟨hj0, ?_⟩
        have he : t ≡ u [MOD p] := by simpa [hj0] using hsmall
        change t % p = u % p at he
        rwa [Nat.mod_eq_of_lt htl, Nat.mod_eq_of_lt hul] at he
      · have hcpos : 0 < c := by
          obtain ⟨k, hk⟩ := hc
          omega
        have hmodulus : c * 2 ^ a - 1 = p := by omega
        rw [← hmodulus] at hsmall htl hul
        have hbound := scaledTwoPowLeMulOfMersenneRotation hcpos (by omega : 0 < j)
          hj ht hu htl hul hsmall
        exact Or.inl ((show p ≤ c * 2 ^ a by omega).trans hbound)
    · apply Or.inl
      have hu_le : u ≤ t * u := by
        simpa using Nat.mul_le_mul_right u (show 1 ≤ t by omega)
      exact (Nat.le_of_not_gt hul).trans hu_le
  · apply Or.inl
    have ht_le : t ≤ t * u := by
      simpa using Nat.mul_le_mul_left t (show 1 ≤ u by omega)
    exact (Nat.le_of_not_gt htl).trans ht_le

/-- The same dichotomy from a divisor and the shifted product identity. -/
theorem oddPartPrimeBoundOrExact {n p c a t d B : ℕ}
    (hp : p + 1 = c * 2 ^ a) (ha : 0 < a) (hc : Odd c) (ht : Odd t) (hd : Odd d)
    (he : n + d = t * 2 ^ B) (hpn : p ∣ n) :
    p ≤ t * d * c ^ (B / a) ∨ B % a = 0 ∧ t = d * c ^ (B / a) := by
  apply oddPartPrimeBoundOrExactOfModEq hp ha hc ht hd
  rw [← he]
  simpa using hpn.modEq_zero_nat.add_right d

end OddWeird
