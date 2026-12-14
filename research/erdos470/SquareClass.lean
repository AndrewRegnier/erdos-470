import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.Data.Nat.ModEq

namespace OddWeird

private def sigma (n : ℕ) := ∑ d ∈ n.divisors, d

private theorem sigma_mul {m n : ℕ} (h : m.Coprime n) : sigma (m * n) = sigma m * sigma n :=
  h.sum_divisors_mul

private theorem sigma_pow_succ {p : ℕ} (hp : p.Prime) (a : ℕ) :
    sigma (p ^ (a + 1)) = p * sigma (p ^ a) + 1 := by
  unfold sigma
  rw [Nat.sum_divisors_prime_pow hp, Nat.sum_divisors_prime_pow hp, geom_sum_succ]

private theorem odd_sigma_even_prime_power {p : ℕ} (hp : p.Prime) (ho : Odd p) (a : ℕ) :
    Odd (sigma (p ^ (2 * a))) := by
  have hone : Odd (1 : ℕ) := by decide
  induction a with
  | zero => simp [sigma]
  | succ a ih =>
    rw [show 2 * (a + 1) = 2 * a + 1 + 1 by omega, sigma_pow_succ hp, sigma_pow_succ hp]
    exact (((ho.mul ih).add_odd hone).mul_left p).add_odd hone

/-- The divisor sum of an odd square is odd. -/
theorem oddSumDivisorsSquare {x : ℕ} (hx : Odd x) : Odd (∑ d ∈ (x ^ 2).divisors, d) := by
  change Odd (sigma (x ^ 2))
  revert hx
  refine Nat.recOnPrimeCoprime (motive := fun y => Odd y → Odd (sigma (y ^ 2))) ?_ ?_ ?_ x
  · exact fun h => (Nat.not_odd_zero h).elim
  · intro p a hp
    cases a with
    | zero => simp [sigma]
    | succ a =>
      intro h
      have ho : Odd p := (Nat.odd_mul.mp (by simpa only [pow_succ] using h)).2
      rw [← pow_mul, Nat.mul_comm (a + 1)]
      exact odd_sigma_even_prime_power hp ho (a + 1)
  · intro a b _ _ hab ha hb ho
    obtain ⟨hoa, hob⟩ := Nat.odd_mul.mp ho
    rw [mul_pow, sigma_mul (hab.pow 2 2)]
    exact (ha hoa).mul (hb hob)

private theorem sigma_three_step (a : ℕ) : sigma (3 ^ (a + 1 + 1)) = 9 * sigma (3 ^ a) + 4 := by
  have hp : Nat.Prime 3 := by decide
  rw [sigma_pow_succ hp, sigma_pow_succ hp]
  ring

private theorem sigma_three_odd_power_mod_eight (a : ℕ) :
    sigma (3 ^ (2 * a + 1)) ≡ 4 * (a + 1) [MOD 8] := by
  induction a with
  | zero => decide
  | succ a ih =>
    rw [show 2 * (a + 1) + 1 = (2 * a + 1) + 1 + 1 by omega, sigma_three_step]
    have h : (9 : ℕ) ≡ 1 [MOD 8] := by decide
    simpa [Nat.mul_add, Nat.add_assoc] using (h.mul ih).add_right 4

private theorem five_dvd_sigma_three (b : ℕ) : 5 ∣ sigma (3 ^ (4 * b + 3)) := by
  induction b with
  | zero => decide
  | succ b ih =>
    rw [show 4 * (b + 1) + 3 = (4 * b + 3) + 1 + 1 + 1 + 1 by omega,
      sigma_three_step, sigma_three_step]
    have heq : 9 * (9 * sigma (3 ^ (4 * b + 3)) + 4) + 4 =
        81 * sigma (3 ^ (4 * b + 3)) + 40 := by ring
    rw [heq]
    exact dvd_add (ih.trans (Nat.dvd_mul_left _ _)) (by decide)

