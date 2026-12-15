import Multi

namespace Cancel224

/-- A nonzero square in a field, including a prime residue field. -/
def Good {K : Type*} [Field K] (x : K) : Prop := ∃ y : K, y ≠ 0 ∧ y^2 = x

/-- Two locally represented values with the same multiplier give
a nonzero square for the product, with no size bound on that multiplier. -/
theorem cancelCommon {K : Type*} [Field K] {c x y : K}
    (hx : Good (c*x)) (hy : Good (c*y)) : Good (x*y) := by
  obtain ⟨a, ha, ax⟩ := hx
  obtain ⟨b, hb, by'⟩ := hy
  have hc : c ≠ 0 := by
    intro h
    exact pow_ne_zero 2 ha (ax.trans (by rw [h, zero_mul]))
  refine ⟨a*b/c, div_ne_zero (mul_ne_zero ha hb) hc, ?_⟩
  rw [div_pow, mul_pow, ax, by']
  exact (div_eq_iff (pow_ne_zero 2 hc)).2 (by ring)

/-- A failed local product test must be charged to one of the two excesses.
A zero residue is included among the failures. -/
theorem forbidden {K : Type*} [Field K] (L x y : K)
    (bad : ¬Good (x*y)) : ¬Good (-2*L*x) ∨ ¬Good (-2*L*y) := by
  by_cases h : Good (-2*L*x)
  · exact Or.inr (fun h' => bad (cancelCommon h h'))
  · exact Or.inl h

end Cancel224
