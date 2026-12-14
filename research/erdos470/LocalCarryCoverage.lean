import DivisorIntervals
import DivisorLayerDigits
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.Linarith

namespace OddWeird

open Finset

/-- Initial proper-divisor coverage lifts through every fresh prime-power
layer when successive translates of the digit interval touch or overlap. -/
theorem attainedProperDivisorSumOfInitialCoverage {m p g B : ℕ}
    (hm : 0 < m) (hp : p.Prime) (hpm : ¬ p ∣ m) (hwidth : p ≤ B + 1)
    (hcover : ∀ i ≤ B, AttainedSum m.properDivisors (g * i)) (a z : ℕ)
    (hz : z ≤ B * ∑ j ∈ range (a + 1), p ^ j) :
    AttainedSum (m * p ^ a).properDivisors (g * z) := by
  induction a generalizing z with
  | zero => simpa using hcover z (by simpa using hz)
  | succ a ih =>
    have hnum : B * (∑ j ∈ range (a + 1 + 1), p ^ j) =
        B + p * (B * ∑ j ∈ range (a + 1), p ^ j) := by
      rw [sum_range_succ']
      simp_rw [pow_succ', pow_zero, ← Finset.mul_sum]
      ring
    rw [hnum] at hz
    obtain ⟨d, t, _, hd, _, ht, rfl⟩ := intervalPlusMultiple (a := 0) (lo := 0)
      (Nat.zero_le _) (by simpa using hwidth) (by simp) hz
    obtain ⟨S, hS, hsum⟩ := hcover d hd
    have hlow : AttainedSum m.divisors (g * d) :=
      ⟨S, hS.trans Nat.properDivisors_subset_divisors, hsum⟩
    exact (attainedProperDivisorSumMulPrimePowSucc hm hp hpm a _).mpr
      ⟨g * d, g * t, hlow, ih t ht, by ring⟩

/-- Represent a stride-normalized excess with the initial digit interval.
Its complement represents the number itself. -/
theorem pseudoperfectPrimePowOfCoveredExcess {m p g B a e : ℕ}
    (hm : 0 < m) (hp : p.Prime) (hpm : ¬ p ∣ m) (hwidth : p ≤ B + 1)
    (hcover : ∀ i ≤ B, AttainedSum m.properDivisors (g * i))
    (hExcess : (∑ d ∈ (m * p ^ a).properDivisors, d) = m * p ^ a + g * e)
    (he : e ≤ B * ∑ j ∈ range (a + 1), p ^ j) :
    (m * p ^ a).Pseudoperfect := by
  obtain ⟨S, hS, hsum⟩ := attainedProperDivisorSumOfInitialCoverage hm hp hpm hwidth
    hcover a e he
  have hcomplement := sum_sdiff (f := fun d : ℕ => d) hS
  exact ⟨Nat.mul_pos hm (pow_pos hp.pos _), (m * p ^ a).properDivisors \ S,
    sdiff_subset, by omega⟩

/-- For an abundant extension, divisibility of the base and its divisor sum
by the stride lets us normalize the actual excess by division. -/
theorem pseudoperfectPrimePowOfLocalCoverage {m p g B a : ℕ}
    (hp : p.Prime) (hc : m.Coprime p) (hg : 0 < g)
    (hgm : g ∣ m) (hgs : g ∣ ∑ d ∈ m.divisors, d)
    (hwidth : p ≤ B + 1) (hcover : ∀ i ≤ B, AttainedSum m.properDivisors (g * i))
    (hab : (m * p ^ a).Abundant)
    (he : ((∑ d ∈ (m * p ^ a).divisors, d) - 2 * (m * p ^ a)) / g ≤
      B * ∑ j ∈ range (a + 1), p ^ j) :
    (m * p ^ a).Pseudoperfect := by
  have hm : 0 < m := Nat.pos_of_mul_pos_right hab.pos
  let e := (∑ d ∈ (m * p ^ a).divisors, d) - 2 * (m * p ^ a)
  have hd₁ : g ∣ (∑ d ∈ (m * p ^ a).divisors, d) := by
    rw [(hc.pow_right a).sum_divisors_mul]
    exact dvd_mul_of_dvd_left hgs _
  have hd₂ : g ∣ 2 * (m * p ^ a) :=
    dvd_mul_of_dvd_right (dvd_mul_of_dvd_left hgm _) _
  have hgdvd : g ∣ e := Nat.dvd_sub hd₁ hd₂
  have heq : g * (e / g) = e := by
    rw [mul_comm]
    exact (Nat.div_eq_iff_eq_mul_left hg hgdvd).mp rfl |>.symm
  apply pseudoperfectPrimePowOfCoveredExcess hm hp (hp.coprime_iff_not_dvd.mp hc.symm)
    hwidth hcover _ he
  rw [heq]
  have hs := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := m * p ^ a)
  have hlt := Nat.abundant_iff_sum_divisors.mp hab
  dsimp [e]
  omega

/-- A bound depending only on the base and the fresh prime suffices for
every abundant exponent. -/
theorem pseudoperfectPrimePowOfUniformLocalCoverage {m p g B a : ℕ}
    (hp : p.Prime) (hc : m.Coprime p) (hg : 0 < g)
    (hgm : g ∣ m) (hgs : g ∣ ∑ d ∈ m.divisors, d)
    (hwidth : p ≤ B + 1) (hcover : ∀ i ≤ B, AttainedSum m.properDivisors (g * i))
    (hbound : p * ((∑ d ∈ m.divisors, d) - g * B) ≤ 2 * m * (p - 1))
    (hab : (m * p ^ a).Abundant) :
    (m * p ^ a).Pseudoperfect := by
  apply pseudoperfectPrimePowOfLocalCoverage hp hc hg hgm hgs hwidth hcover hab
  let Z := ∑ d ∈ m.divisors, d
  let G := ∑ j ∈ range (a + 1), p ^ j
  let P := p ^ a
  rw [(hc.pow_right a).sum_divisors_mul, Nat.sum_divisors_prime_pow hp]
  change (Z * G - 2 * (m * P)) / g ≤ B * G
  have hpred : p - 1 + 1 = p := Nat.sub_add_cancel hp.one_lt.le
  have hgeo : G * (p - 1) + 1 = p * P := by
    simpa only [G, P, hpred, pow_succ'] using geom_sum_mul_add (p - 1) (a + 1)
  change p * (Z - g * B) ≤ 2 * m * (p - 1) at hbound
  have hZG : Z * G ≤ 2 * (m * P) + g * (B * G) := by
    have hcancel : ((Z - g * B) * G) * p ≤ (2 * m * P) * p := by
      calc
        _ = (p * (Z - g * B)) * G := by ring
        _ ≤ (2 * m * (p - 1)) * G := Nat.mul_le_mul_right _ hbound
        _ = (2 * m) * (G * (p - 1)) := by ring
        _ ≤ (2 * m) * (p * P) := Nat.mul_le_mul_left _ (by omega)
        _ = _ := by ring
    have hle := Nat.le_of_mul_le_mul_right hcancel hp.pos
    rw [Nat.mul_assoc 2 m P] at hle
    have hbase : Z ≤ (Z - g * B) + g * B := by omega
    have hlift := Nat.mul_le_mul_right G hbase
    rw [Nat.add_mul, Nat.mul_assoc g B G] at hlift
    omega
  apply Nat.div_le_of_le_mul
  omega

end OddWeird
