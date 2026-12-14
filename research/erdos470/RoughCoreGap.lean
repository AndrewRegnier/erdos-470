import FirstGapLayers
import Excess

namespace OddWeird

/-- The full divisor m and the total of the proper divisors enclose an
unrepresentable interval. A rough tail preserves it as an excess gap. -/
theorem oddWeirdOfRoughCoreGap {m k e : ℕ} (hm : Odd m) (hk : Odd k)
    (ht : 1 < k) (hlo : (∑ d ∈ m.properDivisors, d) < e) (hhi : e < m)
    (hrough : ∀ p : ℕ, p.Prime → p ∣ k → e < p)
    (heq : (∑ d ∈ (m*k).divisors, d) = 2*(m*k)+e) :
    (m*k).Weird ∧ Odd (m*k) := by
  refine ⟨weirdOfMissingExcess (by omega) heq ?_, hm.mul hk⟩
  intro s hs he
  obtain ⟨v, hv, hsum⟩ := (firstGapBelowRoughTail (by omega : 0 < m) ht hrough).mp ⟨s,hs,he⟩
  have hsub : v ⊆ m.properDivisors := by
    intro d hd
    have hle : d ≤ e := hsum ▸ Finset.single_le_sum (f := fun x : ℕ => x)
      (fun _ _ => Nat.zero_le _) hd
    exact Nat.mem_properDivisors.mpr ⟨(Nat.mem_divisors.mp (hv hd)).1, hle.trans_lt hhi⟩
  have hbound := Finset.sum_le_sum_of_subset (f := fun x : ℕ => x) hsub
  omega

/-- Two explicit equations, with reduced index 35/32, in the rough gap of 105. -/
theorem roughCore105Witness {k t : ℕ} (hk : Odd k) (ht : 1 < k)
    (hc : Nat.Coprime 105 k) (htarget : t = 15 ∨ t = 17)
    (hrough : ∀ p : ℕ, p.Prime → p ∣ k → 6*t < p)
    (heq : 32*(∑ i ∈ k.divisors, i) = 35*k+t) :
    (105*k).Weird ∧ Odd (105*k) := by
  have hs : (∑ d ∈ (105 : ℕ).divisors, d) = 192 := by decide
  have hsmall : (∑ d ∈ (105 : ℕ).properDivisors, d) = 87 := by decide
  apply oddWeirdOfRoughCoreGap (e:=6*t) (by decide : Odd (105:ℕ)) hk ht
    (by omega) (by omega) hrough
  rw [hc.sum_divisors_mul, hs]
  omega

/-- Above one third of the excess, every small divisor that uses the
odd tail is itself a single prime. A finite palette can certify the gap. -/
theorem oddWeirdOfSmallPrimePalette {m k e : ℕ} {S : Finset ℕ}
    (hm : Odd m) (hk : Odd k) (he : 0 < e)
    (hprimes : ∀ p : ℕ, p.Prime → p ∣ k → e < 3*p ∧ (p ≤ e → p ∈ S))
    (hmiss : ∀ s ∈ (m.divisors ∪ S).powerset, ∑ d ∈ s, d ≠ e)
    (heq : (∑ d ∈ (m*k).divisors, d) = 2*(m*k)+e) :
    (m*k).Weird ∧ Odd (m*k) := by
  refine ⟨weirdOfMissingExcess he heq ?_, hm.mul hk⟩
  intro s hs hsum
  apply hmiss s _ hsum
  apply Finset.mem_powerset.mpr
  intro d hd
  have hle : d ≤ e := hsum ▸ Finset.single_le_sum (f := fun x : ℕ => x)
      (fun _ _ => Nat.zero_le _) hd
  have hdvd := (Nat.mem_properDivisors.mp (hs hd)).1
  by_cases hc : d.Coprime k
  · exact Finset.mem_union_left _ (Nat.mem_divisors.mpr
      ⟨hc.dvd_of_dvd_mul_right hdvd, (by obtain ⟨v,hv⟩ := hm; omega)⟩)
  · obtain ⟨q,hq,hqd,hqk⟩ := Nat.Prime.not_coprime_iff_dvd.mp hc
    obtain ⟨v,hv⟩ := hqd
    have hod := (hm.mul hk).of_dvd_nat hdvd
    rw [hv] at hod
    have hvodd := (Nat.odd_mul.mp hod).2
    have hp := hprimes q hq hqk
    have hvone : v = 1 := by
      by_contra h
      obtain ⟨j,hj⟩ := hvodd
      have hv3 : 3 ≤ v := by omega
      have hbig := Nat.mul_le_mul_right q hv3
      rw [Nat.mul_comm v q, ← hv] at hbig
      omega
    subst v
    simp only [mul_one] at hv
    exact Finset.mem_union_right _ (hv ▸ hp.2 (hv ▸ hle))

set_option maxRecDepth 10000 in
/-- The prime 73 can be used at any exponent in the excess-90 aperture. -/
theorem core105NinetyWitness {k : ℕ} (hk : Odd k) (hc : Nat.Coprime 105 k)
    (hprimes : ∀ p : ℕ, p.Prime → p ∣ k → p = 73 ∨ 90 < p)
    (heq : 32*(∑ i ∈ k.divisors, i) = 35*k+15) :
    (105*k).Weird ∧ Odd (105*k) := by
  apply oddWeirdOfSmallPrimePalette (e:=90) (S:={73})
    (by decide : Odd (105:ℕ)) hk (by decide)
  · intro p hp hd
    rcases hprimes p hp hd with rfl | h
    · simp
    · exact ⟨by omega, by omega⟩
  · decide
  · have hs : (∑ d ∈ (105:ℕ).divisors, d) = 192 := by decide
    rw [hc.sum_divisors_mul, hs]
    omega

end OddWeird
