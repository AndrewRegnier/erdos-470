import Mathlib.Data.Finset.Prod
import Mathlib.Data.Nat.GCD.BigOperators
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.Data.Nat.Totient

namespace OddWeird

/-- Divisibles in a fixed residue class have distinct block indices for
blocks of length `q*d` when the two moduli are coprime. -/
theorem cardResidueMultiples {q d a Y : ℕ} (hcop : q.Coprime d) :
    ((Finset.Icc 1 Y).filter (fun k => k ≡ a [MOD q] ∧ d ∣ k)).card ≤
      Y / (q * d) + 1 := by
  rw [← Finset.card_range (Y / (q * d) + 1)]
  apply Finset.card_le_card_of_injOn (fun k => k / (q * d))
  · intro k hk
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_Icc] at hk
    exact Finset.mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right hk.1.2))
  · intro k hk l hl heq
    change k / (q * d) = l / (q * d) at heq
    simp only [Finset.mem_coe, Finset.mem_filter] at hk hl
    have hsame : k ≡ l [MOD q * d] := (Nat.modEq_and_modEq_iff_modEq_mul hcop).mp
      ⟨hk.2.1.trans hl.2.1.symm,
        (Nat.modEq_zero_iff_dvd.mpr hk.2.2).trans (Nat.modEq_zero_iff_dvd.mpr hl.2.2).symm⟩
    calc
      k = k % (q * d) + (q * d) * (k / (q * d)) := (Nat.mod_add_div _ _).symm
      _ = l % (q * d) + (q * d) * (l / (q * d)) := by rw [heq, hsame]
      _ = l := Nat.mod_add_div _ _

/-- In a unit class, a divisor sharing a prime with the modulus occurs
zero times, so the same upper bound holds for arbitrary divisors. -/
theorem cardUnitResidueMultiples {q d a Y : ℕ} (ha : a.Coprime q) :
    ((Finset.Icc 1 Y).filter (fun k => k ≡ a [MOD q] ∧ d ∣ k)).card ≤
      Y / (q * d) + 1 := by
  by_cases hcop : q.Coprime d
  · exact cardResidueMultiples hcop
  · obtain ⟨p, hp, hpq, hpd⟩ := Nat.Prime.not_coprime_iff_dvd.mp hcop
    have hempty : (Finset.Icc 1 Y).filter (fun k => k ≡ a [MOD q] ∧ d ∣ k) = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro k hk
      obtain ⟨_, hka, hdk⟩ := Finset.mem_filter.mp hk
      have hk0 := Nat.modEq_zero_iff_dvd.mpr (hpd.trans hdk)
      have hpa := Nat.modEq_zero_iff_dvd.mp ((hka.of_dvd hpq).symm.trans hk0)
      exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpa, hpq⟩) ha
    rw [hempty, Finset.card_empty]
    exact Nat.zero_le _

private theorem residueShift {q M a : ℕ} (hM : 0 < M) (ha : a.Coprime q) :
    ∃ c : ℕ, c ≡ a [MOD q] ∧ ∀ b : ℕ, M.Coprime b → (c + q * b).Coprime M := by
  let S := M.primeFactors.filter (fun p => ¬ p ∣ q)
  let C := ∏ p ∈ S, p
  have hcop : q.Coprime C := by
    apply Nat.Coprime.prod_right
    intro p hp
    obtain ⟨hpm, hnq⟩ := Finset.mem_filter.mp hp
    exact ((Nat.prime_of_mem_primeFactors hpm).coprime_iff_not_dvd.mpr hnq).symm
  let c := Nat.chineseRemainder hcop a 0
  refine ⟨c, c.prop.1, ?_⟩
  intro b hb
  by_contra h
  obtain ⟨p, hp, hpx, hpM⟩ := Nat.Prime.not_coprime_iff_dvd.mp h
  have hx0 : (c : ℕ) + q * b ≡ 0 [MOD p] := Nat.modEq_zero_iff_dvd.mpr hpx
  by_cases hpq : p ∣ q
  · have hxq : (c : ℕ) + q * b ≡ a [MOD q] :=
      (Nat.modEq_add_modulus_mul_iff.mpr (Nat.ModEq.refl (c : ℕ))).symm.trans c.prop.1
    have hpa : p ∣ a := Nat.modEq_zero_iff_dvd.mp ((hxq.of_dvd hpq).symm.trans hx0)
    exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpa, hpq⟩) ha
  · have hpS : p ∈ S := Finset.mem_filter.mpr ⟨hp.mem_primeFactors hpM hM.ne', hpq⟩
    have hpC : p ∣ C := Finset.dvd_prod_of_mem (fun p => p) hpS
    have hc0 : (c : ℕ) ≡ 0 [MOD p] := c.prop.2.of_dvd hpC
    have hq0 : (c : ℕ) + q * b ≡ q * b [MOD p] := by simpa using hc0.add_right (q * b)
    have hpb : p ∣ b := (hp.dvd_mul.mp (Nat.modEq_zero_iff_dvd.mp (hq0.symm.trans hx0))).resolve_left hpq
    exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpM, hpb⟩) hb

