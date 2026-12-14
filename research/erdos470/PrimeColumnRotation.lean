import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic

/-! A rotation bound for prime successors with one odd prime factor. -/

namespace OddWeird

private theorem succ_le_of_ne_modEq_of_lt {p x y : ℕ}
    (hy : 0 < y) (hyp : y < p) (hmod : x ≡ y [MOD p]) (hne : x ≠ y) :
    p + 1 ≤ x := by
  have hyx : y < x := lt_of_not_ge fun h => hne (hmod.eq_of_lt_of_lt (h.trans_lt hyp) hyp)
  have hgap := hmod.symm.add_le_of_lt hyx
  omega

/-- Rotation through the power of `q` in a successor bounds its size outside the exact shift. -/
theorem primeColumnRotation {p q a b B h : ℕ} (hq : q.Prime) (hodd : Odd q)
    (ha : 0 < a) (hb : 0 < b) (hsucc : p + 1 = 2 ^ a * q ^ b)
    (hmod : 2 ^ B * q ^ h ≡ 1 [MOD p]) (hexact : ¬ (h % b = 0 ∧ B = a * (h / b))) :
    p + 1 ≤ 2 ^ (B + a * (h / b)) := by
  let d := h / b
  let s := h % b
  have hs : s < b := Nat.mod_lt h hb
  have hrepr : s + b * d = h := Nat.mod_add_div h b
  have hperiod : 2 ^ a * q ^ b ≡ 1 [MOD p] := by
    rw [← hsucc]
    exact Nat.add_modEq_left
  have hperiodPow : 2 ^ (a * d) * q ^ (b * d) ≡ 1 [MOD p] := by
    simpa only [mul_pow, ← pow_mul, one_pow] using hperiod.pow d
  have hscale : (2 ^ B * q ^ h) * 2 ^ (a * d) =
      (2 ^ B * q ^ s) * (2 ^ (a * d) * q ^ (b * d)) := by
    rw [← hrepr, pow_add]
    ac_rfl
  have hshift := hmod.mul_right (2 ^ (a * d))
  rw [hscale, one_mul] at hshift
  have hleft : 2 ^ B * q ^ s ≡ 2 ^ (a * d) [MOD p] := by
    have hrestore : (2 ^ B * q ^ s) * (2 ^ (a * d) * q ^ (b * d)) ≡ 2 ^ B * q ^ s [MOD p] := by
      simpa only [mul_one] using hperiodPow.mul_left (2 ^ B * q ^ s)
    exact hrestore.symm.trans hshift
  change p + 1 ≤ 2 ^ (B + a * d)
  by_contra! hbound
  have hq2 : q ≠ 2 := by
    obtain ⟨k, hk⟩ := hodd
    omega
  have hqle : q ≤ p + 1 := calc
    q ≤ q ^ b := by
      simpa only [pow_one] using Nat.pow_le_pow_right hq.pos hb
    _ ≤ 2 ^ a * q ^ b := by simpa using Nat.mul_le_mul_right (q ^ b) Nat.one_le_two_pow
    _ = p + 1 := hsucc.symm
  have hp1 : 1 < p := by
    have := hq.two_le
    omega
  have hpNotEven : ¬ Even p := by
    apply Nat.even_add_one.mp
    rw [hsucc]
    exact (Nat.even_pow.mpr ⟨even_two, ha.ne'⟩).mul_right (q ^ b)
  have hscalar (k : ℕ) (hk : k ≤ B + a * d) : 2 ^ k < p := by
    have hkle := (Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) hk).trans_lt hbound
    refine lt_of_le_of_ne (by omega) fun hke => ?_
    by_cases hk0 : k = 0
    · simp [hk0] at hke
      omega
    · exact hpNotEven (hke ▸ Nat.even_pow.mpr ⟨even_two, hk0⟩)
  have hBlt := hscalar B (Nat.le_add_right _ _)
  have hdlt := hscalar (a * d) (Nat.le_add_left _ _)
  by_cases hs0 : s = 0
  · have hsmall : 2 ^ B ≡ 2 ^ (a * d) [MOD p] := by
      simpa only [hs0, pow_zero, mul_one] using hleft
    have heq := hsmall.eq_of_lt_of_lt hBlt hdlt
    exact hexact ⟨hs0, Nat.pow_right_injective (by decide : 2 ≤ (2 : ℕ)) heq⟩
  have hcomp : s + (b - s) = b := Nat.add_sub_of_le hs.le
  have hrightScale : (2 ^ B * q ^ s) * (2 ^ a * q ^ (b - s)) =
      2 ^ B * (2 ^ a * q ^ b) := calc
    _ = 2 ^ B * (2 ^ a * (q ^ s * q ^ (b - s))) := by ac_rfl
    _ = _ := by rw [← pow_add, hcomp]
  have hrightWeight : 2 ^ (a * d) * (2 ^ a * q ^ (b - s)) =
      2 ^ (a * d + a) * q ^ (b - s) := by rw [← Nat.mul_assoc, ← pow_add]
  have hright := hleft.mul_right (2 ^ a * q ^ (b - s))
  rw [hrightScale, hrightWeight] at hright
  have hback : 2 ^ (a * d + a) * q ^ (b - s) ≡ 2 ^ B [MOD p] :=
    hright.symm.trans (by simpa only [mul_one] using hperiod.mul_left (2 ^ B))
  have hnotDvd (k : ℕ) : ¬ q ∣ (2 : ℕ) ^ k :=
    fun hdvd => hq2 ((Nat.prime_dvd_prime_iff_eq hq Nat.prime_two).mp (hq.dvd_of_dvd_pow hdvd))
  have hleftNe : 2 ^ B * q ^ s ≠ 2 ^ (a * d) := by
    intro he
    exact hnotDvd (a * d) (he ▸ dvd_mul_of_dvd_right (dvd_pow_self q hs0) (2 ^ B))
  have hrightNe : 2 ^ (a * d + a) * q ^ (b - s) ≠ 2 ^ B := by
    intro he
    exact hnotDvd B (he ▸ dvd_mul_of_dvd_right (dvd_pow_self q (by omega)) (2 ^ (a * d + a)))
  have hleftLarge := succ_le_of_ne_modEq_of_lt (Nat.two_pow_pos (a * d)) hdlt hleft hleftNe
  have hrightLarge := succ_le_of_ne_modEq_of_lt (Nat.two_pow_pos B) hBlt hback hrightNe
  have hmul : (p + 1) * (p + 1) ≤ 2 ^ (B + a * d) * (p + 1) := calc
    _ ≤ (2 ^ B * q ^ s) * (2 ^ (a * d + a) * q ^ (b - s)) :=
      Nat.mul_le_mul hleftLarge hrightLarge
    _ = (2 ^ B * 2 ^ (a * d)) * (2 ^ a * (q ^ s * q ^ (b - s))) := by
      rw [pow_add (2 : ℕ) (a * d) a]
      ac_rfl
    _ = 2 ^ (B + a * d) * (p + 1) := by
      rw [← pow_add q, hcomp, ← pow_add (2 : ℕ), hsucc]
  exact (Nat.le_of_mul_le_mul_right hmul (Nat.succ_pos p)).not_gt hbound

end OddWeird
