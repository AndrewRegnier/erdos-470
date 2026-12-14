import Mathlib.NumberTheory.ArithmeticFunction.Misc

namespace OddWeird

/-- A linear divisor-sum equation restricts every divisor of the divisor sum
to a square-residue test determined by the square class of the input. -/
theorem affineSigmaSquareResidue {A B t b z d : ℕ}
    (he : A * (∑ i ∈ (b*z^2).divisors, i) = B*(b*z^2)+t)
    (hd : d ∣ ∑ i ∈ (b*z^2).divisors, i) :
    d ∣ (B*b*z)^2+B*b*t := by
  obtain ⟨u, hu⟩ := hd
  refine ⟨B*b*A*u, ?_⟩
  calc
    (B*b*z)^2+B*b*t = B*b*(B*(b*z^2)+t) := by ring
    _ = B*b*(A*(d*u)) := by rw [← he, hu]
    _ = d*(B*b*A*u) := by ring

/-- A prime to an odd exact exponent puts its successor in the same
square-residue test, including when the exponent is greater than one. -/
theorem affineSigmaOddPowerSquareResidue {A B t b z p u j : ℕ}
    (hp : p.Prime) (hc : u.Coprime p) (hk : b*z^2 = u*p^(2*j+1))
    (he : A * (∑ i ∈ (b*z^2).divisors, i) = B*(b*z^2)+t) :
    p+1 ∣ (B*b*z)^2+B*b*t := by
  apply affineSigmaSquareResidue he
  rw [hk, (hc.pow_right _).sum_divisors_mul]
  apply dvd_mul_of_dvd_right
  rw [Nat.sum_divisors_prime_pow hp]
  clear hk
  induction j with
  | zero => simp [Finset.sum_range_succ, add_comm]
  | succ j ih =>
    rw [show 2*(j+1)+1+1 = (2*j+1+1)+1+1 by omega,
      Finset.sum_range_succ, Finset.sum_range_succ]
    rw [add_assoc, pow_succ p (2*j+1+1), ← mul_one_add]
    simpa [add_comm 1 p] using dvd_add ih (dvd_mul_left (p+1) (p^(2*j+1+1)))

end OddWeird
