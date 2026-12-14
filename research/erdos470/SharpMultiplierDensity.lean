import ProgressionDensity
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Nat.GCD.BigOperators

namespace OddWeird

open Finset

/-- Odd reciprocals have half the ordinary reciprocal-square tail bound.
Compare each term with the difference of the adjacent even reciprocals. -/
theorem oddReciprocalSquaresBound (s Y : ℕ) (hs : 2 ≤ s) :
    (∑ d ∈ (Ioc s Y).filter Odd, ((d : ℚ)⁻¹)^2) ≤ (2 * (s : ℚ))⁻¹ := by
  let a := (s + 1) / 2
  let n := (Y + 1) / 2 - a
  have ha : 0 < a := by dsimp [a]; omega
  have hs' : s ≤ 2 * a := by dsimp [a]; omega
  have hsum : (∑ d ∈ (Ioc s Y).filter Odd, ((d : ℚ)⁻¹)^2) =
      ∑ i ∈ range n, ((↑(2 * (a + i) + 1) : ℚ)⁻¹)^2 := by
    apply sum_bij (fun d _ => (d - 1) / 2 - a)
    · intro d hd
      obtain ⟨⟨hds, hdY⟩, ⟨i, hi⟩⟩ := (mem_filter.mp hd).imp mem_Ioc.mp id
      apply mem_range.mpr
      dsimp [a, n]
      omega
    · intro d hd e he hde
      obtain ⟨⟨hds, _⟩, ⟨i, hi⟩⟩ := (mem_filter.mp hd).imp mem_Ioc.mp id
      obtain ⟨⟨hes, _⟩, ⟨j, hj⟩⟩ := (mem_filter.mp he).imp mem_Ioc.mp id
      dsimp [a] at hde
      omega
    · intro i hi
      have hi' := mem_range.mp hi
      refine ⟨2 * (a + i) + 1, mem_filter.mpr ⟨mem_Ioc.mpr ⟨?_, ?_⟩,
        ⟨a + i, by omega⟩⟩, by omega⟩
      · omega
      · dsimp [n] at hi'
        omega
    · intro d hd
      obtain ⟨⟨hds, _⟩, ⟨i, hi⟩⟩ := (mem_filter.mp hd).imp mem_Ioc.mp id
      rw [show d = 2 * (a + ((d - 1) / 2 - a)) + 1 by dsimp [a]; omega]
      congr 4
      omega
  have htel (j : ℕ) : (∑ i ∈ range j, ((↑(2 * (a + i) + 1) : ℚ)⁻¹)^2) ≤
      (4 * (a : ℚ))⁻¹ - (4 * ((a : ℚ) + j))⁻¹ := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [sum_range_succ]
      push_cast at ih ⊢
      have hp : 0 < (a : ℚ) + j := by positivity
      have hx : ((2 * ((a : ℚ) + j) + 1)⁻¹)^2 ≤
          (4 * ((a : ℚ) + j))⁻¹ - (4 * ((a : ℚ) + (j + 1)))⁻¹ := by
        field_simp
        nlinarith
      linarith only [ih, hx]
  rw [hsum]
  refine (htel n).trans ((sub_le_self _ (by positivity)).trans ?_)
  apply inv_anti₀ (by positivity)
  have h : (s : ℚ) ≤ 2 * (a : ℚ) := by exact_mod_cast hs'
  linarith

def roughUnitMultipliers (q M a Y : ℕ) : Finset ℕ :=
  (Icc 1 Y).filter (fun k => (k ≡ a [MOD q]) ∧ k.Coprime M)

