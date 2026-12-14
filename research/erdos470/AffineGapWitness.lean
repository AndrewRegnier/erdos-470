import DivisorLayerDigits
import Excess

namespace OddWeird

open Finset

/-- If the excess exceeds the sum of all base divisors and lies below twice
every tail prime, an excess representation would use exactly one tail prime.
A missing complementary base sum at every eligible prime therefore certifies
weirdness. -/
theorem weirdOfSingleLargeTailDivisor {m k e : ℕ} (hm : 0 < m)
    (hgap : (∑ d ∈ m.divisors, d) < e)
    (heq : (∑ d ∈ (m * k).divisors, d) = 2 * (m * k) + e)
    (hlarge : ∀ p : ℕ, p.Prime → p ∣ k → e < 2 * p)
    (hmissing : ∀ p : ℕ, p.Prime → p ∣ k → p ≤ e →
      ¬ AttainedSum m.divisors (e - p)) : (m * k).Weird := by
  apply weirdOfMissingExcess (Nat.zero_le _ |>.trans_lt hgap) heq
  intro S hS hsum
  have hbound (d : ℕ) (hd : d ∈ S) : d ≤ e := by
    rw [← hsum]
    exact single_le_sum (f := fun x : ℕ => x) (fun _ _ => Nat.zero_le _) hd
  have houtside (d : ℕ) (hd : d ∈ S) (hdm : d ∉ m.divisors) : d.Prime ∧ d ∣ k := by
    have hdc : ¬ d.Coprime k := fun hc =>
      hdm (Nat.mem_divisors.mpr ⟨hc.dvd_of_dvd_mul_right
        (Nat.mem_properDivisors.mp (hS hd)).1, hm.ne'⟩)
    obtain ⟨p, hp, hpd, hpk⟩ := Nat.Prime.not_coprime_iff_dvd.mp hdc
    obtain ⟨a, ha⟩ := hpd
    have ha₀ : 0 < a := Nat.pos_of_mul_pos_left (ha ▸ Nat.pos_of_mem_properDivisors (hS hd))
    have ha₁ : a = 1 := by
      by_contra! h
      have hl := Nat.mul_le_mul_left p (show 2 ≤ a by omega)
      rw [mul_comm p 2, ← ha] at hl
      exact (hlarge p hp hpk).not_ge (hl.trans (hbound d hd))
    have heq : d = p := by simpa [ha₁] using ha
    exact heq.symm ▸ ⟨hp, hpk⟩
  have hnot : ¬ S ⊆ m.divisors := by
    intro h
    have hle := sum_le_sum_of_subset (f := fun d : ℕ => d) h
    omega
  obtain ⟨p, hpS, hpm⟩ := Finset.not_subset.mp hnot
  have ⟨hp, hpk⟩ := houtside p hpS hpm
  have hsub : S.erase p ⊆ m.divisors := by
    intro d hd
    obtain ⟨hdp, hdS⟩ := mem_erase.mp hd
    by_contra! hdm
    obtain ⟨hdprime, hdk⟩ := houtside d hdS hdm
    have hpair : ({d, p} : Finset ℕ) ⊆ S := by
      simp only [insert_subset_iff, singleton_subset_iff]
      exact ⟨hdS, hpS⟩
    have hpnot : d ∉ ({p} : Finset ℕ) := by simpa using hdp
    have hle := sum_le_sum_of_subset (f := fun x : ℕ => x) hpair
    rw [sum_insert hpnot, sum_singleton, hsum] at hle
    have h₁ := hlarge p hp hpk
    have h₂ := hlarge d hdprime hdk
    omega
  have herase := sum_erase_add (s := S) (f := fun d : ℕ => d) hpS
  exact hmissing p hp hpk (hbound p hpS) ⟨S.erase p, hsub, by omega⟩

private theorem twoMissingFromOddDivisors {m : ℕ} (ho : Odd m) :
    ¬ AttainedSum m.divisors 2 := by
  rintro ⟨S, hS, he⟩
  have hsmall : S ⊆ {1} := by
    intro d hd
    have hle := single_le_sum (f := fun x : ℕ => x) (fun _ _ => Nat.zero_le _) hd
    obtain ⟨j, hj⟩ := ho.of_dvd_nat (Nat.dvd_of_mem_divisors (hS hd))
    simp only [mem_singleton]
    omega
  have hle := sum_le_sum_of_subset (f := fun d : ℕ => d) hsmall
  simp only [sum_singleton] at hle
  omega

private theorem missingDeficiencySixAffineDigits {m x : ℕ} (hm : 9 ≤ m) (ho : Odd m)
    (hσ : (∑ d ∈ m.divisors, d) + 6 = 2 * m)
    (hx : x = m + 2 ∨ x = m - 2 ∨ x = m - 4 ∨ x = m - 8) :
    ¬ AttainedSum m.divisors x := by
  rintro ⟨S, hS, hs⟩
  have htwo := twoMissingFromOddDivisors ho
  have hpSum : (∑ d ∈ m.properDivisors, d) + 6 = m := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hσ
    omega
  by_cases hmS : m ∈ S
  · have hle := single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _) hmS
    have hx' : x = m + 2 := by omega
    have he := sum_erase_add (s := S) (f := fun d : ℕ => d) hmS
    apply htwo
    exact ⟨S.erase m, erase_subset m S |>.trans hS, by omega⟩
  · have hproper : S ⊆ m.properDivisors := by
      intro d hd
      have hdvd := Nat.dvd_of_mem_divisors (hS hd)
      have hle := Nat.le_of_dvd (by omega : 0 < m) hdvd
      have hne : d ≠ m := fun h => hmS (h ▸ hd)
      exact Nat.mem_properDivisors.mpr ⟨hdvd, by omega⟩
    have hle := sum_le_sum_of_subset (f := fun d : ℕ => d) hproper
    have hx' : x = m - 8 := by omega
    have he := sum_sdiff (f := fun d : ℕ => d) hproper
    apply htwo
    exact ⟨m.properDivisors \ S, sdiff_subset.trans Nat.properDivisors_subset_divisors, by omega⟩

/-- A deficiency-six odd core with this affine tail-prime restriction gives
an odd weird number whenever the stated exact excess identity holds. -/
theorem oddWeirdOfDeficiencySixAffineTail {m k s : ℕ} (hm : 9 ≤ m) (ho : Odd m) (hs : 4 < s)
    (hσ : (∑ d ∈ m.divisors, d) + 6 = 2 * m)
    (heq : (∑ d ∈ (m * k).divisors, d) = 2 * (m * k) + (2 * m + s))
    (htail : ∀ p : ℕ, p.Prime → p ∣ k → p ≤ 2 * m + s →
      p = m + s - 2 ∨ p = m + s + 2 ∨ p = m + s + 4 ∨ p = m + s + 8) :
    (m * k).Weird ∧ Odd (m * k) := by
  have hlarge (p : ℕ) (hp : p.Prime) (hpk : p ∣ k) : 2 * m + s < 2 * p := by
    by_cases hle : p ≤ 2 * m + s
    · have h := htail p hp hpk hle
      omega
    · omega
  have hk : Odd k := by
    rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
    intro hk₂
    have h := hlarge 2 Nat.prime_two hk₂
    omega
  refine ⟨weirdOfSingleLargeTailDivisor (by omega) (by omega) heq hlarge ?_, ho.mul hk⟩
  intro p hp hpk hle
  apply missingDeficiencySixAffineDigits hm ho hσ
  have h := htail p hp hpk hle
  omega

end OddWeird
