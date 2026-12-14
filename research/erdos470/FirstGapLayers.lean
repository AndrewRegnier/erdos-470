import Mathlib.Data.Finset.Card
import Mathlib.Data.Int.Interval
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OddWeird

private theorem cardRejected {J available domain : Finset ℤ} {f : ℤ → ℤ}
    (hinj : Function.Injective f) (hfit : ∀ y ∈ J, f y ∈ domain) :
    (J.filter (fun y => f y ∉ available)).card ≤ (domain \ available).card := by
  rw [← Finset.card_image_of_injective _ hinj]
  apply Finset.card_le_card
  intro x hx
  obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨hyJ, hyMissing⟩ := Finset.mem_filter.mp hy
  exact Finset.mem_sdiff.mpr ⟨hfit y hyJ, hyMissing⟩

/-- Nearby layer scales permit a one-dimensional family of representations.
Every missing sum rules out at most one family member in each layer. -/
theorem threeLayerFiniteHoles {p q k t : ℤ} (hpq : p < q)
    {J A B C IA IB IC : Finset ℤ}
    (hA : ∀ y ∈ J, t - (q - p) * y ∈ IA)
    (hB : ∀ y ∈ J, k - y ∈ IB)
    (hC : J ⊆ IC)
    (hcount : (IA \ A).card + (IB \ B).card + (IC \ C).card < J.card) :
    ∃ a ∈ A, ∃ b ∈ B, ∃ c ∈ C, p * k + t = a + p * b + q * c := by
  let f := fun y : ℤ => t - (q - p) * y
  let g := fun y : ℤ => k - y
  have hf : Function.Injective f := by
    intro x y h
    dsimp [f] at h
    exact mul_left_cancel₀ (show q - p ≠ 0 by linarith) (by linarith)
  have hg : Function.Injective g := by
    intro x y h
    dsimp [g] at h
    omega
  let badA := J.filter (fun y => f y ∉ A)
  let badB := J.filter (fun y => g y ∉ B)
  let badC := J.filter (fun y => y ∉ C)
  have ha := cardRejected (J := J) (available := A) hf hA
  have hb := cardRejected (J := J) (available := B) hg hB
  have hc := cardRejected (J := J) (available := C) Function.injective_id hC
  have hu := Finset.card_union_le (badA ∪ badB) badC
  have huv := Finset.card_union_le badA badB
  have hproper : (badA ∪ badB ∪ badC).card < J.card := by
    change badA.card ≤ (IA \ A).card at ha
    change badB.card ≤ (IB \ B).card at hb
    change badC.card ≤ (IC \ C).card at hc
    omega
  have hn : ¬ J ⊆ badA ∪ badB ∪ badC := fun hs =>
    (not_le_of_gt hproper) (Finset.card_le_card hs)
  obtain ⟨y, hyJ, hy⟩ := Finset.not_subset.mp hn
  have hfa : f y ∈ A := by
    by_contra h
    exact hy (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hyJ, h⟩)))
  have hgb : g y ∈ B := by
    by_contra h
    exact hy (Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hyJ, h⟩)))
  have hyc : y ∈ C := by
    by_contra h
    exact hy (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hyJ, h⟩))
  refine ⟨f y, hfa, g y, hgb, y, hyc, ?_⟩
  dsimp [f, g]
  ring

/-- A residue slice of the first layer can combine with a sparse second layer. -/
theorem twoLayerFiniteHoles {q e : ℤ} (hq : 0 < q)
    {J A C IA IC : Finset ℤ}
    (hA : ∀ y ∈ J, e - q * y ∈ IA) (hC : J ⊆ IC)
    (hcount : (IA \ A).card + (IC \ C).card < J.card) :
    ∃ a ∈ A, ∃ c ∈ C, e = a + q * c := by
  let B := J.image (fun y => -y)
  have hB : ∀ y ∈ J, 0 - y ∈ B := by
    intro y hy
    simpa [B] using (Finset.mem_image_of_mem (fun y => -y) hy)
  have hc : (IA \ A).card + (B \ B).card + (IC \ C).card < J.card := by
    simpa using hcount
  obtain ⟨a, ha, _, _, c, hc, he⟩ := threeLayerFiniteHoles (p := 0) (k := 0) hq
    (by simpa using hA) hB hC hc
  exact ⟨a, ha, c, hc, by simpa using he⟩

/-- Divisors in a tail with prime factors above the target do not change
which subsets can attain that target. The whole base is available as a
proper divisor after a nontrivial extension. -/
theorem firstGapBelowRoughTail {m tail e : ℕ} (hm : 0 < m) (ht : 1 < tail)
    (hrough : ∀ p : ℕ, p.Prime → p ∣ tail → e < p) :
    (∃ s ⊆ (m * tail).properDivisors, ∑ d ∈ s, d = e) ↔
    (∃ s ⊆ m.divisors, ∑ d ∈ s, d = e) := by
  constructor
  · rintro ⟨s, hs, hsum⟩
    refine ⟨s, ?_, hsum⟩
    intro d hd
    have hle : d ≤ e := hsum ▸ Finset.single_le_sum (f := fun x : ℕ => x)
      (fun _ _ => Nat.zero_le _) hd
    have hc : d.Coprime tail := by
      by_contra h
      obtain ⟨p, hp, hpd, hpt⟩ := Nat.Prime.not_coprime_iff_dvd.mp h
      have hpos := Nat.pos_of_mem_properDivisors (hs hd)
      exact (not_lt_of_ge ((Nat.le_of_dvd hpos hpd).trans hle)) (hrough p hp hpt)
    exact Nat.mem_divisors.mpr ⟨hc.dvd_of_dvd_mul_right (Nat.mem_properDivisors.mp (hs hd)).1,
      hm.ne'⟩
  · rintro ⟨s, hs, hsum⟩
    refine ⟨s, ?_, hsum⟩
    intro d hd
    have hdm := (Nat.mem_divisors.mp (hs hd)).1
    have hlt : m < m * tail := by simpa using Nat.mul_lt_mul_of_pos_left ht hm
    exact Nat.mem_properDivisors.mpr ⟨hdm.trans (dvd_mul_right m tail),
      (Nat.le_of_dvd hm hdm).trans_lt hlt⟩

end OddWeird