/-- Divisibles in the rough unit class inject into one coprime residue
modulo `M` and one block index for blocks of length `q*M*d`. -/
theorem cardRoughUnitMultiples {q M a Y d : ℕ} (hMpos : 0 < M) (hcop : q.Coprime M) (ha : a.Coprime q) :
    #{k ∈ roughUnitMultipliers q M a Y | d ∣ k} ≤ M.totient * (Y / (q * M * d) + 1) := by
  let P := q * M
  let R := (range M).filter (fun r => M.Coprime r)
  let blocks := range (Y / (P * d) + 1)
  have hcard : (R ×ˢ blocks).card = M.totient * (Y / (P * d) + 1) := by
    simp [R, blocks, P, Nat.totient_eq_card_coprime]
  have hcond {k : ℕ} (hk : k ∈ (roughUnitMultipliers q M a Y).filter (d ∣ ·)) :
      (k ≡ a [MOD q]) ∧ k.Coprime M ∧ 1 ≤ k ∧ k ≤ Y ∧ d ∣ k := by
    obtain ⟨hkR, hd⟩ := mem_filter.mp hk
    obtain ⟨hkI, hkmod, hkcop⟩ := mem_filter.mp hkR
    exact ⟨hkmod, hkcop, (mem_Icc.mp hkI).1, (mem_Icc.mp hkI).2, hd⟩
  by_cases hdP : P.Coprime d
  · rw [← hcard]
    apply card_le_card_of_injOn (fun k : ℕ => (k % M, k / (P * d)))
    · intro k hk
      obtain ⟨_, hkM, _, hkY, _⟩ := hcond hk
      exact mem_product.mpr ⟨mem_filter.mpr ⟨mem_range.mpr (Nat.mod_lt _ hMpos),
        ((ZMod.coprime_mod_iff_coprime _ _).mpr hkM).symm⟩,
        mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right hkY))⟩
    · intro k hk l hl heq
      obtain ⟨hkq, _, _, _, hkd⟩ := hcond hk
      obtain ⟨hlq, _, _, _, hld⟩ := hcond hl
      have hM : k ≡ l [MOD M] := congrArg Prod.fst heq
      have hblock : k / (P * d) = l / (P * d) := congrArg Prod.snd heq
      have hP := (Nat.modEq_and_modEq_iff_modEq_mul hcop).mp ⟨hkq.trans hlq.symm, hM⟩
      have hd := (Nat.modEq_zero_iff_dvd.mpr hkd).trans (Nat.modEq_zero_iff_dvd.mpr hld).symm
      have hsame := (Nat.modEq_and_modEq_iff_modEq_mul hdP).mp ⟨hP, hd⟩
      calc
        k = k % (P * d) + (P * d) * (k / (P * d)) := (Nat.mod_add_div _ _).symm
        _ = l % (P * d) + (P * d) * (l / (P * d)) := by rw [hblock, hsame]
        _ = l := Nat.mod_add_div _ _
  · have hempty : (roughUnitMultipliers q M a Y).filter (d ∣ ·) = ∅ := by
      apply eq_empty_iff_forall_notMem.mpr
      intro k hk
      obtain ⟨hkq, hkM, _, _, hkd⟩ := hcond hk
      have hkC : k.Coprime q := hkq.gcd_eq.trans ha.gcd_eq_one
      exact hdP ((hkC.mul_right hkM).of_dvd_left hkd).symm
    rw [hempty, card_empty]
    exact Nat.zero_le _


