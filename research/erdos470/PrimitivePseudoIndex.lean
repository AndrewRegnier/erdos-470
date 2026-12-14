import PrimitiveExcess
import Mathlib.Data.Nat.Factorial.Basic

namespace OddWeird

/-- A deficient one-copy deletion bounds the excess after scaling by the
entire supported power of the deleted prime. -/
theorem primePowerExcessBoundOfDeficientDeletion {n p : ℕ} (hn : 0 < n)
    (hp : p.Prime) (hpn : p ∣ n) (hdef : (n / p).Deficient) :
    p ^ n.factorization p * ((∑ d ∈ n.divisors, d) - 2 * n) < 2 * n := by
  let m := ordCompl[p] n
  have hmpos : 0 < m := Nat.ordCompl_pos p hn.ne'
  have hmc : m.Coprime p := (Nat.coprime_ordCompl hp hn.ne').symm
  have hexp := (hp.dvd_iff_one_le_factorization hn.ne').mp hpn
  obtain ⟨a, ha⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : n.factorization p ≠ 0)
  have hmul : m * p ^ (a + 1) = n := by
    change m * p ^ a.succ = n
    rw [← ha, mul_comm]
    exact Nat.ordProj_mul_ordCompl_eq_self n p
  have hquot : m * p ^ a = n / p := by
    apply mul_right_cancel₀ hp.ne_zero
    rw [mul_assoc, ← pow_succ, hmul, Nat.div_mul_cancel hpn]
  have hqpos : 0 < n / p := hquot ▸ Nat.mul_pos hmpos (pow_pos hp.pos _)
  have hmdvd : m ∣ n / p := hquot ▸ dvd_mul_right m (p ^ a)
  have hqSigma : (∑ d ∈ (n / p).divisors, d) < 2 * (n / p) := by
    unfold Nat.Deficient at hdef
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self]
    omega
  have hqIndex : (n / p).abundancyIndex < 2 := by
    rw [Nat.abundancyIndex, div_lt_iff₀ (by exact_mod_cast hqpos : (0 : ℚ) < (n / p : ℕ))]
    exact_mod_cast hqSigma
  have hmIndex := (Nat.abundancyIndex_le_of_dvd hqpos.ne' hmdvd).trans_lt hqIndex
  rw [Nat.abundancyIndex, div_lt_iff₀ (by exact_mod_cast hmpos : (0 : ℚ) < m)] at hmIndex
  have hmSigma : (∑ d ∈ m.divisors, d) < 2 * m := by exact_mod_cast hmIndex
  have hmdef : m.Deficient := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hmSigma
    unfold Nat.Deficient
    omega
  have he : (∑ d ∈ n.divisors, d) - 2 * n < 2 * m := by
    by_cases h : 2 * n ≤ ∑ d ∈ n.divisors, d
    · have heq : (∑ d ∈ n.divisors, d) = 2 * n + ((∑ d ∈ n.divisors, d) - 2 * n) := by omega
      rw [← hmul] at heq
      have hbound := excessBound hp hmc (hquot ▸ hdef) hmdef heq
      rwa [hmul] at hbound
    · omega
  have hscaled := Nat.mul_lt_mul_of_pos_left he (pow_pos hp.pos (n.factorization p))
  have htotal : p ^ n.factorization p * (2 * m) = 2 * n := by
    calc
      _ = 2 * (p ^ n.factorization p * m) := by ac_rfl
      _ = 2 * n := congrArg (2 * ·) (Nat.ordProj_mul_ordCompl_eq_self n p)
  exact htotal ▸ hscaled

/-- A primitive pseudoperfect number with large excess has an explicit weird
proper divisor obtained by deleting one copy of the chosen prime. -/
theorem weirdPrimeDeletionOfLargeExcess {n p : ℕ} (hn : n.Pseudoperfect) (ho : Odd n)
    (hprim : ∀ d ∈ n.properDivisors, ¬ d.Pseudoperfect) (hp : p.Prime) (hpn : p ∣ n)
    (hlarge : 2 * n ≤ p ^ n.factorization p * ((∑ d ∈ n.divisors, d) - 2 * n)) :
    (n / p).Weird ∧ Odd (n / p) := by
  have hdvd := Nat.div_dvd_of_dvd hpn
  have hlt := Nat.div_lt_self hn.1 hp.one_lt
  have hnot := hprim (n / p) (Nat.mem_properDivisors.mpr ⟨hdvd, hlt⟩)
  have hpos := Nat.div_pos (Nat.le_of_dvd hn.1 hpn) hp.pos
  refine ⟨⟨?_, hnot⟩, ho.of_dvd_nat hdvd⟩
  rcases Nat.deficient_or_perfect_or_abundant hpos.ne with hdef | hab | hperf
  · exact False.elim ((not_le_of_gt (primePowerExcessBoundOfDeficientDeletion hn.1 hp hpn hdef)) hlarge)
  · exact hab
  · exact False.elim (hnot hperf.pseudoperfect)

/-- In the absence of odd weird numbers, the normalized excess of an odd
primitive pseudoperfect number is below `1/c` if a supported prime is at
least `2*c`. The same cutoff applies to the entire supported prime power. -/
theorem primitivePseudoperfectExcessBelowPrimePowerCutoff
    (hno : ¬ ∃ w : ℕ, w.Weird ∧ Odd w) {n p : ℕ} (hn : n.Pseudoperfect) (ho : Odd n)
    (hprim : ∀ d ∈ n.properDivisors, ¬ d.Pseudoperfect) (hp : p.Prime) (hpn : p ∣ n)
    {c : ℚ} (hc : 2 * c ≤ (p ^ n.factorization p : ℕ)) :
    c * (((∑ d ∈ n.divisors, d) - 2 * n : ℕ) : ℚ) < n := by
  have hbound : p ^ n.factorization p * ((∑ d ∈ n.divisors, d) - 2 * n) < 2 * n := by
    by_contra! hlarge
    exact hno ⟨n / p, weirdPrimeDeletionOfLargeExcess hn ho hprim hp hpn hlarge⟩
  have hcast : (p ^ n.factorization p : ℕ) * (((∑ d ∈ n.divisors, d) - 2 * n : ℕ) : ℚ)
      < 2 * (n : ℚ) := by exact_mod_cast hbound
  have hscaled := (mul_le_mul_of_nonneg_right hc (Nat.cast_nonneg _)).trans_lt hcast
  simpa only [mul_assoc, mul_lt_mul_iff_right₀ (by decide : (0 : ℚ) < 2),
    mul_lt_mul_iff_left₀ (by decide : (0 : ℚ) < 2)] using hscaled

/-- A cutoff on the prime alone follows from the bound on its full power. -/
theorem primitivePseudoperfectExcessBelowPrimeCutoff
    (hno : ¬ ∃ w : ℕ, w.Weird ∧ Odd w) {n p : ℕ} (hn : n.Pseudoperfect) (ho : Odd n)
    (hprim : ∀ d ∈ n.properDivisors, ¬ d.Pseudoperfect) (hp : p.Prime) (hpn : p ∣ n)
    {c : ℚ} (hc : 2 * c ≤ p) :
    c * (((∑ d ∈ n.divisors, d) - 2 * n : ℕ) : ℚ) < n := by
  have hpow : p ≤ p ^ n.factorization p := by
    simpa using Nat.pow_le_pow_right hp.pos ((hp.dvd_iff_one_le_factorization hn.1.ne').mp hpn)
  exact primitivePseudoperfectExcessBelowPrimePowerCutoff hno hn ho hprim hp hpn
    (hc.trans (by exact_mod_cast hpow))

/-- If all supported prime powers are at most `B`, then the number divides
`B!`. Thus the prime-power estimate also gives an explicit cutoff on `n`. -/
theorem primitivePseudoperfectExcessBelowFactorialCutoff
    (hno : ¬ ∃ w : ℕ, w.Weird ∧ Odd w) {n B : ℕ} (hn : n.Pseudoperfect) (ho : Odd n)
    (hprim : ∀ d ∈ n.properDivisors, ¬ d.Pseudoperfect) (hlarge : B.factorial < n)
    {c : ℚ} (hc : 2 * c ≤ B) :
    c * (((∑ d ∈ n.divisors, d) - 2 * n : ℕ) : ℚ) < n := by
  have hpower : ∃ p ∈ n.primeFactors, B < p ^ n.factorization p := by
    by_contra! hsmall
    have hdvd : n ∣ B.factorial := by
      apply (Nat.factorization_le_iff_dvd hn.1.ne' (Nat.factorial_pos _).ne').mp
      intro p
      by_cases hp : p ∈ n.primeFactors
      · have hp' := Nat.prime_of_mem_primeFactors hp
        exact (hp'.pow_dvd_iff_le_factorization (Nat.factorial_pos _).ne').mp
          (Nat.dvd_factorial (pow_pos hp'.pos _) (hsmall p hp))
      · have hz : n.factorization p = 0 := by
          simpa [← Nat.support_factorization, Finsupp.mem_support_iff] using hp
        rw [hz]
        exact Nat.zero_le _
    exact (not_le_of_gt hlarge) (Nat.le_of_dvd (Nat.factorial_pos _) hdvd)
  obtain ⟨p, hp, hBp⟩ := hpower
  exact primitivePseudoperfectExcessBelowPrimePowerCutoff hno hn ho hprim
    (Nat.prime_of_mem_primeFactors hp) (Nat.dvd_of_mem_primeFactors hp)
    (hc.trans (by exact_mod_cast hBp.le))

end OddWeird
