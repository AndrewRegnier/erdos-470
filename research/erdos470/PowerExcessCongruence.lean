import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.FieldTheory.Finite.Basic

namespace OddWeird

/-- For each prime ℓ, raising an integer to a multiple of
ℓ(ℓ−1) gives divisor sum one modulo ℓ, provided the base is positive. -/
theorem divisorSumPowerModPrime {l : ℕ} (hl : l.Prime) (x k : ℕ) (hx : x ≠ 0) :
    ((∑ d ∈ (x ^ (l * (l-1) * k)).divisors, d : ℕ) : ZMod l) = 1 := by
  let : Fact l.Prime := ⟨hl⟩
  revert hx
  induction x using Nat.recOnPrimeCoprime with
  | zero => simp
  | prime_pow p a hp =>
    intro _
    rw [← pow_mul, Nat.sum_divisors_prime_pow hp]
    push_cast
    let t := a * (l * (l-1) * k)
    change ∑ i ∈ Finset.range (t+1), (p : ZMod l)^i = 1
    by_cases h0 : (p : ZMod l) = 0
    · simp [h0, geom_sum_succ]
    by_cases h1 : (p : ZMod l) = 1
    · simp [h1, t]
    have hp1 : (p : ZMod l)^t = 1 := by
      rw [show t = (l-1)*(a*l*k) by dsimp [t]; ring, pow_mul,
        ZMod.pow_card_sub_one_eq_one h0, one_pow]
    have hg := geom_sum_mul (p : ZMod l) (t+1)
    rw [pow_succ, hp1, one_mul] at hg
    exact (mul_right_cancel₀ (sub_ne_zero.mpr h1) (hg.trans (one_mul _).symm))
  | coprime a b ha hb hc ih1 ih2 =>
    intro hab
    rw [mul_pow, (hc.pow _ _).sum_divisors_mul, Nat.cast_mul,
      ih1 (left_ne_zero_of_mul hab), ih2 (right_ne_zero_of_mul hab), one_mul]

/-- The excess is one modulo ℓ when ℓ divides the root, and minus one
otherwise. -/
theorem excessPowerResidue {l x k e : ℕ} (hl : l.Prime) (hx : x ≠ 0) (hk : k ≠ 0)
    (he : (∑ d ∈ (x ^ (l * (l-1) * k)).divisors, d) = 2*x^(l*(l-1)*k)+e) :
    (e : ZMod l) = if l ∣ x then 1 else -1 := by
  let : Fact l.Prime := ⟨hl⟩
  have hs := divisorSumPowerModPrime hl x k hx
  rw [he] at hs
  push_cast at hs
  split_ifs with hd
  · have ht : l*(l-1)*k ≠ 0 := by
      have := hl.one_lt
      exact mul_ne_zero (mul_ne_zero hl.ne_zero (by omega)) hk
    simpa [(ZMod.natCast_eq_zero_iff x l).2 hd, ht] using hs
  · have h := (ZMod.natCast_eq_zero_iff x l).not.mpr hd
    rw [show l*(l-1)*k = (l-1)*(l*k) by ring, pow_mul,
      ZMod.pow_card_sub_one_eq_one h, one_pow, mul_one] at hs
    linear_combination hs

/-- For any perfect power with positive exponent divisible by ℓ(ℓ−1),
the square of its excess is one modulo ℓ. -/
theorem excessSquareOfPerfectPower {l x K e : ℕ} (hl : l.Prime) (hx : x ≠ 0)
    (hK : K ≠ 0) (hd : l*(l-1) ∣ K)
    (he : (∑ d ∈ (x ^ K).divisors, d) = 2*x^K+e) : (e : ZMod l)^2 = 1 := by
  obtain ⟨k, rfl⟩ := hd
  have hk : k ≠ 0 := by rintro rfl; simp at hK
  rw [excessPowerResidue hl hx hk he]
  split_ifs <;> simp

end OddWeird
