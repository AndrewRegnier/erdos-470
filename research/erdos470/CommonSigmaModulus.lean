import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.Data.Nat.ModEq
import Mathlib.NumberTheory.ArithmeticFunction.Misc

namespace OddWeird

open ArithmeticFunction
open scoped ArithmeticFunction.sigma

private theorem modEq_one_of_prime_dvd {m d : ℕ} (hm : m ≠ 0)
    (h : ∀ q : ℕ, q.Prime → q ∣ m → q ≡ 1 [MOD d]) : m ≡ 1 [MOD d] := by
  revert hm h
  induction m using induction_on_primes with
  | zero => simp
  | one => exact fun _ _ => Nat.ModEq.rfl
  | prime_mul p m hp ih =>
    intro hm h
    have hpm := h p hp (dvd_mul_right p m)
    have hmm := ih (fun hzero => hm (by simp [hzero]))
      (fun q hq hqm => h q hq (hqm.trans (dvd_mul_left m p)))
    simpa using hpm.mul hmm

/-- A nonzero integer whose divisor-sum primes are all one modulo `d` has
divisor sum one modulo `d`. -/
theorem sigma_modEq_one_of_prime_support {n d : ℕ} (hn : n ≠ 0)
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) : σ 1 n ≡ 1 [MOD d] :=
  modEq_one_of_prime_dvd (sigma_eq_zero.not.mpr hn) h

private theorem prime_pow_succ_modEq_of_sigma {p a d : ℕ} (hp : p.Prime)
    (hs : σ 1 (p ^ a) ≡ 1 [MOD d]) : p ^ (a + 1) ≡ p [MOD d] := by
  have hp' : p - 1 + 1 = p := Nat.sub_add_cancel hp.one_lt.le
  have hgeom : σ 1 (p ^ a) * (p - 1) + 1 = p ^ (a + 1) := by
    rw [sigma_one_apply_prime_pow hp]
    simpa only [hp'] using geom_sum_mul_add (p - 1) (a + 1)
  simpa only [hgeom, one_mul, hp'] using (hs.mul_right (p - 1)).add_right 1

/-- An integer is idempotent modulo any `d` for which its divisor-sum
primes are all one modulo `d`. -/
theorem sq_modEq_self_of_sigma_prime_support {n d : ℕ}
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) : n ^ 2 ≡ n [MOD d] := by
  revert h
  refine Nat.recOnPosPrimePosCoprime (motive := fun m =>
    (∀ q : ℕ, q.Prime → q ∣ σ 1 m → q ≡ 1 [MOD d]) → m ^ 2 ≡ m [MOD d]) ?_ ?_ ?_ ?_ n
  · intro p a hp ha h
    obtain ⟨b, rfl⟩ := Nat.exists_eq_succ_of_ne_zero ha.ne'
    have hs := sigma_modEq_one_of_prime_support (pow_ne_zero _ hp.ne_zero) h
    have hm := (prime_pow_succ_modEq_of_sigma hp hs).mul_right (p ^ b)
    rw [← pow_mul, show (b + 1) * 2 = (b + 1 + 1) + b by omega, pow_add, pow_succ' p b]
    exact hm
  · intro _
    simp only [zero_pow (by decide : (2 : ℕ) ≠ 0), Nat.ModEq.rfl]
  · intro _
    simp only [one_pow, Nat.ModEq.rfl]
  · intro a b _ _ hab ha hb h
    rw [isMultiplicative_sigma.map_mul_of_coprime hab] at h
    have hna := ha (fun q hq hd => h q hq (hd.trans (dvd_mul_right _ _)))
    have hnb := hb (fun q hq hd => h q hq (hd.trans (dvd_mul_left _ _)))
    rw [mul_pow]
    exact hna.mul hnb

/-- A prime dividing `n` can divide a common modulus of its divisor-sum
primes only to the first power. -/
theorem prime_sq_not_dvd_sigma_support_modulus {n d p : ℕ} (hn : n ≠ 0)
    (hp : p.Prime) (hpn : p ∣ n)
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) : ¬p ^ 2 ∣ d := by
  intro hd
  let a := n.factorization p
  let m := ordCompl[p] n
  have ha : 0 < a := hp.factorization_pos_of_dvd hn hpn
  have hprod : p ^ a * m = n := Nat.ordProj_mul_ordCompl_eq_self n p
  have hcop : p.Coprime m := Nat.coprime_ordCompl hp hn
  have hdiv : σ 1 (p ^ a) ∣ σ 1 n := by
    rw [← hprod, isMultiplicative_sigma.map_mul_of_coprime (hcop.pow_left a)]
    exact dvd_mul_right _ _
  have hs := sigma_modEq_one_of_prime_support (pow_ne_zero a hp.ne_zero)
    (fun q hq hqdiv => (h q hq (hqdiv.trans hdiv)).of_dvd hd)
  have hz : p ^ (a + 1) ≡ 0 [MOD p ^ 2] :=
    Nat.modEq_zero_iff_dvd.mpr (pow_dvd_pow p (by omega))
  have hbad : p ^ 2 ∣ p :=
    Nat.modEq_zero_iff_dvd.mp ((prime_pow_succ_modEq_of_sigma hp hs).symm.trans hz)
  have hlt : p < p ^ 2 := by
    simpa only [mul_one, pow_two] using Nat.mul_lt_mul_of_pos_left hp.one_lt hp.pos
  exact hlt.not_ge (Nat.le_of_dvd hp.pos hbad)

/-- If `n` is coprime to the modulus shared by all divisor-sum primes, both
`n` and its divisor sum are one modulo that modulus. -/
theorem modEq_one_and_sigma_modEq_one_of_prime_support {n d : ℕ} (hcop : n.Coprime d)
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) :
    n ≡ 1 [MOD d] ∧ σ 1 n ≡ 1 [MOD d] := by
  by_cases hn : n = 0
  · subst n
    have hd : d = 1 := by simpa using hcop
    subst d
    exact ⟨Nat.modEq_one, Nat.modEq_one⟩
  · refine ⟨Nat.ModEq.cancel_left_of_coprime hcop.symm ?_, sigma_modEq_one_of_prime_support hn h⟩
    simpa only [pow_two, mul_one] using sq_modEq_self_of_sigma_prime_support h

