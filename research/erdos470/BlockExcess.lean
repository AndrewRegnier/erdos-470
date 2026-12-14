import Excess
import Mathlib.Tactic.NormNum.Prime

namespace OddWeird

/-- Two distinct divisors obtained from a proper divisor `d * r` can
certify pseudoperfectness when their sum is exactly the excess. -/
theorem pseudoperfectOfTwoDivisorExcess {n d r : ℕ} (hr : 1 < r)
    (hproper : d * r ∈ n.properDivisors)
    (he : ∑ x ∈ n.divisors, x = 2 * n + d * (1 + r)) : n.Pseudoperfect := by
  obtain ⟨hdiv, hlt⟩ := Nat.mem_properDivisors.mp hproper
  have hpos := Nat.pos_of_mem_properDivisors hproper
  have hd := Nat.pos_of_mul_pos_right hpos
  have hsmall : d < d * r := by
    simpa using Nat.mul_lt_mul_of_pos_left hr hd
  have hdProper : d ∈ n.properDivisors :=
    Nat.mem_properDivisors.mpr ⟨(dvd_mul_right d r).trans hdiv, hsmall.trans hlt⟩
  apply pseudoperfectOfRepresentedExcess (Nat.zero_lt_of_lt hlt) he (t := {d, d * r})
  · intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl
    · exact hdProper
    · exact hproper
  · rw [Finset.sum_insert (by simpa using hsmall.ne), Finset.sum_singleton, Nat.mul_add, Nat.mul_one]

/-- Scale the entire divisor list of `t` by `d`. A proper divisor `d * t`
makes every scaled weight proper, and multiplication by `d` is injective. -/
theorem pseudoperfectOfScaledDivisorBlock {n d t : ℕ}
    (hproper : d * t ∈ n.properDivisors)
    (he : ∑ x ∈ n.divisors, x = 2 * n + d * (∑ a ∈ t.divisors, a)) : n.Pseudoperfect := by
  obtain ⟨hdiv, hlt⟩ := Nat.mem_properDivisors.mp hproper
  have hpos := Nat.pos_of_mem_properDivisors hproper
  have hd := Nat.pos_of_mul_pos_right hpos
  have ht := Nat.pos_of_mul_pos_left hpos
  apply pseudoperfectOfRepresentedExcess (Nat.zero_lt_of_lt hlt) he
    (t := t.divisors.image (d * ·))
  · intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    have had := Nat.dvd_of_mem_divisors ha
    exact Nat.mem_properDivisors.mpr ⟨(Nat.mul_dvd_mul_left d had).trans hdiv,
      (Nat.mul_le_mul_left d (Nat.le_of_dvd ht had)).trans_lt hlt⟩
  · rw [Finset.sum_image (fun _ _ _ _ hab => mul_left_cancel₀ hd.ne' hab), Finset.mul_sum]

/-- The excess of `146418825` is `25 + 25 * 29`. -/
theorem pseudoperfect146418825 : Nat.Pseudoperfect 146418825 := by
  apply pseudoperfectOfTwoDivisorExcess (d := 25) (r := 29) (by decide)
  · exact Nat.mem_properDivisors.mpr ⟨by decide, by decide⟩
  have hfactor : (146418825 : ℕ) = 3 * (25 * (7 * (29 * (59 * 163)))) := by norm_num
  rw [hfactor, (show Nat.Coprime 3 (25 * (7 * (29 * (59 * 163)))) by decide).sum_divisors_mul,
    (show Nat.Coprime 25 (7 * (29 * (59 * 163))) by decide).sum_divisors_mul,
    (show Nat.Coprime 7 (29 * (59 * 163)) by decide).sum_divisors_mul,
    (show Nat.Coprime 29 (59 * 163) by decide).sum_divisors_mul,
    (show Nat.Coprime 59 163 by decide).sum_divisors_mul]
  have primeSum {p : ℕ} (hp : p.Prime) : (∑ x ∈ p.divisors, x) = 1 + p := by
    rw [hp.divisors]
    simp [Ne.symm hp.ne_one]
  have squareSum : (∑ x ∈ (25 : ℕ).divisors, x) = 31 := by decide
  rw [primeSum (p := 3) (by decide), squareSum, primeSum (p := 7) (by decide),
    primeSum (p := 29) (by decide), primeSum (p := 59) (by decide),
    primeSum (p := 163) (by norm_num)] <;> norm_num

end OddWeird
