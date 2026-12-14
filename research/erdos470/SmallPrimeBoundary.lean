import PrimitiveReduction
import Mathlib.Data.Nat.Factorization.Basic

namespace OddWeird

/-- The squarefree product of 3, 5, 7, 11 and 13 has a proper-divisor representation. -/
theorem pseudoperfect15015 : (15015 : ℕ).Pseudoperfect := by
  refine ⟨by decide, {5005, 3003, 2145, 1365, 1155, 1001, 455, 385, 231, 165, 105},
    ?_, by decide⟩
  intro d hd
  apply Nat.mem_properDivisors.mpr
  simp only [Finset.mem_insert, Finset.mem_singleton] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide

/-- An odd weird number exists exactly when one exists with at least one of
the five specified primes missing and every missing prime giving a pseudoperfect
one-step extension. -/
theorem oddWeirdIffSmallPrimeBoundary :
    (∃ n : ℕ, n.Weird ∧ Odd n) ↔
    ∃ w : ℕ, w.Weird ∧ Odd w ∧
      (∃ p ∈ ({3, 5, 7, 11, 13} : Finset ℕ), ¬ p ∣ w) ∧
      (∀ p ∈ ({3, 5, 7, 11, 13} : Finset ℕ), ¬ p ∣ w → (w * p).Pseudoperfect) := by
  classical
  constructor
  · rintro ⟨n, hn, hno⟩
    let S : Finset ℕ := {3, 5, 7, 11, 13}
    have hprod : ∏ p ∈ S, p = 15015 := by decide
    let score (v : ℕ) := (v.primeFactors ∩ S).card
    let Witness (r : ℕ) := ∃ v : ℕ, v.Weird ∧ Odd v ∧ score v = r
    have hbound (v : ℕ) : score v ≤ S.card :=
      Finset.card_le_card Finset.inter_subset_right
    obtain ⟨w, hw, hwo, hscore⟩ := Nat.findGreatest_spec (P := Witness) (hbound n)
      ⟨n, hn, hno, rfl⟩
    have hprime {p : ℕ} (hp : p ∈ S) : p.Prime := by
      change p ∈ ({3, 5, 7, 11, 13} : Finset ℕ) at hp
      simp only [Finset.mem_insert, Finset.mem_singleton] at hp
      rcases hp with rfl | rfl | rfl | rfl | rfl <;> decide
    have hmissing : ∃ p ∈ S, ¬ p ∣ w := by
      by_contra! hall
      have hsub : S ⊆ w.primeFactors := fun p hp =>
        (hprime hp).mem_primeFactors (hall p hp) hw.1.pos.ne'
      have hdvd : 15015 ∣ w := by
        rw [← hprod]
        exact (Finset.prod_dvd_prod_of_subset _ _ _ hsub).trans w.prod_primeFactors_dvd
      obtain ⟨k, hk⟩ := hdvd
      exact hw.2 (hk ▸ scalePseudoperfect pseudoperfect15015
        (Nat.pos_of_mul_pos_left (hk ▸ hw.1.pos)))
    refine ⟨w, hw, hwo, hmissing, ?_⟩
    intro p hp hfresh
    have hp' := hprime hp
    have hwp : w ∣ w * p := ⟨p, rfl⟩
    have hne : w * p ≠ 0 := mul_ne_zero hw.1.pos.ne' hp'.ne_zero
    have hlt : score w < score (w * p) := by
      apply Finset.card_lt_card
      apply Finset.ssubset_iff_subset_ne.mpr
      refine ⟨?_, ?_⟩
      · intro q hq
        obtain ⟨hqw, hqS⟩ := Finset.mem_inter.mp hq
        exact Finset.mem_inter.mpr ⟨Nat.primeFactors_mono hwp hne hqw, hqS⟩
      · intro heq
        have hmem : p ∈ (w * p).primeFactors ∩ S :=
          Finset.mem_inter.mpr ⟨hp'.mem_primeFactors (dvd_mul_left p w) hne, hp⟩
        have hold : p ∈ w.primeFactors ∩ S := heq ▸ hmem
        exact hfresh (Nat.dvd_of_mem_primeFactors (Finset.mem_inter.mp hold).1)
    by_contra hstep
    have hpd : p ∣ 15015 := hprod ▸ Finset.dvd_prod_of_mem id hp
    have hpo : Odd p := (by decide : Odd (15015 : ℕ)).of_dvd_nat hpd
    have hnew : Witness (score (w * p)) :=
      ⟨w * p, ⟨hw.1.of_dvd hwp hne, hstep⟩, hwo.mul hpo, rfl⟩
    have hmax := Nat.le_findGreatest (hbound (w * p)) hnew
    exact (not_le_of_gt hlt) (hscore ▸ hmax)
  · rintro ⟨w, hw, hwo, _⟩
    exact ⟨w, hw, hwo⟩

end OddWeird
