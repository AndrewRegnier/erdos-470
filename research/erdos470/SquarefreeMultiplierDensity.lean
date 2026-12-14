import DensityReduction
import ResidueCount
import Mathlib.Data.Nat.Squarefree

namespace OddWeird

open Finset

private theorem countMultiplesLeRatio {Y d : ℕ} (hd : 0 < d) :
    (#{k ∈ Ioc 0 Y | d ∣ k} : ℚ) ≤ (Y : ℚ) / d := by
  rw [Nat.Ioc_filter_dvd_card_eq_div]
  apply (le_div_iff₀ (by exact_mod_cast hd : (0 : ℚ) < d)).mpr
  exact_mod_cast Nat.div_mul_le_self Y d

/-- Each nonsquarefree integer in a rough set is divisible by the square
of a prime beyond the sieve cutoff. The union bound costs at most `Y/B`. -/
theorem roughNonSquarefreeCount (B Y : ℕ) (hB : 0 < B) (rough : Finset ℕ)
    (hrough : rough ⊆ (Ioc 0 Y).filter (fun k => B.factorial.Coprime k)) :
    (#{k ∈ rough | ¬ Squarefree k} : ℚ) ≤ (Y : ℚ) / B := by
  let multiples (p : ℕ) := (Ioc 0 Y).filter (fun k => p * p ∣ k)
  have hsub : (rough.filter (fun k => ¬ Squarefree k)) ⊆ (Ioc B Y).biUnion multiples := by
    intro k hk
    obtain ⟨hkR, hkbad⟩ := mem_filter.mp hk
    obtain ⟨hkI, hcop⟩ := mem_filter.mp (hrough hkR)
    obtain ⟨hkpos, hkY⟩ := mem_Ioc.mp hkI
    rw [Nat.squarefree_iff_prime_squarefree] at hkbad
    push Not at hkbad
    obtain ⟨p, hp, hpd⟩ := hkbad
    have hpk : p ∣ k := (dvd_mul_right p p).trans hpd
    have hpB : B < p := by
      by_contra! hle
      have hp₁ : p ∣ 1 := hcop.gcd_eq_one ▸ Nat.dvd_gcd (hp.dvd_factorial.mpr hle) hpk
      exact hp.not_dvd_one hp₁
    exact mem_biUnion.mpr ⟨p, mem_Ioc.mpr ⟨hpB, (Nat.le_of_dvd hkpos hpk).trans hkY⟩,
      mem_filter.mpr ⟨hkI, hpd⟩⟩
  have hcard : #{k ∈ rough | ¬ Squarefree k} ≤ ∑ p ∈ Ioc B Y, (multiples p).card :=
    (card_le_card hsub).trans card_biUnion_le
  calc
    _ ≤ ∑ p ∈ Ioc B Y, ((multiples p).card : ℚ) := by exact_mod_cast hcard
    _ ≤ ∑ p ∈ Ioc B Y, (Y : ℚ) * ((p : ℚ)⁻¹)^2 := by
      apply sum_le_sum
      intro p hp
      have hpp : 0 < p := hB.trans ((mem_Ioc.mp hp).1)
      have h := countMultiplesLeRatio (Y := Y) (Nat.mul_pos hpp hpp)
      simpa only [multiples, Nat.cast_mul, div_eq_mul_inv, mul_inv_rev, pow_two, mul_assoc] using h
    _ ≤ _ := by
      rw [← mul_sum, div_eq_mul_inv]
      exact mul_le_mul_of_nonneg_left (sumReciprocalSquares B hB Y) (by positivity)

private theorem roughFailedCount (B Y s : ℕ) (hB : 0 < B) (rough : Finset ℕ)
    (hrough : rough ⊆ (Ioc 0 Y).filter (fun k => B.factorial.Coprime k)) :
    (#{k ∈ rough | k ≤ s * (∑ d ∈ k.properDivisors, d)} : ℚ) ≤ (s : ℚ) * Y / B := by
  apply (failedMultipliersLeWeightedSum B Y s hB rough hrough).trans
  have hsum : (∑ d ∈ Ioc B Y, (#{k ∈ rough | d ∣ k} : ℚ) * (d : ℚ)⁻¹) ≤ (Y : ℚ) / B := by
    calc
      _ ≤ ∑ d ∈ Ioc B Y, (Y : ℚ) * ((d : ℚ)⁻¹)^2 := by
        apply sum_le_sum
        intro d hd
        have hcard : #{k ∈ rough | d ∣ k} ≤ #{k ∈ Ioc 0 Y | d ∣ k} :=
          card_le_card (filter_subset_filter _ (hrough.trans (filter_subset _ _)))
        have hcardQ : (#{k ∈ rough | d ∣ k} : ℚ) ≤ #{k ∈ Ioc 0 Y | d ∣ k} :=
          by exact_mod_cast hcard
        have h := hcardQ.trans (countMultiplesLeRatio (Y := Y) (hB.trans (mem_Ioc.mp hd).1))
        simpa only [div_eq_mul_inv, pow_two, mul_assoc] using
          mul_le_mul_of_nonneg_right h (by positivity : (0 : ℚ) ≤ (d : ℚ)⁻¹)
      _ ≤ _ := by
        rw [← mul_sum, div_eq_mul_inv]
        exact mul_le_mul_of_nonneg_left (sumReciprocalSquares B hB Y) (by positivity)
  simpa only [mul_div_assoc] using mul_le_mul_of_nonneg_left hsum (by positivity : (0 : ℚ) ≤ s)

/-- Squarefree multipliers in the factorial sieve which meet the strict
divisor-sum condition. -/
def squarefreeGoodMultipliers (s Y : ℕ) : Finset ℕ :=
  let M := (16 * (s + 1)^2).factorial
  (Ioc 0 Y).filter (fun k => M.Coprime k ∧ Squarefree k ∧ s * (∑ d ∈ k.properDivisors, d) < k)

private theorem coprimeAtWholePeriodsLower (M t : ℕ) (hM : 0 < M) :
    t * M.totient ≤ #{k ∈ Ioc 0 (M * t) | M.Coprime k} := by
  apply (cardCoprimeResidueBlocks (q := 1) (a := 0) (L := t) (by decide) hM (by decide)).trans
  apply card_le_card
  intro k hk
  have ⟨hi, _, hc⟩ := mem_filter.mp hk
  have ⟨hlo, hhi⟩ := mem_Icc.mp hi
  rw [one_mul, mul_comm t M] at hhi
  exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨hlo, hhi⟩, hc.symm⟩

private theorem roughPeriodLowerBound {M t C R : ℕ} (hM : 0 < M)
    (hden : (1 : ℚ) / C ≤ (M.totient : ℚ) / M) (hcard : t * M.totient ≤ R) :
    (↑(M * t) : ℚ) / C ≤ R := by
  have hMQ : (0 : ℚ) < M := by exact_mod_cast hM
  have hR : (t : ℚ) * M.totient ≤ R := by exact_mod_cast hcard
  push_cast
  calc
    _ = (t : ℚ) * (1 / C * M) := by ring
    _ ≤ (t : ℚ) * M.totient :=
      mul_le_mul_of_nonneg_left ((le_div_iff₀ hMQ).mp hden) (by positivity)
    _ ≤ _ := hR

private theorem filterAndEqSdiff (R : Finset ℕ) (P Q : ℕ → Prop)
    [DecidablePred P] [DecidablePred Q] :
    R.filter (fun k => P k ∧ Q k) =
      R \ (R.filter (fun k => ¬ Q k) ∪ R.filter (fun k => ¬ P k)) := by
  ext k
  simp only [mem_filter, mem_sdiff, mem_union]
  tauto

private theorem periodCountOfRatio {s Y G : ℕ}
    (h : (Y : ℚ) / (16 * ((s : ℚ) + 1)) ≤ G) : Y ≤ (16 * (s + 1)) * G := by
  have hh := (div_le_iff₀ (by positivity : (0 : ℚ) < 16 * ((s : ℚ) + 1))).mp h
  rw [mul_comm] at hh
  exact_mod_cast hh

/-- Each full sieve period supplies at least one squarefree successful
multiplier per `16 * (s + 1)` integers, with rational rounding down avoided. -/
theorem squarefreeGoodMultipliersAtPeriods (s t : ℕ) :
    let Y := (16 * (s + 1)^2).factorial * t
    Y ≤ (16 * (s + 1)) * (squarefreeGoodMultipliers s Y).card := by
  let B := 16 * (s + 1)^2
  let M := B.factorial
  let Y := M * t
  let rough := (Ioc 0 Y).filter (fun k => M.Coprime k)
  let bad := rough.filter (fun k => k ≤ s * (∑ d ∈ k.properDivisors, d))
  let repeated := rough.filter (fun k => ¬ Squarefree k)
  let good := squarefreeGoodMultipliers s Y
  have hB : 0 < B := by dsimp [B]; positivity
  have hM : 0 < M := Nat.factorial_pos B
  have hrough : t * M.totient ≤ rough.card := coprimeAtWholePeriodsLower M t hM
  have hi := roughPeriodLowerBound (M := M) (C := 8 * (s + 1)) hM
    (by exact_mod_cast factorialTotientDensity (s + 1) (Nat.succ_pos s)) hrough
  have hr : (Y : ℚ) / (8 * ((s : ℚ) + 1)) ≤ rough.card := by
    change (Y : ℚ) / (↑(8 * (s + 1)) : ℚ) ≤ rough.card at hi
    push_cast at hi
    exact hi
  have hb : (bad.card : ℚ) ≤ (s : ℚ) * Y / B :=
    roughFailedCount B Y s hB rough subset_rfl
  have hsq : (repeated.card : ℚ) ≤ (Y : ℚ) / B :=
    roughNonSquarefreeCount B Y hB rough subset_rfl
  have hD : good = rough \ (bad ∪ repeated) := by
    calc
      _ = rough.filter (fun k => Squarefree k ∧ s * (∑ d ∈ k.properDivisors, d) < k) := by
        rw [filter_filter]
        rfl
      _ = _ := by
        simpa only [not_lt] using filterAndEqSdiff rough Squarefree
          (fun k => s * (∑ d ∈ k.properDivisors, d) < k)
  have hsubset : bad ∪ repeated ⊆ rough := union_subset (filter_subset _ _) (filter_subset _ _)
  have hcnt : rough.card ≤ good.card + bad.card + repeated.card := by
    have hcnt := card_sdiff_add_card_eq_card hsubset
    rw [← hD] at hcnt
    have hu := card_union_le bad repeated
    omega
  have hcntQ : (rough.card : ℚ) ≤ good.card + bad.card + repeated.card := by exact_mod_cast hcnt
  have hrat : (s : ℚ) * Y / B + (Y : ℚ) / B = (Y : ℚ) / (16 * ((s : ℚ) + 1)) := by
    dsimp only [B]
    push_cast
    field_simp
  have hdouble : (Y : ℚ) / (8 * ((s : ℚ) + 1)) = 2 * ((Y : ℚ) / (16 * ((s : ℚ) + 1))) := by
    field_simp
    ring
  have hg : (Y : ℚ) / (16 * ((s : ℚ) + 1)) ≤ good.card := by
    linarith only [hr, hb, hsq, hcntQ, hrat, hdouble]
  exact periodCountOfRatio hg


/-- The product of the complete prime powers whose exponents are at least two. -/
def squarefullPart (n : ℕ) : ℕ :=
  ∏ p ∈ n.factorization.support.filter (fun p => 2 ≤ n.factorization p), p ^ n.factorization p

/-- A coprime squarefree multiplier changes only prime exponents that were
zero before multiplication. Their new exponents are at most one. -/
theorem squarefullPartMulCoprimeSquarefree {w k : ℕ} (hc : w.Coprime k) (hk : Squarefree k) :
    squarefullPart (w * k) = squarefullPart w := by
  have hf (p : ℕ) (hp : w.factorization p ≠ 0) : k.factorization p = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro hd
    have h1 : p ∣ 1 := hc.gcd_eq_one ▸ Nat.dvd_gcd (Nat.dvd_of_factorization_pos hp) hd
    have hp' : p.Prime := Nat.prime_of_mem_primeFactors
      (Nat.support_factorization w ▸ Finsupp.mem_support_iff.mpr hp)
    exact hp'.not_dvd_one h1
  have hmem (n p : ℕ) : p ∈ n.factorization.support.filter (fun p => 2 ≤ n.factorization p) ↔
      2 ≤ n.factorization p := by
    rw [mem_filter, Finsupp.mem_support_iff]
    exact ⟨And.right, fun hp => ⟨by omega, hp⟩⟩
  have heq : (w * k).factorization.support.filter (fun p => 2 ≤ (w * k).factorization p) =
      w.factorization.support.filter (fun p => 2 ≤ w.factorization p) := by
    ext p
    rw [hmem, hmem, Nat.factorization_mul_apply_of_coprime hc]
    by_cases hw : w.factorization p = 0
    · have hk₁ := hk.natFactorization_le_one p
      omega
    · rw [hf p hw, Nat.add_zero]
  unfold squarefullPart
  rw [heq]
  apply prod_congr rfl
  intro p hp
  have hp' := (hmem w p).mp hp
  rw [Nat.factorization_mul_apply_of_coprime hc, hf p (by omega), Nat.add_zero]

/-- Count odd weird numbers up to the given cutoff with a fixed squarefull part. -/
noncomputable def countOddWeirdWithSquarefullPart (part X : ℕ) : ℕ := by
  classical
  exact ((Ioc 0 X).filter fun n => n.Weird ∧ Odd n ∧ squarefullPart n = part).card

/-- An odd weird witness forces a linear count on full sieve periods
within the class having its own squarefull part. -/
theorem countOddWeirdWithSquarefullPartLowerAtPeriods {w : ℕ} (hw : w.Weird) (ho : Odd w) (t : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    let X := w * ((16 * (s + 1)^2).factorial * t)
    X ≤ (16 * w * (s + 1)) * countOddWeirdWithSquarefullPart (squarefullPart w) X := by
  classical
  let s := ∑ d ∈ w.divisors, d
  let B := 16 * (s + 1)^2
  let Y := B.factorial * t
  have hwpos : 0 < w := hw.1.pos
  have hws : w ≤ s := single_le_sum (fun d _ => Nat.zero_le d) (Nat.mem_divisors_self _ hwpos.ne')
  have hB : 2 ≤ B := by dsimp [B]; nlinarith
  have hwB : w ≤ B := by dsimp [B]; nlinarith
  have hcount : (squarefreeGoodMultipliers s Y).card ≤
      countOddWeirdWithSquarefullPart (squarefullPart w) (w * Y) := by
    unfold countOddWeirdWithSquarefullPart
    apply card_le_card_of_injOn (fun k => w * k)
    · intro k hk
      obtain ⟨hkI, hkC, hkSq, hkSum⟩ := mem_filter.mp hk
      obtain ⟨hkpos, hkY⟩ := mem_Ioc.mp hkI
      have hcop : w.Coprime k := hkC.of_dvd_left (Nat.dvd_factorial hwpos hwB)
      have hodd : Odd k := by
        rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
        intro hk₂
        have h₂ : 2 ∣ 1 := hkC.gcd_eq_one ▸
          Nat.dvd_gcd (Nat.dvd_factorial (by decide : 0 < 2) hB) hk₂
        exact Nat.prime_two.not_dvd_one h₂
      exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨Nat.mul_pos hwpos hkpos, Nat.mul_le_mul_left _ hkY⟩,
        weirdMultiply hw hkpos hcop hkSum, ho.mul hodd, squarefullPartMulCoprimeSquarefree hcop hkSq⟩
    · intro x _ y _ h
      exact mul_left_cancel₀ hwpos.ne' h
  have hm := squarefreeGoodMultipliersAtPeriods s t
  change Y ≤ (16 * (s + 1)) * (squarefreeGoodMultipliers s Y).card at hm
  change w * Y ≤ (16 * w * (s + 1)) * countOddWeirdWithSquarefullPart (squarefullPart w) (w * Y)
  calc
    _ ≤ w * ((16 * (s + 1)) * (squarefreeGoodMultipliers s Y).card) := Nat.mul_le_mul_left _ hm
    _ = (16 * w * (s + 1)) * (squarefreeGoodMultipliers s Y).card := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ hcount

/-- The squarefull-part lower bound holds at arbitrary cutoffs up to
a fixed additive error of one period. -/
theorem countOddWeirdWithSquarefullPartLower {w : ℕ} (hw : w.Weird) (ho : Odd w) (X : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    X < (16 * w * (s + 1)) * countOddWeirdWithSquarefullPart (squarefullPart w) X +
      w * (16 * (s + 1)^2).factorial := by
  classical
  let s := ∑ d ∈ w.divisors, d
  let M := (16 * (s + 1)^2).factorial
  let P := w * M
  let L := X / P
  have hP : 0 < P := Nat.mul_pos hw.1.pos (Nat.factorial_pos _)
  have hle : P * L ≤ X := Nat.mul_div_le X P
  have hcnt : countOddWeirdWithSquarefullPart (squarefullPart w) (P * L) ≤
      countOddWeirdWithSquarefullPart (squarefullPart w) X := by
    unfold countOddWeirdWithSquarefullPart
    apply card_le_card
    apply filter_subset_filter
    intro k hk
    exact mem_Ioc.mpr ⟨(mem_Ioc.mp hk).1, (mem_Ioc.mp hk).2.trans hle⟩
  have h := countOddWeirdWithSquarefullPartLowerAtPeriods hw ho L
  change w * (M * L) ≤ (16 * w * (s + 1)) *
    countOddWeirdWithSquarefullPart (squarefullPart w) (w * (M * L)) at h
  rw [← Nat.mul_assoc] at h
  change P * L ≤ (16 * w * (s + 1)) *
    countOddWeirdWithSquarefullPart (squarefullPart w) (P * L) at h
  have hl := Nat.mul_le_mul_left (16 * w * (s + 1)) hcnt
  have hm := Nat.mod_lt X hP
  have hd := Nat.mod_add_div X P
  change X % P + P * L = X at hd
  change X < (16 * w * (s + 1)) * countOddWeirdWithSquarefullPart (squarefullPart w) X + P
  omega

/-- Each fixed squarefull part may use its own sequence of cutoffs. -/
theorem noOddWeirdOfSmallFixedSquarefullPartCounts
    (h : ∀ H c B : ℕ, 0 < c →
      ∃ X > B, c * countOddWeirdWithSquarefullPart H X < X) :
    ¬ ∃ w : ℕ, w.Weird ∧ Odd w := by
  rintro ⟨w, hw, ho⟩
  let s := ∑ d ∈ w.divisors, d
  let A := w * (16 * (s + 1)^2).factorial
  let C := 16 * w * (s + 1)
  have hwpos := hw.1.pos
  have hC : 0 < C := by dsimp [C]; positivity
  obtain ⟨X, hX, hsmall⟩ := h (squarefullPart w) (2 * C) (2 * A) (by positivity)
  have hlo := countOddWeirdWithSquarefullPartLower hw ho X
  change X < C * countOddWeirdWithSquarefullPart (squarefullPart w) X + A at hlo
  rw [mul_assoc] at hsmall
  omega

end OddWeird
