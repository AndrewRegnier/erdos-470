import HigherPowerOddPart
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace OddWeird

/-- The product of the full prime powers of exponent at least two in an odd integer
is at most the cube of the odd part of its divisor sum. -/
theorem higherPowerProduct_le_oddPart_cube {n B t : ℕ} (hn : 0 < n) (ho : Odd n)
    (ht : Odd t) (hs : (∑ d ∈ n.divisors, d) = 2^B * t) :
    (∏ p ∈ n.primeFactors.filter (fun p => 2 ≤ n.factorization p), p ^ n.factorization p)
      ≤ t^3 := by
  classical
  let localSum (p : ℕ) := ∑ i ∈ Finset.range (n.factorization p + 1), p^i
  have hlocalPos (p : ℕ) : localSum p ≠ 0 := by
    have hzero : 0 ∈ Finset.range (n.factorization p + 1) :=
      Finset.mem_range.mpr (Nat.zero_lt_succ _)
    have h := Finset.single_le_sum (f := fun i : ℕ => p^i) (fun _ _ => Nat.zero_le _) hzero
    rw [pow_zero] at h
    exact (Nat.zero_lt_one.trans_le h).ne'
  choose v c hc hlocal using fun p => Nat.exists_eq_two_pow_mul_odd (hlocalPos p)
  have hfactor : (∑ d ∈ n.divisors, d) = ∏ p ∈ n.primeFactors, localSum p := by
    rw [← ArithmeticFunction.sigma_one_apply]
    simpa only [localSum, Nat.mul_one] using
      ArithmeticFunction.sigma_eq_prod_primeFactors_sum_range_factorization_pow_mul (k := 1) hn.ne'
  have hwhole : (∏ p ∈ n.primeFactors, c p) ∣ ∑ d ∈ n.divisors, d := by
    rw [hfactor]
    exact Finset.prod_dvd_prod_of_dvd _ _ fun p _ => hlocal p ▸ dvd_mul_left _ _
  let s := n.primeFactors.filter (fun p => 2 ≤ n.factorization p)
  have hsubset : s ⊆ n.primeFactors := Finset.filter_subset _ _
  have hodd : Odd (∏ p ∈ s, c p) :=
    Finset.prod_induction c Odd (fun _ _ ha hb => ha.mul hb) odd_one (fun p _ => hc p)
  have hdiv : (∏ p ∈ s, c p) ∣ (2^B * t) :=
    hs ▸ (Finset.prod_dvd_prod_of_subset s n.primeFactors c hsubset).trans hwhole
  have hdivt := (hodd.coprime_two_right.pow_right B).dvd_of_dvd_mul_left hdiv
  have htpos : 0 < t := by obtain ⟨k, hk⟩ := ht; omega
  calc
    (∏ p ∈ s, p ^ n.factorization p) ≤ ∏ p ∈ s, (c p)^3 := by
      refine Finset.prod_le_prod (fun _ _ => Nat.zero_le _) fun p hp => ?_
      have hp' := Finset.mem_filter.mp hp
      have hprime := Nat.prime_of_mem_primeFactors hp'.1
      have hoddp := ho.of_dvd_nat (Nat.dvd_of_mem_primeFactors hp'.1)
      apply primePower_le_oddPart_divisorSum_cube hprime hoddp hp'.2 (hc p)
      rw [Nat.sum_divisors_prime_pow hprime]
      exact hlocal p
    _ = (∏ p ∈ s, c p)^3 := Finset.prod_pow s 3 c
    _ ≤ t^3 := Nat.pow_le_pow_left (Nat.le_of_dvd htpos hdivt) 3

end OddWeird
