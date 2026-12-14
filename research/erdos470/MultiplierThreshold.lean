import MultiplierGap

namespace OddWeird

/-- A coprime multiplier can make a weird number pseudoperfect only if the
divisors below the scaled layer have enough total weight to fill the scaled gap. -/
theorem multiplierLowerBoundOfPseudoperfect {w k δ : ℕ} (hw : w.Weird) (hc : w.Coprime k)
    (hp : (w * k).Pseudoperfect)
    (hgap : ∀ u ⊆ w.properDivisors, (∑ d ∈ u, d) < w → δ ≤ w - ∑ d ∈ u, d) :
    k * δ ≤ (∑ d ∈ w.divisors, d) * (∑ d ∈ k.properDivisors, d) := by
  obtain ⟨hpos, t, ht, hsum⟩ := hp
  have hk := Nat.pos_of_mul_pos_left hpos
  obtain ⟨u, hu, r, hsplit, hr⟩ := multiplierSubsetSumSplit hw.1.pos hk hc t ht hsum
  let a := ∑ d ∈ u, d
  change w * k = a * k + r at hsplit
  have hle : a ≤ w := Nat.le_of_mul_le_mul_right (by omega) hk
  have hne : a ≠ w := fun he => hw.2 ⟨hw.1.pos, u, hu, he⟩
  have hlt : a < w := lt_of_le_of_ne hle hne
  calc
    k * δ = δ * k := Nat.mul_comm k δ
    _ ≤ (w - a) * k := Nat.mul_le_mul_right k (hgap u hu hlt)
    _ = r := by rw [Nat.sub_mul]; omega
    _ ≤ _ := hr

/-- A base subset attaining `w - δ` and a subset outside the scaled
divisor layer attaining `δ * k` give a pseudoperfect representation of `w * k`. -/
theorem pseudoperfectOfMultiplierRemainder {w k δ : ℕ} (hw : 0 < w) (hk : 0 < k)
    (hδ : δ ≤ w) (u t : Finset ℕ) (hu : u ⊆ w.properDivisors)
    (huSum : ∑ d ∈ u, d = w - δ)
    (ht : t ⊆ (w * k).divisors \ w.divisors.image (· * k))
    (htSum : ∑ d ∈ t, d = δ * k) : (w * k).Pseudoperfect := by
  let v := u.image (· * k)
  have hv : v ⊆ (w * k).properDivisors := by
    intro d hd
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hd
    obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp (hu ha)
    exact Nat.mem_properDivisors.mpr
      ⟨Nat.mul_dvd_mul_right hdvd k, Nat.mul_lt_mul_of_pos_right hlt hk⟩
  have htProper : t ⊆ (w * k).properDivisors := by
    intro d hd
    obtain ⟨hdiv, hout⟩ := Finset.mem_sdiff.mp (ht hd)
    have hdvd := Nat.dvd_of_mem_divisors hdiv
    refine Nat.mem_properDivisors.mpr
      ⟨hdvd, lt_of_le_of_ne (Nat.le_of_dvd (Nat.mul_pos hw hk) hdvd) ?_⟩
    rintro rfl
    exact hout (Finset.mem_image_of_mem _ (Nat.mem_divisors_self w hw.ne'))
  have hvTop : v ⊆ w.divisors.image (· * k) :=
    Finset.image_subset_image (fun _ ha => Nat.properDivisors_subset_divisors (hu ha))
  have hdis : Disjoint v t :=
    Finset.disjoint_left.mpr (fun _ ha hb => (Finset.mem_sdiff.mp (ht hb)).2 (hvTop ha))
  have hvSum : (∑ d ∈ v, d) = (w - δ) * k := by
    rw [show v = u.image (· * k) from rfl,
      Finset.sum_image (fun _ _ _ _ h => mul_right_cancel₀ hk.ne' h), ← Finset.sum_mul, huSum]
  refine ⟨Nat.mul_pos hw hk, v ∪ t, Finset.union_subset hv htProper, ?_⟩
  rw [Finset.sum_union hdis, hvSum, htSum, ← Nat.add_mul, Nat.sub_add_cancel hδ]

end OddWeird