private theorem roughUnitCountLower {q M a Y : ℕ} (hq : 0 < q) (hM : 0 < M)
    (ha : a.Coprime q) :
    (M.totient : ℚ) / (q * M) * Y - M.totient ≤ (roughUnitMultipliers q M a Y).card := by
  let P := q * M
  have hP : 0 < P := Nat.mul_pos hq hM
  let L := Y / P
  have hcard : L * M.totient ≤ (roughUnitMultipliers q M a Y).card := by
    apply (cardCoprimeResidueBlocks (L := L) hq hM ha).trans
    apply card_le_card
    apply filter_subset_filter
    intro k hk
    have hk' := mem_Icc.mp hk
    exact mem_Icc.mpr ⟨hk'.1, hk'.2.trans (Nat.div_mul_le_self Y P)⟩
  have hfloor : (Y : ℚ) / (q * M) ≤ (L : ℚ) + 1 := by
    have hr := Nat.mod_lt Y hP
    have heq := Nat.mod_add_div Y P
    change Y % P + P * L = Y at heq
    have hn : Y ≤ P * (L + 1) := by rw [Nat.mul_add, Nat.mul_one]; omega
    apply (div_le_iff₀ (by positivity)).mpr
    rw [mul_comm]
    exact_mod_cast hn
  have hl := mul_le_mul_of_nonneg_left hfloor (by positivity : (0 : ℚ) ≤ M.totient)
  have hcardQ : (L : ℚ) * M.totient ≤ (roughUnitMultipliers q M a Y).card :=
    by exact_mod_cast hcard
  rw [mul_add, mul_one, mul_comm (M.totient : ℚ) (L : ℚ)] at hl
  rw [div_mul_eq_mul_div, mul_comm (M.totient : ℚ), ← div_mul_eq_mul_div]
  linarith

