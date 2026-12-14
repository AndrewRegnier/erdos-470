import SquareClass
import Mathlib.Algebra.BigOperators.ModEq
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic.LinearCombination

namespace OddWeird

private def divisorSum (n : ℕ) := ∑ d ∈ n.divisors, d

private theorem succ_dvd_divisorSum_odd_prime_power {r : ℕ} (hr : r.Prime) (a : ℕ) :
    r + 1 ∣ divisorSum (r ^ (2 * a + 1)) := by
  induction a with
  | zero => simp [divisorSum, hr.sum_divisors]
  | succ a ih =>
    change r + 1 ∣ ∑ d ∈ (r ^ (2 * (a + 1) + 1)).divisors, d
    have hbase : divisorSum (r ^ (2 * a + 1)) = ∑ i ∈ Finset.range (2 * a + 2), r ^ i := by
      exact Nat.sum_divisors_prime_pow hr
    rw [show 2 * (a + 1) + 1 = (2 * a + 1) + 1 + 1 by omega,
      Nat.sum_divisors_prime_pow hr, geom_sum_succ, geom_sum_succ,
      ← hbase]
    change r + 1 ∣ r * (r * divisorSum (r ^ (2 * a + 1)) + 1) + 1
    rw [show r * (r * divisorSum (r ^ (2 * a + 1)) + 1) + 1 =
      r ^ 2 * divisorSum (r ^ (2 * a + 1)) + (r + 1) by ring]
    exact dvd_add (dvd_mul_of_dvd_right ih _) dvd_rfl

private theorem succ_mul_succ_dvd_divisorSum {n r s : ℕ} (hn : n ≠ 0) (hr : r.Prime)
    (hs : s.Prime) (hrs : r ≠ s) (ha : Odd (n.factorization r)) (hb : Odd (n.factorization s)) :
    (r + 1) * (s + 1) ∣ divisorSum n := by
  let m := ordCompl[r] n
  have hm : r ^ n.factorization r * m = n := Nat.ordProj_mul_ordCompl_eq_self n r
  have hm0 : m ≠ 0 := by
    intro h
    rw [h, mul_zero] at hm
    exact hn hm.symm
  have hsf : r.factorization s = 0 := by rw [hr.factorization, Finsupp.single_eq_of_ne hrs.symm]
  have hbf : m.factorization s = n.factorization s := by
    conv_rhs => rw [← hm]
    rw [Nat.factorization_mul (pow_ne_zero _ hr.ne_zero) hm0, Nat.factorization_pow,
      Finsupp.add_apply, Finsupp.smul_apply, hsf, smul_zero, zero_add]
  let k := ordCompl[s] m
  have hk : s ^ m.factorization s * k = m := Nat.ordProj_mul_ordCompl_eq_self m s
  have hsum : divisorSum n =
      divisorSum (r ^ n.factorization r) *
        (divisorSum (s ^ m.factorization s) * divisorSum k) := by
    calc
      divisorSum n = divisorSum (r ^ n.factorization r) * divisorSum m := by
        conv_lhs => rw [← hm]
        exact ((Nat.coprime_ordCompl hr hn).pow_left _).sum_divisors_mul
      _ = _ := by
        congr 1
        conv_lhs => rw [← hk]
        exact ((Nat.coprime_ordCompl hs hm0).pow_left _).sum_divisors_mul
  obtain ⟨a, ha⟩ := ha
  obtain ⟨b, hb⟩ := hb
  rw [hsum, hbf, ha, hb, ← mul_assoc]
  exact dvd_mul_of_dvd_left
    (Nat.mul_dvd_mul (succ_dvd_divisorSum_odd_prime_power hr a)
      (succ_dvd_divisorSum_odd_prime_power hs b)) _

