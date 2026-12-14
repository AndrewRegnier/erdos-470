import PrimitiveExcess
import PrimitiveReduction
import Mathlib.Data.Nat.Factorization.Basic

namespace OddWeird

/-- At prime reduced denominator, deleting one copy of that precise prime
always gives a weird divisor. No minimality or oddness is required. -/
theorem weirdDivPrimeDenominator {n p : ℕ} (hw : n.Weird) (hp : p.Prime)
    (hden : n / n.gcd (∑ d ∈ n.divisors, d) = p) : (n / p).Weird := by
  let g := n.gcd (∑ d ∈ n.divisors, d)
  have hfac : n = g * p := by
    rw [← hden]
    exact (Nat.mul_div_cancel' (Nat.gcd_dvd_left n _)).symm
  have hn := hw.1.pos
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hn
  have hquot : n / p = g := by
    conv_lhs => rw [hfac]
    exact Nat.mul_div_cancel _ hp.pos
  rw [hquot]
  have hgd : g ∣ n := Nat.gcd_dvd_left n _
  have hnp : ¬ g.Pseudoperfect := fun h => hw.2 (hfac ▸ scalePseudoperfect h hp.pos)
  rcases Nat.deficient_or_perfect_or_abundant hg.ne with hd | ha | hperf
  · obtain ⟨a, m, hpm, he⟩ := Nat.exists_eq_pow_mul_and_not_dvd hg.ne' p hp.ne_one
    have he' : m * p^a = g := by simpa [Nat.mul_comm] using he.symm
    have hn' : m * p^(a+1) = n := by rw [pow_succ, ← Nat.mul_assoc, he', ← hfac]
    have hm : 0 < m := Nat.pos_of_mul_pos_right (he' ▸ hg)
    have hmd : m ∣ g := he' ▸ dvd_mul_right m _
    have hmdef : m.Deficient := by
      rcases Nat.deficient_or_perfect_or_abundant hm.ne with hh | hh | hh
      · exact hh
      · have hab := hh.of_dvd hmd hg.ne'
        exact False.elim ((not_lt_of_gt hd) hab)
      · exact False.elim (hnp (he' ▸ scalePseudoperfect hh.pseudoperfect (pow_pos hp.pos a)))
    let e := (∑ d ∈ n.divisors, d) - 2*n
    have hab := Nat.abundant_iff_sum_divisors.mp hw.1
    have heq : (∑ d ∈ n.divisors, d) = 2*n+e := by dsimp [e]; omega
    have hbound := primePowerBelowDenominator hp (hp.coprime_iff_not_dvd.mpr hpm).symm
      (he' ▸ hd) hmdef (hn' ▸ hw) (hn' ▸ heq)
    rw [hn', ← Nat.gcd_mul_right_add_right n e 2, ← heq, hden] at hbound
    have hle : p ≤ p^(a+1) := by
      rw [pow_succ]
      exact Nat.le_mul_of_pos_left p (pow_pos hp.pos a)
    omega
  · exact weirdOfAbundantDivisor hw hgd ha
  · exact False.elim (hnp hperf.pseudoperfect)

end OddWeird