private theorem five_not_dvd_three_square_add_one (x : ℕ) : ¬ 5 ∣ 3 * x ^ 2 + 1 := by
  intro h
  have hmod := (((Nat.mod_modEq x 5).pow 2).mul_left 3).add_right 1
  have hzero := Nat.modEq_zero_iff_dvd.mpr h
  have hz := hmod.trans hzero
  have hr : x % 5 < 5 := Nat.mod_lt x (by decide)
  have hcases : x % 5 = 0 ∨ x % 5 = 1 ∨ x % 5 = 2 ∨ x % 5 = 3 ∨ x % 5 = 4 := by omega
  rcases hcases with hv | hv | hv | hv | hv <;> norm_num [hv, Nat.ModEq] at hz

/-- No three times an odd square has divisor-sum excess two. -/
theorem threeMulOddSquareNeExcessTwo {x : ℕ} (hx : Odd x) :
    (∑ d ∈ (3 * x ^ 2).divisors, d) ≠ 2 * (3 * x ^ 2) + 2 := by
  intro h
  have hp : Nat.Prime 3 := by decide
  let a := x.factorization 3
  let y := ordCompl[3] x
  have hy : Odd y := hx.of_dvd_nat (Nat.ordCompl_dvd x 3)
  have hcop : (3 : ℕ).Coprime y := Nat.coprime_ordCompl hp (by
    intro hx0
    exact Nat.not_odd_zero (hx0 ▸ hx))
  have hxy : 3 ^ a * y = x := Nat.ordProj_mul_ordCompl_eq_self x 3
  have hsplit : 3 * x ^ 2 = 3 ^ (2 * a + 1) * y ^ 2 := by
    rw [← hxy, mul_pow, ← pow_mul, Nat.mul_comm a 2, pow_succ' (3 : ℕ) (2 * a), mul_assoc]
  have hsig : sigma (3 * x ^ 2) = sigma (3 ^ (2 * a + 1)) * sigma (y ^ 2) := by
    rw [hsplit, sigma_mul (hcop.pow (2 * a + 1) 2)]
  change sigma (3 * x ^ 2) = _ at h
  have h8 : 8 ∣ sigma (3 ^ (2 * a + 1)) * sigma (y ^ 2) := by
    rw [← hsig, h]
    obtain ⟨z, rfl⟩ := hx
    exact ⟨3 * z ^ 2 + 3 * z + 1, by ring⟩
  have hodd : Odd (sigma (y ^ 2)) := oddSumDivisorsSquare hy
  have hcop2 : (2 : ℕ).Coprime (sigma (y ^ 2)) :=
    Nat.prime_two.coprime_iff_not_dvd.mpr fun hd => by
      have ht : Odd (2 : ℕ) := hodd.of_dvd_nat hd
      exact (by decide : ¬Odd (2 : ℕ)) ht
  have hcop8 : (8 : ℕ).Coprime (sigma (y ^ 2)) := hcop2.pow_left 3
  have hm := (sigma_three_odd_power_mod_eight a).symm.trans
    (Nat.modEq_zero_iff_dvd.mpr (hcop8.dvd_of_dvd_mul_right h8))
  have ha : Odd a := by
    have hd := Nat.modEq_zero_iff_dvd.mp hm
    obtain ⟨b, hb⟩ := hd
    refine Nat.odd_iff.mpr ?_
    omega
  obtain ⟨b, hb⟩ := ha
  have h5 : 5 ∣ sigma (3 * x ^ 2) := by
    rw [hsig, show 2 * a + 1 = 4 * b + 3 by omega]
    exact (five_dvd_sigma_three b).trans (Nat.dvd_mul_right _ _)
  rw [h, show 2 * (3 * x ^ 2) + 2 = 2 * (3 * x ^ 2 + 1) by ring] at h5
  have hprime : Nat.Prime 5 := by decide
  exact five_not_dvd_three_square_add_one x ((hprime.dvd_mul.mp h5).resolve_left (by decide))

end OddWeird
