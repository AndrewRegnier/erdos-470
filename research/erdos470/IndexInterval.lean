import Multipliers
import RoughAbundance

namespace OddWeird

/-- A finite product that crosses a target has a subproduct at or below
the target whose multiplicative distance is at most one permitted step. -/
theorem existsSubproductNear {ι : Type*} (S : Finset ι) (f : ι → ℝ) {t η : ℝ}
    (ht : 1 ≤ t) (hf : ∀ i ∈ S, 0 ≤ f i ∧ f i ≤ 1 + η)
    (hcross : t < ∏ i ∈ S, f i) :
    ∃ T ⊆ S, (∏ i ∈ T, f i) ≤ t ∧ t < (1 + η) * (∏ i ∈ T, f i) := by
  classical
  induction S using Finset.induction_on with
  | empty => simpa using (not_lt_of_ge ht) hcross
  | insert a S ha ih =>
    have hs (i : ι) (hi : i ∈ S) := hf i (Finset.mem_insert_of_mem hi)
    by_cases h : t < ∏ i ∈ S, f i
    · obtain ⟨T, hTS, hlo, hhi⟩ := ih hs h
      exact ⟨T, hTS.trans (Finset.subset_insert _ _), hlo, hhi⟩
    · have hnonneg : 0 ≤ ∏ i ∈ S, f i := Finset.prod_nonneg (fun i hi => (hs i hi).1)
      have hle := mul_le_mul_of_nonneg_right (hf a (Finset.mem_insert_self _ _)).2 hnonneg
      rw [Finset.prod_insert ha] at hcross
      exact ⟨S, Finset.subset_insert _ _, le_of_not_gt h, hcross.trans_le hle⟩

/-- The divisor sum divided by the integer, expressed over the reals. -/
noncomputable def realAbundancyIndex (n : ℕ) : ℝ :=
  ((∑ d ∈ n.divisors, d : ℕ) : ℝ) / n

private theorem realIndexMul {m n : ℕ} (hc : m.Coprime n) :
    realAbundancyIndex (m * n) = realAbundancyIndex m * realAbundancyIndex n := by
  simp only [realAbundancyIndex, hc.sum_divisors_mul, Nat.cast_mul, mul_div_mul_comm]

private theorem realIndexPrime {p : ℕ} (hp : p.Prime) :
    realAbundancyIndex p = 1 + 1 / (p : ℝ) := by
  have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne_zero
  simp only [realAbundancyIndex, hp.sum_divisors, Nat.cast_add, Nat.cast_one,
    add_div, div_self hp0]

private theorem realIndexProd (S : Finset ℕ) (hprime : ∀ p ∈ S, p.Prime) :
    realAbundancyIndex (∏ p ∈ S, p) = ∏ p ∈ S, (1 + 1 / (p : ℝ)) := by
  induction S using Finset.induction_on with
  | empty => simp [realAbundancyIndex]
  | insert p S hp ih =>
    have hpp := hprime p (Finset.mem_insert_self _ _)
    have hs (q : ℕ) (hq : q ∈ S) := hprime q (Finset.mem_insert_of_mem hq)
    have hcop : p.Coprime (∏ q ∈ S, q) := by
      apply Nat.Coprime.prod_right
      intro q hq
      exact (Nat.coprime_primes hpp (hs q hq)).mpr (fun he => hp (he ▸ hq))
    rw [Finset.prod_insert hp, Finset.prod_insert hp, realIndexMul hcop, realIndexPrime hpp, ih hs]