/-- A complete block of length `q*M` contains at least `φ(M)` integers
in a specified unit class modulo `q` that are also coprime to `M`.
The moduli `q` and `M` may share prime factors. -/
theorem cardCoprimeResidueBlocks {q M a L : ℕ} (hq : 0 < q) (hM : 0 < M)
    (ha : a.Coprime q) :
    L * M.totient ≤ ((Finset.Icc 1 (L * (q * M))).filter
      (fun k => k ≡ a [MOD q] ∧ k.Coprime M)).card := by
  obtain ⟨c, hca, hc⟩ := residueShift hM ha
  let P := q * M
  have hP : 0 < P := Nat.mul_pos hq hM
  let R (b : ℕ) := if (c + q * b) % P = 0 then P else (c + q * b) % P
  have hR (b : ℕ) : 1 ≤ R b ∧ R b ≤ P ∧ R b ≡ c + q * b [MOD P] := by
    dsimp only [R]
    split
    · rename_i h0
      exact ⟨hP, le_rfl, by simp [Nat.ModEq, h0]⟩
    · rename_i h0
      exact ⟨Nat.pos_of_ne_zero h0, (Nat.mod_lt _ hP).le, Nat.mod_modEq _ _⟩
  let D := (Finset.range L) ×ˢ ((Finset.range M).filter (fun b => M.Coprime b))
  have hD : D.card = L * M.totient := by
    simp [D, Nat.totient_eq_card_coprime]
  let f (x : ℕ × ℕ) := R x.2 + P * x.1
  have hf (x : ℕ × ℕ) : f x ≡ c + q * x.2 [MOD P] :=
    (Nat.modEq_add_modulus_mul_iff.mpr (Nat.ModEq.refl (R x.2))).symm.trans (hR x.2).2.2
  rw [← hD]
  apply Finset.card_le_card_of_injOn f
  · intro x hx
    obtain ⟨hi, hb⟩ := Finset.mem_product.mp hx
    obtain ⟨_, hb⟩ := Finset.mem_filter.mp hb
    have hi' := Finset.mem_range.mp hi
    have htop : f x ≤ L * P := by
      calc
        f x ≤ P + P * x.1 := Nat.add_le_add_right (hR x.2).2.1 _
        _ = P * (x.1 + 1) := by rw [Nat.mul_add, Nat.mul_one, Nat.add_comm]
        _ ≤ P * L := Nat.mul_le_mul_left _ hi'
        _ = L * P := Nat.mul_comm ..
    have hfq := (hf x).of_mul_right M
    have hfa : f x ≡ a [MOD q] := hfq.trans
      (Nat.modEq_add_modulus_mul_iff.mpr (Nat.ModEq.refl c)).symm |>.trans hca
    have hcp := hc x.2 hb
    have hfp : (f x).Coprime M := by
      by_contra h
      obtain ⟨p, hp, hpx, hpM⟩ := Nat.Prime.not_coprime_iff_dvd.mp h
      have hpP : p ∣ P := hpM.trans (dvd_mul_left M q)
      have hz := ((hf x).of_dvd hpP).symm.trans (Nat.modEq_zero_iff_dvd.mpr hpx)
      exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, Nat.modEq_zero_iff_dvd.mp hz, hpM⟩) hcp
    exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨(hR x.2).1.trans (Nat.le_add_right _ _), htop⟩,
      hfa, hfp⟩
  · intro x hx y hy heq
    have hxb := Finset.mem_range.mp (Finset.mem_filter.mp (Finset.mem_product.mp hx).2).1
    have hyb := Finset.mem_range.mp (Finset.mem_filter.mp (Finset.mem_product.mp hy).2).1
    have he : c + q * x.2 ≡ c + q * y.2 [MOD P] := (hf x).symm.trans (heq ▸ hf y)
    have hsame := Nat.ModEq.mul_left_cancel' hq.ne' ((Nat.ModEq.refl c).add_left_cancel he)
    have hb : x.2 = y.2 := by
      simpa only [Nat.ModEq, Nat.mod_eq_of_lt hxb, Nat.mod_eq_of_lt hyb] using hsame
    have hi : x.1 = y.1 := by
      dsimp only [f] at heq
      rw [hb] at heq
      exact Nat.eq_of_mul_eq_mul_left hP (Nat.add_left_cancel heq)
    exact Prod.ext hi hb

/-- Over complete periods, a unit class contains at least the usual
totient proportion of multipliers with no prime factors up through `B`. -/
theorem cardRoughResidueBlocks {q B a L : ℕ} (hq : 0 < q) (ha : a.Coprime q) :
    L * B.factorial.totient ≤ ((Finset.Icc 1 (L * (q * B.factorial))).filter
      (fun k => k ≡ a [MOD q] ∧ k.Coprime B.factorial)).card :=
  cardCoprimeResidueBlocks hq (Nat.factorial_pos B) ha

/-- Counting the complete periods inside an arbitrary prefix gives a
pointwise lower bound with a single floor. -/
theorem cardRoughResiduePrefix {q B a Y : ℕ} (hq : 0 < q) (ha : a.Coprime q) :
    (Y / (q * B.factorial)) * B.factorial.totient ≤
      ((Finset.Icc 1 Y).filter (fun k => k ≡ a [MOD q] ∧ k.Coprime B.factorial)).card := by
  apply (cardRoughResidueBlocks hq ha).trans
  apply Finset.card_le_card
  intro k hk
  obtain ⟨hinterval, hka⟩ := Finset.mem_filter.mp hk
  obtain ⟨hlo, hhi⟩ := Finset.mem_Icc.mp hinterval
  exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hlo, hhi.trans (Nat.div_mul_le_self _ _)⟩, hka⟩

theorem coprimeFactorialIffRough {k B : ℕ} :
    k.Coprime B.factorial ↔ ∀ p : ℕ, p.Prime → p ∣ k → B < p := by
  constructor
  · intro h p hp hpk
    by_contra! hpB
    exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, hpk, hp.dvd_factorial.mpr hpB⟩) h
  · intro h
    by_contra hc
    obtain ⟨p, hp, hpk, hpB⟩ := Nat.Prime.not_coprime_iff_dvd.mp hc
    exact (not_lt_of_ge (hp.dvd_factorial.mp hpB)) (h p hp hpk)

end OddWeird
