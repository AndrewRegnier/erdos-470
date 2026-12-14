import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.FactorisationProperties

namespace OddWeird

private theorem sumScaled {k : ℕ} (hk : 0 < k) (s : Finset ℕ) :
    (∑ d ∈ s.image (· * k), d) = (∑ d ∈ s, d) * k := by
  rw [Finset.sum_image, Finset.sum_mul]
  intro a _ b _ hab
  exact mul_right_cancel₀ hk.ne' hab

private theorem sumLowerLayers {w k : ℕ} (hw : 0 < w) (hk : 0 < k) (hc : w.Coprime k) :
    (∑ d ∈ (w * k).divisors \ w.divisors.image (· * k), d) =
      (∑ d ∈ w.divisors, d) * (∑ d ∈ k.properDivisors, d) := by
  have htop : w.divisors.image (· * k) ⊆ (w * k).divisors := by
    intro x hx
    obtain ⟨d, hd, rfl⟩ := Finset.mem_image.mp hx
    exact Nat.mem_divisors.mpr
      ⟨Nat.mul_dvd_mul_right (Nat.dvd_of_mem_divisors hd) k, (Nat.mul_pos hw hk).ne'⟩
  have hsum := Finset.sum_sdiff (f := fun x : ℕ => x) htop
  rw [hc.sum_divisors_mul, Nat.sum_divisors_eq_sum_properDivisors_add_self (n := k),
    Nat.mul_add, sumScaled hk] at hsum
  omega

/-- Split a proper-divisor subset sum of a coprime product into its top
layer and a remainder bounded by the total weight below that layer. -/
theorem multiplierSubsetSumSplit {w k z : ℕ} (hw : 0 < w) (hk : 0 < k)
    (hc : w.Coprime k) (t : Finset ℕ) (ht : t ⊆ (w * k).properDivisors)
    (hz : ∑ d ∈ t, d = z) :
    ∃ u ⊆ w.properDivisors, ∃ r : ℕ,
      z = (∑ d ∈ u, d) * k + r ∧
      r ≤ (∑ d ∈ w.divisors, d) * (∑ d ∈ k.properDivisors, d) := by
  classical
  let top := w.divisors.image (· * k)
  let u := w.properDivisors.filter (fun d => d * k ∈ t)
  let v := u.image (· * k)
  have hv : v ⊆ t := by
    intro x hx
    obtain ⟨d, hd, rfl⟩ := Finset.mem_image.mp hx
    exact (Finset.mem_filter.mp hd).2
  have hrest : t \ v ⊆ (w * k).divisors \ top := by
    intro x hx
    obtain ⟨hxt, hxv⟩ := Finset.mem_sdiff.mp hx
    refine Finset.mem_sdiff.mpr ⟨Nat.properDivisors_subset_divisors (ht hxt), ?_⟩
    intro hxtop
    obtain ⟨d, hd, rfl⟩ := Finset.mem_image.mp hxtop
    have hlt := (Nat.mem_properDivisors.mp (ht hxt)).2
    exact hxv (Finset.mem_image.mpr ⟨d, Finset.mem_filter.mpr
      ⟨Nat.mem_properDivisors.mpr
        ⟨Nat.dvd_of_mem_divisors hd, Nat.lt_of_mul_lt_mul_right hlt⟩, hxt⟩, rfl⟩)
  have hleft := Finset.sum_sdiff (f := fun x : ℕ => x) hv
  have hle := Finset.sum_le_sum_of_subset (f := fun x : ℕ => x) hrest
  change (∑ d ∈ t \ v, d) ≤ (∑ d ∈ (w * k).divisors \ w.divisors.image (· * k), d) at hle
  rw [sumLowerLayers hw hk hc] at hle
  rw [hz, show (∑ d ∈ v, d) = _ from sumScaled hk u] at hleft
  exact ⟨u, Finset.filter_subset _ _, ∑ d ∈ t \ v, d, by omega, by omega⟩

