import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic.LinearCombination

namespace OddWeird

/-- The excess of a coprime prime-power completion gives a linear equation
in the full prime power. Integer subtraction retains the sign of the
coefficient even before the deficiency of the base has been determined. -/
theorem primePowerCompletionIdentity {m q a e s : ℕ} (hq : q.Prime) (hc : m.Coprime q)
    (hs : (∑ d ∈ m.divisors, d) = s)
    (he : (∑ d ∈ (m * q ^ a).divisors, d) = 2 * (m * q ^ a) + e) :
    (2 * (m : ℤ) - (2 * m - s) * q) * (q : ℤ) ^ a = s + e * (q - 1 : ℤ) := by
  rw [(hc.pow_right a).sum_divisors_mul, hs, Nat.sum_divisors_prime_pow hq] at he
  have h := congrArg (fun v : ℕ => (v : ℤ)) he
  push_cast at h
  have hg := geom_sum_mul (q : ℤ) (a + 1)
  rw [pow_succ] at hg
  linear_combination (q - 1 : ℤ) * h - (s : ℤ) * hg

/-- Above the first exponent and below the base divisor sum in excess,
the completing prime lies in a strict interval of length one. -/
theorem primePowerCompletionWindow {m q a e s : ℕ} (hq : q.Prime) (hc : m.Coprime q)
    (hs : (∑ d ∈ m.divisors, d) = s) (ha : 2 ≤ a) (helt : e < s)
    (he : (∑ d ∈ (m * q ^ a).divisors, d) = 2 * (m * q ^ a) + e) :
    (s : ℤ) < (2 * m - s : ℤ) * q ∧ (2 * m - s : ℤ) * q < 2 * m := by
  have hi := primePowerCompletionIdentity hq hc hs he
  let Q : ℤ := q
  let S : ℤ := s
  let D : ℤ := 2 * m - S
  let H : ℤ := 2 * m - D * Q
  change H * Q ^ a = S + e * (Q - 1) at hi
  have hQ : 1 < Q := by dsimp [Q]; exact_mod_cast hq.one_lt
  have hE : (e : ℤ) < S := by dsimp [S]; exact_mod_cast helt
  have hS : 0 < S := by have := Int.natCast_nonneg e; omega
  have hH : 0 < H := by
    by_contra! h
    have ht := mul_nonpos_of_nonpos_of_nonneg h (pow_nonneg (by omega : 0 ≤ Q) a)
    have hh := mul_nonneg (Int.natCast_nonneg e) (by omega : 0 ≤ Q-1)
    omega
  have hpow : Q ^ 2 ≤ Q ^ a := pow_le_pow_right₀ (by omega) ha
  have hupper := mul_le_mul_of_nonneg_left hpow hH.le
  have heq := mul_lt_mul_of_pos_right hE (by omega : 0 < Q-1)
  have hl : H * Q * Q < S * Q := by nlinarith [hi, hupper, heq]
  have hl' : H * Q < S := lt_of_mul_lt_mul_right hl (by omega : 0 ≤ Q)
  change S < D * Q ∧ D * Q < 2 * m
  refine ⟨?_, by dsimp [H] at hH; omega⟩
  by_contra! h
  have hmul := mul_nonneg (sub_nonneg.mpr h) (by omega : 0 ≤ Q-1)
  dsimp [H, D] at hl' hmul
  nlinarith

/-- A deficiency smaller than the fresh odd prime gives the same strict
window, including the lower bound on the completing prime. -/
theorem primePowerDeficiencyWindow {m q a j s : ℕ} (hq : q.Prime) (ho : Odd q)
    (hc : m.Coprime q) (hs : (∑ d ∈ m.divisors, d) = s) (ha : 2 ≤ a)
    (hj : j < q)
    (he : (∑ d ∈ (m * q ^ a).divisors, d) + j = 2 * (m * q ^ a)) :
    (s : ℤ) < (2 * m - s : ℤ) * q ∧ (2 * m - s : ℤ) * q < 2 * m := by
  rw [(hc.pow_right a).sum_divisors_mul, hs, Nat.sum_divisors_prime_pow hq] at he
  have h := congrArg (fun v : ℕ => (v : ℤ)) he
  push_cast at h
  have hg := geom_sum_mul (q : ℤ) (a + 1)
  rw [pow_succ] at hg
  let H : ℤ := 2 * m - (2 * m - s) * q
  have hi : H * (q : ℤ) ^ a = s - j * (q - 1 : ℤ) := by
    dsimp [H]
    linear_combination (q - 1 : ℤ) * h - (s : ℤ) * hg
  have hq' : 1 < (q : ℤ) := by exact_mod_cast hq.one_lt
  have hj' : (j : ℤ) < q := by exact_mod_cast hj
  have hpow : (q : ℤ) ^ 2 ≤ (q : ℤ) ^ a := pow_le_pow_right₀ (by omega) ha
  have hH : 0 < H := by
    have hn : H ≠ 0 := by
      intro heq
      have hd : (q : ℤ) ∣ 2 * m := ⟨2*m-s, by dsimp [H] at heq; linarith⟩
      have hd' : q ∣ 2 * m := by exact_mod_cast hd
      rcases hq.dvd_mul.mp hd' with hd2 | hdm
      · have := Nat.le_of_dvd (by decide : 0 < 2) hd2
        obtain ⟨k,hk⟩ := ho
        omega
      · exact (Nat.Prime.not_dvd_one hq) (hc ▸ Nat.dvd_gcd hdm (dvd_refl q))
    by_contra! hh
    have hh' : H ≤ -1 := by omega
    have hbound := mul_le_mul_of_nonneg_right hh' (pow_nonneg (by omega : 0 ≤ (q : ℤ)) a)
    have hjbound := mul_le_mul_of_nonneg_right hj'.le (by omega : 0 ≤ (q : ℤ)-1)
    nlinarith
  have hupper := mul_le_mul_of_nonneg_left hpow hH.le
  have hjpos := mul_nonneg (Int.natCast_nonneg j) (by omega : 0 ≤ (q : ℤ)-1)
  have hsmall : H * (q : ℤ) < s := by
    have hstrict := mul_pos hH (mul_pos (by omega : 0 < (q : ℤ)) (by omega : 0 < (q : ℤ)-1))
    nlinarith
  constructor
  · by_contra! hh
    have hmul := mul_nonneg (sub_nonneg.mpr hh) (by omega : 0 ≤ (q : ℤ)-1)
    dsimp [H] at hsmall
    nlinarith
  · dsimp [H] at hH
    omega

end OddWeird
