import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Tactic.Ring

namespace OddWeird

open Finset

/-- The numbers expressible as sums of distinct elements of a finite set. -/
def AttainedSum (D : Finset ℕ) (z : ℕ) : Prop :=
  ∃ S ⊆ D, ∑ d ∈ S, d = z

/-- A divisor of the base cannot belong to a layer scaled by a prime
that does not divide the base. -/
theorem divisorLayerDisjoint {m p : ℕ} (hpm : ¬ p ∣ m) (D : Finset ℕ) :
    Disjoint m.divisors (D.image (p * ·)) := by
  rw [Finset.disjoint_left]
  intro d hdm hdD
  obtain ⟨k, _, rfl⟩ := mem_image.mp hdD
  exact hpm ((dvd_mul_right p k).trans (Nat.dvd_of_mem_divisors hdm))

/-- The divisors of a prime-power extension are the union of the unscaled
base divisors and the divisors of the preceding extension scaled by `p`. -/
theorem divisorsMulPrimePowSucc {m p : ℕ} (hm : 0 < m) (hp : p.Prime) (a : ℕ) :
    (m * p ^ (a + 1)).divisors =
      m.divisors ∪ (m * p ^ a).divisors.image (p * ·) := by
  have hprev : 0 < m * p ^ a := Nat.mul_pos hm (pow_pos hp.pos _)
  have hcurr : m * p ^ (a + 1) = p * (m * p ^ a) := by rw [pow_succ]; ac_rfl
  ext d
  constructor
  · intro hd
    have hdvd := Nat.dvd_of_mem_divisors hd
    by_cases hpd : p ∣ d
    · obtain ⟨k, rfl⟩ := hpd
      rw [hcurr, Nat.mul_dvd_mul_iff_left hp.pos] at hdvd
      exact mem_union_right _ (mem_image_of_mem _ (Nat.mem_divisors.mpr ⟨hdvd, hprev.ne'⟩))
    · have hcop : d.Coprime (p ^ (a + 1)) := (hp.coprime_iff_not_dvd.mpr hpd).symm.pow_right _
      exact mem_union_left _ (Nat.mem_divisors.mpr ⟨hcop.dvd_of_dvd_mul_right hdvd, hm.ne'⟩)
  · intro hd
    rcases mem_union.mp hd with hdm | hdp
    · exact Nat.mem_divisors.mpr ⟨(Nat.dvd_of_mem_divisors hdm).trans (dvd_mul_right _ _),
        (Nat.mul_pos hm (pow_pos hp.pos _)).ne'⟩
    · obtain ⟨k, hk, rfl⟩ := mem_image.mp hdp
      rw [hcurr]
      exact Nat.mem_divisors.mpr ⟨mul_dvd_mul_left _ (Nat.dvd_of_mem_divisors hk),
        (Nat.mul_pos hp.pos hprev).ne'⟩

/-- Removing the full number leaves the entire unscaled layer available and
removes the full divisor from the preceding extension's scaled layer. -/
theorem properDivisorsMulPrimePowSucc {m p : ℕ} (hm : 0 < m) (hp : p.Prime) (a : ℕ) :
    (m * p ^ (a + 1)).properDivisors =
      m.divisors ∪ (m * p ^ a).properDivisors.image (p * ·) := by
  have hprev : 0 < m * p ^ a := Nat.mul_pos hm (pow_pos hp.pos _)
  have hcurr : m * p ^ (a + 1) = p * (m * p ^ a) := by rw [pow_succ]; ac_rfl
  have hmle : m ≤ m * p ^ a := by
    simpa only [mul_one] using Nat.mul_le_mul_left m (show 1 ≤ p ^ a from pow_pos hp.pos _)
  have hbig : m < m * p ^ (a + 1) := by
    rw [hcurr]
    refine hmle.trans_lt ?_
    simpa only [one_mul] using Nat.mul_lt_mul_of_pos_right hp.one_lt hprev
  ext d
  constructor
  · intro hd
    have hdlt := (Nat.mem_properDivisors.mp hd).2
    have hall := Nat.properDivisors_subset_divisors hd
    rw [divisorsMulPrimePowSucc hm hp a] at hall
    rcases mem_union.mp hall with hdm | hdp
    · exact mem_union_left _ hdm
    · obtain ⟨k, hk, rfl⟩ := mem_image.mp hdp
      rw [hcurr] at hdlt
      exact mem_union_right _ (mem_image_of_mem _ (Nat.mem_properDivisors.mpr
        ⟨Nat.dvd_of_mem_divisors hk, (Nat.mul_lt_mul_left hp.pos).mp hdlt⟩))
  · intro hd
    rcases mem_union.mp hd with hdm | hdp
    · have hdvd := Nat.dvd_of_mem_divisors hdm
      exact Nat.mem_properDivisors.mpr ⟨hdvd.trans (dvd_mul_right _ _),
        (Nat.le_of_dvd hm hdvd).trans_lt hbig⟩
    · obtain ⟨k, hk, rfl⟩ := mem_image.mp hdp
      have ⟨hkdvd, hklt⟩ := Nat.mem_properDivisors.mp hk
      rw [hcurr]
      exact Nat.mem_properDivisors.mpr
        ⟨mul_dvd_mul_left p hkdvd, Nat.mul_lt_mul_of_pos_left hklt hp.pos⟩

private theorem attainedSumScaleUnion {A D : Finset ℕ} {p z : ℕ} (hp : 0 < p)
    (hdis : Disjoint A (D.image (p * ·))) :
    AttainedSum (A ∪ D.image (p * ·)) z ↔
      ∃ x y, AttainedSum A x ∧ AttainedSum D y ∧ z = x + p * y := by
  have hInj : Function.Injective (p * ·) := fun _ _ h => mul_left_cancel₀ hp.ne' h
  have sumScaled (S : Finset ℕ) :
      ∑ d ∈ S.image (p * ·), d = p * ∑ d ∈ S, d := by
    rw [sum_image (fun _ _ _ _ h => hInj h), mul_sum]
  constructor
  · rintro ⟨T, hT, hsum⟩
    have hsub : T \ A ⊆ D.image (p * ·) := by
      intro d hd
      obtain ⟨hdT, hdA⟩ := mem_sdiff.mp hd
      exact (mem_union.mp (hT hdT)).resolve_left hdA
    obtain ⟨S, hS, hscaled⟩ := subset_image_iff.mp hsub
    refine ⟨∑ d ∈ T ∩ A, d, ∑ d ∈ S, d, ⟨T ∩ A, inter_subset_right, rfl⟩,
      ⟨S, hS, rfl⟩, ?_⟩
    have hsplit := sum_sdiff (f := fun d : ℕ => d) (inter_subset_left : T ∩ A ⊆ T)
    have hleft : T \ (T ∩ A) = T \ A := by
      ext d
      simp only [mem_sdiff, mem_inter]
      tauto
    rw [hleft, ← hscaled, sumScaled, hsum] at hsplit
    exact hsplit.symm.trans (Nat.add_comm _ _)
  · rintro ⟨x, y, ⟨T, hT, rfl⟩, ⟨S, hS, rfl⟩, rfl⟩
    have hS' : S.image (p * ·) ⊆ D.image (p * ·) := image_subset_image hS
    exact ⟨T ∪ S.image (p * ·), union_subset_union hT hS',
      (sum_union (hdis.mono hT hS')).trans (congrArg (_ + ·) (sumScaled S))⟩

/-- Digit recursion for sums of distinct divisors, including the full number. -/
theorem attainedDivisorSumMulPrimePowSucc {m p : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hpm : ¬ p ∣ m) (a z : ℕ) :
    AttainedSum (m * p ^ (a + 1)).divisors z ↔
      ∃ x y, AttainedSum m.divisors x ∧ AttainedSum (m * p ^ a).divisors y ∧
        z = x + p * y := by
  rw [divisorsMulPrimePowSucc hm hp a]
  exact attainedSumScaleUnion hp.pos (divisorLayerDisjoint hpm _)

/-- Digit recursion for sums of distinct proper divisors. Only the final
scaled layer must exclude its full divisor. -/
theorem attainedProperDivisorSumMulPrimePowSucc {m p : ℕ} (hm : 0 < m) (hp : p.Prime)
    (hpm : ¬ p ∣ m) (a z : ℕ) :
    AttainedSum (m * p ^ (a + 1)).properDivisors z ↔
      ∃ x y, AttainedSum m.divisors x ∧ AttainedSum (m * p ^ a).properDivisors y ∧
        z = x + p * y := by
  rw [properDivisorsMulPrimePowSucc hm hp a]
  exact attainedSumScaleUnion hp.pos (divisorLayerDisjoint hpm _)

end OddWeird
