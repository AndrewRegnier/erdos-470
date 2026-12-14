import Mathlib.NumberTheory.ArithmeticFunction.Misc

namespace OddWeird

/-- In a product of half-excess h, all odd tail primes above h are
coprime to the full divisor sum. No primitivity assumption is required. -/
theorem coprimeDivisorSumOfLargeTail {m k h : ℕ} (hk : Odd k) (hh : 0 < h)
    (he : (∑ d ∈ (m*k).divisors, d) = 2*(m*k) + 2*h)
    (hlarge : ∀ p : ℕ, p.Prime → p ∣ k → h < p) :
    k.Coprime (∑ d ∈ (m*k).divisors, d) := by
  apply Nat.coprime_of_dvd
  intro p hp hpk hd
  rw [he] at hd
  have hprod : p ∣ 2*(m*k) := dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hpk m) 2
  have hhalf := hp.dvd_mul.mp ((Nat.dvd_add_iff_right hprod).mpr hd)
  rcases hhalf with htwo | hdiv
  · have h2 : p = 2 := (Nat.dvd_prime Nat.prime_two).mp htwo |>.resolve_left hp.ne_one
    subst p
    exact (Nat.not_even_iff_odd.mpr hk) (even_iff_two_dvd.mpr hpk)
  · exact (hlarge p hp hpk).not_ge (Nat.le_of_dvd hh hdiv)

/-- Multiplicativity passes the exclusion to the tail's own divisor sum. -/
theorem coprimeSelfDivisorSumOfLargeTail {m k h : ℕ} (hc : m.Coprime k) (hk : Odd k)
    (hh : 0 < h) (he : (∑ d ∈ (m*k).divisors, d) = 2*(m*k) + 2*h)
    (hlarge : ∀ p : ℕ, p.Prime → p ∣ k → h < p) :
    k.Coprime (∑ d ∈ k.divisors, d) := by
  have ht := coprimeDivisorSumOfLargeTail hk hh he hlarge
  rw [hc.sum_divisors_mul] at ht
  exact Nat.Coprime.of_dvd dvd_rfl (dvd_mul_left _ _) ht

end OddWeird