private theorem sigma_affine_modEq_zero {n d a k : ℕ} (heq : σ 1 n = a * n + k + 1)
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) : a * n + k ≡ 0 [MOD d] := by
  have hn : n ≠ 0 := by
    rintro rfl
    simp at heq
  have hs := sigma_modEq_one_of_prime_support hn h
  rw [heq] at hs
  exact Nat.ModEq.add_right_cancel' 1 (by simpa only [zero_add] using hs)

/-- Every common modulus of the divisor-sum primes of an affine divisor sum
`a * n + k + 1` divides `k * (a + k)`. -/
theorem dvd_mul_of_sigma_affine_prime_support {n d a k : ℕ}
    (heq : σ 1 n = a * n + k + 1)
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) : d ∣ k * (a + k) := by
  have hzero := sigma_affine_modEq_zero heq h
  have hidem := sq_modEq_self_of_sigma_prime_support h
  have hmul : a * n * (a * n + k) ≡ a * n * (a + k) [MOD d] := by
    rw [Nat.mul_add, Nat.mul_add]
    apply Nat.ModEq.add_right _
    rw [show a * n * (a * n) = (a * a) * (n * n) by ac_rfl,
      show a * n * a = (a * a) * n by ac_rfl]
    exact (by simpa only [pow_two] using hidem : n * n ≡ n [MOD d]).mul_left _
  have hleft : a * n * (a + k) ≡ 0 [MOD d] :=
    hmul.symm.trans (by simpa only [mul_zero] using hzero.mul_left (a * n))
  have hsum : a * n * (a + k) + k * (a + k) ≡ 0 + 0 [MOD d] := by
    simpa only [Nat.add_mul, zero_mul, zero_add] using hzero.mul_right (a + k)
  exact Nat.modEq_zero_iff_dvd.mp (hleft.add_left_cancel hsum)

/-- For an affine divisor sum `a * n + k + 1`, coprimality of `n` and `k`
forces every common modulus of the divisor-sum primes to divide `a + k`. -/
theorem coprime_and_dvd_of_sigma_affine_prime_support {n d a k : ℕ} (hcop : n.Coprime k)
    (heq : σ 1 n = a * n + k + 1)
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) : n.Coprime d ∧ d ∣ a + k := by
  have hzero := sigma_affine_modEq_zero heq h
  have hc : n.Coprime d := by
    apply Nat.Coprime.of_dvd_right (Nat.modEq_zero_iff_dvd.mp hzero)
    simpa using hcop
  have hnm := (modEq_one_and_sigma_modEq_one_of_prime_support hc h).1
  refine ⟨hc, Nat.modEq_zero_iff_dvd.mp ?_⟩
  exact (by simpa only [mul_one] using (hnm.mul_left a).add_right k :
    a * n + k ≡ a + k [MOD d]).symm.trans hzero

/-- For odd `n` with divisor-sum excess three, every modulus for which all
divisor-sum primes are one modulo that modulus divides four. -/
theorem sigma_excess_three_support_modulus_dvd_four {n d : ℕ} (ho : Odd n)
    (heq : σ 1 n = 2 * n + 3)
    (h : ∀ q : ℕ, q.Prime → q ∣ σ 1 n → q ≡ 1 [MOD d]) : n.Coprime d ∧ d ∣ 4 :=
  coprime_and_dvd_of_sigma_affine_prime_support (Nat.coprime_two_right.mpr ho) heq h

end OddWeird