/-- A finite conditional mean estimate. The main term loses only half the
rough density, and complete-period errors contribute a harmonic tail. -/
theorem goodMultipliersInRoughUnitClass {q M a s : ℕ} (hq : 0 < q) (hM : 0 < M)
    (hcop : q.Coprime M) (ha : a.Coprime q) (hs : 2 ≤ s)
    (hsieve : ∀ p : ℕ, p.Prime → p ≤ s → p ∣ q * M) (Y : ℕ) :
    (M.totient : ℚ) / (q * M) * Y / 2 - M.totient -
        (s : ℚ) * M.totient * reciprocalTail s Y ≤
      (#{k ∈ roughUnitMultipliers q M a Y | s * (∑ d ∈ k.properDivisors, d) < k} : ℚ) := by
  let rough := roughUnitMultipliers q M a Y
  let bad := rough.filter (fun k => k ≤ s * (∑ d ∈ k.properDivisors, d))
  let good := rough.filter (fun k => s * (∑ d ∈ k.properDivisors, d) < k)
  let U := (Ioc s Y).filter Odd
  let φ : ℚ := M.totient
  let z : ℚ := (Y : ℚ) / (q * M)
  have hφ : 0 ≤ φ := by dsimp [φ]; positivity
  have hz : 0 ≤ z := by dsimp [z]; positivity
  have hP (k : ℕ) (hk : k ∈ rough) : k.Coprime (q * M) := by
    obtain ⟨_, hkq, hkM⟩ := mem_filter.mp hk
    exact (show k.Coprime q from hkq.gcd_eq.trans ha.gcd_eq_one).mul_right hkM
  have hsub : rough ⊆ (Ioc 0 Y).filter (fun k => s.factorial.Coprime k) := by
    intro k hk
    have hkI := mem_Icc.mp (mem_filter.mp hk).1
    refine mem_filter.mpr ⟨mem_Ioc.mpr ⟨by omega, hkI.2⟩, ?_⟩
    apply Nat.Coprime.symm
    apply (coprimeFactorialIffRough (k := k) (B := s)).mpr
    intro p hp hpk
    by_contra! hle
    have hd : p ∣ 1 := (hP k hk).gcd_eq_one ▸ Nat.dvd_gcd hpk (hsieve p hp hle)
    exact hp.not_dvd_one hd
  have hterm (d : ℕ) (hd : d ∈ Ioc s Y) :
      (#{k ∈ rough | d ∣ k} : ℚ) * (d : ℚ)⁻¹ ≤
        if Odd d then φ * (z * ((d : ℚ)⁻¹)^2 + (d : ℚ)⁻¹) else 0 := by
    have hdpos : 0 < d := (Nat.zero_le s).trans_lt (mem_Ioc.mp hd).1
    have hdQ : (0 : ℚ) < d := by exact_mod_cast hdpos
    by_cases ho : Odd d
    · rw [if_pos ho]
      have hcard := cardRoughUnitMultiples (d := d) (Y := Y) hM hcop ha
      have hcQ : (#{k ∈ rough | d ∣ k} : ℚ) ≤ φ * (↑(Y / (q * M * d) : ℕ) + 1) := by
        dsimp [φ]
        exact_mod_cast hcard
      have hfloor : (↑(Y / (q * M * d) : ℕ) : ℚ) ≤ (Y : ℚ) / (q * M * d) := by
        apply (le_div_iff₀ (by positivity)).mpr
        exact_mod_cast Nat.div_mul_le_self Y (q * M * d)
      have hle := hcQ.trans (mul_le_mul_of_nonneg_left (add_le_add_left hfloor 1) hφ)
      calc
        _ ≤ (φ * ((Y : ℚ) / (q * M * d) + 1)) * (d : ℚ)⁻¹ :=
          mul_le_mul_of_nonneg_right hle (by positivity)
        _ = _ := by
          dsimp [z]
          rw [div_mul_eq_div_div (Y : ℚ) ((q : ℚ) * M), div_eq_mul_inv ((Y : ℚ) / (q * M))]
          ring
    · have hempty : (rough.filter (d ∣ ·)) = ∅ := by
        apply eq_empty_iff_forall_notMem.mpr
        intro k hk
        obtain ⟨hkR, hdk⟩ := mem_filter.mp hk
        have hkodd : Odd k := by
          rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
          intro heven
          have hh : 2 ∣ 1 := (hP k hkR).gcd_eq_one ▸
            Nat.dvd_gcd heven (hsieve 2 Nat.prime_two hs)
          exact Nat.prime_two.not_dvd_one hh
        exact ho (hkodd.of_dvd_nat hdk)
      rw [if_neg ho, hempty, card_empty, Nat.cast_zero, zero_mul]
  have hrec : (∑ d ∈ U, (d : ℚ)⁻¹) ≤ reciprocalTail s Y :=
    sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => by positivity)
  have hweighted : (∑ d ∈ Ioc s Y, (#{k ∈ rough | d ∣ k} : ℚ) * (d : ℚ)⁻¹) ≤
      φ * (z * (2 * (s : ℚ))⁻¹ + reciprocalTail s Y) := by
    calc
      _ ≤ ∑ d ∈ Ioc s Y, if Odd d then φ * (z * ((d : ℚ)⁻¹)^2 + (d : ℚ)⁻¹) else 0 :=
        sum_le_sum hterm
      _ = φ * (z * (∑ d ∈ U, ((d : ℚ)⁻¹)^2) + ∑ d ∈ U, (d : ℚ)⁻¹) := by
        rw [← sum_filter]
        change (∑ d ∈ U, φ * (z * ((d : ℚ)⁻¹)^2 + (d : ℚ)⁻¹)) = _
        rw [← mul_sum, sum_add_distrib, ← mul_sum]
      _ ≤ _ := by
        apply mul_le_mul_of_nonneg_left _ hφ
        exact add_le_add (mul_le_mul_of_nonneg_left (oddReciprocalSquaresBound s Y hs) hz) hrec
  have hbad := (failedMultipliersLeWeightedSum s Y s (by omega) rough hsub).trans
    (mul_le_mul_of_nonneg_left hweighted (by positivity : (0 : ℚ) ≤ s))
  have hscaled : (s : ℚ) * (φ * (z * (2 * (s : ℚ))⁻¹ + reciprocalTail s Y)) =
      φ * z / 2 + (s : ℚ) * φ * reciprocalTail s Y := by
    have hsQ : (0 : ℚ) < s := by exact_mod_cast (show 0 < s by omega)
    field_simp
  rw [hscaled] at hbad
  have hrough := roughUnitCountLower (Y := Y) hq hM ha
  change φ / (q * M) * Y - φ ≤ (rough.card : ℚ) at hrough
  have hid : φ / (q * M) * Y = φ * z := by dsimp [z]; ring
  rw [hid] at hrough
  have hpartition : good.card + bad.card = rough.card := by
    simpa only [good, bad, not_lt] using
      (card_filter_add_card_filter_not (s := rough)
        (p := fun k => s * (∑ d ∈ k.properDivisors, d) < k))
  have hpartitionQ : (good.card : ℚ) + bad.card = rough.card := by exact_mod_cast hpartition
  change φ / (q * M) * Y / 2 - φ - (s : ℚ) * φ * reciprocalTail s Y ≤ (good.card : ℚ)
  rw [hid]
  linarith


/-- The small primes whose removal is not already forced by the unit class. -/
def sievePrimesOutsideModulus (q s : ℕ) : Finset ℕ :=
  s.factorial.primeFactors.filter (fun p => ¬ p ∣ q)

/-- The product of the small primes outside the residue modulus. -/
def sieveModulusOutside (q s : ℕ) : ℕ := ∏ p ∈ sievePrimesOutsideModulus q s, p

private theorem sieveModulusOutsidePos (q s : ℕ) : 0 < sieveModulusOutside q s := by
  apply Finset.prod_pos
  intro p hp
  exact (Nat.prime_of_mem_primeFactors (mem_filter.mp hp).1).pos

private theorem sieveModulusOutsideCoprime (q s : ℕ) : q.Coprime (sieveModulusOutside q s) := by
  apply Nat.Coprime.prod_right
  intro p hp
  obtain ⟨hp₀, hp₁⟩ := mem_filter.mp hp
  exact ((Nat.prime_of_mem_primeFactors hp₀).coprime_iff_not_dvd.mpr hp₁).symm

private theorem smallPrimeDvdSieveModulus {q s p : ℕ} (hp : p.Prime) (hs : p ≤ s) :
    p ∣ q * sieveModulusOutside q s := by
  by_cases hq : p ∣ q
  · exact dvd_mul_of_dvd_left hq _
  · have hmem : p ∈ sievePrimesOutsideModulus q s :=
      mem_filter.mpr ⟨hp.mem_primeFactors (hp.dvd_factorial.mpr hs) (Nat.factorial_pos _).ne', hq⟩
    exact dvd_mul_of_dvd_right (dvd_prod_of_mem (fun p => p) hmem) _

/-- The complete-period density conditional on the unit class is the
Euler product over exactly the small primes outside the modulus. -/
theorem sieveModulusOutsideTotientRatio (q s : ℕ) :
    ((sieveModulusOutside q s).totient : ℚ) / sieveModulusOutside q s =
      ∏ p ∈ sievePrimesOutsideModulus q s, (1 - (p : ℚ)⁻¹) := by
  have hp : (sieveModulusOutside q s).primeFactors = sievePrimesOutsideModulus q s :=
    Nat.primeFactors_prod (fun _ hx => Nat.prime_of_mem_primeFactors (mem_filter.mp hx).1)
  rw [Nat.totient_eq_mul_prod_factors, hp, mul_div_cancel_left₀ _
    (by exact_mod_cast (sieveModulusOutsidePos q s).ne')]

/-- A single odd weird witness gives the Euler-product lower bound in
each unit class, with only a harmonic error at finite cutoffs. -/
theorem countResidueLowerWithEulerProduct {w q a : ℕ} (hw : w.Weird) (ho : Odd w)
    (hq : 0 < q) (hwq : w.Coprime q) (ha : a.Coprime q) (X : ℕ) :
    let s := ∑ d ∈ w.divisors, d
    let M := sieveModulusOutside q s
    let Y := X / w
    ((∏ p ∈ sievePrimesOutsideModulus q s, (1 - (p : ℚ)⁻¹)) / q) * Y / 2 -
        M.totient - (s : ℚ) * M.totient * reciprocalTail s Y ≤
      (countResidue q a X : ℚ) := by
  classical
  let s := ∑ d ∈ w.divisors, d
  let M := sieveModulusOutside q s
  let Y := X / w
  have hwpos := hw.1.pos
  have hws : w ≤ s := single_le_sum (fun d _ => Nat.zero_le d) (Nat.mem_divisors_self _ hwpos.ne')
  have hss : 2 ≤ s := by
    have hsig := Nat.abundant_iff_sum_divisors.mp hw.1
    change 2 * w < s at hsig
    omega
  let : NeZero q := ⟨hq.ne'⟩
  let u := ZMod.unitOfCoprime w hwq
  let v := ZMod.unitOfCoprime a ha
  let b := ((↑(u⁻¹ * v) : ZMod q)).val
  have hb : (b : ZMod q) = ↑(u⁻¹ * v) := ZMod.natCast_zmod_val _
  have hbq : b.Coprime q := (ZMod.isUnit_iff_coprime b q).mp (hb ▸ (u⁻¹ * v).isUnit)
  have hwb : w * b ≡ a [MOD q] := by
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    rw [Nat.cast_mul, hb, ← ZMod.coe_unitOfCoprime w hwq]
    change (u : ZMod q) * (↑(u⁻¹ * v) : ZMod q) = a
    rw [← Units.val_mul, mul_inv_cancel_left]
    exact ZMod.coe_unitOfCoprime a ha
  have hlo := goodMultipliersInRoughUnitClass (M := M) hq (sieveModulusOutsidePos q s)
    (sieveModulusOutsideCoprime q s) hbq hss (fun _ hp hs => smallPrimeDvdSieveModulus hp hs) Y
  let good := (roughUnitMultipliers q M b Y).filter (fun k => s * (∑ d ∈ k.properDivisors, d) < k)
  have hcard : good.card ≤ countResidue q a X := by
    unfold countResidue
    apply card_le_card_of_injOn (fun k => w * k)
    · intro k hk
      obtain ⟨hkR, hks⟩ := mem_filter.mp hk
      obtain ⟨hkI, hkmod, hkM⟩ := mem_filter.mp hkR
      obtain ⟨hklo, hkhi⟩ := mem_Icc.mp hkI
      have hkpos : 0 < k := by omega
      have hkP := (show k.Coprime q from hkmod.gcd_eq.trans hbq.gcd_eq_one).mul_right hkM
      have hkfact : k.Coprime s.factorial := coprimeFactorialIffRough.mpr fun p hp hpk => by
        by_contra! hle
        have hp₁ : p ∣ 1 := hkP.gcd_eq_one ▸
          Nat.dvd_gcd hpk (smallPrimeDvdSieveModulus (q := q) hp hle)
        exact hp.not_dvd_one hp₁
      have hwkC := hkfact.symm.of_dvd_left (Nat.dvd_factorial hwpos hws)
      have hko : Odd k := by
        rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
        intro hk₂
        have h₂ : 2 ∣ 1 := hkfact.gcd_eq_one ▸
          Nat.dvd_gcd hk₂ (Nat.dvd_factorial (by decide : 0 < 2) hss)
        exact Nat.prime_two.not_dvd_one h₂
      have hwkX := (Nat.mul_le_mul_left w hkhi).trans (Nat.mul_div_le X w)
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.mul_pos hwpos hkpos, hwkX⟩,
        (hkmod.mul_left w).trans hwb, weirdMultiply hw hkpos hwkC hks, ho.mul hko⟩
    · intro x _ y _ h
      exact mul_left_cancel₀ hwpos.ne' h
  have hEuler : (M.totient : ℚ) / (q * M) =
      (∏ p ∈ sievePrimesOutsideModulus q s, (1 - (p : ℚ)⁻¹)) / q := by
    rw [mul_comm (q : ℚ) (M : ℚ), div_mul_eq_div_div]
    exact congrArg (· / (q : ℚ)) (sieveModulusOutsideTotientRatio q s)
  rw [hEuler] at hlo
  exact hlo.trans (by exact_mod_cast hcard : (good.card : ℚ) ≤ countResidue q a X)

end OddWeird
