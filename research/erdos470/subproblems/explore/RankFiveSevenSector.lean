import PrimeFloor
import NineDivisor

namespace OddWeirdSubproblems

/-- The rank-four and rank-five boxes rooted at 3 and 7 cover the
coprime-to-five sector with 63 dividing the input. -/
theorem primitiveAbundant_63_not_five_throughFive
    (rankFour : (⟨[⟨3, 2, false⟩, ⟨7, 1, false⟩], 9, 2⟩ : Box).Closed)
    (rankFive : (⟨[⟨3, 2, false⟩, ⟨7, 1, false⟩], 9, 3⟩ : Box).Closed)
    {n : ℕ} (ho : Odd n) (ha : n.Abundant)
    (hlo : 4 ≤ n.primeFactors.card) (hhi : n.primeFactors.card ≤ 5)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (h63 : 63 ∣ n) (h5 : ¬ 5 ∣ n) :
    n.Pseudoperfect := by
  by_contra hnp
  have h3 := (by decide : 3 ∣ 63).trans h63
  have h7 := (by decide : 7 ∣ 63).trans h63
  obtain ⟨ys, heq, _⟩ := primeCoordinates_three ho h3
  have ho' := primeCoordinates_pairwise n
  rw [heq, List.pairwise_cons] at ho'
  have hlocal (x : ℕ × ℕ) (hx : x ∈ ys) : x.1.Prime ∧ Odd x.1 ∧ 0 < x.2 := by
    have hm : x ∈ primeCoordinates n := heq.symm ▸ List.mem_cons_of_mem _ hx
    have hp := primeCoordinates_prime_pos hm
    exact ⟨hp.1, primeCoordinates_odd ho hm, hp.2⟩
  have ht : TailFits 7 ys := by
    apply tailFits_of_sorted (by decide) _ hlocal ho'.2
    intro x hx
    have hm : x ∈ primeCoordinates n := heq.symm ▸ List.mem_cons_of_mem _ hx
    have hnot : x.1 ≠ 5 := fun e => h5 (e ▸ Nat.dvd_of_mem_primeFactors (mem_primeCoordinates.mp hm).1)
    have hlt := ho'.1 x hx
    obtain ⟨i, hi⟩ := (hlocal x hx).2.1
    change 3 < x.1 at hlt
    omega
  have hmem7 : (7, n.factorization 7) ∈ ys := by
    have hm := mem_primeCoordinates.mpr
      ⟨Nat.mem_primeFactors.mpr ⟨(by decide : Nat.Prime 7), h7, ho.pos.ne'⟩, rfl⟩
    rw [heq, List.mem_cons] at hm
    exact hm.resolve_left (by simp)
  cases ys with
  | nil => simp at hmem7
  | cons y rest =>
    obtain ⟨q, b⟩ := y
    obtain ⟨h7q, _, hq, _, hb, htail⟩ := ht
    have hy : q = 7 := by
      rcases List.mem_cons.mp hmem7 with he | hm
      · exact (congrArg Prod.fst he).symm
      · have hlt := (List.pairwise_cons.mp ho'.2).1 _ hm
        change q < 7 at hlt
        omega
    subst q
    have ha3 := (Nat.prime_three.pow_dvd_iff_le_factorization ho.pos.ne').mp
      ((by decide : 3 ^ 2 ∣ 63).trans h63)
    have hf3 : Slot.Fits ⟨3, 2, false⟩ (3, n.factorization 3) :=
      ⟨Nat.prime_three, rfl, ha3, by simp⟩
    have hf7 : Slot.Fits ⟨7, 1, false⟩ (7, b) :=
      ⟨hq, rfl, hb, by simp⟩
    let fs : Coordinates := [(3, n.factorization 3), (7, b)]
    have he : primeCoordinates n = fs ++ rest := heq
    have hnum : number (fs ++ rest) = n := by
      rw [← he]
      exact primeCoordinates_prod ho.pos.ne'
    have hcoords : PrimeCoordinates (fs ++ rest) := by
      rw [← he]
      exact ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise n⟩
    have hlen := primeCoordinates_length n
    rw [heq] at hlen
    simp only [List.length_cons] at hlen
    have hclose : (⟨[⟨3, 2, false⟩, ⟨7, 1, false⟩], 9, rest.length⟩ : Box).Closed := by
      obtain h | h : rest.length = 2 ∨ rest.length = 3 := by omega
      · exact h.symm ▸ rankFour
      · exact h.symm ▸ rankFive
    exact hclose fs rest ⟨.cons hf3 (.cons hf7 .nil), htail, rfl⟩ hcoords
      (hnum.symm ▸ (show n.Weird from ⟨ha, hnp⟩)) (hnum.symm ▸ hproper)

end OddWeirdSubproblems
