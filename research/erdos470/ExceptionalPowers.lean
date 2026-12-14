import PrimitiveReduction
import Mathlib.Data.Nat.Factorization.Defs

namespace OddWeird

/-- The primes whose exact powers in `n` are exceptional, meaning that
the exponent is not one or the prime is not a Mersenne prime. -/
noncomputable def exceptionalPrimes (n : ℕ) : Finset ℕ := by
  classical
  exact n.primeFactors.filter (fun p => n.factorization p ≠ 1 ∨ ¬ ∃ j : ℕ, p + 1 = 2 ^ j)

/-- An exceptional prime of a positive divisor is exceptional in the original number. -/
theorem exceptionalPrimes_subset_of_dvd {d n : ℕ} (hn : 0 < n) (hdn : d ∣ n) :
    exceptionalPrimes d ⊆ exceptionalPrimes n := by
  classical
  intro p hp
  rw [exceptionalPrimes, Finset.mem_filter] at hp ⊢
  obtain ⟨hmem, hexceptional⟩ := hp
  refine ⟨Nat.primeFactors_mono hdn hn.ne' hmem, ?_⟩
  rcases hexceptional with hpow | hMersenne
  · left
    obtain ⟨hprime, hpd, hd0⟩ := Nat.mem_primeFactors.mp hmem
    have hpos := Nat.Prime.factorization_pos_of_dvd hprime hd0 hpd
    have hle := (Nat.factorization_le_iff_dvd hd0 hn.ne').mpr hdn p
    omega
  · exact Or.inr hMersenne

/-- The number of exceptional exact prime powers cannot increase on divisors. -/
theorem exceptionalPrimes_card_le_of_dvd {d n : ℕ} (hn : 0 < n) (hdn : d ∣ n) :
    (exceptionalPrimes d).card ≤ (exceptionalPrimes n).card :=
  Finset.card_le_card (exceptionalPrimes_subset_of_dvd hn hdn)

private theorem primitiveWeirdDivisor {n : ℕ} (hn : n.Weird) :
    ∃ d : ℕ, d ∣ n ∧ d.Weird ∧ ∀ m ∈ d.properDivisors, m.Deficient := by
  have hex : ∃ d : ℕ, d ∣ n ∧ ¬ d.Deficient :=
    ⟨n, dvd_rfl, not_lt_of_gt hn.1⟩
  let d := Nat.find hex
  obtain ⟨hd, hdef⟩ : d ∣ n ∧ ¬ d.Deficient := Nat.find_spec hex
  have hdpos := Nat.pos_of_dvd_of_pos hd hn.1.pos
  have hnp : ¬ d.Pseudoperfect := by
    intro hp
    obtain ⟨k, hk⟩ := hd
    have hkpos : 0 < k := Nat.pos_of_mul_pos_left (hk ▸ hn.1.pos)
    exact hn.2 (hk.symm ▸ scalePseudoperfect hp hkpos)
  refine ⟨d, hd, ⟨?_, hnp⟩, ?_⟩
  · by_contra hab
    exact hnp ((Nat.perfect_iff_not_abundant_and_not_deficient hdpos.ne).2
      ⟨hab, hdef⟩).pseudoperfect
  · intro m hm
    obtain ⟨hmd, hlt⟩ := Nat.mem_properDivisors.mp hm
    by_contra hnot
    exact (not_le_of_gt hlt) (Nat.find_min' hex ⟨hmd.trans hd, hnot⟩)

/-- A primitive exclusion in an additional divisor-closed sector applies
to every odd weird number in that sector with the same exceptional count bound. -/
theorem noOddWeirdInExceptionalSectorOfPrimitive {k : ℕ} {P : ℕ → Prop}
    (hclosed : ∀ {d n : ℕ}, d ∣ n → P n → P d)
    (verify : ∀ d : ℕ, Odd d → P d → d.Abundant →
      (exceptionalPrimes d).card ≤ k →
      (∀ m ∈ d.properDivisors, m.Deficient) → d.Pseudoperfect) :
    ∀ n : ℕ, Odd n → P n → (exceptionalPrimes n).card ≤ k → ¬ n.Weird := by
  intro n ho hnP hcard hn
  obtain ⟨d, hd, hdw, hproper⟩ := primitiveWeirdDivisor hn
  exact hdw.2 (verify d (ho.of_dvd_nat hd) (hclosed hd hnP) hdw.1
    ((exceptionalPrimes_card_le_of_dvd hn.1.pos hd).trans hcard) hproper)

end OddWeird
