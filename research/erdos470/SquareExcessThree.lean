import Mathlib.Data.Nat.Squarefree
import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.ZMod.Basic

namespace OddWeird

private abbrev sigma3 (n : ℕ) : ZMod 3 := (∑ d ∈ n.divisors, d : ℕ)

private theorem sigma3_mul {m n : ℕ} (hc : m.Coprime n) :
    sigma3 (m*n) = sigma3 m * sigma3 n := by
  unfold sigma3
  rw [hc.sum_divisors_mul, Nat.cast_mul]

/-- The divisor sum of the square of a squarefree integer is zero or one
modulo three. -/
theorem squarefreeSquareSumModThree (x : ℕ) (hx : Squarefree x) :
    sigma3 (x^2) ≠ 2 := by
  revert hx
  induction x using Nat.recOnPrimeCoprime with
  | zero => simp [sigma3]
  | prime_pow p k hp =>
    intro hs
    by_cases hk : k = 0
    · simp [hk, sigma3]
      decide
    · have h := (Nat.squarefree_pow_iff hp.ne_one hk).mp hs
      obtain ⟨_, rfl⟩ := h
      simp only [pow_one]
      unfold sigma3
      rw [Nat.sum_divisors_prime_pow hp]
      simp only [geom_sum_succ, geom_sum_zero, mul_zero, zero_add, Nat.cast_add,
        Nat.cast_mul, Nat.cast_one, mul_one]
      exact (by decide : ∀ z : ZMod 3, z*(z+1)+1 ≠ 2) _
  | coprime a b ha hb hc ih1 ih2 =>
    intro hs
    have h1 := ih1 (hs.squarefree_of_dvd (dvd_mul_right a b))
    have h2 := ih2 (hs.squarefree_of_dvd (dvd_mul_left b a))
    rw [mul_pow, sigma3_mul (hc.pow 2 2)]
    exact (by decide : ∀ u v : ZMod 3, u ≠ 2 → v ≠ 2 → u*v ≠ 2) _ _ h1 h2

theorem noSquarefreeRootExcessThree {x : ℕ} (hx : Squarefree x) (h3 : ¬3 ∣ x) :
    (∑ d ∈ (x^2).divisors, d) ≠ 2*x^2+3 := by
  intro h
  have hnon : (x : ZMod 3) ≠ 0 := (ZMod.natCast_eq_zero_iff x 3).not.mpr h3
  have hone := (by decide : ∀ z : ZMod 3, z ≠ 0 → 2*z^2+3=2) _ hnon
  apply squarefreeSquareSumModThree x hx
  change (↑(∑ d ∈ (x^2).divisors, d : ℕ) : ZMod 3) = 2
  rw [h]
  push_cast
  exact hone

end OddWeird
