import PrimitiveReduction
import Mathlib.Data.Nat.Factorization.Basic

namespace OddWeird

private theorem weirdPrimeStepOfList {n : ℕ} {ps : List ℕ} (hn : n.Weird) (ho : Odd n)
    (hs : ∀ p ∈ ps, p.Prime ∧ p ∣ n) (hfinal : (n * ps.prod).Pseudoperfect) :
    ∃ w p : ℕ, w.Weird ∧ Odd w ∧ p.Prime ∧ p ∣ w ∧
      w.primeFactors = n.primeFactors ∧ (w * p).Pseudoperfect := by
  induction ps generalizing n with
  | nil =>
    exact False.elim (hn.2 (by simpa using hfinal))
  | cons p ps ih =>
    obtain ⟨hp, hpn⟩ := hs p (by simp)
    by_cases hnext : (n * p).Pseudoperfect
    · exact ⟨n, p, hn, ho, hp, hpn, rfl, hnext⟩
    · have hnp : n ∣ n * p := ⟨p, rfl⟩
      have hmul : (n * p).Weird :=
        ⟨hn.1.of_dvd hnp (mul_ne_zero hn.1.pos.ne' hp.ne_zero), hnext⟩
      have hsupport : (n * p).primeFactors = n.primeFactors := by
        rw [Nat.primeFactors_mul hn.1.pos.ne' hp.ne_zero, hp.primeFactors]
        exact Finset.union_eq_left.mpr (Finset.singleton_subset_iff.mpr
          (hp.mem_primeFactors hpn hn.1.pos.ne'))
      obtain ⟨w, q, hw, how, hq, hqw, hws, hstep⟩ := ih hmul
        (ho.mul (ho.of_dvd_nat hpn))
        (fun q hq => let h := hs q (by simp [hq]); ⟨h.1, h.2.trans hnp⟩)
        (by simpa [List.prod_cons, mul_assoc] using hfinal)
      exact ⟨w, q, hw, how, hq, hqw, hws.trans hsupport, hstep⟩

/-- A positive pseudoperfect power yields a first pseudoperfect prime step
while preserving the support of the odd weird input. -/
theorem weirdPrimeStepOfPseudoperfectPower {n k : ℕ} (hn : n.Weird) (ho : Odd n)
    (hk : 0 < k) (hpower : (n ^ k).Pseudoperfect) :
    ∃ w p : ℕ, w.Weird ∧ Odd w ∧ p.Prime ∧ p ∣ w ∧
      w.primeFactors = n.primeFactors ∧ (w * p).Pseudoperfect := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
  apply weirdPrimeStepOfList (ps := (n ^ k).primeFactorsList) hn ho
  · intro p hp
    obtain ⟨hprime, hdvd⟩ := (Nat.mem_primeFactorsList (pow_ne_zero _ hn.1.pos.ne')).mp hp
    exact ⟨hprime, hprime.dvd_of_dvd_pow hdvd⟩
  · rw [Nat.prod_primeFactorsList (pow_ne_zero _ hn.1.pos.ne'), ← pow_succ']
    exact hpower

/-- Assuming the positive pseudoperfect power theorem for odd abundant numbers,
an odd weird number implies a transition across adjacent exponents of a single
odd prime over a deficient odd cofactor. -/
theorem oddWeirdImpliesCarryBoundary
    (hpowers : ∀ n : ℕ, Odd n → n.Abundant → ∃ k > 0, (n ^ k).Pseudoperfect)
    (hex : ∃ n : ℕ, n.Weird ∧ Odd n) :
    ∃ m p a : ℕ, m.Deficient ∧ Odd m ∧ p.Prime ∧ Odd p ∧ ¬ p ∣ m ∧
      (m * p ^ (a + 1)).Weird ∧ (m * p ^ (a + 2)).Pseudoperfect := by
  classical
  have hex' : ∃ r : ℕ, ∃ n : ℕ, n.Weird ∧ Odd n ∧ n.primeFactors.card = r := by
    obtain ⟨n, hw, ho⟩ := hex
    exact ⟨n.primeFactors.card, n, hw, ho, rfl⟩
  obtain ⟨n, hn, hno, hcard⟩ := Nat.find_spec hex'
  obtain ⟨k, hk, hpower⟩ := hpowers n hno hn.1
  obtain ⟨w, p, hw, hwo, hp, hpw, hsupport, hstep⟩ :=
    weirdPrimeStepOfPseudoperfectPower hn hno hk hpower
  let m := ordCompl[p] w
  have hm : m ∣ w := Nat.ordCompl_dvd w p
  have hmpos : 0 < m := Nat.ordCompl_pos p hw.1.pos.ne'
  have hfresh : ¬ p ∣ m := Nat.not_dvd_ordCompl hp hw.1.pos.ne'
  have hmo : Odd m := hwo.of_dvd_nat hm
  have hless : m.primeFactors.card < Nat.find hex' := by
    rw [← hcard, ← hsupport]
    apply Finset.card_lt_card
    apply Finset.ssubset_iff_subset_ne.mpr
    refine ⟨Nat.primeFactors_mono hm hw.1.pos.ne', ?_⟩
    intro heq
    have hmem : p ∈ m.primeFactors := heq ▸ hp.mem_primeFactors hpw hw.1.pos.ne'
    exact hfresh (Nat.dvd_of_mem_primeFactors hmem)
  have hdef : m.Deficient := by
    rcases Nat.deficient_or_perfect_or_abundant hmpos.ne with hd | ha | hperfect
    · exact hd
    · exact False.elim (Nat.find_min hex' hless ⟨m, weirdOfAbundantDivisor hw hm ha, hmo, rfl⟩)
    · obtain ⟨d, hd⟩ := hm
      exact False.elim (hw.2 (hd ▸ scalePseudoperfect hperfect.pseudoperfect
        (Nat.pos_of_mul_pos_left (hd ▸ hw.1.pos))))
  have hexponent : w.factorization p ≠ 0 := by
    have h := (hp.dvd_iff_one_le_factorization hw.1.pos.ne').mp hpw
    omega
  obtain ⟨a, ha⟩ := Nat.exists_eq_succ_of_ne_zero hexponent
  have heq : m * p ^ (a + 1) = w := by
    change m * p ^ a.succ = w
    rw [← ha, mul_comm]
    exact Nat.ordProj_mul_ordCompl_eq_self w p
  refine ⟨m, p, a, hdef, hmo, hp, hwo.of_dvd_nat hpw, hfresh, heq ▸ hw, ?_⟩
  rw [show a + 2 = (a + 1) + 1 by omega, pow_succ, ← mul_assoc, heq]
  exact hstep

end OddWeird
