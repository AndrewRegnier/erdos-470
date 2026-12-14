import MultiplierThreshold

namespace OddWeird

/-- A covered middle interval lets an attained undershoot decrease by almost
the full weight of the lower divisor layer, unless the product is pseudoperfect. -/
theorem bandDecrement {m h g R : ℕ} (hm : 0 < m) (hc : m.Coprime h)
    (hg : 0 < g) (hgm : g ≤ m) (hR : R < h) (u : Finset ℕ)
    (hu : u ⊆ m.properDivisors) (huSum : ∑ d ∈ u, d = m - g)
    (hnp : ¬ (m * h).Pseudoperfect) :
    let L := (∑ d ∈ m.divisors, d) * (∑ d ∈ h.properDivisors, d)
    2 * R ≤ L →
    (∀ y : ℕ, R ≤ y → y ≤ L - R →
      ∃ t ⊆ (m * h).divisors \ m.divisors.image (· * h), ∑ d ∈ t, d = y) →
    ∃ s ⊆ (m * h).properDivisors,
      (∑ d ∈ s, d) < m * h ∧ m * h - (∑ d ∈ s, d) + L ≤ h * g + R := by
  intro L hwidth hcover
  have hh : 0 < h := Nat.zero_lt_of_lt hR
  have hscaled : (m - g) * h = m * h - g * h := Nat.sub_mul ..
  have hupper : g * h ≤ m * h := Nat.mul_le_mul_right h hgm
  have hlower : h ≤ g * h := by
    simpa using Nat.mul_le_mul_right h (show 1 ≤ g by omega)
  by_cases hfull : L < g * h
  · obtain ⟨s, hs, hsSum⟩ := (multiplierSubsetSumEndpoints hm hh hc u hu).2
    change (∑ d ∈ s, d) = (∑ d ∈ u, d) * h + L at hsSum
    rw [huSum, hscaled] at hsSum
    exact ⟨s, hs, by omega, by rw [Nat.mul_comm h g]; omega⟩
  · have hfringe : L - R < g * h := by
      by_contra! hmiddle
      obtain ⟨t, ht, htSum⟩ := hcover (g * h) (hR.le.trans hlower) hmiddle
      exact hnp (pseudoperfectOfMultiplierRemainder hm hh hgm u t hu huSum ht htSum)
    obtain ⟨t, ht, htSum⟩ := hcover (L - R) (by omega) le_rfl
    let v := u.image (· * h)
    have hv : v ⊆ (m * h).properDivisors := by
      intro d hd
      obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hd
      obtain ⟨had, hal⟩ := Nat.mem_properDivisors.mp (hu ha)
      exact Nat.mem_properDivisors.mpr
        ⟨Nat.mul_dvd_mul_right had h, Nat.mul_lt_mul_of_pos_right hal hh⟩
    have htProper : t ⊆ (m * h).properDivisors := by
      intro d hd
      obtain ⟨hdiv, hnot⟩ := Finset.mem_sdiff.mp (ht hd)
      have hdvd := Nat.dvd_of_mem_divisors hdiv
      refine Nat.mem_properDivisors.mpr
        ⟨hdvd, lt_of_le_of_ne (Nat.le_of_dvd (Nat.mul_pos hm hh) hdvd) ?_⟩
      rintro rfl
      exact hnot (Finset.mem_image_of_mem _ (Nat.mem_divisors_self m hm.ne'))
    have hvTop : v ⊆ m.divisors.image (· * h) := Finset.image_subset_image
      (fun _ ha => Nat.properDivisors_subset_divisors (hu ha))
    have hdis : Disjoint v t := Finset.disjoint_left.mpr
      (fun _ ha hb => (Finset.mem_sdiff.mp (ht hb)).2 (hvTop ha))
    have hvSum : (∑ d ∈ v, d) = m * h - g * h := by
      rw [show v = u.image (· * h) from rfl,
        Finset.sum_image (fun _ _ _ _ he => mul_right_cancel₀ hh.ne' he),
        ← Finset.sum_mul, huSum, hscaled]
    have hsSum := Finset.sum_union (f := fun d : ℕ => d) hdis
    rw [hvSum, htSum] at hsSum
    refine ⟨v ∪ t, Finset.union_subset hv htProper, by omega, ?_⟩
    rw [Nat.mul_comm h g]
    omega

end OddWeird
