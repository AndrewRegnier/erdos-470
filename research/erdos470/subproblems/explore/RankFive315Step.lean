import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1
import FangAnchorResult
import RankThree315
import RankFour315

/-! Exclude the anchor-315 branch, including inputs that are not primitive. -/

namespace OddWeirdSubproblems

open Finset
open OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1

private theorem abundantDivisorRetains315 {n d : ℕ} (ho : Odd n) (hw : n.Weird)
    (h315 : 315 ∣ n) (hc : n.primeFactors.card = 5) (hdn : d ∣ n)
    (hda : d.Abundant) : 315 ∣ d := by
  obtain ⟨he3, he5, he7⟩ := weird315_exact_anchor hw h315
  let S : Finset ℕ := {3, 5, 7}
  have hsub : S ⊆ n.primeFactors := by
    intro p hp
    simp [S] at hp
    rcases hp with rfl | rfl | rfl
    all_goals exact Nat.mem_primeFactors.mpr ⟨by decide, (by decide : _ ∣ 315).trans h315, hw.1.pos.ne'⟩
  have outside (p : ℕ) (hp : p ∈ n.primeFactors) (hps : p ∉ S) : 107 ≤ p := by
    have hprime := Nat.prime_of_mem_primeFactors hp
    have hpd := Nat.dvd_of_mem_primeFactors hp
    have h8 : 7 < p := by
      by_contra! hsmall
      have cases' : ∀ q : Fin 8, q.val.Prime → q.val ∈ ([2, 3, 5, 7] : List ℕ) := by decide
      have h := cases' ⟨p, by omega⟩ hprime
      simp [S] at hps
      simp at h
      rcases h with rfl | rfl | rfl | rfl
      · exact (ho.not_two_dvd_nat hpd).elim
      all_goals simp at hps
    by_contra! hsmall
    have hcop : (315 : ℕ).Coprime p := by
      apply Nat.Coprime.symm
      apply hprime.coprime_iff_not_dvd.mpr
      intro hd
      have hd' : p ∣ 3 * (3 * (5 * 7)) := hd
      simp only [hprime.dvd_mul] at hd'
      rcases hd' with h | h | h | h <;> have := Nat.le_of_dvd (by decide) h <;> omega
    exact hw.2 (pseudoperfectOfDvd hw.1.pos (hcop.mul_dvd_of_dvd_of_dvd h315 hpd)
      (small_multiple p hprime h8 hsmall))
  by_contra hno
  have hpos := hda.pos
  have hfac := (Nat.factorization_le_iff_dvd hpos.ne' hw.1.pos.ne').mpr hdn
  have h3 : d.factorization 3 ≤ 2 := (hfac 3).trans he3.le
  have h5 : d.factorization 5 ≤ 1 := (hfac 5).trans he5.le
  have h7 : d.factorization 7 ≤ 1 := (hfac 7).trans he7.le
  have hdrop : d.factorization 3 ≤ 1 ∨ d.factorization 5 = 0 ∨ d.factorization 7 = 0 := by
    by_contra! h
    have h9 : 3 ^ 2 ∣ d := (Nat.prime_three.pow_dvd_iff_le_factorization hpos.ne').mpr (by omega)
    have h5d : 5 ∣ d := by
      rw [← pow_one 5]
      exact (Nat.Prime.pow_dvd_iff_le_factorization (by decide) hpos.ne').mpr (by omega)
    have h7d : 7 ∣ d := by
      rw [← pow_one 7]
      exact (Nat.Prime.pow_dvd_iff_le_factorization (by decide) hpos.ne').mpr (by omega)
    exact hno (combine_dvd (combine_dvd h9 h5d (by decide)) h7d (by decide))
  let f := fun p : ℕ => (p ^ d.factorization p).abundancyIndex
  have hnonneg (p : ℕ) : 0 ≤ f p := ratio_nonneg _ _
  have old : (∏ p ∈ S, f p) ≤ (192 / 105 : ℚ) := by
    have r3 : f 3 ≤ (13 / 9 : ℚ) :=
      ratio_to_cap 3 2 d (by decide) h3 _ (by norm_num [Finset.sum_range_succ])
    have r5 : f 5 ≤ (6 / 5 : ℚ) :=
      ratio_to_cap 5 1 d (by decide) h5 _ (by norm_num [Finset.sum_range_succ])
    have r7 : f 7 ≤ (8 / 7 : ℚ) :=
      ratio_to_cap 7 1 d (by decide) h7 _ (by norm_num [Finset.sum_range_succ])
    change (∏ p ∈ ({3, 5, 7} : Finset ℕ), f p) ≤ _
    rw [prod_insert (by decide), prod_insert (by decide), prod_singleton]
    rcases hdrop with h | h | h
    · have r3' : f 3 ≤ (4 / 3 : ℚ) :=
        ratio_to_cap 3 1 d (by decide) h _ (by norm_num [Finset.sum_range_succ])
      calc
        _ ≤ (4 / 3 : ℚ) * ((6 / 5) * (8 / 7)) :=
          mul_le_mul r3' (mul_le_mul r5 r7 (hnonneg _) (by norm_num))
            (mul_nonneg (hnonneg _) (hnonneg _)) (by norm_num)
        _ ≤ _ := by norm_num
    · have r5' : f 5 ≤ (1 : ℚ) :=
        ratio_to_cap 5 0 d (by decide) (by omega) _ (by norm_num [Finset.sum_range_succ])
      calc
        _ ≤ (13 / 9 : ℚ) * (1 * (8 / 7)) :=
          mul_le_mul r3 (mul_le_mul r5' r7 (hnonneg _) (by norm_num))
            (mul_nonneg (hnonneg _) (hnonneg _)) (by norm_num)
        _ ≤ _ := by norm_num
    · have r7' : f 7 ≤ (1 : ℚ) :=
        ratio_to_cap 7 0 d (by decide) (by omega) _ (by norm_num [Finset.sum_range_succ])
      calc
        _ ≤ (13 / 9 : ℚ) * ((6 / 5) * 1) :=
          mul_le_mul r3 (mul_le_mul r5 r7' (hnonneg _) (by norm_num))
            (mul_nonneg (hnonneg _) (hnonneg _)) (by norm_num)
        _ ≤ _ := by norm_num
  have hout (p : ℕ) (hp : p ∈ n.primeFactors \ S) : f p ≤ (107 / 106 : ℚ) := by
    have h := Finset.mem_sdiff.mp hp
    have lower : (107 : ℚ) ≤ p := by exact_mod_cast outside p h.1 h.2
    apply local_ratio_le p _ (Nat.prime_of_mem_primeFactors h.1)
    linarith
  have htcard : (n.primeFactors \ S).card = 2 := by
    rw [Finset.card_sdiff_of_subset hsub, hc]
    rfl
  have fresh : (∏ p ∈ n.primeFactors \ S, f p) ≤ (107 / 106 : ℚ)^2 := by
    calc
      _ ≤ ∏ _p ∈ n.primeFactors \ S, (107 / 106 : ℚ) :=
        Finset.prod_le_prod (fun p _ => hnonneg p) hout
      _ = _ := by rw [Finset.prod_const, htcard]
  have heq : d.abundancyIndex = ∏ p ∈ n.primeFactors, f p := by
    rw [ratio_factors d hpos]
    apply Finset.prod_subset (Nat.primeFactors_mono hdn hw.1.pos.ne')
    intro p _ hp
    have h0 : d.factorization p = 0 := by
      rw [← Finsupp.notMem_support_iff, Nat.support_factorization]
      exact hp
    have hp1 : (1 : ℕ).abundancyIndex = 1 := by norm_num [Nat.abundancyIndex]
    simpa only [f, h0, pow_zero] using hp1
  rw [← prod_sdiff hsub] at heq
  have hbound : d.abundancyIndex ≤ 2 := calc
    _ = _ := heq
    _ ≤ (107 / 106 : ℚ)^2 * (192 / 105 : ℚ) :=
      mul_le_mul fresh old (Finset.prod_nonneg (fun p _ => hnonneg p)) (by norm_num)
    _ ≤ _ := by norm_num
  exact (Nat.abundant_iff_two_lt_abundancyIndex.mp hda).not_ge hbound

end OddWeirdSubproblems

open OddWeirdSubproblems

theorem OMA.solution : OMA.R_Erdos470_erdos_470_variants_odd_weird_prime_div_R2_H2_R1.H1 := by
  intro n ho ha hc h3 h5 h7 _ _
  by_contra hnot
  have hw : n.Weird := ⟨ha, hnot⟩
  have h315 : 315 ∣ n := by
    have hd3 := (Nat.prime_three.pow_dvd_iff_le_factorization ho.pos.ne' (k := 2)).mpr h3.ge
    have hd5 := (Nat.Prime.pow_dvd_iff_le_factorization (by decide : (5 : ℕ).Prime)
      ho.pos.ne' (k := 1)).mpr h5.ge
    have hd7 := (Nat.Prime.pow_dvd_iff_le_factorization (by decide : (7 : ℕ).Prime)
      ho.pos.ne' (k := 1)).mpr h7.ge
    exact (by decide : Nat.Coprime 45 7).mul_dvd_of_dvd_of_dvd
      ((by decide : Nat.Coprime 9 5).mul_dvd_of_dvd_of_dvd hd3 hd5) hd7
  obtain ⟨d, hdn, hdw, hproper⟩ := primitiveWeirdDivisor hw
  have hd315 := abundantDivisorRetains315 ho hw h315 hc hdn hdw.1
  have hdcard := Finset.card_le_card (Nat.primeFactors_mono hdn ho.pos.ne')
  have hdlo : 3 ≤ d.primeFactors.card := by
    have hsub : ({3, 5, 7} : Finset ℕ) ⊆ d.primeFactors := by
      intro p hp
      simp at hp
      rcases hp with rfl | rfl | rfl
      all_goals
        exact Nat.mem_primeFactors.mpr ⟨by decide, (by decide : _ ∣ 315).trans hd315, hdw.1.pos.ne'⟩
    exact Finset.card_le_card hsub
  obtain h | h | h : d.primeFactors.card = 3 ∨ d.primeFactors.card = 4 ∨
      d.primeFactors.card = 5 := by omega
  · apply noPrimitiveOddWeird_of_315_root (r := 0) _ (ho.of_dvd_nat hdn) hdw hproper h hd315
    intro xs ys ⟨hf, ht, hlen⟩
    exact rankThree315_closed xs ys ⟨hf, tailFits_weaken (by decide) ht, hlen⟩
  · apply noPrimitiveOddWeird_of_315_root (r := 1) _ (ho.of_dvd_nat hdn) hdw hproper h hd315
    intro xs ys ⟨hf, ht, hlen⟩
    exact rankFour315_closed xs ys ⟨hf, tailFits_weaken (by decide) ht, hlen⟩
  · exact noPrimitiveOddWeird_five_of_315 (ho.of_dvd_nat hdn) hdw hproper h hd315
