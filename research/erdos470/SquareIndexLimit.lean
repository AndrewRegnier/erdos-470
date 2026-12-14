import SquareClass

/-! Parity excludes index two for odd squares with saturated odd-prime factors. -/

namespace OddWeird

/-- A product of fractions with odd numerators differs from two after cross-multiplication. -/
theorem oddNumeratorProduct_ne_two {ι : Type*} {N D : ℕ}
    (s : Finset ι) (numerator denominator : ι → ℕ) (hN : Odd N)
    (hnum : ∀ i ∈ s, Odd (numerator i)) :
    N * (∏ i ∈ s, numerator i) ≠ 2 * D * (∏ i ∈ s, denominator i) := by
  have hprod : Odd (∏ i ∈ s, numerator i) :=
    Finset.prod_induction numerator Odd (fun _ _ ha hb => ha.mul hb) odd_one hnum
  have heven : Even (2 * D * (∏ i ∈ s, denominator i)) :=
    (even_two.mul_right D).mul_right _
  intro heq
  exact (Nat.not_even_iff_odd.mpr (hN.mul hprod)) (heq.symm ▸ heven)

/-- Multiplying the index of an odd square by saturated odd-prime factors
cannot give two. -/
theorem oddSquareSaturatedIndexNeTwo {x : ℕ} (hx : Odd x) (s : Finset ℕ)
    (hs : ∀ p ∈ s, Odd p) :
    (∑ d ∈ (x ^ 2).divisors, d) * (∏ p ∈ s, p) ≠
      2 * x ^ 2 * (∏ p ∈ s, (p - 1)) :=
  oddNumeratorProduct_ne_two (D := x ^ 2) s (fun p => p) (· - 1)
    (oddSumDivisorsSquare hx) hs

end OddWeird
