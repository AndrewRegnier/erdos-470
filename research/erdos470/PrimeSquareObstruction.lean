import Mathlib.NumberTheory.LegendreSymbol.Basic
import Mathlib.Tactic.LinearCombination

import Mathlib.Algebra.BigOperators.ModEq
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import SquareClass

namespace OddWeird

private theorem square_eq_neg_one_of_dvd {p r : ℕ} (h : p ∣ r ^ 2 + 1) :
    (r : ZMod p) ^ 2 = -1 := by
  have hz := (ZMod.natCast_eq_zero_iff (r ^ 2 + 1) p).2 h
  push_cast at hz
  exact eq_neg_of_add_eq_zero_left hz

/-- A prime congruent to five modulo eight that divides `r² + 1`
cannot divide `r * x² + 1`. -/
theorem primeFiveModEightNotDvdMulSquareAddOne {p r x : ℕ} (hp : p.Prime)
    (hp8 : p % 8 = 5) (hr : p ∣ r ^ 2 + 1) : ¬ p ∣ r * x ^ 2 + 1 := by
  let : Fact p.Prime := ⟨hp⟩
  intro h
  have hr' := square_eq_neg_one_of_dvd hr
  have hz := (ZMod.natCast_eq_zero_iff (r * x ^ 2 + 1) p).2 h
  push_cast at hz
  have hm : (r : ZMod p) * (x : ZMod p) ^ 2 = -1 :=
    eq_neg_of_add_eq_zero_left hz
  have hx4 : (x : ZMod p) ^ 4 = -1 := by
    have hs := congrArg (· ^ 2) hm
    rw [mul_pow, ← pow_mul, hr', neg_sq, one_pow] at hs
    linear_combination -hs
  have hx : (x : ZMod p) ≠ 0 := by
    intro hzero
    simp [hzero] at hm
  have hfermat := ZMod.pow_card_sub_one_eq_one hx
  rw [show p - 1 = 4 * (2 * (p / 8) + 1) by omega, pow_mul, hx4,
    pow_succ, pow_mul] at hfermat
  have hn1 : (-1 : ZMod p) = 1 := by simpa using hfermat
  have htwo : (2 : ZMod p) = 0 := by linear_combination -hn1
  have hd := (ZMod.natCast_eq_zero_iff 2 p).1 htwo
  have hle := Nat.le_of_dvd (by decide : 0 < 2) hd
  omega


/-- When `r` is three or five modulo eight, `r² + 1` has a prime
divisor congruent to five modulo eight. -/
theorem existsPrimeFiveModEightDvdSquareAddOne {r : ℕ}
    (hr : r % 8 = 3 ∨ r % 8 = 5) : ∃ p, p.Prime ∧ p % 8 = 5 ∧ p ∣ r ^ 2 + 1 := by
  let n := (r ^ 2 + 1) / 2
  have hr16 : r % 16 = 3 ∨ r % 16 = 5 ∨ r % 16 = 11 ∨ r % 16 = 13 := by omega
  have hmod : (r ^ 2 + 1) % 16 = 10 := by
    have h := ((Nat.mod_modEq r 16).pow 2).add_right 1
    rcases hr16 with h16 | h16 | h16 | h16 <;>
      norm_num [h16, Nat.ModEq] at h <;> omega
  have hn : r ^ 2 + 1 = 2 * n := by dsimp [n]; omega
  have hn8 : n % 8 = 5 := by dsimp [n]; omega
  have hn0 : n ≠ 0 := by omega
  by_contra! h
  have hprod : n ≡ 1 [MOD 8] := by
    conv_lhs => rw [← Nat.prod_factorization_pow_eq_self hn0,
      Nat.prod_factorization_eq_prod_primeFactors]
    apply Nat.ModEq.prod_one
    intro p hp
    obtain ⟨hpprime, hpd, _⟩ := Nat.mem_primeFactors.mp hp
    have hp2 : p ≠ 2 := by
      intro heq
      subst p
      omega
    have : Fact p.Prime := ⟨hpprime⟩
    have hpd' : p ∣ r ^ 2 + 1 := by rw [hn]; exact dvd_mul_of_dvd_right hpd _
    have hp4 := ZMod.mod_four_ne_three_of_sq_eq_neg_one (square_eq_neg_one_of_dvd hpd')
    have hodd := Nat.odd_iff.mp (hpprime.odd_of_ne_two hp2)
    have hp5 := h p hpprime
    have hp8 : p ≡ 1 [MOD 8] := by
      change p % 8 = 1
      by_contra hbad
      exact hp5 (by omega) hpd'
    simpa using hp8.pow (n.factorization p)
  change n % 8 = 1 at hprod
  omega


private def divisorSum (n : ℕ) := ∑ d ∈ n.divisors, d

private theorem divisorSumPrimePowerStep {r : ℕ} (hr : r.Prime) (j : ℕ) :
    divisorSum (r ^ (j + 1 + 1)) = r ^ 2 * divisorSum (r ^ j) + (r + 1) := by
  unfold divisorSum
  rw [Nat.sum_divisors_prime_pow hr, Nat.sum_divisors_prime_pow hr,
    geom_sum_succ, geom_sum_succ]
  ring

private theorem divisorSumOddPrimePowerModEight {r : ℕ} (hr : r.Prime)
    (hr8 : r % 8 = 3 ∨ r % 8 = 5) (a : ℕ) :
    divisorSum (r ^ (2 * a + 1)) ≡ (r + 1) * (a + 1) [MOD 8] := by
  induction a with
  | zero =>
    simp only [Nat.mul_zero, Nat.zero_add, pow_one, mul_one, divisorSum]
    rw [← pow_one r, Nat.sum_divisors_prime_pow hr, geom_sum_two, pow_one]
  | succ a ih =>
    rw [show 2 * (a + 1) + 1 = (2 * a + 1) + 1 + 1 by omega,
      divisorSumPrimePowerStep hr]
    have hr2 : r ^ 2 ≡ 1 [MOD 8] := by
      have h := (Nat.mod_modEq r 8).pow 2
      rcases hr8 with h8 | h8 <;> norm_num [h8, Nat.ModEq] at h ⊢ <;> omega
    simpa [Nat.mul_add] using (hr2.mul ih).add_right (r + 1)

private theorem squareAddOneDvdDivisorSum {r : ℕ} (hr : r.Prime) (b : ℕ) :
    r ^ 2 + 1 ∣ divisorSum (r ^ (4 * b + 3)) := by
  induction b with
  | zero =>
    rw [show 4 * 0 + 3 = 1 + 1 + 1 by decide, divisorSumPrimePowerStep hr]
    have h : divisorSum (r ^ 1) = r + 1 := by
      rw [divisorSum, Nat.sum_divisors_prime_pow hr, geom_sum_two]
    rw [h]
    exact ⟨r + 1, by ring⟩
  | succ b ih =>
    rw [show 4 * (b + 1) + 3 = (4 * b + 3) + 1 + 1 + 1 + 1 by omega,
      divisorSumPrimePowerStep hr, divisorSumPrimePowerStep hr]
    have heq :
        r ^ 2 * (r ^ 2 * divisorSum (r ^ (4 * b + 3)) + (r + 1)) + (r + 1) =
          r ^ 4 * divisorSum (r ^ (4 * b + 3)) + (r ^ 2 + 1) * (r + 1) := by ring
    rw [heq]
    exact dvd_add (dvd_mul_of_dvd_right ih _) (dvd_mul_right _ _)

/-- For a prime `r` congruent to three or five modulo eight, multiplying
an odd square by `r` cannot give divisor-sum excess two. -/
theorem primeMulOddSquareNeExcessTwoOfModEight {r x : ℕ} (hr : r.Prime)
    (hr8 : r % 8 = 3 ∨ r % 8 = 5) (hx : Odd x) :
    (∑ d ∈ (r * x ^ 2).divisors, d) ≠ 2 * (r * x ^ 2) + 2 := by
  intro h
  let a := x.factorization r
  let y := ordCompl[r] x
  have hy : Odd y := hx.of_dvd_nat (Nat.ordCompl_dvd x r)
  have hcop : r.Coprime y := Nat.coprime_ordCompl hr (by
    intro hx0
    exact Nat.not_odd_zero (hx0 ▸ hx))
  have hxy : r ^ a * y = x := Nat.ordProj_mul_ordCompl_eq_self x r
  have hsplit : r * x ^ 2 = r ^ (2 * a + 1) * y ^ 2 := by
    rw [← hxy, mul_pow, ← pow_mul, Nat.mul_comm a 2, pow_succ' r (2 * a), mul_assoc]
  have hsig : divisorSum (r * x ^ 2) = divisorSum (r ^ (2 * a + 1)) * divisorSum (y ^ 2) := by
    rw [hsplit]
    exact (hcop.pow (2 * a + 1) 2).sum_divisors_mul
  change divisorSum (r * x ^ 2) = _ at h
  have hodd : Odd (divisorSum (y ^ 2)) := oddSumDivisorsSquare hy
  have hcop2 : (2 : ℕ).Coprime (divisorSum (y ^ 2)) :=
    Nat.prime_two.coprime_iff_not_dvd.mpr fun hd =>
      (by decide : ¬Odd (2 : ℕ)) (hodd.of_dvd_nat hd)

  have hx8 : x ^ 2 ≡ 1 [MOD 8] := by
    have hx2 := Nat.odd_iff.mp hx
    have h := (Nat.mod_modEq x 8).pow 2
    have hcases : x % 8 = 1 ∨ x % 8 = 3 ∨ x % 8 = 5 ∨ x % 8 = 7 := by omega
    rcases hcases with h8 | h8 | h8 | h8 <;>
      norm_num [h8, Nat.ModEq] at h ⊢ <;> omega
  have hRhs : 2 * (r * x ^ 2) + 2 ≡ 2 * r + 2 [MOD 8] := by
    simpa using ((hx8.mul_left r).mul_left 2).add_right 2
  have hEven : 2 ∣ a + 1 := by
    have hprimePart := divisorSumOddPrimePowerModEight hr hr8 a
    have hRhs' : (r + 1) * (a + 1) * divisorSum (y ^ 2) ≡ 2 * r + 2 [MOD 8] := by
      rw [← h, hsig] at hRhs
      exact (hprimePart.mul_right _).symm.trans hRhs
    rcases hr8 with h3 | h5
    · have hr' : (r + 1) ≡ 4 [MOD 8] := by
        have hr'' : r ≡ 3 [MOD 8] := h3
        exact hr''.add_right 1
      have hzero : 2 * r + 2 ≡ 0 [MOD 8] := by
        have hr'' : r ≡ 3 [MOD 8] := h3
        exact ((hr''.mul_left 2).add_right 2).trans (by decide)
      have hd₈ := Nat.modEq_zero_iff_dvd.mp
        ((((hr'.mul_right (a + 1)).mul_right _).symm.trans hRhs').trans hzero)
      have hd₄ : 8 ∣ 4 * (a + 1) := (hcop2.pow_left 3).dvd_of_dvd_mul_right hd₈
      obtain ⟨k, hk⟩ := hd₄
      exact ⟨k, by omega⟩
    · have hr' : (r + 1) ≡ 6 [MOD 8] := by
        have hr'' : r ≡ 5 [MOD 8] := h5
        exact hr''.add_right 1
      have hzero : 2 * r + 2 ≡ 0 [MOD 4] := by
        have hr'' : r ≡ 5 [MOD 8] := h5
        exact (((hr''.mul_left 2).add_right 2).of_dvd (by decide : 4 ∣ 8)).trans
          (by decide)
      have hm := (((hr'.mul_right (a + 1)).mul_right _).symm.trans hRhs').of_dvd
        (by decide : 4 ∣ 8)
      have hd₄ := Nat.modEq_zero_iff_dvd.mp (hm.trans hzero)
      have hd₆ : 4 ∣ 6 * (a + 1) := (hcop2.pow_left 2).dvd_of_dvd_mul_right hd₄
      obtain ⟨k, hk⟩ := hd₆
      exact ⟨k - (a + 1), by omega⟩

  have ha : Odd a := by
    obtain ⟨k, hk⟩ := hEven
    exact Nat.odd_iff.mpr (by omega)
  obtain ⟨b, hb⟩ := ha
  obtain ⟨p, hp, hp8, hpd⟩ := existsPrimeFiveModEightDvdSquareAddOne hr8
  have hpσ : p ∣ divisorSum (r * x ^ 2) := by
    rw [hsig, show 2 * a + 1 = 4 * b + 3 by omega]
    exact dvd_mul_of_dvd_left (hpd.trans (squareAddOneDvdDivisorSum hr b)) _
  rw [h, show 2 * (r * x ^ 2) + 2 = 2 * (r * x ^ 2 + 1) by ring] at hpσ
  have hp2 : ¬ p ∣ 2 := by
    intro hd
    have hle := Nat.le_of_dvd (by decide : 0 < 2) hd
    omega
  exact primeFiveModEightNotDvdMulSquareAddOne hp hp8 hpd ((hp.dvd_mul.mp hpσ).resolve_left hp2)

end OddWeird