private theorem odd_factorization_mul_square {r s x : ℕ} (hr : r.Prime) (hs : s.Prime)
    (hrs : r ≠ s) (hx : x ≠ 0) : Odd ((r * s * x ^ 2).factorization r) := by
  rw [Nat.factorization_mul (mul_ne_zero hr.ne_zero hs.ne_zero) (pow_ne_zero _ hx),
    Nat.factorization_mul hr.ne_zero hs.ne_zero, Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.add_apply, Finsupp.smul_apply,
    hr.factorization, hs.factorization, Finsupp.single_eq_same,
    Finsupp.single_eq_of_ne hrs, add_zero, smul_eq_mul]
  exact Nat.odd_iff.mpr (by omega)

private theorem prime_mod_three_of_dvd_three_square_add_one {r x : ℕ} (hr : r.Prime)
    (hr2 : r ≠ 2) (hd : r ∣ 3 * x ^ 2 + 1) : r ≡ 1 [MOD 3] := by
  let : Fact r.Prime := ⟨hr⟩
  have hr3 : r ≠ 3 := by
    intro h
    subst r
    have := Nat.mod_eq_zero_of_dvd hd
    omega
  have h2 : (2 : ZMod r) ≠ 0 := by
    intro h
    have hd₂ := (ZMod.natCast_eq_zero_iff 2 r).mp (by exact_mod_cast h)
    exact hr2 ((Nat.dvd_prime Nat.prime_two).mp hd₂ |>.resolve_left hr.ne_one)
  have h3 : (3 : ZMod r) ≠ 0 := by
    intro h
    have hd₃ := (ZMod.natCast_eq_zero_iff 3 r).mp (by exact_mod_cast h)
    exact hr3 ((Nat.dvd_prime (by decide : Nat.Prime 3)).mp hd₃ |>.resolve_left hr.ne_one)
  have hz := (ZMod.natCast_eq_zero_iff (3 * x ^ 2 + 1) r).2 hd
  push_cast at hz
  let z : ZMod r := (3 * (x : ZMod r) - 1) / 2
  have hzcube : z ^ 3 = 1 := by
    have he : (3 * (x : ZMod r) - 1) ^ 3 = (2 : ZMod r) ^ 3 := by
      linear_combination (9 * (x : ZMod r) - 9) * hz
    change ((3 * (x : ZMod r) - 1) / 2) ^ 3 = 1
    rw [div_pow, he, div_self (pow_ne_zero _ h2)]
  have hz1 : z ≠ 1 := by
    intro h
    have he : (3 : ZMod r) * x = 3 := by
      have hm := (div_eq_iff h2).1 h
      linear_combination hm
    have hx1 : (x : ZMod r) = 1 :=
      mul_left_cancel₀ h3 (he.trans (mul_one _).symm)
    rw [hx1] at hz
    have hfour : (2 : ZMod r) ^ 2 = 0 := by linear_combination hz
    exact (pow_ne_zero _ h2) hfour
  have hd₃ := orderOf_dvd_of_pow_eq_one hzcube
  have ho : orderOf z = 3 := (Nat.dvd_prime (by decide : Nat.Prime 3)).mp hd₃
    |>.resolve_left (fun h => hz1 (orderOf_eq_one_iff.mp h))
  have hcard := ZMod.orderOf_dvd_card_sub_one (show z ≠ 0 by intro h; simp [h] at hzcube)
  rw [ho] at hcard
  change r % 3 = 1
  have := Nat.mod_eq_zero_of_dvd hcard
  have := hr.two_le
  omega

private theorem odd_divisor_mod_three_of_dvd_three_square_add_one {m x : ℕ} (hm : Odd m)
    (hd : m ∣ 3 * x ^ 2 + 1) : m ≡ 1 [MOD 3] := by
  have hm0 : m ≠ 0 := by
    intro h
    exact Nat.not_odd_zero (h ▸ hm)
  conv_lhs => rw [← Nat.prod_factorization_pow_eq_self hm0,
    Nat.prod_factorization_eq_prod_primeFactors]
  apply Nat.ModEq.prod_one
  intro r hr
  obtain ⟨hrp, hrd, _⟩ := Nat.mem_primeFactors.mp hr
  have hr2 : r ≠ 2 := by
    intro h
    subst r
    exact (by decide : ¬Odd (2 : ℕ)) (hm.of_dvd_nat hrd)
  simpa using (prime_mod_three_of_dvd_three_square_add_one hrp hr2 (hrd.trans hd)).pow
    (m.factorization r)

