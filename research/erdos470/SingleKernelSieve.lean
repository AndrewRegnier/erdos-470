import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.LegendreSymbol.Basic
import Mathlib.Tactic.LinearCombination

namespace OddWeird

/-- Minus one is excluded from the fourth powers modulo a prime congruent to five modulo eight. -/
theorem fourthPowerNeNegOneOfPrimeFiveModEight {r : ℕ} (hr : r.Prime)
    (hr8 : r % 8 = 5) (y : ZMod r) : y ^ 4 ≠ -1 := by
  let : Fact r.Prime := ⟨hr⟩
  let : Fact (2 < r) := ⟨by omega⟩
  intro hy
  have hy0 : y ≠ 0 := by
    intro hzero
    simp [hzero] at hy
  have hfermat := ZMod.pow_card_sub_one_eq_one hy0
  have hodd : Odd (2 * (r / 8) + 1) := ⟨r / 8, rfl⟩
  rw [show r - 1 = 4 * (2 * (r / 8) + 1) by omega, pow_mul, hy,
    hodd.neg_one_pow] at hfermat
  exact ZMod.neg_one_ne_one hfermat

/-- An odd power of a square root of minus one cannot take a square to minus one
modulo a prime congruent to five modulo eight. -/
theorem oddPowerMulSquareNeNegOneOfPrimeFiveModEight {r a : ℕ} (hr : r.Prime)
    (hr8 : r % 8 = 5) {p y : ZMod r} (hp : p ^ 2 = -1) (ha : Odd a) :
    p ^ a * y ^ 2 ≠ -1 := by
  intro h
  have hs := congrArg (fun z : ZMod r => z ^ 2) h
  rw [mul_pow, ← pow_mul p, mul_comm a 2, pow_mul p, hp, ha.neg_one_pow,
    ← pow_mul y, neg_sq, one_pow] at hs
  exact fourthPowerNeNegOneOfPrimeFiveModEight hr hr8 y (by linear_combination -hs)

/-- If `p` has odd order modulo a prime congruent to three modulo four, every
power of `p` times a square avoids minus one. Any odd exponent `l` with `p ^ l = 1`
suffices. -/
theorem oddOrderPowerMulSquareNeNegOneOfPrimeThreeModFour {r a l : ℕ} (hr : r.Prime)
    (hr4 : r % 4 = 3) {p y : ZMod r} (hl : Odd l) (hp : p ^ l = 1) :
    p ^ a * y ^ 2 ≠ -1 := by
  let : Fact r.Prime := ⟨hr⟩
  intro h
  have hs := congrArg (fun z : ZMod r => z ^ l) h
  rw [mul_pow, ← pow_mul p, mul_comm a l, pow_mul p, hp, one_pow, one_mul,
    ← pow_mul y, mul_comm 2 l, pow_mul y, hl.neg_one_pow] at hs
  exact ZMod.mod_four_ne_three_of_sq_eq_neg_one hs hr4

/-- The divisor sum of a prime power of exponent three modulo four is divisible by `p² + 1`. -/
theorem squareAddOneDvdPrimePowerDivisorSum {p a : ℕ} (hp : p.Prime) (ha : a % 4 = 3) :
    p ^ 2 + 1 ∣ ∑ d ∈ (p ^ a).divisors, d := by
  rw [Nat.sum_divisors_prime_pow hp, show a + 1 = 4 * (a / 4 + 1) by omega]
  suffices h : ∀ k : ℕ, p ^ 2 + 1 ∣ ∑ i ∈ Finset.range (4 * k), p ^ i by exact h _
  have hfour : (∑ i ∈ Finset.range 4, p ^ i) = (p ^ 2 + 1) * (p + 1) := by
    rw [geom_sum_succ, geom_sum_succ, geom_sum_two]
    ring
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show 4 * (k + 1) = 4 + 4 * k by omega, Finset.sum_range_add, hfour]
    simp only [pow_add, ← Finset.mul_sum]
    exact dvd_add (dvd_mul_right _ _) (dvd_mul_of_dvd_right ih _)

