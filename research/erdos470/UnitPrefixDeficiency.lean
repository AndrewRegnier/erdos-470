import SquareSuccessorSemiprime

namespace OddWeird

/-- A unit normalized deficiency forces the odd cofactor to be a square
root of the inverse of twice the normalized core, modulo its divisor sum. -/
theorem unitPrefixSquareCongruence {F A t k : ℕ} (ht : Odd t) (hk : k ∣ A)
    (h : A*(∑ d ∈ t.divisors, d)+1 = 2*F*t) :
    ∃ x : ℕ, t=x*x ∧ (2*(F : ZMod k))*(x : ZMod k)^2=1 := by
  have ho : Odd (A * ∑ d ∈ t.divisors, d) := by
    refine ⟨F*t-1, ?_⟩
    rw [Nat.mul_assoc] at h
    omega
  obtain ⟨x,hx⟩ := isSquareOfOddDivisorSum ht (Nat.odd_mul.mp ho).2
  refine ⟨x,hx,?_⟩
  have hc := congrArg (fun n : ℕ => (n : ZMod k)) h
  have hA := (ZMod.natCast_eq_zero_iff A k).mpr hk
  rw [hx] at hc
  push_cast at hc
  simpa [hA,pow_two,mul_assoc] using hc.symm

/-- The square core 195² has normalized parameters F=975 and A=1891.
Its unit-deficiency equation fails already modulo the divisor 61 of A. -/
theorem noUnitPrefix195Square {t : ℕ} (ht : Odd t) :
    1891*(∑ d ∈ t.divisors, d)+1 ≠ 2*975*t := by
  intro h
  obtain ⟨x,_,hx⟩ := unitPrefixSquareCongruence (k:=61) ht (by decide) h
  have hnone : ∀ z : ZMod 61, (2*975 : ZMod 61)*z^2 ≠ 1 := by decide
  exact hnone x hx

end OddWeird
