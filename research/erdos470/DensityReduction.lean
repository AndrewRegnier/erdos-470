import Multipliers
import Mathlib.Data.Nat.Totient
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# Counting odd weird numbers from a single witness

For a witness `w` with divisor sum `s`, use multipliers coprime to
`(16 * s ^ 2)!`. Bound the number of multipliers that fail the divisor-sum
condition in `weirdMultiply` by summing reciprocals of their divisors.
-/

namespace OddWeird

open Finset

/-- The number of odd weird positive integers at most `x`. -/
noncomputable def count (x : ℕ) : ℕ := by
  classical
  exact ((Ioc 0 x).filter fun n => n.Weird ∧ Odd n).card

private theorem coprimeBlocks (M t : ℕ) :
    #{k ∈ Ioc 0 (M * t) | M.Coprime k} = M.totient * t := by
  have step (y : ℕ) :
      #{k ∈ Ioc y (y + M) | M.Coprime k} = M.totient := by
    rw [show Ioc y (y + M) = Ico (y + 1) (y + 1 + M) by
      ext k
      simp only [mem_Ioc, mem_Ico]
      omega]
    exact Nat.filter_coprime_Ico_eq_totient _ _
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Nat.mul_succ,
      show Ioc 0 (M * t + M) = Ioc 0 (M * t) ∪ Ioc (M * t) (M * t + M) by
        ext k
        simp only [mem_Ioc, mem_union]
        omega,
      filter_union, card_union_of_disjoint, ih, step, Nat.mul_succ]
    exact Finset.disjoint_left.mpr fun k hk hk' => by
      have h₁ := (mem_Ioc.mp (mem_filter.mp hk).1).2
      have h₂ := (mem_Ioc.mp (mem_filter.mp hk').1).1
      omega

/-- Compare each reciprocal square with the preceding difference of reciprocals. -/
theorem sumReciprocalSquares (B : ℕ) (hB : 0 < B) (Y : ℕ) :
    (∑ d ∈ Ioc B Y, ((d : ℚ)⁻¹) ^ 2) ≤ (B : ℚ)⁻¹ := by
  by_cases hY : B ≤ Y
  · suffices h : ∀ j : ℕ,
        (∑ d ∈ Ioc B (B + j), ((d : ℚ)⁻¹) ^ 2) ≤
          (B : ℚ)⁻¹ - (↑(B + j) : ℚ)⁻¹ by
      have h' := h (Y - B)
      rw [Nat.add_sub_of_le hY] at h'
      exact h'.trans (sub_le_self _ (by positivity))
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      change (∑ d ∈ Ioc B (B + j + 1), ((d : ℚ)⁻¹) ^ 2) ≤
        (B : ℚ)⁻¹ - (↑(B + j + 1) : ℚ)⁻¹
      rw [← Finset.insert_Ioc_right_eq_Ioc_add_one (by omega : B ≤ B + j),
        Finset.sum_insert (by simp)]
      push_cast at ih ⊢
      have hx : (0 : ℚ) < ↑B + ↑j := by positivity
      have hnext : ((↑B + ↑j + 1 : ℚ)⁻¹)^2 ≤
          (↑B + ↑j : ℚ)⁻¹ - (↑B + ↑j + 1 : ℚ)⁻¹ := by
        field_simp
        nlinarith
      linarith
  · have hempty : Ioc B Y = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro d hd
      have := mem_Ioc.mp hd
      omega
    rw [hempty, sum_empty]
    positivity

/-- Pair each proper divisor with its complementary divisor. -/
private theorem sumProperRatio (B k : ℕ) (hB : 1 ≤ B) (hk : 0 < k)
    (hrough : ∀ d : ℕ, 1 < d → d ∣ k → B < d) :
    ((∑ a ∈ k.properDivisors, a : ℕ) : ℚ) / k =
      ∑ d ∈ (Ioc B k).filter (· ∣ k), (d : ℚ)⁻¹ := by
  rw [Nat.cast_sum, Finset.sum_div]
  apply Finset.sum_bij (fun a _ => k / a)
  · intro a ha
    have hd := (Nat.mem_properDivisors.mp ha).1
    have hqa := Nat.div_dvd_of_dvd hd
    exact mem_filter.mpr ⟨mem_Ioc.mpr
      ⟨hrough _ (Nat.one_lt_div_of_mem_properDivisors ha) hqa, Nat.div_le_self _ _⟩, hqa⟩
  · intro a ha b hb hab
    have h₁ := Nat.div_div_self (Nat.mem_properDivisors.mp ha).1 hk.ne'
    have h₂ := Nat.div_div_self (Nat.mem_properDivisors.mp hb).1 hk.ne'
    rw [hab, h₂] at h₁
    exact h₁.symm
  · intro d hd
    have hdvd := (mem_filter.mp hd).2
    have hdgt : 1 < d := lt_of_le_of_lt hB (mem_Ioc.mp (mem_filter.mp hd).1).1
    have hdlt : k / d < k := Nat.div_lt_self hk hdgt
    exact ⟨k / d, Nat.mem_properDivisors.mpr ⟨Nat.div_dvd_of_dvd hdvd, hdlt⟩,
      Nat.div_div_self hdvd hk.ne'⟩
  · intro a ha
    have hmul := Nat.mul_div_cancel' (Nat.mem_properDivisors.mp ha).1
    have hmulQ : (a : ℚ) * (↑(k / a) : ℚ) = k := by exact_mod_cast hmul
    have hdiv : 0 < k / a := by have := Nat.one_lt_div_of_mem_properDivisors ha; omega
    field_simp
    exact hmulQ

/-- Each failed multiplier contributes at least one to the weighted divisor sum.
The finite set may impose extra conditions, such as an arithmetic progression. -/
theorem failedMultipliersLeWeightedSum (B Y s : ℕ) (hB : 1 ≤ B) (rough : Finset ℕ)
    (hrough : rough ⊆ (Ioc 0 Y).filter (fun k => B.factorial.Coprime k)) :
    (#{k ∈ rough | k ≤ s * (∑ a ∈ k.properDivisors, a)} : ℚ) ≤
      (s : ℚ) * ∑ d ∈ Ioc B Y, (#{k ∈ rough | d ∣ k} : ℚ) * (d : ℚ)⁻¹ := by
  let bad := rough.filter (fun k => k ≤ s * (∑ a ∈ k.properDivisors, a))
  have hbad : (bad.card : ℚ) ≤ ∑ k ∈ rough,
      (s : ℚ) * (∑ d ∈ (Ioc B Y).filter (· ∣ k), (d : ℚ)⁻¹) := by
    rw [Finset.card_eq_sum_ones, Nat.cast_sum]
    simp only [Nat.cast_one]
    calc
      _ ≤ ∑ k ∈ bad, ((s : ℚ) * (∑ a ∈ k.properDivisors, (a : ℚ))) / k := by
        apply sum_le_sum
        intro k hk
        have hbadk := (mem_filter.mp hk).2
        have hkpos := (mem_Ioc.mp (mem_filter.mp (hrough (mem_filter.mp hk).1)).1).1
        have hkQ : (0 : ℚ) < k := by exact_mod_cast hkpos
        apply (le_div_iff₀ hkQ).mpr
        simpa only [one_mul, Nat.cast_mul, Nat.cast_sum] using
          (show (k : ℚ) ≤ ↑(s * (∑ a ∈ k.properDivisors, a)) by exact_mod_cast hbadk)
      _ ≤ _ := by
        have hsubset : bad ⊆ rough := filter_subset _ _
        apply (sum_le_sum_of_subset_of_nonneg (f := fun k : ℕ =>
          ((s : ℚ) * (∑ a ∈ k.properDivisors, (a : ℚ))) / k)
          hsubset (fun k _ _ => by positivity)).trans
        apply sum_le_sum
        intro k hk
        have ⟨hkr, hcop⟩ := mem_filter.mp (hrough hk)
        have ⟨hkpos, hkle⟩ := mem_Ioc.mp hkr
        rw [mul_div_assoc, ← Nat.cast_sum, sumProperRatio B k hB hkpos]
        · gcongr
        · intro d hd hdk
          by_contra! h
          have hdf := Nat.dvd_factorial (by omega : 0 < d) h
          have hone : d ∣ 1 := hcop.gcd_eq_one ▸ Nat.dvd_gcd hdf hdk
          exact (ne_of_gt hd) (Nat.dvd_one.mp hone)
  convert hbad using 1
  simp_rw [← Finset.mul_sum, sum_filter]
  rw [Finset.sum_comm]
  apply congrArg ((s : ℚ) * ·)
  apply sum_congr rfl
  intro d _
  rw [← sum_filter]
  simp only [sum_const, nsmul_eq_mul]

private theorem badCoprimeCount (B Y s : ℕ) (hB : 1 ≤ B) :
    (#{k ∈ Ioc 0 Y | B.factorial.Coprime k ∧
        k ≤ s * (∑ a ∈ k.properDivisors, a)} : ℚ) ≤ (s : ℚ) * Y / B := by
  let rough := (Ioc 0 Y).filter (fun k => B.factorial.Coprime k)
  let bad := rough.filter (fun k => k ≤ s * (∑ a ∈ k.properDivisors, a))
  have hBpos : 0 < B := by omega
  have hbad := failedMultipliersLeWeightedSum B Y s hB rough subset_rfl
  have htotal :
      (s : ℚ) * (∑ d ∈ Ioc B Y, (#{k ∈ rough | d ∣ k} : ℚ) * (d : ℚ)⁻¹) ≤
        (s : ℚ) * Y / B := by
    calc
      _ ≤ (s : ℚ) * ∑ d ∈ Ioc B Y, ((Y : ℚ) * ((d : ℚ)⁻¹) ^ 2) := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        apply sum_le_sum
        intro d hd
        have hdpos : (0 : ℚ) < d := by
          exact_mod_cast (show 0 < d from lt_of_le_of_lt (Nat.zero_le _) (mem_Ioc.mp hd).1)
        have hcard : #{k ∈ rough | d ∣ k} ≤ Y / d := by
          rw [← Nat.Ioc_filter_dvd_card_eq_div]
          exact card_le_card (filter_subset_filter _ (filter_subset _ _))
        have hfloor : ((Y / d : ℕ) : ℚ) ≤ (Y : ℚ) / d := by
          apply (le_div_iff₀ hdpos).mpr
          exact_mod_cast (Nat.div_mul_le_self Y d)
        have hcardQ : (#{k ∈ rough | d ∣ k} : ℚ) ≤ (Y : ℚ) / d :=
          (by exact_mod_cast hcard : (#{k ∈ rough | d ∣ k} : ℚ) ≤ ↑(Y / d : ℕ)).trans hfloor
        calc
          _ ≤ ((Y : ℚ) / d) * (d : ℚ)⁻¹ := by gcongr
          _ = _ := by rw [div_eq_mul_inv, pow_two, mul_assoc]
      _ ≤ _ := by
        rw [← Finset.mul_sum, ← mul_assoc, div_eq_mul_inv]
        exact mul_le_mul_of_nonneg_left (sumReciprocalSquares B hBpos Y) (by positivity)
  simpa only [bad, rough, filter_filter, and_assoc] using hbad.trans htotal

private theorem oddFactorProduct (m : ℕ) :
    ((2 * (m : ℚ) + 1)⁻¹) ≤
        (∏ i ∈ range m, (1 - (2 * (i : ℚ) + 3)⁻¹)) ^ 2 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [prod_range_succ, mul_pow]
    push_cast
    have h : (2 * (m : ℚ) + 1) / (2 * (m : ℚ) + 3) ≤
        (1 - (2 * (m : ℚ) + 3)⁻¹)^2 := by
      have hd : (0 : ℚ) < 2 * (m : ℚ) + 3 := by positivity
      field_simp
      nlinarith
    have hpos : 0 ≤ (2 * (m : ℚ) + 1) / (2 * (m : ℚ) + 3) := by positivity
    calc
      _ = (2 * (m : ℚ) + 1)⁻¹ * ((2 * (m : ℚ) + 1) / (2 * (m : ℚ) + 3)) := by
        have hd : (0 : ℚ) < 2 * (m : ℚ) + 1 := by positivity
        have he : (0 : ℚ) < 2 * (m : ℚ) + 3 := by positivity
        field_simp
        ring
      _ ≤ _ := mul_le_mul ih h hpos (sq_nonneg _)

/-- Replace the odd prime factors in Euler's product by all odd integers up to
the factorial cutoff, then use the telescoping square bound. -/
theorem factorialTotientDensity (s : ℕ) (hs : 0 < s) :
    (1 : ℚ) / (8 * s) ≤ ((16 * s ^ 2).factorial.totient : ℚ) / (16 * s ^ 2).factorial := by
  let B := 16 * s ^ 2
  let m := 8 * s ^ 2 - 1
  have hs2 : 0 < s ^ 2 := pow_pos hs _
  have hB : B = 2 * (m + 1) := by dsimp [B,m]; omega
  let f := fun p : ℕ => (1 : ℚ) - (p : ℚ)⁻¹
  let odds := (range m).image (fun i : ℕ => 2 * i + 3)
  have hf (p : ℕ) (hp : 1 ≤ p) : 0 ≤ f p := by
    apply sub_nonneg.mpr
    have hpQ : (1 : ℚ) ≤ p := by exact_mod_cast hp
    simpa [one_div] using (one_div_le_one_div_of_le (by norm_num : (0 : ℚ) < 1) hpQ)
  have ho₂ : 2 ∉ odds := by
    intro h
    obtain ⟨i, _, hi⟩ := mem_image.mp h
    omega
  have hsub : B.factorial.primeFactors ⊆ insert 2 odds := by
    intro p hp
    have hp' := Nat.prime_of_mem_primeFactors hp
    by_cases he : p = 2
    · simp [he]
    · apply mem_insert_of_mem
      have hple := hp'.dvd_factorial.mp (Nat.dvd_of_mem_primeFactors hp)
      have hp₂ := hp'.two_le
      obtain ⟨j, hj⟩ := hp'.odd_of_ne_two he
      exact mem_image.mpr ⟨j - 1, mem_range.mpr (by omega), by omega⟩
  have hprod : (∏ p ∈ insert 2 odds, f p) ≤ ∏ p ∈ B.factorial.primeFactors, f p := by
    apply prod_le_prod_of_subset_of_le_one hsub
    · intro p hp
      apply hf
      rcases mem_insert.mp hp with rfl | h
      · decide
      · obtain ⟨_, _, rfl⟩ := mem_image.mp h
        omega
    · intro p _ _
      exact sub_le_self _ (by positivity)
  let P := ∏ i ∈ range m, (1 - (2 * (i : ℚ) + 3)⁻¹)
  have hPpos : 0 ≤ P := by
    apply prod_nonneg
    intro i _
    simpa [f, Nat.cast_add, Nat.cast_mul] using hf (2 * i + 3) (by omega)
  have hProdEq : (∏ p ∈ insert 2 odds, f p) = (1 / 2 : ℚ) * P := by
    rw [prod_insert ho₂, prod_image]
    · simp [f, P]
      norm_num
    · intro a _ b _ h
      change 2 * a + 3 = 2 * b + 3 at h
      omega
  have hmQ : (2 : ℚ) * m + 1 ≤ (4 * (s : ℚ)) ^ 2 := by
    calc
      _ ≤ (B : ℚ) := by exact_mod_cast (show 2 * m + 1 ≤ B by omega)
      _ = _ := by dsimp [B]; push_cast; ring
  have hbound : (4 * (s : ℚ))⁻¹ ≤ P := by
    apply (sq_le_sq₀ (by positivity) hPpos).mp
    rw [inv_pow]
    exact (inv_anti₀ (by positivity) hmQ).trans (oddFactorProduct m)
  change (1 : ℚ) / (8 * s) ≤ (B.factorial.totient : ℚ) / B.factorial
  rw [Nat.totient_eq_mul_prod_factors, mul_div_cancel_left₀ _ (by positivity : (B.factorial : ℚ) ≠ 0)]
  change _ ≤ ∏ p ∈ B.factorial.primeFactors, f p
  rw [hProdEq] at hprod
  calc
    _ = (1 / 2 : ℚ) * (4 * (s : ℚ))⁻¹ := by field_simp; ring
    _ ≤ _ := (mul_le_mul_of_nonneg_left hbound (by norm_num)).trans hprod

/-- Count odd weird positive integers up to a cutoff that satisfy an extra predicate. -/
noncomputable def countWith (P : ℕ → Prop) (x : ℕ) : ℕ := by
  classical
  exact ((Ioc 0 x).filter fun n => n.Weird ∧ Odd n ∧ P n).card

/-- At every multiple of `w * (16 * σ(w)^2)!`, a witness `w` forces at least
`x / (16 * w * σ(w))` odd weird integers satisfying `P` up to `x`, provided every positive
multiple of the witness satisfies `P`. -/
theorem countWithLowerAtMultiples {w : ℕ} (hw : w.Weird) (ho : Odd w)
    (P : ℕ → Prop) (hmul : ∀ k : ℕ, 0 < k → P (w * k)) (t : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    let x := w * (16 * s ^ 2).factorial * t
    x ≤ (16 * w * s) * countWith P x := by
  classical
  let s := ∑ d ∈ w.divisors, d
  let B := 16 * s ^ 2
  let M := B.factorial
  let Y := M * t
  have hwpos : 0 < w := Nat.pos_of_ne_zero (fun h => Nat.not_weird_zero (h ▸ hw))
  have hws : w ≤ s := single_le_sum (fun d _ => Nat.zero_le d) (Nat.mem_divisors_self _ hwpos.ne')
  have hs : 0 < s := hwpos.trans_le hws
  have hsQ : (0 : ℚ) < s := by exact_mod_cast hs
  have hB : 2 ≤ B := by
    dsimp [B]
    have : 0 < s ^ 2 := pow_pos hs 2
    omega
  have hwB : w ≤ B := by
    dsimp [B]
    nlinarith
  let rough := (Ioc 0 Y).filter (fun k => M.Coprime k)
  let good := rough.filter (fun k => s * (∑ d ∈ k.properDivisors, d) < k)
  let bad := rough.filter (fun k => k ≤ s * (∑ d ∈ k.properDivisors, d))
  have hrough : rough.card = M.totient * t := coprimeBlocks M t
  have hpartition : good.card + bad.card = rough.card := by
    simpa only [good, bad, not_lt] using
      (Finset.card_filter_add_card_filter_not (s := rough)
        (p := fun k => s * (∑ d ∈ k.properDivisors, d) < k))
  have hb : (bad.card : ℚ) ≤ (s : ℚ) * Y / B := by
    simpa only [bad, rough, M, filter_filter] using badCoprimeCount B Y s (by omega)
  have hd := factorialTotientDensity s hs
  change (1 : ℚ) / (8 * s) ≤ (M.totient : ℚ) / M at hd
  have hM : (0 : ℚ) < M := by exact_mod_cast Nat.factorial_pos B
  have hroughQ : (Y : ℚ) / (8 * s) ≤ rough.card := by
    rw [hrough]
    change (↑(M * t) : ℚ) / (8 * s) ≤ ↑(M.totient * t)
    push_cast
    calc
      _ = (1 / (8 * s) * (M : ℚ)) * t := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right ((le_div_iff₀ hM).mp hd) (by positivity)
  have hb' : (bad.card : ℚ) ≤ (Y : ℚ) / (16 * s) := by
    refine hb.trans_eq ?_
    dsimp [B]
    push_cast
    field_simp
  have hg : (Y : ℚ) / (16 * s) ≤ good.card := by
    have hp : (good.card : ℚ) + bad.card = rough.card := by exact_mod_cast hpartition
    have h2 : (Y : ℚ) / (8 * s) = 2 * ((Y : ℚ) / (16 * s)) := by
      field_simp
      ring
    linarith
  have hg' : Y ≤ (16 * s) * good.card := by
    have h := (div_le_iff₀ (by positivity : (0 : ℚ) < 16 * s)).mp hg
    rw [mul_comm] at h
    exact_mod_cast h
  have hinj : good.card ≤ countWith P (w * Y) := by
    unfold countWith
    apply Finset.card_le_card_of_injOn (fun k => w * k)
    · intro k hk
      obtain ⟨hkR, hkSmall⟩ := mem_filter.mp hk
      obtain ⟨hkI, hkCop⟩ := mem_filter.mp hkR
      obtain ⟨hkpos, hkle⟩ := mem_Ioc.mp hkI
      have hkOdd : Odd k := by
        rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
        intro h
        have h₂ := Nat.dvd_factorial (by decide : 0 < 2) hB
        have : 2 ∣ 1 := hkCop.gcd_eq_one ▸ Nat.dvd_gcd h₂ h
        norm_num at this
      have hwkCop := hkCop.of_dvd_left (Nat.dvd_factorial hwpos hwB)
      exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨Nat.mul_pos hwpos hkpos,
        Nat.mul_le_mul_left _ hkle⟩, weirdMultiply hw hkpos hwkCop hkSmall, ho.mul hkOdd, hmul k hkpos⟩
    · intro a _ b _ h
      exact mul_left_cancel₀ hwpos.ne' h
  change w * M * t ≤ (16 * w * s) * countWith P (w * M * t)
  rw [mul_assoc w M t]
  calc
    w * Y ≤ w * ((16 * s) * good.card) := Nat.mul_le_mul_left _ hg'
    _ = (16 * w * s) * good.card := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ hinj

/-- A uniform linear lower bound, up to a fixed additive error, follows from any odd
weird witness. In particular, the coefficient along the progression is retained. -/
theorem countWithLowerWithAdditiveError {w : ℕ} (hw : w.Weird) (ho : Odd w)
    (P : ℕ → Prop) (hmul : ∀ k : ℕ, 0 < k → P (w * k)) (x : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    x < (16 * w * s) * countWith P x + w * (16 * s ^ 2).factorial := by
  classical
  let s := ∑ d ∈ w.divisors, d
  let A := w * (16 * s ^ 2).factorial
  have hwpos : 0 < w := Nat.pos_of_ne_zero (fun h => Nat.not_weird_zero (h ▸ hw))
  have hA : 0 < A := Nat.mul_pos hwpos (Nat.factorial_pos _)
  have hcount : countWith P (A * (x / A)) ≤ countWith P x := by
    unfold countWith
    apply card_le_card
    apply filter_subset_filter
    intro n hn
    obtain ⟨h₁, h₂⟩ := mem_Ioc.mp hn
    exact mem_Ioc.mpr ⟨h₁, h₂.trans (Nat.mul_div_le x A)⟩
  have hlo := countWithLowerAtMultiples hw ho P hmul (x / A)
  change A * (x / A) ≤ (16 * w * s) * countWith P (A * (x / A)) at hlo
  have hmod := Nat.mod_lt x hA
  have hsplit := Nat.mod_add_div x A
  have hmono := Nat.mul_le_mul_left (16 * w * s) hcount
  change x < (16 * w * s) * countWith P x + A
  omega

theorem countLowerAtMultiples {w : ℕ} (hw : w.Weird) (ho : Odd w) (t : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    let x := w * (16 * s ^ 2).factorial * t
    x ≤ (16 * w * s) * count x := by
  simpa [countWith, count] using countWithLowerAtMultiples hw ho (fun _ => True)
    (fun _ _ => trivial) t

theorem countLowerWithAdditiveError {w : ℕ} (hw : w.Weird) (ho : Odd w) (x : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    x < (16 * w * s) * count x + w * (16 * s ^ 2).factorial := by
  simpa [countWith, count] using countWithLowerWithAdditiveError hw ho (fun _ => True)
    (fun _ _ => trivial) x

/-- An unbounded subsequence on which the ratio of odd weird numbers tends to zero
would contradict the lower bound forced by any odd weird witness. The hypothesis
gives arbitrarily large cutoffs with ratio below every positive reciprocal integer. -/
theorem noOddWeirdOfArbitrarilySmallCount
    (hupper : ∀ c B : ℕ, 0 < c → ∃ x > B, c * count x < x) :
    ¬ ∃ w : ℕ, w.Weird ∧ Odd w := by
  rintro ⟨w, hw, ho⟩
  let s := ∑ d ∈ w.divisors, d
  let A := w * (16 * s ^ 2).factorial
  let C := 16 * w * s
  have hwpos : 0 < w := Nat.pos_of_ne_zero (fun h => Nat.not_weird_zero (h ▸ hw))
  have hws : w ≤ s := single_le_sum (fun d _ => Nat.zero_le d) (Nat.mem_divisors_self _ hwpos.ne')
  have hC : 0 < C := by dsimp [C]; exact Nat.mul_pos (by positivity) (hwpos.trans_le hws)
  obtain ⟨x, hx, hsmall⟩ := hupper (2 * C) (2 * A) (by positivity)
  have hlo := countLowerWithAdditiveError hw ho x
  change x < C * count x + A at hlo
  rw [mul_assoc] at hsmall
  omega

end OddWeird
