import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Data.Nat.Factorization.Basic

namespace OddWeird

/-- A prime successor that is a proper perfect power must be a power of two. -/
theorem primeSuccessor_eq_two_pow_of_eq_pow {p b k : ℕ} (hp : p.Prime)
    (hk : 1 < k) (h : p + 1 = b ^ k) : p + 1 = 2 ^ k := by
  have hb : 1 < b := by
    by_contra hnot
    have hsmall : b = 0 ∨ b = 1 := by omega
    rcases hsmall with rfl | rfl
    · simp [Nat.ne_of_gt (show 0 < k by omega)] at h
    · simp at h
      have := hp.two_le
      omega
  have hdiv : b - 1 ∣ p := by
    rw [show p = b ^ k - 1 by omega, ← geom_sum_mul_of_one_le hb.le]
    exact dvd_mul_left _ _
  rcases (Nat.dvd_prime hp).mp hdiv with htwo | heq
  · have hb' : b = 2 := by omega
    simpa only [hb'] using h
  · have hlt : b ^ 1 < b ^ k := Nat.pow_lt_pow_right hb hk
    simp only [pow_one] at hlt
    omega

/-- A non-Mersenne prime successor has no perfect-power representation with
exponent larger than one. -/
theorem nonMersennePrimeSuccessor_exponent_eq_one {p b k : ℕ} (hp : p.Prime)
    (hpm : ∀ j : ℕ, p + 1 ≠ 2 ^ j) (hk : 0 < k) (h : p + 1 = b ^ k) : k = 1 := by
  by_contra hne
  exact hpm k (primeSuccessor_eq_two_pow_of_eq_pow hp (by omega) h)

/-- Two non-Mersenne prime successors with a common positive power have the same
prime predecessor. -/
theorem nonMersennePrime_eq_of_successor_pow_eq {p r k l : ℕ} (hp : p.Prime)
    (hr : r.Prime) (hpm : ∀ j : ℕ, p + 1 ≠ 2 ^ j) (hrm : ∀ j : ℕ, r + 1 ≠ 2 ^ j)
    (hk : 0 < k) (hl : 0 < l) (h : (p + 1) ^ k = (r + 1) ^ l) : p = r := by
  obtain ⟨b, hp', hr'⟩ := Nat.exists_eq_pow_of_pow_eq_pow (Or.inl hk.ne') h
  have hg := Nat.gcd_pos_of_pos_left l hk
  have hkp := Nat.div_pos (Nat.gcd_le_left l hk) hg
  have hlp := Nat.div_pos (Nat.gcd_le_right k hl) hg
  rw [nonMersennePrimeSuccessor_exponent_eq_one hp hpm hlp hp', pow_one] at hp'
  rw [nonMersennePrimeSuccessor_exponent_eq_one hr hrm hkp hr', pow_one] at hr'
  omega

end OddWeird
