import DivisorLayerDigits
import Mathlib.NumberTheory.ArithmeticFunction.Misc

namespace OddWeird

open Finset

/-- For coprime factors, two divisor pairs with the same product have the
same cofactor component. -/
private theorem coprimeDivisorLayerUnique {m k d e x y : ℕ} (hc : m.Coprime k)
    (hd : d ∣ k) (he : e ∣ k) (hx : x ∣ m) (hy : y ∣ m) (hxy : d * x = e * y) : d = e := by
  apply Nat.dvd_antisymm
  · exact ((hc.of_dvd hy hd).symm.dvd_mul_right).mp (hxy ▸ dvd_mul_right d x)
  · exact ((hc.of_dvd hx he).symm.dvd_mul_right).mp (hxy.symm ▸ dvd_mul_right e y)

/-- Assemble subsets independently in each coprime divisor layer. The
layer indexed by the whole cofactor must omit the whole base. -/
theorem attainedCoprimeDivisorLayers {m k : ℕ} (hm : 0 < m) (hk : 0 < k) (hc : m.Coprime k)
    (B : ℕ → Finset ℕ) (hB : ∀ d ∈ k.divisors, B d ⊆ m.divisors) (hproper : m ∉ B k) :
    AttainedSum (m * k).properDivisors (∑ d ∈ k.divisors, d * (∑ x ∈ B d, x)) := by
  let layer (d : ℕ) := (B d).image (d * ·)
  have hdis : Set.PairwiseDisjoint (↑k.divisors) layer := by
    intro d hd e he hne
    change Disjoint (layer d) (layer e)
    rw [Finset.disjoint_left]
    intro a ha ha'
    obtain ⟨x, hx, rfl⟩ := mem_image.mp ha
    obtain ⟨y, hy, heq⟩ := mem_image.mp ha'
    exact hne (coprimeDivisorLayerUnique hc (Nat.dvd_of_mem_divisors hd) (Nat.dvd_of_mem_divisors he)
      (Nat.dvd_of_mem_divisors (hB d hd hx)) (Nat.dvd_of_mem_divisors (hB e he hy)) heq.symm)
  refine ⟨k.divisors.biUnion layer, ?_, ?_⟩
  · intro a ha
    obtain ⟨d, hd, ha⟩ := mem_biUnion.mp ha
    obtain ⟨x, hx, rfl⟩ := mem_image.mp ha
    have hdx := Nat.dvd_of_mem_divisors (hB d hd hx)
    have hdk := Nat.dvd_of_mem_divisors hd
    have hxm := Nat.le_of_dvd hm hdx
    have hdk' := Nat.le_of_dvd hk hdk
    refine Nat.mem_properDivisors.mpr ⟨by simpa [mul_comm] using Nat.mul_dvd_mul hdk hdx, ?_⟩
    rw [Nat.mul_comm m k]
    by_cases heq : d = k
    · subst d
      exact Nat.mul_lt_mul_of_pos_left (lt_of_le_of_ne hxm (fun he => hproper (he ▸ hx))) hk
    · exact (Nat.mul_le_mul_left d hxm).trans_lt (Nat.mul_lt_mul_of_pos_right
        (lt_of_le_of_ne hdk' heq) hm)
  · rw [Finset.sum_biUnion hdis]
    apply Finset.sum_congr rfl
    intro d hd
    have hd' := Nat.pos_of_mem_divisors hd
    rw [show layer d = (B d).image (d * ·) from rfl,
      Finset.sum_image (fun _ _ _ _ h => Nat.eq_of_mul_eq_mul_left hd' h), Finset.mul_sum]

/-- If the digits can represent the scaled cofactor deficiency, include
the full base at each proper cofactor divisor to complete the representation. -/
theorem pseudoperfectOfCofactorResidual {m k g H M : ℕ} (hm : 0 < m) (hk : 0 < k)
    (hc : m.Coprime k) (hM : m = g * M)
    (hkdef : (∑ d ∈ k.properDivisors, d) ≤ k)
    (hbase : ∀ z ≤ H, AttainedSum m.properDivisors (g * z))
    (f : ℕ → ℕ) (hf : ∀ d ∈ k.divisors, f d ≤ H)
    (hsum : (∑ d ∈ k.divisors, d * f d) = M * (k - ∑ d ∈ k.properDivisors, d)) :
    (m * k).Pseudoperfect := by
  classical
  let T := ∑ d ∈ k.properDivisors, d
  let D := k - T
  have hD : T + D = k := by rw [Nat.add_comm]; exact Nat.sub_add_cancel hkdef
  have hgot (d : ℕ) (hd : d ∈ k.divisors) : ∃ F ⊆ m.properDivisors, ∑ x ∈ F, x = g * f d :=
    hbase (f d) (hf d hd)
  let F (d : ℕ) : Finset ℕ := if hd : d ∈ k.divisors then (hgot d hd).choose else ∅
  have hF (d : ℕ) (hd : d ∈ k.divisors) :
      F d ⊆ m.properDivisors ∧ (∑ x ∈ F d, x) = g * f d := by
    simpa only [F, dif_pos hd] using (hgot d hd).choose_spec
  have hFm (d : ℕ) (hd : d ∈ k.divisors) : m ∉ F d := fun hx =>
    Nat.self_notMem_properDivisors ((hF d hd).1 hx)
  let B (d : ℕ) := if d ∈ k.properDivisors then insert m (F d) else F d
  have hB (d : ℕ) (hd : d ∈ k.divisors) : B d ⊆ m.divisors := by
    have hsub := (hF d hd).1.trans Nat.properDivisors_subset_divisors
    by_cases hdp : d ∈ k.properDivisors
    · simpa only [B, if_pos hdp] using insert_subset (Nat.mem_divisors_self m hm.ne') hsub
    · simpa only [B, if_neg hdp] using hsub
  have hBk : m ∉ B k := by
    simpa only [B, if_neg Nat.self_notMem_properDivisors] using hFm k (Nat.mem_divisors_self k hk.ne')
  have hweight (d : ℕ) (hd : d ∈ k.divisors) :
      d * (∑ x ∈ B d, x) = g * (d * f d) + if d ∈ k.properDivisors then m * d else 0 := by
    by_cases hdp : d ∈ k.properDivisors
    · rw [show B d = insert m (F d) from if_pos hdp, if_pos hdp, sum_insert (hFm d hd), (hF d hd).2]
      ring
    · rw [show B d = F d from if_neg hdp, if_neg hdp, (hF d hd).2, Nat.add_zero]
      ring
  have hwhole : (∑ d ∈ k.divisors, d * (∑ x ∈ B d, x)) = m * k := by
    rw [sum_congr rfl hweight, sum_add_distrib, ← mul_sum, hsum]
    have hfiltered : k.divisors.filter (· ∈ k.properDivisors) = k.properDivisors := by
      ext x
      exact ⟨fun h => (mem_filter.mp h).2,
        fun h => mem_filter.mpr ⟨Nat.properDivisors_subset_divisors h, h⟩⟩
    rw [← sum_filter, hfiltered, ← mul_sum]
    change g * (M * D) + m * T = m * k
    rw [← Nat.mul_assoc, ← hM, ← Nat.mul_add, Nat.add_comm D, hD]
  exact ⟨Nat.mul_pos hm hk, hwhole ▸ attainedCoprimeDivisorLayers hm hk hc B hB hBk⟩

/-- Full coverage by the bounded cofactor digits guarantees a
pseudoperfect extension whenever the deficient cofactor becomes abundant. -/
theorem pseudoperfectOfCofactorCoverage {m k g H : ℕ} (hm : 0 < m) (hc : m.Coprime k)
    (hg : g ∣ m) (hH : (∑ d ∈ m.properDivisors, d) = g * H)
    (hbase : ∀ z ≤ H, AttainedSum m.properDivisors (g * z))
    (hcover : ∀ z ≤ H * (∑ d ∈ k.divisors, d), ∃ f : ℕ → ℕ,
      (∀ d ∈ k.divisors, f d ≤ H) ∧ (∑ d ∈ k.divisors, d * f d) = z)
    (hkdef : k.Deficient) (hab : (m * k).Abundant) : (m * k).Pseudoperfect := by
  let S := ∑ d ∈ k.divisors, d
  let T := ∑ d ∈ k.properDivisors, d
  let D := k - T
  have hS : S = T + k := Nat.sum_divisors_eq_sum_properDivisors_add_self
  have hTk : T < k := hkdef
  have hD : T + D = k := by rw [Nat.add_comm]; exact Nat.sub_add_cancel hTk.le
  obtain ⟨M, hM⟩ := hg
  rw [Nat.abundant_iff_sum_divisors, hc.sum_divisors_mul,
    Nat.sum_divisors_eq_sum_properDivisors_add_self (n := m), hH] at hab
  change 2 * (m * k) < (g * H + m) * S at hab
  have hEq : 2 * (m * k) = m * S + m * D := by rw [hS, ← hD]; ring
  rw [hEq, Nat.add_mul] at hab
  have hlt : m * D < (g * H) * S := by omega
  rw [hM, Nat.mul_assoc, Nat.mul_assoc] at hlt
  have hres : M * D ≤ H * S := (Nat.lt_of_mul_lt_mul_left hlt).le
  obtain ⟨f, hf, hsum⟩ := hcover (M * D) hres
  exact pseudoperfectOfCofactorResidual hm hkdef.pos hc hM hTk.le hbase f hf hsum

end OddWeird
