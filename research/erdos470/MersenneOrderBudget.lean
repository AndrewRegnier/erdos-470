import Mathlib.Data.Nat.Factorization.Basic

namespace OddWeird

private theorem twiceAddLeMulAddFour {x y : ℕ} (hx : 2 ≤ x) (hy : 2 ≤ y) :
    2 * (x + y) ≤ x * y + 4 := by
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le hx
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hy
  simp only [Nat.add_mul, Nat.mul_add]
  omega

private theorem twoLeSumOfNonempty {l : List ℕ} (hne : l ≠ [])
    (hl : ∀ p ∈ l, 2 ≤ p) : 2 ≤ l.sum := by
  cases l with
  | nil => exact (hne rfl).elim
  | cons p l =>
    have hp := hl p (by simp)
    simp only [List.sum_cons]
    omega

private theorem sumLeProductOfTwoLe {l : List ℕ} (hl : ∀ p ∈ l, 2 ≤ p) :
    l.sum ≤ l.prod := by
  induction l with
  | nil => simp
  | cons p l ih =>
    have hp := hl p (by simp)
    have hl' : ∀ q ∈ l, 2 ≤ q := fun q hq => hl q (List.mem_cons_of_mem _ hq)
    by_cases hnil : l = []
    · simp [hnil]
    · have hsum := ih hl'
      have hprod := (twoLeSumOfNonempty hnil hl').trans hsum
      have htwice := twiceAddLeMulAddFour hp hprod
      have hfour : 4 ≤ p * l.prod := Nat.mul_le_mul hp hprod
      rw [List.sum_cons, List.prod_cons]
      omega

private theorem sumToFinsetLeSumList (l : List ℕ) : (∑ p ∈ l.toFinset, p) ≤ l.sum := by
  induction l with
  | nil => simp
  | cons p l ih =>
    rw [List.toFinset_cons, List.sum_cons]
    by_cases hp : p ∈ l.toFinset
    · rw [Finset.insert_eq_of_mem hp]
      omega
    · rw [Finset.sum_insert hp]
      omega

/-- The bound even counts all prime factors of a composite with multiplicity. -/
theorem twiceSumPrimeFactorsListLeOfComposite {B : ℕ} (hB : 4 ≤ B)
    (hcomposite : ¬ B.Prime) : 2 * B.primeFactorsList.sum ≤ B + 4 := by
  have hprod := Nat.prod_primeFactorsList (show B ≠ 0 by omega)
  cases hs : B.primeFactorsList with
  | nil => simp
  | cons p l =>
    have hp : p.Prime := Nat.prime_of_mem_primeFactorsList (n := B) (by simp [hs])
    have hl : ∀ q ∈ l, 2 ≤ q := by
      intro q hq
      exact (Nat.prime_of_mem_primeFactorsList (n := B) (by simp [hs, hq])).two_le
    have hne : l ≠ [] := by
      intro hnil
      have heq : p = B := by simpa [hs, hnil] using hprod
      exact hcomposite (heq ▸ hp)
    have hsum := sumLeProductOfTwoLe hl
    have ht := (twoLeSumOfNonempty hne hl).trans hsum
    have hbound := twiceAddLeMulAddFour hp.two_le ht
    have hfactor : p * l.prod = B := by simpa [hs] using hprod
    rw [hfactor] at hbound
    rw [List.sum_cons]
    omega

/-- Twice the sum of the distinct prime factors of a composite is at most
the composite plus four. -/
theorem twiceSumPrimeFactorsLeOfComposite {B : ℕ} (hB : 4 ≤ B)
    (hcomposite : ¬ B.Prime) : 2 * (∑ p ∈ B.primeFactors, p) ≤ B + 4 := by
  have hsum := sumToFinsetLeSumList B.primeFactorsList
  rw [Nat.toFinset_factors] at hsum
  exact (Nat.mul_le_mul_left 2 hsum).trans (twiceSumPrimeFactorsListLeOfComposite hB hcomposite)

/-- The same budget applies to any finite set of distinct prime divisors. -/
theorem twiceSumPrimeDivisorsLeOfComposite {B : ℕ} (hB : 4 ≤ B)
    (hcomposite : ¬ B.Prime) (S : Finset ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ B) :
    2 * (∑ p ∈ S, p) ≤ B + 4 := by
  have hsub : S ⊆ B.primeFactors := by
    intro p hp
    exact (hS p hp).1.mem_primeFactors (hS p hp).2 (by omega)
  have hsum := Finset.sum_le_sum_of_subset (f := fun p : ℕ => p) hsub
  exact (Nat.mul_le_mul_left 2 hsum).trans (twiceSumPrimeFactorsLeOfComposite hB hcomposite)

end OddWeird
