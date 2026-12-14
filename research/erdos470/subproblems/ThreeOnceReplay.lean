import Mathlib.Tactic.IntervalCases
import ThreeOnceCertificate
import PrimeCoordinates

namespace OddWeirdSubproblems

def threeOnceRoot (r : ℕ) : Box :=
  ⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, r⟩

theorem threeOnceRoot_closed (r : ℕ) (hr : r ≤ 3) : (threeOnceRoot r).Closed := by
  interval_cases r
  · exact threeOnceComputed0
  · exact threeOnceComputed1
  · exact threeOnceComputed2
  · exact threeOnceComputed3

theorem noPrimitiveWeird_threeOnce_five {n : ℕ} (hodd : Odd n) (hw : n.Weird)
    (hcard : n.primeFactors.card ≤ 5) (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (hthree : n.factorization 3 = 1) (hfive : 5 ∣ n) : False := by
  obtain ⟨ys, hys, hpos, hlarge⟩ := primeCoordinates_three_one_five hodd hthree hfive
  let xs : Coordinates := [(3, 1), (5, n.factorization 5)]
  have hcat : primeCoordinates n = xs ++ ys := hys
  have hcard' := primeCoordinates_length n
  rw [hcat] at hcard'
  simp only [xs, List.cons_append, List.nil_append, List.length_cons] at hcard'
  have hr : ys.length ≤ 3 := by omega
  have hprime (x : ℕ × ℕ) (hx : x ∈ xs ++ ys) : x.1.Prime ∧ 0 < x.2 :=
    primeCoordinates_prime_pos (hcat.symm ▸ hx)
  have hpw : (xs ++ ys).Pairwise (fun x y => x.1 < y.1) :=
    hcat ▸ primeCoordinates_pairwise n
  have hm : (threeOnceRoot ys.length).Matches xs ys := by
    refine ⟨.cons ⟨by decide, rfl, by decide, by simp⟩
      (.cons ⟨show Nat.Prime 5 by decide, rfl, hpos, by simp⟩ .nil), ?_, rfl⟩
    apply tailFits_of_sorted (by decide : 2 < 7) hlarge _
      (List.pairwise_append.mp hpw).2.1
    intro x hx
    have hxmem : x ∈ xs ++ ys := List.mem_append_right _ hx
    exact ⟨(hprime x hxmem).1, primeCoordinates_odd hodd (hcat.symm ▸ hxmem),
      (hprime x hxmem).2⟩
  have heq : number (xs ++ ys) = n := by
    rw [← hcat]
    exact primeCoordinates_prod hodd.pos.ne'
  exact threeOnceRoot_closed ys.length hr xs ys hm ⟨fun x hx => (hprime x hx).1, hpw⟩
    (heq.symm ▸ hw) (heq.symm ▸ hproper)

/-- The first branch of the accepted Left to Solve R2 reduction. -/
theorem primitiveAbundant_fifteen_not_nine (n : ℕ) (hodd : Odd n)
    (hab : n.Abundant) (hcard : n.primeFactors.card ≤ 5)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (h15 : 15 ∣ n) (h9 : ¬ 9 ∣ n) : n.Pseudoperfect := by
  by_contra hnp
  have hp : Nat.Prime 3 := by decide
  have hlo := hp.factorization_pos_of_dvd hodd.pos.ne' ((by decide : 3 ∣ 15).trans h15)
  have hhi : ¬ 2 ≤ n.factorization 3 :=
    fun h => h9 ((hp.pow_dvd_iff_le_factorization hodd.pos.ne').mpr h)
  exact noPrimitiveWeird_threeOnce_five hodd ⟨hab, hnp⟩ hcard hproper (by omega)
    ((by decide : 5 ∣ 15).trans h15)

end OddWeirdSubproblems