private theorem eight_not_dvd_three_square_add_one (x : ℕ) : ¬8 ∣ 3 * x ^ 2 + 1 := by
  intro h
  have hmod := (((Nat.mod_modEq x 8).pow 2).mul_left 3).add_right 1
  have hz := hmod.trans (Nat.modEq_zero_iff_dvd.mpr h)
  have hx := Nat.mod_lt x (by decide : 0 < 8)
  interval_cases hres : x % 8 <;> norm_num [hres, Nat.ModEq] at hz

private theorem twinSquareSuccProductDvd {p x : ℕ} (hp : p.Prime) (hq : (p + 2).Prime)
    (he : divisorSum (p * (p + 2) * x ^ 2) = 2 * (p * (p + 2) * x ^ 2 + 1)) :
    (p + 1) * (p + 3) ∣ 2 * (p * (p + 2) * x ^ 2 + 1) := by
  have hx : x ≠ 0 := by
    intro h
    simp [h, divisorSum] at he
  rw [← he]
  have hqf : Odd ((p * (p + 2) * x ^ 2).factorization (p + 2)) := by
    rw [mul_comm p (p + 2)]
    exact odd_factorization_mul_square hq hp (by omega) hx
  exact succ_mul_succ_dvd_divisorSum (mul_ne_zero (mul_ne_zero hp.ne_zero hq.ne_zero)
    (pow_ne_zero _ hx)) hp hq (by omega) (odd_factorization_mul_square hp hq (by omega) hx) hqf

private theorem twin_smaller_prime_mod_three {p : ℕ} (hp : p.Prime)
    (hq : (p + 2).Prime) (hp3 : 3 < p) : p % 3 = 2 := by
  have hpnd : ¬3 ∣ p := fun hd => by
    rcases (Nat.dvd_prime hp).mp hd with h | h <;> omega
  have hqnd : ¬3 ∣ p + 2 := fun hd => by
    rcases (Nat.dvd_prime hq).mp hd with h | h <;> omega
  simp only [Nat.dvd_iff_mod_eq_zero] at hpnd hqnd
  omega