/-- A nontrivial root of `p^(a+1) = 1` modulo a prime makes that prime divide
the divisor sum of `p^a`. -/
theorem primePowerDivisorSumDvdOfPowEqOne {p r a : ℕ} (hp : p.Prime) (hr : r.Prime)
    (hne : (p : ZMod r) ≠ 1) (hpow : (p : ZMod r) ^ (a + 1) = 1) :
    r ∣ ∑ d ∈ (p ^ a).divisors, d := by
  let : Fact r.Prime := ⟨hr⟩
  rw [Nat.sum_divisors_prime_pow hp, ← ZMod.natCast_eq_zero_iff]
  push_cast
  have hs := geom_sum_mul (p : ZMod r) (a + 1)
  rw [hpow, sub_self] at hs
  exact (mul_eq_zero.mp hs).resolve_right (sub_ne_zero.mpr hne)

private theorem zmodEqNegOneOfDvdPrimePowerDivisorSum {p r a y : ℕ}
    (hr : r.Prime) (hr2 : 2 < r) (hcop : p.Coprime y)
    (hd : r ∣ ∑ d ∈ (p ^ a).divisors, d)
    (he : (∑ d ∈ (p ^ a * y ^ 2).divisors, d) = 2 * (p ^ a * y ^ 2) + 2) :
    (p : ZMod r) ^ a * (y : ZMod r) ^ 2 = -1 := by
  have hs := dvd_mul_of_dvd_left hd (∑ d ∈ (y ^ 2).divisors, d)
  rw [← (hcop.pow a 2).sum_divisors_mul, he,
    show 2 * (p ^ a * y ^ 2) + 2 = 2 * (p ^ a * y ^ 2 + 1) by ring] at hs
  have hr2' : ¬ r ∣ 2 := fun h => (not_le_of_gt hr2) (Nat.le_of_dvd (by decide) h)
  have hz := (ZMod.natCast_eq_zero_iff (p ^ a * y ^ 2 + 1) r).2
    ((hr.dvd_mul.mp hs).resolve_left hr2')
  push_cast at hz
  exact eq_neg_of_add_eq_zero_left hz

/-- A five-modulo-eight prime dividing `p² + 1` excludes excess two for
`p^a * y²` when `a` is three modulo four and `p` is coprime to `y`. -/
theorem singleKernelNeExcessTwoOfPrimeFiveModEight {p r a y : ℕ} (hp : p.Prime)
    (hr : r.Prime) (hr8 : r % 8 = 5) (hd : r ∣ p ^ 2 + 1)
    (ha : a % 4 = 3) (hcop : p.Coprime y) :
    (∑ d ∈ (p ^ a * y ^ 2).divisors, d) ≠ 2 * (p ^ a * y ^ 2) + 2 := by
  intro he
  have hp' := (ZMod.natCast_eq_zero_iff (p ^ 2 + 1) r).2 hd
  push_cast at hp'
  exact oddPowerMulSquareNeNegOneOfPrimeFiveModEight hr hr8 (eq_neg_of_add_eq_zero_left hp')
    (Nat.odd_iff.mpr (by omega))
    (zmodEqNegOneOfDvdPrimePowerDivisorSum hr (by omega) hcop
      (hd.trans (squareAddOneDvdPrimePowerDivisorSum hp ha)) he)

/-- A three-modulo-four prime for which `p` has nontrivial odd order dividing `a + 1`
excludes excess two for `p^a * y²` when `p` is coprime to `y`. -/
theorem singleKernelNeExcessTwoOfOddOrder {p r a l y : ℕ} (hp : p.Prime) (hr : r.Prime)
    (hr4 : r % 4 = 3) (hl : Odd l) (hdiv : l ∣ a + 1) (hne : (p : ZMod r) ≠ 1)
    (horder : (p : ZMod r) ^ l = 1) (hcop : p.Coprime y) :
    (∑ d ∈ (p ^ a * y ^ 2).divisors, d) ≠ 2 * (p ^ a * y ^ 2) + 2 := by
  intro he
  have hpow : (p : ZMod r) ^ (a + 1) = 1 := by
    obtain ⟨k, hk⟩ := hdiv
    rw [hk, pow_mul, horder, one_pow]
  exact oddOrderPowerMulSquareNeNegOneOfPrimeThreeModFour hr hr4 hl horder
    (zmodEqNegOneOfDvdPrimePowerDivisorSum hr (by omega) hcop
      (primePowerDivisorSumDvdOfPowEqOne hp hr hne hpow) he)

/-- A geometric sum of length `l ^ j` over `ZMod l` is zero at one and one elsewhere. -/
theorem geomSumModPrimeOfPrimePowerLength {l j : ℕ} (hl : l.Prime) (hj : 0 < j)
    (x : ZMod l) : (∑ i ∈ Finset.range (l ^ j), x ^ i) = if x = 1 then 0 else 1 := by
  let : Fact l.Prime := ⟨hl⟩
  split_ifs with hx
  · subst x
    rw [one_geom_sum, Nat.cast_pow, ZMod.natCast_self, zero_pow hj.ne']
  · have hs := geom_sum_mul x (l ^ j)
    rw [ZMod.pow_card_pow] at hs
    exact mul_right_cancel₀ (sub_ne_zero.mpr hx) (hs.trans (one_mul _).symm)

/-- If `a + 1` is a positive power of `l`, the divisor sum of `q ^ a` is zero
modulo `l` when `q ≡ 1`, and one otherwise. -/
theorem primePowerDivisorSumModPrimeOfPrimePowerLength {l q a j : ℕ}
    (hl : l.Prime) (hq : q.Prime) (hj : 0 < j) (ha : a + 1 = l ^ j) :
    ((∑ d ∈ (q ^ a).divisors, d : ℕ) : ZMod l) = if (q : ZMod l) = 1 then 0 else 1 := by
  rw [Nat.sum_divisors_prime_pow hq, ha]
  push_cast
  exact geomSumModPrimeOfPrimePowerLength hl hj _

/-- A divisor sum is zero or one modulo `l` if every prime factor other than `l`
has exponent one less than a positive power of `l`. The factor at `l` has residue one. -/
theorem divisorSumModPrimeOfExceptionalExponents {l n : ℕ} (hl : l.Prime) (hn : n ≠ 0)
    (hexp : ∀ q ∈ n.primeFactors, q ≠ l → ∃ j : ℕ, 0 < j ∧ n.factorization q + 1 = l ^ j) :
    ((∑ d ∈ n.divisors, d : ℕ) : ZMod l) = 0 ∨ ((∑ d ∈ n.divisors, d : ℕ) : ZMod l) = 1 := by
  rw [Nat.sum_divisors hn]
  push_cast
  let f (q : ℕ) := ∑ i ∈ Finset.range (n.factorization q + 1), (q : ZMod l) ^ i
  change (∏ q ∈ n.primeFactors, f q) = 0 ∨ (∏ q ∈ n.primeFactors, f q) = 1
  have hf (q : ℕ) (hq : q ∈ n.primeFactors) : f q = 0 ∨ f q = 1 := by
    by_cases hq' : q = l
    · subst q
      exact Or.inr (by simp [f])
    · obtain ⟨j, hj, hlen⟩ := hexp q hq hq'
      dsimp only [f]
      rw [hlen, geomSumModPrimeOfPrimePowerLength hl hj]
      split_ifs <;> simp
  by_cases hz : ∃ q ∈ n.primeFactors, f q = 0
  · obtain ⟨q, hq, hq0⟩ := hz
    exact Or.inl (Finset.prod_eq_zero hq hq0)
  · exact Or.inr (Finset.prod_eq_one fun q hq => (hf q hq).resolve_left fun h => hz ⟨q, hq, h⟩)

/-- If `l` divides `n` and all other prime exponents are one less than positive
powers of `l`, then `n` cannot have divisor-sum excess two. -/
theorem neExcessTwoOfExceptionalExponents {l n : ℕ} (hl : l.Prime) (hl2 : 2 < l) (hd : l ∣ n)
    (hexp : ∀ q ∈ n.primeFactors, q ≠ l → ∃ j : ℕ, 0 < j ∧ n.factorization q + 1 = l ^ j) :
    (∑ d ∈ n.divisors, d) ≠ 2 * n + 2 := by
  by_cases hn : n = 0
  · simp [hn]
  intro he
  have hs := divisorSumModPrimeOfExceptionalExponents hl hn hexp
  have hz := (ZMod.natCast_eq_zero_iff n l).2 hd
  rw [he] at hs
  push_cast at hs
  simp only [hz, mul_zero, zero_add] at hs
  rcases hs with h | h
  · have hle := Nat.le_of_dvd (by decide : 0 < 2) ((ZMod.natCast_eq_zero_iff 2 l).1 h)
    omega
  · let : Fact l.Prime := ⟨hl⟩
    exact one_ne_zero (show (1 : ZMod l) = 0 by linear_combination h)

end OddWeird