/-- A base subset sum can be scaled with either no lower-layer divisors or
all of them. -/
theorem multiplierSubsetSumEndpoints {w k : ℕ} (hw : 0 < w) (hk : 0 < k)
    (hc : w.Coprime k) (u : Finset ℕ) (hu : u ⊆ w.properDivisors) :
    (∃ t ⊆ (w * k).properDivisors, ∑ d ∈ t, d = (∑ d ∈ u, d) * k) ∧
      ∃ t ⊆ (w * k).properDivisors, ∑ d ∈ t, d =
        (∑ d ∈ u, d) * k + (∑ d ∈ w.divisors, d) * (∑ d ∈ k.properDivisors, d) := by
  classical
  let v := u.image (· * k)
  let top := w.divisors.image (· * k)
  let lower := (w * k).divisors \ top
  have hv : v ⊆ (w * k).properDivisors := by
    intro x hx
    obtain ⟨d, hd, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp (hu hd)
    exact Nat.mem_properDivisors.mpr
      ⟨Nat.mul_dvd_mul_right hdvd k, Nat.mul_lt_mul_of_pos_right hlt hk⟩
  have hvtop : v ⊆ top :=
    Finset.image_subset_image (fun d hd => Nat.properDivisors_subset_divisors (hu hd))
  have hltop : lower ⊆ (w * k).properDivisors := by
    intro x hx
    obtain ⟨hxd, hxnt⟩ := Finset.mem_sdiff.mp hx
    have hdvd := Nat.dvd_of_mem_divisors hxd
    refine Nat.mem_properDivisors.mpr
      ⟨hdvd, lt_of_le_of_ne (Nat.le_of_dvd (Nat.mul_pos hw hk) hdvd) ?_⟩
    intro he
    subst x
    exact hxnt (Finset.mem_image_of_mem _ (Nat.mem_divisors.mpr ⟨dvd_refl w, hw.ne'⟩))
  have hdis : Disjoint v lower := Finset.disjoint_left.mpr (fun _ ha hb =>
    (Finset.mem_sdiff.mp hb).2 (hvtop ha))
  refine ⟨⟨v, hv, sumScaled hk u⟩, v ∪ lower, Finset.union_subset hv hltop, ?_⟩
  rw [Finset.sum_union hdis, show (∑ d ∈ v, d) = _ from sumScaled hk u]
  exact congrArg (_ + ·) (sumLowerLayers hw hk hc)

/-- If no base subset sum lies strictly between two given values, the
corresponding scaled gap can only be shortened by the lower layers. -/
theorem multiplierSubsetSumGap {w k z lo hi : ℕ} (hw : 0 < w) (hk : 0 < k)
    (hc : w.Coprime k)
    (hgap : ∀ u ⊆ w.properDivisors, (∑ d ∈ u, d) ≤ lo ∨ hi ≤ (∑ d ∈ u, d))
    (t : Finset ℕ) (ht : t ⊆ (w * k).properDivisors) (hz : ∑ d ∈ t, d = z) :
    z ≤ lo * k + (∑ d ∈ w.divisors, d) * (∑ d ∈ k.properDivisors, d) ∨ hi * k ≤ z := by
  obtain ⟨u, hu, r, hsplit, hr⟩ := multiplierSubsetSumSplit hw hk hc t ht hz
  rcases hgap u hu with hbelow | habove
  · left
    rw [hsplit]
    exact Nat.add_le_add (Nat.mul_le_mul_right k hbelow) hr
  · right
    rw [hsplit]
    exact (Nat.mul_le_mul_right k habove).trans (Nat.le_add_right _ _)

/-- A coprime multiplier with lower layers of total weight less than itself
leaves a gap of at least its own size above a weird number times the multiplier. -/
theorem multiplierGapAbove {w k z : ℕ} (hw : w.Weird) (hc : w.Coprime k)
    (hsmall : (∑ d ∈ w.divisors, d) * (∑ d ∈ k.properDivisors, d) < k)
    (t : Finset ℕ) (ht : t ⊆ (w * k).properDivisors)
    (hz : ∑ d ∈ t, d = z) (habove : w * k < z) :
    w * k + k ≤ z := by
  have hwpos : 0 < w := Nat.pos_of_ne_zero (fun he => Nat.not_weird_zero (he ▸ hw))
  have hkpos : 0 < k := by omega
  obtain ⟨u, hu, r, hsplit, hr⟩ := multiplierSubsetSumSplit hwpos hkpos hc t ht hz
  let a := ∑ d ∈ u, d
  change z = a * k + r at hsplit
  have hne : a ≠ w := fun he => hw.2 ⟨hwpos, u, hu, he⟩
  rcases lt_or_gt_of_ne hne with hbelow | hmore
  · have hbound := Nat.mul_le_mul_right k (show a + 1 ≤ w by omega)
    rw [Nat.add_mul, Nat.one_mul] at hbound
    omega
  · have hbound := Nat.mul_le_mul_right k (show w + 1 ≤ a by omega)
    rw [Nat.add_mul, Nat.one_mul] at hbound
    omega

end OddWeird