/-- For twin primes above three, excess two forces the larger prime to be one modulo four,
even if the squared factor shares primes with the twin pair. -/
theorem twinMulSquareExcessTwoLargerPrimeModFour {p x : ℕ} (hp : p.Prime)
    (hq : (p + 2).Prime) (hp3 : 3 < p)
    (he : (∑ d ∈ (p * (p + 2) * x ^ 2).divisors, d) = 2 * (p * (p + 2) * x ^ 2 + 1)) :
    (p + 3) % 4 = 2 := by
  have ho := Nat.odd_iff.mp (hp.odd_of_ne_two (by omega))
  have hpm := twin_smaller_prime_mod_three hp hq hp3
  have hprod := twinSquareSuccProductDvd hp hq he
  have htwo : 2 ∣ p + 1 := by omega
  have hd : p + 3 ∣ p * (p + 2) * x ^ 2 + 1 := by
    apply Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 2)
    exact (Nat.mul_dvd_mul_right htwo _).trans hprod
  have hd' : p + 3 ∣ 3 * x ^ 2 + 1 := by
    have heq' : p * (p + 2) * x ^ 2 + 1 = (p + 3) * ((p - 1) * x ^ 2) + (3 * x ^ 2 + 1) := by
      obtain ⟨a, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hp.ne_zero
      simp only [Nat.succ_sub_one, Nat.succ_eq_add_one]
      ring
    rw [heq'] at hd
    exact (Nat.dvd_add_iff_right (dvd_mul_right (p + 3) ((p - 1) * x ^ 2))).mpr hd
  have h8 : ¬8 ∣ p + 3 := fun h => eight_not_dvd_three_square_add_one x (h.trans hd')
  by_contra h
  have hp4 : 4 ∣ p + 3 := by omega
  obtain ⟨a, ha⟩ := hp4
  have hoa : Odd a := Nat.odd_iff.mpr (by omega)
  have had : a ∣ p + 3 := ⟨4, by omega⟩
  have hmod := odd_divisor_mod_three_of_dvd_three_square_add_one hoa (had.trans hd')
  change a % 3 = 1 at hmod
  omega

private theorem coprime_twin_square_divisorSum {p x : ℕ} (hp : p.Prime)
    (hq : (p + 2).Prime) (hc : (p * (p + 2)).Coprime x) :
    divisorSum (p * (p + 2) * x ^ 2) = (p + 1) * (p + 3) * divisorSum (x ^ 2) := by
  have hcp : p.Coprime (p + 2) := by
    apply hp.coprime_iff_not_dvd.mpr
    intro hd
    have := hp.one_lt
    rcases (Nat.dvd_prime hq).mp hd with h | h <;> omega
  rw [divisorSum, (hc.pow_right 2).sum_divisors_mul, hcp.sum_divisors_mul,
    hp.sum_divisors, hq.sum_divisors]
  unfold divisorSum
  congr 2

/-- When the square is coprime to the twin primes, excess two also forces the
smaller prime to be seven modulo eight. -/
theorem twinMulCoprimeSquareExcessTwoSmallerPrimeModEight {p x : ℕ} (hp : p.Prime)
    (hq : (p + 2).Prime) (hp3 : 3 < p) (hc : (p * (p + 2)).Coprime x)
    (he : (∑ d ∈ (p * (p + 2) * x ^ 2).divisors, d) = 2 * (p * (p + 2) * x ^ 2 + 1)) :
    p % 8 = 7 := by
  have hq4 := twinMulSquareExcessTwoLargerPrimeModFour hp hq hp3 he
  have hp4 : 4 ∣ p + 1 := by omega
  have hq2 : 2 ∣ p + 3 := by omega
  have hprod := twinSquareSuccProductDvd hp hq he
  have hEven : 2 ∣ p * (p + 2) * x ^ 2 + 1 := by
    have h4 : 4 ∣ 2 * (p * (p + 2) * x ^ 2 + 1) :=
      (hp4.trans (dvd_mul_right _ _)).trans hprod
    exact Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 2) h4
  have hOdd : Odd (p * (p + 2) * x ^ 2) := Nat.odd_iff.mpr (by omega)
  have hx : Odd x := hOdd.of_dvd_nat
    (dvd_mul_of_dvd_right (dvd_pow_self x (by decide : 2 ≠ 0)) _)
  have hx8 : x ^ 2 ≡ 1 [MOD 8] := by
    have hx2 := Nat.odd_iff.mp hx
    have h := (Nat.mod_modEq x 8).pow 2
    have hcases : x % 8 = 1 ∨ x % 8 = 3 ∨ x % 8 = 5 ∨ x % 8 = 7 := by omega
    rcases hcases with h8 | h8 | h8 | h8 <;>
      norm_num [h8, Nat.ModEq] at h ⊢ <;> omega
  have hpq8 : p * (p + 2) ≡ 7 [MOD 8] := by
    have h := (Nat.mod_modEq p 8).mul ((Nat.mod_modEq p 8).add_right 2)
    have hcases : p % 8 = 3 ∨ p % 8 = 7 := by omega
    rcases hcases with h8 | h8 <;>
      norm_num [h8, Nat.ModEq] at h ⊢ <;> omega
  have h8 : 8 ∣ p * (p + 2) * x ^ 2 + 1 :=
    Nat.modEq_zero_iff_dvd.mp (((hpq8.mul hx8).add_right 1).trans (by decide))
  have h16 : 16 ∣ 2 * (p * (p + 2) * x ^ 2 + 1) := Nat.mul_dvd_mul_left 2 h8
  have hsig := coprime_twin_square_divisorSum hp hq hc
  change divisorSum (p * (p + 2) * x ^ 2) = _ at he
  rw [← he, hsig] at h16
  obtain ⟨a, ha⟩ := hp4
  obtain ⟨b, hb⟩ := hq2
  have hh : 2 ∣ a * (b * divisorSum (x ^ 2)) := by
    apply Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 8)
    rwa [ha, hb, show 4 * a * (2 * b) * divisorSum (x ^ 2) =
      8 * (a * (b * divisorSum (x ^ 2))) by ring] at h16
  have hbOdd : Odd b := Nat.odd_iff.mpr (by omega)
  have hsOdd : Odd (b * divisorSum (x ^ 2)) := hbOdd.mul (oddSumDivisorsSquare hx)
  have haEven : 2 ∣ a := by
    refine (Nat.prime_two.dvd_mul.mp hh).resolve_right ?_
    intro hd
    exact (by decide : ¬Odd (2 : ℕ)) (hsOdd.of_dvd_nat hd)
  omega

/-- The excess-two equation in the coprime twin-prime square family forces a
generalized Pell equation, with the parameter also determining the divisor sum of the square. -/
theorem twinMulCoprimeSquareExcessTwoPell {p x : ℕ} (hp : p.Prime)
    (hq : (p + 2).Prime) (hp3 : 3 < p) (hc : (p * (p + 2)).Coprime x)
    (he : (∑ d ∈ (p * (p + 2) * x ^ 2).divisors, d) = 2 * (p * (p + 2) * x ^ 2 + 1)) :
    ∃ k : ℕ, k % 6 = 1 ∧
      6 * x ^ 2 + k = k * (p + 2) ^ 2 + 4 * (p + 2) + 2 ∧
      3 * (∑ d ∈ (x ^ 2).divisors, d) + 8 + k * (2 * p + 3) = 6 * x ^ 2 := by
  have hp2 := Nat.odd_iff.mp (hp.odd_of_ne_two (by omega))
  have hprod := twinSquareSuccProductDvd hp hq he
  have h4 : 4 ∣ 2 * (p * (p + 2) * x ^ 2 + 1) := by
    have hpa : 2 ∣ p + 1 := by omega
    have hqa : 2 ∣ p + 3 := by omega
    exact (Nat.mul_dvd_mul hpa hqa).trans hprod
  have hn : 2 ∣ p * (p + 2) * x ^ 2 + 1 :=
    Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 2) h4
  have hOdd : Odd (p * (p + 2) * x ^ 2) := Nat.odd_iff.mpr (by omega)
  have hx : Odd x := hOdd.of_dvd_nat
    (dvd_mul_of_dvd_right (dvd_pow_self x (by decide : 2 ≠ 0)) _)
  change divisorSum (p * (p + 2) * x ^ 2) = _ at he
  rw [coprime_twin_square_divisorSum hp hq hc] at he
  have heq := congrArg (fun t : ℕ => (t : ℤ)) he
  push_cast at heq
  let P : ℤ := p
  let X : ℤ := x
  let S : ℤ := divisorSum (x ^ 2)
  let A : ℤ := (P + 1) * (P + 3)
  let c : ℤ := 2 * P + 3
  let d : ℤ := 2 * X ^ 2 - S
  let k : ℤ := (c + 2) * d - 8 * X ^ 2
  change A * S = 2 * (P * (P + 2) * X ^ 2 + 1) at heq
  have hid : A * d = 2 * c * X ^ 2 - 2 := by
    dsimp [A, d, c] at heq ⊢
    linear_combination -heq
  have hk : 3 * d - 8 = c * k := by
    dsimp only [A, k, c] at hid ⊢
    linear_combination -4 * hid
  have hP : 3 < P := by dsimp [P]; exact_mod_cast hp3
  have hA : 0 < A := by dsimp [A, P]; positivity
  have hcpos : 0 < c := by dsimp [c]; omega
  have hX : 1 ≤ X := by
    have h : 1 ≤ x := Nat.pos_of_ne_zero (fun h => Nat.not_odd_zero (h ▸ hx))
    dsimp [X]
    exact_mod_cast h
  have hdpos : 0 < d := by
    by_contra! h
    have hleft := mul_nonpos_of_nonneg_of_nonpos hA.le h
    have hright := mul_nonneg hcpos.le (show 0 ≤ X ^ 2 - 1 by nlinarith)
    nlinarith
  have hk0 : 0 ≤ k := by
    by_contra! h
    have ht := mul_nonneg hcpos.le (show 0 ≤ -1 - k by omega)
    dsimp [c] at ht
    change 3 * d - 8 = (2 * P + 3) * k at hk
    nlinarith
  have hP3 : P % 3 = 2 := by
    dsimp [P]
    exact_mod_cast twin_smaller_prime_mod_three hp hq hp3
  have hc3 : c % 3 = 1 := by dsimp [c]; omega
  have hk3 : k % 3 = 1 := by
    have hm := Int.mul_emod c k 3
    rw [hc3, one_mul] at hm
    omega
  have hS2 : S % 2 = 1 := by
    have hs := Nat.odd_iff.mp (oddSumDivisorsSquare hx)
    dsimp [S, divisorSum]
    exact_mod_cast hs
  have hd2 : d % 2 = 1 := by dsimp [d]; omega
  have hc2 : c % 2 = 1 := by dsimp [c]; omega
  have hk2 : k % 2 = 1 := by
    have hm := Int.mul_emod c k 2
    rw [hc2, one_mul] at hm
    omega
  have hk6 : k % 6 = 1 := by omega
  have hform : 6 * X ^ 2 + k = k * (P + 2) ^ 2 + 4 * (P + 2) + 2 := by
    apply mul_left_cancel₀ hcpos.ne'
    dsimp only [A, c] at hid hk ⊢
    linear_combination -3 * hid + ((P + 1) * (P + 3)) * hk
  have hsum : 3 * S + 8 + k * (2 * P + 3) = 6 * X ^ 2 := by
    dsimp [d, c] at hk
    linear_combination -hk
  rw [← Int.toNat_of_nonneg hk0] at hk6 hform hsum
  dsimp only [P, X, S, divisorSum] at hform hsum
  refine ⟨k.toNat, ?_, ?_, ?_⟩
  · exact_mod_cast hk6
  · exact_mod_cast hform
  · exact_mod_cast hsum

/-- Every divisor of the square root gives a square congruence for the Pell norm,
and the congruence holds modulo the full square of that divisor. -/
theorem twinPellNormModSquare {k q x m : ℕ} (hk : 0 < k)
    (he : 6 * x ^ 2 + k = k * q ^ 2 + 4 * q + 2) (hm : m ∣ x) :
    (k * q + 2) ^ 2 ≡ (k - 1) ^ 2 + 3 [MOD m ^ 2] := by
  have hPell : (k * q + 2) ^ 2 = 6 * k * x ^ 2 + ((k - 1) ^ 2 + 3) := by
    obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
    simp only [Nat.succ_sub_one, Nat.succ_eq_add_one] at he ⊢
    apply Nat.add_right_cancel (m := (j + 1) ^ 2)
    calc
      _ = (j + 1) * ((j + 1) * q ^ 2 + 4 * q + 2) + (j ^ 2 + 3) := by ring
      _ = _ := by rw [← he]; ring
  rw [hPell]
  have hd : m ^ 2 ∣ 6 * k * x ^ 2 :=
    dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd hm 2) _
  simpa using (Nat.modEq_zero_iff_dvd.mpr hd).add_right ((k - 1) ^ 2 + 3)

end OddWeird
