import ProperPowerCoverage

namespace OddWeird

/-- A coprime factorization preserves coprimality with the divisor sum
on either factor, whenever the full product has this coprimality. -/
theorem coprimeSigmaOfCoprimeProduct {m k : ℕ} (hc : m.Coprime k)
    (h : (m*k).Coprime (∑ d ∈ (m*k).divisors, d)) :
    m.Coprime (∑ d ∈ m.divisors, d) := by
  rw [hc.sum_divisors_mul] at h
  exact Nat.Coprime.of_dvd (dvd_mul_right m k) (dvd_mul_right _ _) h

/-- The unattainable sum two blocks every common stride on an odd core
coprime to its divisor sum once its proper-divisor sum reaches two. -/
theorem noCoveredStrideOfCoprimeOddCore {m g : ℕ} (ho : Odd m)
    (h : m.Coprime (∑ d ∈ m.divisors, d)) (hgm : g ∣ m)
    (hgs : g ∣ ∑ d ∈ m.divisors, d) (hT : 2 ≤ ∑ d ∈ m.properDivisors, d) :
    ¬ CoversProperMultiples m g := by
  have hg : g=1 := Nat.dvd_one.mp (h ▸ Nat.dvd_gcd hgm hgs : g ∣ 1)
  subst g
  intro hcover
  obtain ⟨t,ht,hs⟩ := hcover 2 (by simpa using hT)
  simp only [Nat.one_mul] at hs
  have hsub : t ⊆ {1} := by
    intro d hd
    have hle := Finset.single_le_sum (f:=id) (fun i _ => Nat.zero_le i) hd
    obtain ⟨j,hj⟩ := ho.of_dvd_nat (Nat.mem_properDivisors.mp (ht hd)).1
    simp only [id_eq] at hle
    exact Finset.mem_singleton.mpr (by omega)
  have hsum := Finset.sum_le_sum_of_subset (f:=id) hsub
  simp only [Finset.sum_singleton, id_eq] at hsum
  omega

end OddWeird
