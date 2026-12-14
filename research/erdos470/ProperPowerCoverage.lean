import DivisorIntervals
import DivisorLayerDigits
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.Linarith

namespace OddWeird

open Finset

private theorem attainedWithFullDivisor {m z : ℕ} (hm : 0 < m)
    (hz : AttainedSum m.properDivisors z) : AttainedSum m.divisors (m + z) := by
  obtain ⟨S, hS, rfl⟩ := hz
  have hmS : m ∉ S := fun h => Nat.self_notMem_properDivisors (hS h)
  exact ⟨insert m S, insert_subset (Nat.mem_divisors_self m hm.ne')
    (hS.trans Nat.properDivisors_subset_divisors), sum_insert hmS⟩

private theorem sumProperDivisorsPowerSucc {m p a : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hpm : ¬ p ∣ m) :
    (∑ d ∈ (m * p ^ (a + 1)).properDivisors, d) =
      (∑ d ∈ m.divisors, d) + p * ∑ d ∈ (m * p ^ a).properDivisors, d := by
  rw [properDivisorsMulPrimePowSucc hm hp a, sum_union (divisorLayerDisjoint hpm _),
    sum_image (fun _ _ _ _ h => mul_left_cancel₀ hp.ne_zero h), mul_sum]

private theorem coverageByFullLowDigits {m p g H M : ℕ} (hm : 0 < m)
    (hp : p.Prime) (hpm : ¬ p ∣ m) (hM : m = g * M)
    (hH : (∑ d ∈ m.properDivisors, d) = g * H)
    (hbase : ∀ z ≤ H, AttainedSum m.properDivisors (g * z))
    (hstep : ∀ T ≥ H, ∀ z ≤ M + H + p * T,
      ∃ d t, AttainedSum m.divisors (g * d) ∧ t ≤ T ∧ z = d + p * t)
    (a : ℕ) :
    ∃ T ≥ H, (∑ d ∈ (m * p ^ a).properDivisors, d) = g * T ∧
      ∀ z ≤ T, AttainedSum (m * p ^ a).properDivisors (g * z) := by
  induction a with
  | zero =>
    simpa only [pow_zero, mul_one] using
      (show ∃ T ≥ H, (∑ d ∈ m.properDivisors, d) = g * T ∧
        ∀ z ≤ T, AttainedSum m.properDivisors (g * z) from ⟨H, le_rfl, hH, hbase⟩)
  | succ a ih =>
    obtain ⟨T, hTH, hT, hcovered⟩ := ih
    have htotal : (∑ d ∈ (m * p ^ (a + 1)).properDivisors, d) =
        g * (M + H + p * T) := by
      rw [sumProperDivisorsPowerSucc hm hp hpm, Nat.sum_divisors_eq_sum_properDivisors_add_self,
        hT, hH, hM]
      ring
    refine ⟨M + H + p * T, by omega, htotal, ?_⟩
    intro z hz
    obtain ⟨d, t, hd, ht, rfl⟩ := hstep T hTH z hz
    exact (attainedProperDivisorSumMulPrimePowSucc hm hp hpm a _).mpr
      ⟨g * d, g * t, hd, hcovered t ht, by ring⟩

private theorem fullLowDigitInterval {m p g H M : ℕ} (hpWidth : p ≤ H + 1) (hMH : M ≤ p * H)
    (hlower : ∀ z ≤ H, AttainedSum m.divisors (g * z))
    (hshift : ∀ z ≤ H, AttainedSum m.divisors (g * (M + z)))
    (T : ℕ) (hTH : H ≤ T) (z : ℕ) (hz : z ≤ M + H + p * T) :
    ∃ d t, AttainedSum m.divisors (g * d) ∧ t ≤ T ∧ z = d + p * t := by
  by_cases hz' : z ≤ H + p * T
  · obtain ⟨d, t, _, hd, _, ht, he⟩ := intervalPlusMultiple (a := 0) (lo := 0)
      (Nat.zero_le _) (by simpa using hpWidth) (by simp) hz'
    exact ⟨d, t, hlower d hd, ht, he⟩
  · have hle : M ≤ z := by
      have := Nat.mul_le_mul_left p hTH
      omega
    obtain ⟨d, t, _, hd, _, ht, he⟩ := intervalPlusMultiple (a := 0) (lo := 0)
      (Nat.zero_le _) (by simpa using hpWidth) (by simp)
      (show z - M ≤ H + p * T by omega)
    exact ⟨M + d, t, hshift d hd, ht, by omega⟩

private theorem abundantToScaledBound {m p g M H a : ℕ} (hp : p.Prime)
    (hpm : ¬ p ∣ m) (hM : m = g * M)
    (hH : (∑ d ∈ m.properDivisors, d) = g * H) (hab : (m * p ^ a).Abundant) :
    2 * M * p ^ a < (M + H) * ∑ j ∈ range (a + 1), p ^ j := by
  rw [Nat.abundant_iff_sum_divisors, ((hp.coprime_iff_not_dvd.mpr hpm).symm.pow_right a).sum_divisors_mul,
    Nat.sum_divisors_prime_pow hp, Nat.sum_divisors_eq_sum_properDivisors_add_self, hH, hM] at hab
  apply Nat.lt_of_mul_lt_mul_left (a := g)
  convert hab using 1 <;> ring

private theorem primeTimesDeficiencyLt {p M H a : ℕ} (hp : 1 < p) (hHM : H < M)
    (hab : 2 * M * p ^ a < (M + H) * ∑ j ∈ range (a + 1), p ^ j) :
    p * (M - H) < 2 * M := by
  let P := p ^ a
  let S := ∑ j ∈ range (a + 1), p ^ j
  have hpred : p - 1 + 1 = p := Nat.sub_add_cancel hp.le
  have hgeo : S * (p - 1) + 1 = p * P := by
    dsimp [S, P]
    simpa only [hpred, pow_succ'] using geom_sum_mul_add (p - 1) (a + 1)
  have h := Nat.mul_lt_mul_of_pos_right hab (show 0 < p - 1 by omega)
  change (2 * M * P) * (p - 1) < ((M + H) * S) * (p - 1) at h
  have hlt : (2 * M * (p - 1)) * P < ((M + H) * p) * P := by
    calc
      _ = (2 * M * P) * (p - 1) := by ring
      _ < ((M + H) * S) * (p - 1) := h
      _ = (M + H) * (S * (p - 1)) := by ring
      _ ≤ (M + H) * (p * P) := Nat.mul_le_mul_left _ (by omega)
      _ = _ := by ring
  have hcancel := Nat.lt_of_mul_lt_mul_right hlt
  have hD : M - H + H = M := Nat.sub_add_cancel hHM.le
  have hDmul := congrArg (p * ·) hD
  have hpMul := congrArg (M * ·) hpred
  simp only [Nat.mul_add, Nat.mul_one] at hDmul hpMul
  nlinarith only [hcancel, hDmul, hpMul]

/-- All attainable values in a complete lower interval remain attainable after
adding the full divisor in each of the lower layers. -/
private theorem shiftedCoverage {m p g M H : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hpm : ¬ p ∣ m) (hM : m = g * M) (hwidth : p ≤ H + 1)
    (hbase : ∀ z ≤ H, AttainedSum m.properDivisors (g * z)) (a z : ℕ)
    (hz : z ≤ H * ∑ j ∈ range (a + 1), p ^ j) :
    AttainedSum (m * p ^ a).properDivisors
      (g * (z + M * ∑ j ∈ range a, p ^ j)) := by
  induction a generalizing z with
  | zero =>
    simpa using hbase z (by simpa using hz)
  | succ a ih =>
    have hnum : H * (∑ j ∈ range (a + 1 + 1), p ^ j) =
        H + p * (H * ∑ j ∈ range (a + 1), p ^ j) := by
      rw [sum_range_succ']
      simp_rw [pow_succ', pow_zero]
      rw [← Finset.mul_sum]
      ring
    rw [hnum] at hz
    obtain ⟨d, t, _, hd, _, ht, rfl⟩ := intervalPlusMultiple (a := 0) (lo := 0)
      (Nat.zero_le _) (by simpa using hwidth) (by simp) hz
    have hhigh := ih t ht
    have hlow : AttainedSum m.divisors (g * (M + d)) := by
      rw [Nat.mul_add, ← hM]
      exact attainedWithFullDivisor hm (hbase d hd)
    apply (attainedProperDivisorSumMulPrimePowSucc hm hp hpm a _).mpr
    refine ⟨g * (M + d), g * (t + M * ∑ j ∈ range a, p ^ j), hlow, hhigh, ?_⟩
    rw [sum_range_succ']
    simp_rw [pow_succ', pow_zero]
    rw [← Finset.mul_sum]
    ring

/-- Abundance upgrades a prime-power extension of a deficient base to
pseudoperfectness when the base covers its proper-divisor sums on a common stride. -/
theorem pseudoperfectFreshPrimePowOfCoversProperMultiples {m p g a : ℕ}
    (hp : p.Prime) (hc : m.Coprime p) (hg : 0 < g) (hgm : g ∣ m)
    (hgs : g ∣ ∑ d ∈ m.divisors, d) (hdef : m.Deficient)
    (hab : (m * p ^ a).Abundant) (hcover : CoversProperMultiples m g) :
    (m * p ^ a).Pseudoperfect := by
  let s := ∑ d ∈ m.properDivisors, d
  change s < m at hdef
  have hm : 0 < m := by omega
  have hpm := hp.coprime_iff_not_dvd.mp hc.symm
  have hgs' : g ∣ s := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hgs
    simpa [s] using Nat.dvd_sub hgs hgm
  obtain ⟨M, hM⟩ := hgm
  obtain ⟨H, hH⟩ := hgs'
  have hHM : H < M := (Nat.mul_lt_mul_left hg).mp (by simpa only [hH, hM] using hdef)
  have hbase (z : ℕ) (hz : z ≤ H) : AttainedSum m.properDivisors (g * z) := by
    apply hcover
    change g * z ≤ s
    rw [hH]
    exact Nat.mul_le_mul_left g hz
  have hlower (z : ℕ) (hz : z ≤ H) : AttainedSum m.divisors (g * z) := by
    obtain ⟨S, hS, hsum⟩ := hbase z hz
    exact ⟨S, hS.trans Nat.properDivisors_subset_divisors, hsum⟩
  have hshift (z : ℕ) (hz : z ≤ H) : AttainedSum m.divisors (g * (M + z)) := by
    rw [Nat.mul_add, ← hM]
    exact attainedWithFullDivisor hm (hbase z hz)
  have hscale := abundantToScaledBound hp hpm hM hH hab
  have hdefBound := primeTimesDeficiencyLt hp.one_lt hHM hscale
  have conclude (hstep : ∀ T ≥ H, ∀ z ≤ M + H + p * T,
      ∃ d t, AttainedSum m.divisors (g * d) ∧ t ≤ T ∧ z = d + p * t) :
      AttainedSum (m * p ^ a).properDivisors (m * p ^ a) := by
    obtain ⟨T, _, hT, hcov⟩ := coverageByFullLowDigits hm hp hpm hM hH hbase hstep a
    have htarget : M * p ^ a ≤ T := by
      change m * p ^ a < _ at hab
      rw [hT, hM, Nat.mul_assoc] at hab
      exact (Nat.lt_of_mul_lt_mul_left hab).le
    simpa only [hM, Nat.mul_assoc] using hcov _ htarget
  refine ⟨Nat.mul_pos hm (pow_pos hp.pos _), ?_⟩
  change AttainedSum (m * p ^ a).properDivisors (m * p ^ a)
  by_cases hD : M = H + 1
  · have hunit : M - H = 1 := by omega
    rw [hunit, Nat.mul_one] at hdefBound
    have hpWidth : p ≤ M + H + 1 := by omega
    have hstep (T : ℕ) (_ : H ≤ T) (z : ℕ) (hz : z ≤ M + H + p * T) :
        ∃ d t, AttainedSum m.divisors (g * d) ∧ t ≤ T ∧ z = d + p * t := by
      obtain ⟨d, t, _, hd, _, ht, hdt⟩ := intervalPlusMultiple (a := 0) (lo := 0)
        (Nat.zero_le _) (by simpa using hpWidth) (by simp) hz
      refine ⟨d, t, ?_, ht, hdt⟩
      by_cases hd' : d ≤ H
      · exact hlower d hd'
      · have heq : M + (d - M) = d := by omega
        rw [← heq]
        exact hshift (d - M) (by omega)
    exact conclude hstep
  · have hHpos : 0 < H := by
      by_contra! hzero
      have hz : H = 0 := by omega
      rw [hz, Nat.sub_zero] at hdefBound
      have h := Nat.mul_le_mul_right M hp.two_le
      omega
    by_cases htwo : p = 2
    · subst p
      let S := ∑ j ∈ range a, (2 : ℕ) ^ j
      let U := ∑ j ∈ range (a + 1), (2 : ℕ) ^ j
      have hS : S + 1 = 2 ^ a := by
        simpa [S] using geom_sum_mul_add (1 : ℕ) a
      have hU : U + 1 = 2 * 2 ^ a := by
        simpa [U, pow_succ'] using geom_sum_mul_add (1 : ℕ) (a + 1)
      change 2 * M * 2 ^ a < (M + H) * U at hscale
      have heq := congrArg (M * ·) hU
      rw [Nat.mul_add, Nat.mul_one] at heq
      have htarget : M ≤ H * U := by nlinarith only [hscale, heq]
      have hf := shiftedCoverage hm hp hpm hM (show 2 ≤ H + 1 by omega) hbase a M htarget
      change AttainedSum (m * 2 ^ a).properDivisors (g * (M + M * S)) at hf
      have htargetEq : M + M * S = M * 2 ^ a := by rw [← hS, Nat.mul_add, Nat.mul_one, add_comm]
      rw [htargetEq] at hf
      simpa only [hM, Nat.mul_assoc] using hf
    · have hp3 : 3 ≤ p := by have := hp.two_le; omega
      let D := M - H
      have hD2 : 2 ≤ D := by dsimp [D]; omega
      have hDsum : H + D = M := by dsimp [D]; omega
      have hpD : (p - 2) * D < 2 * H := by
        have heq := congrArg (· * D) (Nat.sub_add_cancel hp.two_le)
        simp only [Nat.add_mul] at heq
        change p * D < 2 * M at hdefBound
        omega
      have hpWidth : p ≤ H + 1 := by
        have h := Nat.mul_le_mul_left (p - 2) hD2
        rw [Nat.mul_comm (p - 2) 2, Nat.two_mul] at h
        omega
      have hMH : M ≤ p * H := by
        have h := Nat.mul_le_mul_right D (show 1 ≤ p - 2 by omega)
        rw [Nat.one_mul] at h
        have h' := Nat.mul_le_mul_right H hp3
        omega
      exact conclude (fullLowDigitInterval hpWidth hMH hlower hshift)

/-- A weird prime-power extension of a deficient base requires a missing
proper-divisor sum that is a multiple of the base's gcd with its divisor sum. -/
theorem missingProperMultipleOfWeirdFreshPrimePow {m p a : ℕ} (hp : p.Prime)
    (hc : m.Coprime p) (hdef : m.Deficient) (hw : (m * p ^ a).Weird) :
    let g := Nat.gcd m (∑ d ∈ m.divisors, d)
    ∃ i, g * i ≤ ∑ d ∈ m.properDivisors, d ∧
      ¬ AttainedSum m.properDivisors (g * i) := by
  intro g
  have hm := hdef.pos
  by_contra! h
  exact hw.2 (pseudoperfectFreshPrimePowOfCoversProperMultiples hp hc
    (Nat.gcd_pos_of_pos_left _ hm) (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _) hdef hw.1 h)

/-- A fresh prime satisfying the interval fit inequalities preserves the
entire proper-divisor coverage at the same stride for every exponent. The new
scaled endpoint is `H*p^a + (M+H) * (1 + p + ... + p^(a-1))`.

At fixed stride `g`, the fit inequalities also persist under increasing
the base exponents whenever both scaled endpoints are defined. If `m' = c*m`,
scaling the proper divisors of `m` gives `H' ≥ c*H` while `M' = c*M`.
This preserves both inequalities at any fixed fresh prime. -/
theorem coversProperMultiplesFreshPrimePow {m p g H M : ℕ} (hm : 0 < m)
    (hp : p.Prime) (hc : m.Coprime p) (hM : m = g * M)
    (hH : (∑ d ∈ m.properDivisors, d) = g * H) (hcover : CoversProperMultiples m g)
    (hpWidth : p ≤ H + 1) (hMH : M ≤ p * H) (a : ℕ) :
    (∑ d ∈ (m * p ^ a).properDivisors, d) =
      g * (H * p ^ a + (M + H) * ∑ j ∈ range a, p ^ j) ∧
      CoversProperMultiples (m * p ^ a) g := by
  have hg : 0 < g := Nat.pos_of_ne_zero (by rintro rfl; simp at hM; omega)
  have hpm := hp.coprime_iff_not_dvd.mp hc.symm
  have hbase (z : ℕ) (hz : z ≤ H) : AttainedSum m.properDivisors (g * z) := by
    apply hcover
    rw [hH]
    exact Nat.mul_le_mul_left g hz
  have hlower (z : ℕ) (hz : z ≤ H) : AttainedSum m.divisors (g * z) := by
    obtain ⟨S, hS, hsum⟩ := hbase z hz
    exact ⟨S, hS.trans Nat.properDivisors_subset_divisors, hsum⟩
  have hshift (z : ℕ) (hz : z ≤ H) : AttainedSum m.divisors (g * (M + z)) := by
    rw [Nat.mul_add, ← hM]
    exact attainedWithFullDivisor hm (hbase z hz)
  obtain ⟨T, _, hT, hcov⟩ := coverageByFullLowDigits hm hp hpm hM hH hbase
    (fullLowDigitInterval hpWidth hMH hlower hshift) a
  refine ⟨?_, ?_⟩
  · have hs := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := m * p ^ a)
    rw [(hc.pow_right a).sum_divisors_mul, Nat.sum_divisors_eq_sum_properDivisors_add_self (n := m),
      Nat.sum_divisors_prime_pow hp, Finset.sum_range_succ, hH] at hs
    have heq : (g * H + m) * ((∑ j ∈ range a, p ^ j) + p ^ a) =
        g * (H * p ^ a + (M + H) * ∑ j ∈ range a, p ^ j) + m * p ^ a := by
      rw [hM]
      ring
    exact Nat.add_right_cancel (hs.symm.trans heq)
  · intro z hz
    rw [hT] at hz
    exact hcov z (Nat.le_of_mul_le_mul_left hz hg)

end OddWeird