/-- If an odd weird number exists, each point in its multiplier interval
can be approached from below by the abundancy indices of arbitrarily large
odd weird multiples with squarefree coprime multiplier. -/
theorem weirdMultiplesNearIndex {w : ℕ} (hw : w.Weird) (how : Odd w)
    {t ε : ℝ} (ht : realAbundancyIndex w < t)
    (htop : t < ((∑ d ∈ w.divisors, d : ℕ) + 1 : ℕ) / (w : ℝ)) (hε : 0 < ε)
    (bound : ℕ) :
    ∃ k : ℕ, bound < w * k ∧ (w * k).Weird ∧ Odd (w * k) ∧ Squarefree k ∧
      w.Coprime k ∧ t - ε < realAbundancyIndex (w * k) ∧ realAbundancyIndex (w * k) ≤ t := by
  let s : ℕ := ∑ d ∈ w.divisors, d
  let a : ℝ := realAbundancyIndex w
  let r := t / a
  have hw' : 0 < (w : ℝ) := by exact_mod_cast hw.pos
  have hs : 0 < s := by
    have hwMem : w ∈ w.divisors := Nat.mem_divisors.mpr ⟨dvd_refl w, hw.pos.ne'⟩
    exact hw.pos.trans_le (Finset.single_le_sum (fun d _ => d.zero_le) hwMem)
  have hs' : 0 < (s : ℝ) := by exact_mod_cast hs
  have ha : a = (s : ℝ) / w := rfl
  have ha' : 0 < a := ha ▸ div_pos hs' hw'
  have ht' : 0 < t := ha'.trans ht
  have hr : 1 < r := (lt_div_iff₀ ha').mpr (by simpa using ht)
  let δ := min (ε / (2 * t)) ((r - 1) / 2)
  have hδ : 0 < δ := lt_min (div_pos hε (by positivity)) (div_pos (sub_pos.mpr hr) (by positivity))
  have hδt : δ * t ≤ ε / 2 := by
    apply (le_div_iff₀ ht').mp
    calc
      δ ≤ ε / (2 * t) := min_le_left _ _
      _ = (ε / 2) / t := by ring
  have hδr : 1 + δ < r := by linarith [min_le_right (ε / (2*t)) ((r-1)/2)]
  obtain ⟨B, hB⟩ := exists_nat_gt (1 / δ)
  let C := max 2 (max B (max w bound))
  obtain ⟨M, hModd, hM, hMpos, hrough, hlarge⟩ := existsRoughSquarefreeLargeDivisorSum C r
  let S := M.primeFactors
  have hprime (p : ℕ) (hp : p ∈ S) : p.Prime := Nat.prime_of_mem_primeFactors hp
  have hbig (p : ℕ) (hp : p ∈ S) : C < p := hrough p (hprime p hp) (Nat.dvd_of_mem_primeFactors hp)
  have hcross : r < ∏ p ∈ S, (1 + 1 / (p : ℝ)) := by
    rw [← realIndexProd S hprime, show (∏ p ∈ S, p) = M from Nat.prod_primeFactors_of_squarefree hM]
    have hM' : 0 < (M : ℝ) := by exact_mod_cast hMpos
    have hsum : (∑ d ∈ M.properDivisors, d : ℕ) ≤ ∑ d ∈ M.divisors, d :=
      Finset.sum_le_sum_of_subset Nat.properDivisors_subset_divisors
    simpa only [realAbundancyIndex] using
      (lt_div_iff₀ hM').mpr (hlarge.trans_le (by exact_mod_cast hsum))
  obtain ⟨T, hTS, hbelow, habove⟩ := existsSubproductNear S (fun p => 1 + 1 / (p : ℝ)) (η := δ) hr.le
    (fun p hp => by
      have hp' : 0 < (p : ℝ) := by exact_mod_cast (hprime p hp).pos
      have hBp : (B : ℝ) < (p : ℝ) := by exact_mod_cast (show B ≤ C by dsimp [C]; omega).trans_lt (hbig p hp)
      have hsmall : 1 / (p : ℝ) < δ := by
        apply (div_lt_iff₀ hp').mpr
        have h := (div_lt_iff₀ hδ).mp (hB.trans hBp)
        simpa [mul_comm] using h
      exact ⟨by positivity, add_le_add_right hsmall.le 1⟩) hcross
  let k := ∏ p ∈ T, p
  have hk : 0 < k := Finset.prod_pos (fun p hp => (hprime p (hTS hp)).pos)
  have hk' : 0 < (k : ℝ) := by exact_mod_cast hk
  have hki := realIndexProd T (fun p hp => hprime p (hTS hp))
  change realAbundancyIndex k = _ at hki
  rw [← hki] at hbelow habove
  have hT : T.Nonempty := by
    by_contra hn
    have he := Finset.not_nonempty_iff_eq_empty.mp hn
    simp [k, he, realAbundancyIndex] at habove
    linarith
  obtain ⟨p, hp⟩ := hT
  have hpbig := hbig p (hTS hp)
  have hpk : p ∣ k := Finset.dvd_prod_of_mem (fun p => p) hp
  have hbound : bound < w * k := by
    have hbk : bound < k := (show bound ≤ C by dsimp [C]; omega).trans_lt (hpbig.trans_le (Nat.le_of_dvd hk hpk))
    exact hbk.trans_le (by simpa using Nat.mul_le_mul_right k hw.pos)
  have hcop : w.Coprime k := by
    apply Nat.Coprime.prod_right
    intro p hpT
    apply ((hprime p (hTS hpT)).coprime_iff_not_dvd.mpr ?_).symm
    intro hd
    have hwC : w ≤ C := by dsimp [C]; omega
    exact (not_lt_of_ge ((Nat.le_of_dvd hw.pos hd).trans hwC)) (hbig p (hTS hpT))
  have hok : Odd k := by
    apply hModd.of_dvd_nat
    rw [← Nat.prod_primeFactors_of_squarefree hM]
    exact Finset.prod_dvd_prod_of_subset T S (fun p => p) hTS
  have hsq : Squarefree k := by
    apply Finset.squarefree_prod_of_pairwise_isCoprime
    · intro p hpT q hqT hpq
      exact Nat.coprime_iff_isRelPrime.mp ((Nat.coprime_primes (hprime p (hTS hpT))
        (hprime q (hTS hqT))).mpr hpq)
    · exact fun p hpT => (hprime p (hTS hpT)).squarefree
  have hindex : realAbundancyIndex (w * k) = a * realAbundancyIndex k := realIndexMul hcop
  have hupper : realAbundancyIndex (w * k) ≤ t := by
    rw [hindex]
    simpa [r, mul_comm] using (le_div_iff₀ ha').mp hbelow
  have hlower : t - ε < realAbundancyIndex (w * k) := by
    have hm := (div_lt_iff₀ ha').mp habove
    have he : t < (1 + δ) * realAbundancyIndex (w * k) := by
      rwa [hindex, mul_left_comm (1 + δ), mul_comm a] 
    have hh := mul_le_mul_of_nonneg_left hupper hδ.le
    linarith
  have hsmall : s * (∑ d ∈ k.properDivisors, d) < k := by
    have hreal : (s : ℝ) * (∑ d ∈ k.properDivisors, d : ℕ) < (k : ℝ) := by
      have h := hupper.trans_lt htop
      rw [hindex, ha, realAbundancyIndex,
        Nat.sum_divisors_eq_sum_properDivisors_add_self, Nat.cast_add] at h
      change (s : ℝ) / w * ((↑(∑ d ∈ k.properDivisors, d : ℕ) + k) / k) <
        ((↑(s + 1 : ℕ) : ℝ) / w) at h
      rw [Nat.cast_add, Nat.cast_one, div_mul_eq_mul_div, div_lt_div_iff_of_pos_right hw',
        ← mul_div_assoc] at h
      nlinarith [(div_lt_iff₀ hk').mp h]
    exact_mod_cast hreal
  exact ⟨k, hbound, weirdMultiply hw hk hcop hsmall, how.mul hok, hsq, hcop, hlower, hupper⟩

end OddWeird

namespace OddWeird

/-- A dense set of forbidden accumulation points above two suffices for
nonexistence. Quantifying the width of the excluded neighborhood matters. -/
theorem noOddWeirdOfDenseIndexGaps
    (hg : ∀ x y : ℝ, 2<x → x<y → ∃ t : ℝ, x<t ∧ t<y ∧
      ∃ ε : ℝ, 0<ε ∧ ∀ n : ℕ, n.Weird → Odd n →
        ¬(t-ε < realAbundancyIndex n ∧ realAbundancyIndex n ≤ t)) :
    ¬ ∃ n : ℕ, n.Weird ∧ Odd n := by
  rintro ⟨w,hw,ho⟩
  have hwpos := hw.1.pos
  have hwr : 0<(w:ℝ) := by exact_mod_cast hwpos
  have hlarge := Nat.abundant_iff_sum_divisors.mp hw.1
  have h2 : 2 < realAbundancyIndex w := by
    apply (lt_div_iff₀ hwr).mpr
    exact_mod_cast hlarge
  let y : ℝ := ((∑ d ∈ w.divisors, d : ℕ)+1 : ℕ) / (w : ℝ)
  have hxy : realAbundancyIndex w < y := by
    apply (div_lt_div_iff_of_pos_right hwr).mpr
    push_cast
    linarith
  obtain ⟨t,hxt,hty,ε,hε,hgap⟩ := hg _ _ h2 hxy
  obtain ⟨k,_,hwo,hoo,_,_,hlo,hhi⟩ := weirdMultiplesNearIndex hw ho hxt hty hε 0
  exact hgap _ hwo hoo ⟨hlo,hhi⟩

end OddWeird
