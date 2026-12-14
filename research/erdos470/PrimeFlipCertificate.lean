import DivisorLayerDigits
import Mathlib.Data.Nat.Factorization.Basic

/-! An exact certificate for pseudoperfectness after multiplying a weird
number by a prime, including a prime that already divides it. -/

namespace OddWeird

/-- The unscaled divisor layer must supply `p` times an undershoot of `w`. -/
theorem pseudoperfectMulPrimeIffUndershoot {w p : ℕ} (hw : w.Weird) (hp : p.Prime) :
    (w * p).Pseudoperfect ↔
      ∃ h : ℕ, 0 < h ∧ h ≤ w ∧ AttainedSum w.properDivisors (w - h) ∧
        AttainedSum (ordCompl[p] w).divisors (p * h) := by
  let m := ordCompl[p] w
  let a := w.factorization p
  have hwpos := hw.1.pos
  have hm : 0 < m := Nat.ordCompl_pos p hwpos.ne'
  have hpm : ¬ p ∣ m := Nat.not_dvd_ordCompl hp hwpos.ne'
  have hbase : m * p ^ a = w := by
    rw [mul_comm]
    exact Nat.ordProj_mul_ordCompl_eq_self w p
  have hlayers : AttainedSum (w * p).properDivisors (w * p) ↔
      ∃ x y, AttainedSum m.divisors x ∧ AttainedSum w.properDivisors y ∧
        w * p = x + p * y := by
    simpa only [pow_succ, ← mul_assoc, hbase] using
      attainedProperDivisorSumMulPrimePowSucc hm hp hpm a (w * p)
  change (0 < w * p ∧ AttainedSum (w * p).properDivisors (w * p)) ↔ _
  rw [and_iff_right (Nat.mul_pos hwpos hp.pos), hlayers]
  constructor
  · rintro ⟨x, y, hx, hy, heq⟩
    rw [mul_comm w p] at heq
    have hyw : y ≤ w := Nat.le_of_mul_le_mul_left (by omega) hp.pos
    have hyne : y ≠ w := fun he ↦ hw.2 ⟨hwpos, he ▸ hy⟩
    refine ⟨w - y, by omega, by omega, ?_, ?_⟩
    · rwa [show w - (w - y) = y by omega]
    · rw [Nat.mul_sub, show p * w - p * y = x by omega]
      exact hx
  · rintro ⟨h, _, hle, hproper, hfull⟩
    refine ⟨p * h, w - h, hfull, hproper, ?_⟩
    rw [mul_comm w p, Nat.mul_sub]
    have hmul := Nat.mul_le_mul_left p hle
    omega

/-- Taking the complement in the proper divisors of `w` replaces the
undershoot by the excess plus its distance from `w`. -/
theorem pseudoperfectMulPrimeIffExcessPlusGap {w p : ℕ} (hw : w.Weird) (hp : p.Prime) :
    let e := (∑ d ∈ w.divisors, d) - 2 * w
    (w * p).Pseudoperfect ↔
      ∃ h : ℕ, 0 < h ∧ h ≤ w ∧ AttainedSum w.properDivisors (e + h) ∧
        AttainedSum (ordCompl[p] w).divisors (p * h) := by
  let e := (∑ d ∈ w.divisors, d) - 2 * w
  change (w * p).Pseudoperfect ↔
    ∃ h : ℕ, 0 < h ∧ h ≤ w ∧ AttainedSum w.properDivisors (e + h) ∧
      AttainedSum (ordCompl[p] w).divisors (p * h)
  have hab := Nat.abundant_iff_sum_divisors.mp hw.1
  have hsum : (∑ d ∈ w.properDivisors, d) = w + e := by
    dsimp [e]
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hab ⊢
    omega
  rw [pseudoperfectMulPrimeIffUndershoot hw hp]
  constructor
  · rintro ⟨h, hpos, hle, ⟨S, hS, hs⟩, hfull⟩
    refine ⟨h, hpos, hle, ⟨w.properDivisors \ S, Finset.sdiff_subset, ?_⟩, hfull⟩
    have hcompl := Finset.sum_sdiff (f := fun d : ℕ => d) hS
    omega
  · rintro ⟨h, hpos, hle, ⟨S, hS, hs⟩, hfull⟩
    refine ⟨h, hpos, hle, ⟨w.properDivisors \ S, Finset.sdiff_subset, ?_⟩, hfull⟩
    have hcompl := Finset.sum_sdiff (f := fun d : ℕ => d) hS
    omega

end OddWeird
