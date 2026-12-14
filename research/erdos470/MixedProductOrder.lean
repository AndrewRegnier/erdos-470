import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.Squarefree
import Mathlib.GroupTheory.OrderOfElement

/-! The order of the pure-base product in the mixed divisor-sum congruence. -/

namespace OddWeird

/-- A common annihilating exponent for a finite product is the product of the
distinct annihilating exponents of its factors. -/
theorem orderOf_finset_prod_dvd_distinct_lengths {ι G : Type*} [CommMonoid G]
    (s : Finset ι) (x : ι → G) (length : ι → ℕ)
    (hpow : ∀ i ∈ s, x i ^ length i = 1) :
    orderOf (∏ i ∈ s, x i) ∣ ∏ ℓ ∈ s.image length, ℓ := by
  apply orderOf_dvd_of_pow_eq_one
  rw [← Finset.prod_pow]
  apply Finset.prod_eq_one
  intro i hi
  apply orderOf_dvd_iff_pow_eq_one.mp
  exact (orderOf_dvd_of_pow_eq_one (hpow i hi)).trans
    (Finset.dvd_prod_of_mem id (Finset.mem_image_of_mem length hi))

private theorem odd_prod_of_odd (s : Finset ℕ) (hodd : ∀ ℓ ∈ s, Odd ℓ) :
    Odd (∏ ℓ ∈ s, ℓ) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.prod_insert ha]
    exact (hodd a (Finset.mem_insert_self a s)).mul
      (ih fun ℓ hℓ ↦ hodd ℓ (Finset.mem_insert_of_mem hℓ))

/-- Odd prime annihilating lengths give an odd squarefree product order. -/
theorem squarefree_odd_orderOf_finset_prod {ι G : Type*} [CommMonoid G]
    (s : Finset ι) (x : ι → G) (length : ι → ℕ)
    (hprime : ∀ i ∈ s, (length i).Prime) (hodd : ∀ i ∈ s, Odd (length i))
    (hpow : ∀ i ∈ s, x i ^ length i = 1) :
    Squarefree (orderOf (∏ i ∈ s, x i)) ∧ Odd (orderOf (∏ i ∈ s, x i)) := by
  have hp : ∀ ℓ ∈ s.image length, ℓ.Prime := by
    intro ℓ hℓ
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hℓ
    exact hprime i hi
  have hsq : Squarefree (∏ ℓ ∈ s.image length, ℓ) := by
    refine Finset.squarefree_prod_of_pairwise_isCoprime (fun a ha b hb hab ↦ ?_)
      fun ℓ hℓ ↦ (hp ℓ hℓ).squarefree
    exact Nat.coprime_iff_isRelPrime.mp ((Nat.coprime_primes (hp a ha) (hp b hb)).mpr hab)
  have ho : Odd (∏ ℓ ∈ s.image length, ℓ) := by
    apply odd_prod_of_odd
    intro ℓ hℓ
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hℓ
    exact hodd i hi
  have hd := orderOf_finset_prod_dvd_distinct_lengths s x length hpow
  exact ⟨hsq.squarefree_of_dvd hd, ho.of_dvd_nat hd⟩

/-- The mixed congruence `3P = -2` forces `-2/3` to have odd squarefree order. -/
theorem squarefree_odd_orderOf_mixed_product {ι : Type*} {q : ℕ} [Fact q.Prime]
    (hq : 5 < q) (s : Finset ι) (x : ι → ZMod q) (length : ι → ℕ)
    (hprime : ∀ i ∈ s, (length i).Prime) (hodd : ∀ i ∈ s, Odd (length i))
    (hpow : ∀ i ∈ s, x i ^ length i = 1) (hprod : (∏ i ∈ s, x i) * 3 = -2) :
    Squarefree (orderOf ((-2 : ZMod q) / 3)) ∧ Odd (orderOf ((-2 : ZMod q) / 3)) := by
  have hthree : (3 : ZMod q) ≠ 0 := by
    intro hzero
    have hd : q ∣ 3 := (ZMod.natCast_eq_zero_iff 3 q).mp hzero
    exact (Nat.not_le_of_gt (by omega : 3 < q)) (Nat.le_of_dvd (by decide) hd)
  have heq : (∏ i ∈ s, x i) = (-2 : ZMod q) / 3 := (eq_div_iff hthree).mpr hprod
  rw [← heq]
  exact squarefree_odd_orderOf_finset_prod s x length hprime hodd hpow

end OddWeird
