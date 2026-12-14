import CarryLayers
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import DivisorIntervals
import DivisorLayerDigits

namespace OddWeird

open Finset

/-- If the last prime lies beyond the preceding digit budget, the
abundance inequality forces the normalized deficiency to be small. -/
theorem lastGapDeficiencyBound {F H U d q : ℕ}
    (hab : (q - 1) * d < (F + H) * U) (hgap : H * U + 1 < q) :
    H * d < F + H := by
  have hq : H * U ≤ q - 1 := by omega
  have hmul := Nat.mul_le_mul_right d hq
  exact Nat.lt_of_mul_lt_mul_right (by
    calc
      (H * d) * U = (H * U) * d := by ac_rfl
      _ ≤ _ := hmul
      _ < _ := hab)

theorem lastGapDeficiencyLeTwo {F H d : ℕ} (hF : F ≤ 2 * H)
    (hbound : H * d < F + H) : d ≤ 2 := by
  by_contra! hd
  have hmul := Nat.mul_le_mul_left H (show 3 ≤ d by omega)
  rw [mul_comm H 3] at hmul
  omega

theorem lastGapEvenDeficiencyEqTwo {F H d : ℕ} (hF : F ≤ 2 * H)
    (hbound : H * d < F + H) (hd : 0 < d) (heven : Even d) : d = 2 := by
  have hle := lastGapDeficiencyLeTwo hF hbound
  obtain ⟨k, hk⟩ := heven
  omega

/-- The geometric layers of a fresh prime power cover the entire enlarged
budget when its radix fits the original cofactor budget. -/
theorem cofactorRadixLayerSumComplete {u p H a z : ℕ} (hp : p.Prime) (hcop : u.Coprime p)
    (hfit : p ≤ H * (∑ d ∈ u.divisors, d) + 1)
    (hz : z ≤ H * ∑ d ∈ (u * p ^ a).divisors, d) :
    RadixLayerSum (range (H * (∑ d ∈ u.divisors, d) + 1)) p (a + 1) z := by
  apply radixLayerSumComplete hp.pos hfit
  rw [(hcop.pow_right a).sum_divisors_mul, Nat.sum_divisors_prime_pow hp, ← Nat.mul_assoc] at hz
  exact hz

/-- If each divisor of a cofactor has an independent digit in `[0,H]`,
coverage of the full budget persists after adjoining a fresh prime power
whose radix fits the budget of the cofactor. -/
theorem limitedDivisorDigitsMulPrimePow {u p H : ℕ} (hu : 0 < u) (hp : p.Prime)
    (hcop : u.Coprime p) (hfit : p ≤ H * (∑ d ∈ u.divisors, d) + 1)
    (hcover : ∀ z ≤ H * (∑ d ∈ u.divisors, d), ∃ f : ℕ → ℕ,
      (∀ d ∈ u.divisors, f d ≤ H) ∧ (∑ d ∈ u.divisors, d * f d) = z)
    (a z : ℕ) (hz : z ≤ H * (∑ d ∈ (u * p ^ a).divisors, d)) :
    ∃ f : ℕ → ℕ, (∀ d ∈ (u * p ^ a).divisors, f d ≤ H) ∧
      (∑ d ∈ (u * p ^ a).divisors, d * f d) = z := by
  induction a generalizing z with
  | zero =>
    simpa only [pow_zero, mul_one] using hcover z (by simpa only [pow_zero, mul_one] using hz)
  | succ a ih =>
    let D := (u * p ^ a).divisors
    let low := H * ∑ d ∈ u.divisors, d
    let high := H * ∑ d ∈ D, d
    have hpm := hp.coprime_iff_not_dvd.mp hcop.symm
    have hunion : (u * p ^ (a + 1)).divisors = u.divisors ∪ D.image (p * ·) :=
      divisorsMulPrimePowSucc hu hp a
    have hdis := divisorLayerDisjoint hpm D
    have hinj : Function.Injective (p * ·) := fun _ _ he => mul_left_cancel₀ hp.ne_zero he
    have htotal : H * (∑ d ∈ (u * p ^ (a + 1)).divisors, d) = low + p * high := by
      rw [hunion, sum_union hdis, sum_image (fun _ _ _ _ he => hinj he), ← mul_sum]
      dsimp [low, high]
      ring
    rw [htotal] at hz
    obtain ⟨l, t, _, hl, _, ht, rfl⟩ := intervalPlusMultiple (a := 0) (lo := 0)
      (Nat.zero_le high) (by simpa only [zero_add] using hfit) (by simp) hz
    obtain ⟨f, hf, hfsum⟩ := hcover l hl
    obtain ⟨e, he, hesum⟩ := ih t ht
    let c := fun d : ℕ => if p ∣ d then e (d / p) else f d
    have hcLow (d : ℕ) (hd : d ∈ u.divisors) : c d = f d :=
      if_neg (fun h => hpm (h.trans (Nat.dvd_of_mem_divisors hd)))
    have hcHigh (d : ℕ) : c (p * d) = e d := by
      dsimp [c]
      rw [if_pos (dvd_mul_right p d), Nat.mul_div_cancel_left _ hp.pos]
    refine ⟨c, ?_, ?_⟩
    · intro d hd
      rw [hunion] at hd
      rcases mem_union.mp hd with h | h
      · rw [hcLow d h]
        exact hf d h
      · obtain ⟨b, hb, rfl⟩ := mem_image.mp h
        rw [hcHigh]
        exact he b hb
    · rw [hunion, sum_union hdis, sum_image (fun _ _ _ _ hh => hinj hh)]
      have hsumLow : (∑ d ∈ u.divisors, d * c d) = l := by
        rw [← hfsum]
        exact sum_congr rfl (fun d hd => congrArg (d * ·) (hcLow d hd))
      have hsumHigh : (∑ d ∈ D, (p * d) * c (p * d)) = p * t := by
        rw [← hesum, mul_sum]
        apply sum_congr rfl
        intro d _
        rw [hcHigh, Nat.mul_assoc]
      rw [hsumLow, hsumHigh]

end OddWeird
