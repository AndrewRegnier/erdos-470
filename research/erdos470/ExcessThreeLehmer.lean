import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.ZMod.Basic

/-! Finite residue checks for the prime indices of the excess-three Lehmer pair. -/

namespace OddWeird

/-- The odd-index Lehmer term for the conjugate pair with coefficients `a` and `±1`. -/
def excessThreeLehmerTerm {R : Type*} [Ring R] (l : ℕ) (a : R) : R :=
  let m := (l - 1) / 2
  ∑ i ∈ Finset.range (m + 1),
    (l.choose (2 * i + 1) : R) * (2 * a ^ 2) ^ (m - i) * (-3) ^ i

private theorem lehmerNeOfResidues {m l : ℕ} {a s : ℤ} (ha : Odd a)
    (hres : ∀ k : ZMod m, excessThreeLehmerTerm l (2 * k + 1) ≠ (s : ZMod m)) :
    excessThreeLehmerTerm l a ≠ s := by
  obtain ⟨k, rfl⟩ := ha
  intro he
  apply hres (k : ZMod m)
  have hc := congrArg (fun z : ℤ => (z : ZMod m)) he
  simpa only [excessThreeLehmerTerm, Int.cast_sum, Int.cast_mul, Int.cast_add,
    Int.cast_pow, Int.cast_neg, Int.cast_ofNat, Int.cast_one, Int.cast_natCast] using hc

/-- At every odd prime index through 29, the excess-three Lehmer term with odd
coefficient differs from both units of the integers. -/
theorem excessThreeLehmerTerm_ne_sign {l : ℕ} (hl : l.Prime) (hodd : Odd l)
    (hle : l ≤ 29) {a : ℤ} (ha : Odd a) :
    excessThreeLehmerTerm l a ≠ 1 ∧ excessThreeLehmerTerm l a ≠ -1 := by
  have hcases : ∀ j : Fin 30, (j : ℕ).Prime → Odd (j : ℕ) →
      (j : ℕ) = 3 ∨ (j : ℕ) = 5 ∨ (j : ℕ) = 7 ∨ (j : ℕ) = 11 ∨ (j : ℕ) = 13 ∨
      (j : ℕ) = 17 ∨ (j : ℕ) = 19 ∨ (j : ℕ) = 23 ∨ (j : ℕ) = 29 := by decide
  rcases hcases ⟨l, Nat.lt_succ_of_le hle⟩ hl hodd with
    rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · refine ⟨lehmerNeOfResidues (m := 3) ha ?_, lehmerNeOfResidues (m := 3) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 3) ha ?_, lehmerNeOfResidues (m := 4) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 3) ha ?_, lehmerNeOfResidues (m := 7) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 4) ha ?_, lehmerNeOfResidues (m := 3) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 5) ha ?_, lehmerNeOfResidues (m := 3) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 3) ha ?_, lehmerNeOfResidues (m := 4) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 3) ha ?_, lehmerNeOfResidues (m := 5) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 4) ha ?_, lehmerNeOfResidues (m := 3) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide
  · refine ⟨lehmerNeOfResidues (m := 3) ha ?_, lehmerNeOfResidues (m := 4) ha ?_⟩
    all_goals simp only [excessThreeLehmerTerm, Nat.choose_eq_fast_choose]; decide

end OddWeird
