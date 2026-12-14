import NineDivisor

/-! Interpret an exact five-prime root with a specified exponent at three. -/

namespace OddWeirdSubproblems

theorem primitiveAbundant_five_pseudoperfect_of_three_root {n a : ℕ} {fixed : Bool}
    (root : (⟨[⟨3, a, fixed⟩], 5, 4⟩ : Box).Closed)
    (ho : Odd n) (ha : n.Abundant) (hc : n.primeFactors.card = 5)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (ha2 : 2 ≤ a) (hval : a ≤ n.factorization 3)
    (hfixed : fixed = true → a = n.factorization 3) : n.Pseudoperfect := by
  by_contra hpp
  have hpow : (3 : ℕ) ^ a ∣ n :=
    (Nat.prime_three.pow_dvd_iff_le_factorization ho.pos.ne').mpr hval
  have hthree : 3 ∣ n := (dvd_pow_self 3 (by omega : a ≠ 0)).trans hpow
  apply noPrimitiveWeird_three_of_coordinate_cover _ ho ⟨ha, hpp⟩ hproper hthree hval hfixed
  intro r hr
  have heq : r = 4 := by omega
  subst r
  exact root

end OddWeirdSubproblems
