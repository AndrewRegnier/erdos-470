import SearchRules
import PrimeCoordinates
import PrimitiveDivisor
import CoprimeThree

namespace OddWeirdSubproblems

theorem noPrimitiveWeird_three_of_coordinate_cover {n lower : ℕ} {fixed : Bool}
    (roots : ∀ r, r + 1 = n.primeFactors.card → (⟨[⟨3, lower, fixed⟩], 5, r⟩ : Box).Closed)
    (ho : Odd n) (hw : n.Weird)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (h3 : 3 ∣ n)
    (hval : lower ≤ n.factorization 3) (hfixed : fixed = true → lower = n.factorization 3) :
    False := by
  obtain ⟨ys, hys, hmin⟩ := primeCoordinates_three ho h3
  let xs : Coordinates := [(3, n.factorization 3)]
  have hcat : primeCoordinates n = xs ++ ys := hys
  have hn : number (xs ++ ys) = n := by
    rw [← hcat]
    exact primeCoordinates_prod ho.pos.ne'
  have hpw : (xs ++ ys).Pairwise (fun x y => x.1 < y.1) := hcat ▸ primeCoordinates_pairwise n
  have hprime (x : ℕ × ℕ) (hx : x ∈ xs ++ ys) : x.1.Prime ∧ 0 < x.2 :=
    primeCoordinates_prime_pos (hcat.symm ▸ hx)
  have hlen := primeCoordinates_length n
  rw [hcat] at hlen
  simp only [xs, List.cons_append, List.nil_append, List.length_cons] at hlen
  have ht : TailFits 5 ys := by
    apply tailFits_of_sorted (by decide : 2 < 5) hmin _
      (List.pairwise_append.mp hpw).2.1
    intro x hx
    have hxmem : x ∈ xs ++ ys := List.mem_append_right _ hx
    exact ⟨(hprime x hxmem).1, primeCoordinates_odd ho (hcat.symm ▸ hxmem),
      (hprime x hxmem).2⟩
  have hfit : List.Forall₂ Slot.Fits [⟨3, lower, fixed⟩] xs :=
    .cons ⟨show Nat.Prime 3 by decide, rfl, hval, hfixed⟩ .nil
  exact roots ys.length hlen xs ys ⟨hfit, ht, rfl⟩ ⟨fun x hx => (hprime x hx).1, hpw⟩
    (hn.symm ▸ hw) (hn.symm ▸ hproper)

theorem noPrimitiveWeird_three_of_coordinate_roots {k lower : ℕ} {fixed : Bool}
    (roots : ∀ r ≤ k, (⟨[⟨3, lower, fixed⟩], 5, r⟩ : Box).Closed)
    {n : ℕ} (ho : Odd n) (hw : n.Weird) (hc : n.primeFactors.card ≤ k + 1)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (h3 : 3 ∣ n)
    (hval : lower ≤ n.factorization 3) (hfixed : fixed = true → lower = n.factorization 3) :
    False :=
  noPrimitiveWeird_three_of_coordinate_cover
    (fun r hr => roots r (by omega)) ho hw hproper h3 hval hfixed

theorem noPrimitiveWeird_nine_of_roots {k : ℕ}
    (roots : ∀ r ≤ k, (⟨[⟨3, 2, false⟩], 5, r⟩ : Box).Closed)
    {n : ℕ} (ho : Odd n) (hw : n.Weird) (hc : n.primeFactors.card ≤ k + 1)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (h9 : 9 ∣ n) : False := by
  have h3 : 3 ∣ n := (by decide : 3 ∣ 9).trans h9
  have hval : 2 ≤ n.factorization 3 :=
    ((by decide : Nat.Prime 3).pow_dvd_iff_le_factorization ho.pos.ne').mp h9
  exact noPrimitiveWeird_three_of_coordinate_roots roots ho hw hc hproper h3 hval (by simp)

theorem atLeastSix_of_threeRoots
    (one : ∀ r ≤ 4, (⟨[⟨3, 1, true⟩], 5, r⟩ : Box).Closed)
    (high : ∀ r ≤ 4, (⟨[⟨3, 2, false⟩], 5, r⟩ : Box).Closed) :
    ∀ n : ℕ, Odd n → n.Weird → 6 ≤ {p : ℕ | p ∈ n.divisors ∧ p.Prime}.ncard := by
  apply atLeastSixOfPrimitive
  intro n ho ha hc hproper
  by_contra hpp
  have h3 : 3 ∣ n := by
    by_contra h
    exact (not_lt_of_gt ha)
      (OddWeird.deficient_of_odd_of_primeFactors_card_le_five_of_not_three_dvd ho hc h)
  have hprime : Nat.Prime 3 := by decide
  have hpositive := hprime.factorization_pos_of_dvd ho.pos.ne' h3
  by_cases h9 : 2 ≤ n.factorization 3
  · exact noPrimitiveWeird_three_of_coordinate_roots high ho ⟨ha, hpp⟩ hc hproper h3 h9
      (by simp)
  · exact noPrimitiveWeird_three_of_coordinate_roots one ho ⟨ha, hpp⟩ hc hproper h3
      (by omega) (by omega)

end OddWeirdSubproblems
