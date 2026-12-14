import DensityReduction
import ResidueCount
import Mathlib.NumberTheory.Harmonic.Bounds

/-!
# Quantitative lower bounds in unit residue classes

Period counts for rough multipliers and divisor counts within a progression
give a finite lower bound. The harmonic error is logarithmic in the cutoff.
-/

namespace OddWeird

open Finset Filter
open scoped Topology

/-- The number of odd weird positive integers at most `X` in the class `a`
modulo `q`. -/
noncomputable def countResidue (q a X : ℕ) : ℕ := by
  classical
  exact ((Icc 1 X).filter fun n => (n ≡ a [MOD q]) ∧ n.Weird ∧ Odd n).card

/-- Harmonic sum over the possible complementary divisors of rough multipliers. -/
def reciprocalTail (B Y : ℕ) : ℚ := ∑ d ∈ Ioc B Y, (d : ℚ)⁻¹

private def roughResidue (q a B Y : ℕ) : Finset ℕ :=
  (Icc 1 Y).filter (fun k => (k ≡ a [MOD q]) ∧ k.Coprime B.factorial)

private theorem failedResidueCount (q a B Y s : ℕ) (hq : 0 < q) (ha : a.Coprime q)
    (hB : 1 ≤ B) :
    (#{k ∈ roughResidue q a B Y | k ≤ s * (∑ d ∈ k.properDivisors, d)} : ℚ) ≤
      (s : ℚ) * ((Y : ℚ) / (q * B) + reciprocalTail B Y) := by
  let rough := roughResidue q a B Y
  have hsubset : rough ⊆ (Ioc 0 Y).filter (fun k => B.factorial.Coprime k) := by
    intro k hk
    have ⟨hki, _, hkc⟩ := mem_filter.mp hk
    have ⟨hklo, hkhi⟩ := mem_Icc.mp hki
    exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨by omega, hkhi⟩, hkc.symm⟩
  apply (failedMultipliersLeWeightedSum B Y s hB rough hsubset).trans
  have hBpos : 0 < B := by omega
  have hqQ : (0 : ℚ) < q := by exact_mod_cast hq
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  calc
    _ ≤ ∑ d ∈ Ioc B Y, ((Y : ℚ) / (q * d) + 1) * (d : ℚ)⁻¹ := by
      apply sum_le_sum
      intro d hd
      apply mul_le_mul_of_nonneg_right _ (by positivity)
      have hdpos : 0 < d := hBpos.trans ((mem_Ioc.mp hd).1)
      have hdQ : (0 : ℚ) < d := by exact_mod_cast hdpos
      have hle : #{k ∈ rough | d ∣ k} ≤ Y / (q * d) + 1 := by
        apply le_trans _ (cardUnitResidueMultiples (d := d) (Y := Y) ha)
        apply card_le_card
        intro k hk
        obtain ⟨hkR, hkd⟩ := mem_filter.mp hk
        obtain ⟨hkI, hka, _⟩ := mem_filter.mp hkR
        exact mem_filter.mpr ⟨hkI, hka, hkd⟩
      have hleQ : (#{k ∈ rough | d ∣ k} : ℚ) ≤ ↑(Y / (q * d) : ℕ) + 1 := by
        exact_mod_cast hle
      refine hleQ.trans (add_le_add_left ?_ _)
      apply (le_div_iff₀ (by positivity : (0 : ℚ) < q * d)).mpr
      exact_mod_cast (Nat.div_mul_le_self Y (q * d))
    _ = (Y : ℚ) / q * (∑ d ∈ Ioc B Y, ((d : ℚ)⁻¹)^2) + reciprocalTail B Y := by
      rw [reciprocalTail, Finset.mul_sum, ← Finset.sum_add_distrib]
      apply sum_congr rfl
      intro d hd
      have hdpos : 0 < d := hBpos.trans ((mem_Ioc.mp hd).1)
      have hdQ : (0 : ℚ) < d := by exact_mod_cast hdpos
      field_simp
    _ ≤ _ := by
      rw [div_mul_eq_div_div, div_eq_mul_inv ((Y : ℚ) / q)]
      exact add_le_add_left
        (mul_le_mul_of_nonneg_left (sumReciprocalSquares B hBpos Y) (by positivity)) _

private theorem roughResidueLower (q a s Y : ℕ) (hq : 0 < q) (ha : a.Coprime q)
    (hs : 0 < s) :
    let B := 16 * s ^ 2
    let M := B.factorial
    (Y : ℚ) / (8 * s * q) - M ≤ (roughResidue q a B Y).card := by
  let B := 16 * s ^ 2
  let M := B.factorial
  let L := Y / (q * M)
  have hM : 0 < M := Nat.factorial_pos B
  have hqQ : (0 : ℚ) < q := by exact_mod_cast hq
  have hMQ : (0 : ℚ) < M := by exact_mod_cast hM
  have hsQ : (0 : ℚ) < s := by exact_mod_cast hs
  have hmod := Nat.mod_lt Y (Nat.mul_pos hq hM)
  have hdiv := Nat.mod_add_div Y (q * M)
  change Y % (q * M) + (q * M) * L = Y at hdiv
  have hlt : Y < (L + 1) * (q * M) := by
    rw [Nat.add_mul, Nat.one_mul, mul_comm L]
    omega
  have hblocks : L * M.totient ≤ (roughResidue q a B Y).card :=
    cardRoughResiduePrefix hq ha
  have hYQ : (Y : ℚ) / ((q : ℚ) * M) ≤ (L : ℚ) + 1 := by
    apply (div_le_iff₀ (by positivity)).mpr
    exact_mod_cast hlt.le
  have hφ := factorialTotientDensity s hs
  change (1 : ℚ) / (8 * s) ≤ (M.totient : ℚ) / M at hφ
  have hlower : (Y : ℚ) / (8 * s * q) ≤ (Y : ℚ) / (q * M) * M.totient := by
    calc
      _ = (Y : ℚ) / q * (1 / (8 * s)) := by field_simp
      _ ≤ (Y : ℚ) / q * ((M.totient : ℚ) / M) := by gcongr
      _ = _ := by field_simp
  have hbound := hlower.trans (mul_le_mul_of_nonneg_right hYQ
    (by positivity : 0 ≤ (M.totient : ℚ)))
  have htotient : (M.totient : ℚ) ≤ M := by exact_mod_cast M.totient_le
  have hcard : (L : ℚ) * (M.totient : ℚ) ≤ (roughResidue q a B Y).card := by
    exact_mod_cast hblocks
  change (Y : ℚ) / (8 * s * q) - M ≤ (roughResidue q a B Y).card
  rw [add_mul, one_mul] at hbound
  linarith

/-- Count multipliers in a unit residue class that are coprime to the factorial
cutoff and meet the strict divisor-sum condition. Coprimality forces oddness.
The harmonic error accounts for incomplete progressions of complementary divisors. -/
theorem goodMultipliersInResidue {q a s : ℕ} (hq : 0 < q) (ha : a.Coprime q)
    (hs : 0 < s) (Y : ℕ) :
    let B := 16 * s ^ 2
    let M := B.factorial
    (Y : ℚ) / (16 * s * q) - M - (s : ℚ) * reciprocalTail B Y ≤
      (#{k ∈ Icc 1 Y | (k ≡ a [MOD q]) ∧ k.Coprime M ∧
        s * (∑ d ∈ k.properDivisors, d) < k} : ℚ) := by
  let B := 16 * s ^ 2
  let M := B.factorial
  let rough := roughResidue q a B Y
  let good := rough.filter (fun k => s * (∑ d ∈ k.properDivisors, d) < k)
  let bad := rough.filter (fun k => k ≤ s * (∑ d ∈ k.properDivisors, d))
  have hB : 1 ≤ B := by
    dsimp [B]
    have := pow_pos hs 2
    omega
  have hsQ : (0 : ℚ) < s := by exact_mod_cast hs
  have hqQ : (0 : ℚ) < q := by exact_mod_cast hq
  have hpartition : good.card + bad.card = rough.card := by
    simpa only [good, bad, not_lt] using
      (Finset.card_filter_add_card_filter_not (s := rough)
        (p := fun k => s * (∑ d ∈ k.properDivisors, d) < k))
  have hpartitionQ : (good.card : ℚ) + bad.card = rough.card := by exact_mod_cast hpartition
  have hrough := roughResidueLower q a s Y hq ha hs
  change (Y : ℚ) / (8 * s * q) - M ≤ rough.card at hrough
  have hbad := failedResidueCount q a B Y s hq ha hB
  change (bad.card : ℚ) ≤ (s : ℚ) * ((Y : ℚ) / (q * B) + reciprocalTail B Y) at hbad
  have hbadTerm : (s : ℚ) * ((Y : ℚ) / (q * B)) = (Y : ℚ) / (16 * s * q) := by
    dsimp [B]
    push_cast
    field_simp
  have hgoodTerm : (Y : ℚ) / (8 * s * q) = 2 * ((Y : ℚ) / (16 * s * q)) := by
    field_simp
    ring
  rw [mul_add, hbadTerm] at hbad
  rw [hgoodTerm] at hrough
  have hgood : (Y : ℚ) / (16 * s * q) - M - (s : ℚ) * reciprocalTail B Y ≤
      (good.card : ℚ) := by linarith
  simpa only [good, rough, roughResidue, M, filter_filter, and_assoc] using hgood

/-- A single odd weird witness forces a quantitative lower bound in every unit
class modulo every positive modulus coprime to the witness. -/
theorem countResidueLower {w q a : ℕ} (hw : w.Weird) (ho : Odd w) (hq : 0 < q)
    (hwq : w.Coprime q) (ha : a.Coprime q) (X : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    let B := 16 * s ^ 2
    let Y := X / w
    (Y : ℚ) / (16 * s * q) - B.factorial - (s : ℚ) * reciprocalTail B Y ≤
      (countResidue q a X : ℚ) := by
  classical
  let s := ∑ d ∈ w.divisors, d
  let B := 16 * s ^ 2
  let Y := X / w
  have hwpos : 0 < w := Nat.pos_of_ne_zero (fun h => Nat.not_weird_zero (h ▸ hw))
  have hws : w ≤ s := single_le_sum (fun d _ => Nat.zero_le d) (Nat.mem_divisors_self _ hwpos.ne')
  have hs : 0 < s := hwpos.trans_le hws
  have hB : 2 ≤ B := by
    dsimp [B]
    have := pow_pos hs 2
    omega
  have hwB : w ≤ B := by
    dsimp [B]
    nlinarith
  let : NeZero q := ⟨hq.ne'⟩
  let u := ZMod.unitOfCoprime w hwq
  let v := ZMod.unitOfCoprime a ha
  let b := ((↑(u⁻¹ * v) : ZMod q)).val
  have hb := ZMod.natCast_zmod_val (↑(u⁻¹ * v) : ZMod q)
  change (b : ZMod q) = ↑(u⁻¹ * v) at hb
  have hbq : b.Coprime q := (ZMod.isUnit_iff_coprime b q).mp (hb ▸ (u⁻¹ * v).isUnit)
  have hwb : w * b ≡ a [MOD q] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    rw [Nat.cast_mul, hb, ← ZMod.coe_unitOfCoprime w hwq]
    change (u : ZMod q) * (↑(u⁻¹ * v) : ZMod q) = a
    rw [← Units.val_mul, mul_inv_cancel_left]
    exact ZMod.coe_unitOfCoprime a ha
  have hlo := goodMultipliersInResidue hq hbq hs Y
  let good := (Icc 1 Y).filter (fun k => (k ≡ b [MOD q]) ∧ k.Coprime B.factorial ∧
    s * (∑ d ∈ k.properDivisors, d) < k)
  have hcard : good.card ≤ countResidue q a X := by
    unfold countResidue
    apply Finset.card_le_card_of_injOn (fun k => w * k)
    · intro k hk
      obtain ⟨hkI, hkmod, hkcop, hks⟩ := mem_filter.mp hk
      obtain ⟨hklo, hkhi⟩ := mem_Icc.mp hkI
      have hkpos : 0 < k := by omega
      have hkc : w.Coprime k := hkcop.symm.of_dvd_left (Nat.dvd_factorial hwpos hwB)
      have hko : Odd k := by
        rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
        intro h
        have h₂ := Nat.dvd_factorial (by decide : 0 < 2) hB
        have : 2 ∣ 1 := hkcop.gcd_eq_one ▸ Nat.dvd_gcd h h₂
        norm_num at this
      have hwk : 1 ≤ w * k := Nat.mul_pos hwpos hkpos
      have hwkX : w * k ≤ X := (Nat.mul_le_mul_left w hkhi).trans (Nat.mul_div_le _ _)
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hwk, hwkX⟩, (hkmod.mul_left w).trans hwb,
        weirdMultiply hw hkpos hkc hks, ho.mul hko⟩
    · intro x _ y _ h
      exact mul_left_cancel₀ hwpos.ne' h
  exact hlo.trans (by exact_mod_cast hcard : (good.card : ℚ) ≤ countResidue q a X)

/-- The finite lower bound with an explicit logarithmic error at each cutoff. -/
theorem countResidueLowerLog {w q a : ℕ} (hw : w.Weird) (ho : Odd w) (hq : 0 < q)
    (hwq : w.Coprime q) (ha : a.Coprime q) (X : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    let B := 16 * s ^ 2
    (X : ℝ) / (16 * w * s * q) -
      (1 / (16 * s * q) + B.factorial + s * (1 + Real.log X)) ≤
      (countResidue q a X : ℝ) := by
  let s := ∑ d ∈ w.divisors, d
  let B := 16 * s ^ 2
  let Y := X / w
  have hwpos : 0 < w := Nat.pos_of_ne_zero (fun h => Nat.not_weird_zero (h ▸ hw))
  have hws : w ≤ s := single_le_sum (fun d _ => Nat.zero_le d) (Nat.mem_divisors_self _ hwpos.ne')
  have hwR : (0 : ℝ) < w := by exact_mod_cast hwpos
  have hsR : (0 : ℝ) < s := by exact_mod_cast hwpos.trans_le hws
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  have hH : reciprocalTail B Y ≤ harmonic X := by
    rw [reciprocalTail, harmonic_eq_sum_Icc]
    apply sum_le_sum_of_subset_of_nonneg _ (fun d _ _ => by positivity)
    intro d hd
    have ⟨hdlo, hdhi⟩ := mem_Ioc.mp hd
    exact mem_Icc.mpr ⟨by omega, hdhi.trans (Nat.div_le_self _ _)⟩
  have hlog : (reciprocalTail B Y : ℝ) ≤ 1 + Real.log X :=
    (by exact_mod_cast hH : (reciprocalTail B Y : ℝ) ≤ harmonic X).trans
      (harmonic_le_one_add_log X)
  have hfloor : (X : ℝ) / w ≤ (Y : ℝ) + 1 := by
    apply (div_le_iff₀ hwR).mpr
    have hdiv := Nat.mod_add_div X w
    have hm := Nat.mod_lt X hwpos
    have hle : X ≤ (Y + 1) * w := by
      change X % w + w * Y = X at hdiv
      rw [Nat.add_mul, Nat.one_mul, mul_comm Y]
      omega
    exact_mod_cast hle
  have hfloor' : (X : ℝ) / (16 * w * s * q) ≤
      (Y : ℝ) / (16 * s * q) + 1 / (16 * s * q) := by
    calc
      _ = (X : ℝ) / w / (16 * s * q) := by field_simp
      _ ≤ ((Y : ℝ) + 1) / (16 * s * q) := by gcongr
      _ = _ := by rw [add_div]
  have hr := countResidueLower hw ho hq hwq ha X
  change (Y : ℚ) / (16 * s * q) - B.factorial - (s : ℚ) * reciprocalTail B Y ≤
    (countResidue q a X : ℚ) at hr
  have hr' : (Y : ℝ) / (16 * s * q) - B.factorial - (s : ℝ) * reciprocalTail B Y ≤
      (countResidue q a X : ℝ) := by
    simpa only [Rat.cast_sub, Rat.cast_div, Rat.cast_mul, Rat.cast_natCast, Rat.cast_ofNat] using
      (Rat.cast_le (K := ℝ)).mpr hr
  have hscaled := mul_le_mul_of_nonneg_left hlog hsR.le
  change (X : ℝ) / (16 * w * s * q) -
    (1 / (16 * s * q) + B.factorial + s * (1 + Real.log X)) ≤ (countResidue q a X : ℝ)
  linarith

/-- A unit class modulo a positive modulus coprime to an odd weird witness has
lower asymptotic density at least the global bound divided by the modulus. -/
theorem countResidueLiminf {w q a : ℕ} (hw : w.Weird) (ho : Odd w) (hq : 0 < q)
    (hwq : w.Coprime q) (ha : a.Coprime q) :
    let s := ∑ d ∈ w.divisors, d
    (1 : ℝ) / (16 * w * s * q) ≤
      liminf (fun X : ℕ => (countResidue q a X : ℝ) / (X : ℝ)) atTop := by
  let s := ∑ d ∈ w.divisors, d
  let B := 16 * s ^ 2
  let C : ℝ := 16 * w * s * q
  let E : ℝ := 1 / (16 * s * q) + B.factorial + s
  let f := fun X : ℕ => (countResidue q a X : ℝ) / (X : ℝ)
  have hnonneg : ∀ X, 0 ≤ f X := fun X => by dsimp [f]; positivity
  have hbounded : IsBoundedUnder (· ≥ ·) atTop f := isBoundedUnder_of_eventually_ge (Eventually.of_forall hnonneg)
  have hupper : ∀ X, f X ≤ 1 := by
    intro X
    by_cases hX : X = 0
    · simp [hX, f]
    have hXpos : (0 : ℝ) < X := by exact_mod_cast Nat.pos_of_ne_zero hX
    have hcount : countResidue q a X ≤ X := by
      unfold countResidue
      exact (card_filter_le _ _).trans (by simp)
    dsimp [f]
    apply (div_le_iff₀ hXpos).mpr
    simpa only [one_mul] using (show (countResidue q a X : ℝ) ≤ X by exact_mod_cast hcount)
  have hcobounded : IsCoboundedUnder (· ≥ ·) atTop f :=
    (isBoundedUnder_of_eventually_le (Eventually.of_forall hupper)).isCoboundedUnder_flip
  change 1 / C ≤ liminf f atTop
  apply (le_liminf_iff' hcobounded hbounded).mpr
  intro y hy
  have hlog : Tendsto (fun X : ℕ => Real.log X / (X : ℝ)) atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have hconst : Tendsto (fun X : ℕ => E / (X : ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have herror : Tendsto (fun X : ℕ => E / (X : ℝ) + s * (Real.log X / (X : ℝ))) atTop (𝓝 0) := by
    simpa only [mul_zero, add_zero] using hconst.add (hlog.const_mul (s : ℝ))
  have hε : 0 < 1 / C - y := sub_pos.mpr hy
  filter_upwards [herror.eventually (gt_mem_nhds hε), eventually_gt_atTop (0 : ℕ)] with X hX hx
  have hxR : (0 : ℝ) < X := by exact_mod_cast hx
  have hloglower := countResidueLowerLog hw ho hq hwq ha X
  change (X : ℝ) / C - (1 / (16 * s * q) + B.factorial + s * (1 + Real.log X)) ≤
    (countResidue q a X : ℝ) at hloglower
  have hnormalized : 1 / C - (E / (X : ℝ) + s * (Real.log X / (X : ℝ))) ≤ f X := by
    dsimp only [f]
    apply (le_div_iff₀ hxR).mpr
    have heq : (1 / C - (E / (X : ℝ) + s * (Real.log X / (X : ℝ)))) * X =
        (X : ℝ) / C - (1 / (16 * s * q) + B.factorial + s * (1 + Real.log X)) := by
      rw [sub_mul, add_mul, div_mul_cancel₀ _ hxR.ne', mul_assoc, div_mul_cancel₀ _ hxR.ne',
        one_div, div_eq_mul_inv (X : ℝ)]
      dsimp only [E]
      ring
    rw [heq]
    exact hloglower
  exact (show y ≤ 1 / C - (E / (X : ℝ) + s * (Real.log X / (X : ℝ))) by linarith).trans
    hnormalized

/-- An arbitrarily small counting ratio in a single unit class rules out
all odd weird witnesses coprime to the modulus. -/
theorem noCoprimeOddWeirdOfArbitrarilySmallResidueCount {q a : ℕ} (hq : 0 < q)
    (ha : a.Coprime q)
    (hupper : ∀ c H : ℕ, 0 < c → ∃ X > H, c * countResidue q a X < X) :
    ¬ ∃ w : ℕ, w.Weird ∧ Odd w ∧ w.Coprime q := by
  rintro ⟨w, hw, ho, hwq⟩
  let s := ∑ d ∈ w.divisors, d
  let C := 16 * w * s * q
  let f := fun X : ℕ => (countResidue q a X : ℝ) / (X : ℝ)
  have hwpos : 0 < w := Nat.pos_of_ne_zero (fun h => Nat.not_weird_zero (h ▸ hw))
  have hws : w ≤ s := single_le_sum (fun d _ => Nat.zero_le d) (Nat.mem_divisors_self _ hwpos.ne')
  have hs : 0 < s := hwpos.trans_le hws
  have hC : 0 < C := by dsimp [C]; positivity
  have hCR : (0 : ℝ) < C := by exact_mod_cast hC
  have hfreq : ∃ᶠ X : ℕ in atTop, f X ≤ 1 / (2 * (C : ℝ)) := by
    apply frequently_atTop'.mpr
    intro H
    obtain ⟨X, hX, hxlt⟩ := hupper (2 * C) H (by positivity)
    have hXpos : (0 : ℝ) < X := by exact_mod_cast (show 0 < X by omega)
    have hcast : (countResidue q a X : ℝ) * (2 * (C : ℝ)) < X := by
      rw [mul_comm]
      exact_mod_cast hxlt
    refine ⟨X, hX, ?_⟩
    apply (div_le_iff₀ hXpos).mpr
    rw [div_mul_eq_mul_div, one_mul]
    exact ((lt_div_iff₀ (by positivity)).mpr hcast).le
  have hnonneg : ∀ X, 0 ≤ f X := fun X => by dsimp [f]; positivity
  have hliminfUpper := liminf_le_of_frequently_le hfreq
    (isBoundedUnder_of_eventually_ge (Eventually.of_forall hnonneg))
  have hliminf := countResidueLiminf hw ho hq hwq ha
  change (1 : ℝ) / (16 * w * s * q) ≤ liminf f atTop at hliminf
  have hcoef : (16 * (w : ℝ) * s * q) = (C : ℝ) := by
    change (16 * (w : ℝ) * s * q) = ↑(16 * w * s * q)
    push_cast
    rfl
  rw [hcoef] at hliminf
  have hlt : (1 : ℝ) / (2 * (C : ℝ)) < 1 / (C : ℝ) := by
    apply one_div_lt_one_div_of_lt hCR
    linarith
  exact hlt.not_ge (hliminf.trans hliminfUpper)

/-- For a fixed odd residue modulo a power of two, an arbitrarily small
counting ratio in that residue alone would rule out all odd weird numbers. -/
theorem noOddWeirdOfArbitrarilySmallTwoPowerResidueCount {e a : ℕ} (ha : Odd a)
    (hupper : ∀ c H : ℕ, 0 < c → ∃ X > H, c * countResidue (2 ^ e) a X < X) :
    ¬ ∃ w : ℕ, w.Weird ∧ Odd w := by
  rintro ⟨w, hw, ho⟩
  exact noCoprimeOddWeirdOfArbitrarilySmallResidueCount
    (pow_pos (by decide : 0 < (2 : ℕ)) e) (ha.coprime_two_right.pow_right e) hupper
    ⟨w, hw, ho, ho.coprime_two_right.pow_right e⟩

end OddWeird
