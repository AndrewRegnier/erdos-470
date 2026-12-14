import NineDivisor

namespace OddWeirdSubproblems

/-- The ordered factorization of an odd multiple of 63 coprime to five
starts with three and seven. -/
theorem primeCoordinates_three_seven {n : ℕ} (ho : Odd n) (h3 : 3 ∣ n)
    (h7 : 7 ∣ n) (hn5 : ¬ 5 ∣ n) :
    ∃ ys, primeCoordinates n = (3, n.factorization 3) :: (7, n.factorization 7) :: ys := by
  obtain ⟨zs, hz, hlo⟩ := primeCoordinates_three ho h3
  have hp7 : Nat.Prime 7 := by decide
  have hmem : (7, n.factorization 7) ∈ primeCoordinates n :=
    mem_primeCoordinates.mpr ⟨Nat.mem_primeFactors.mpr ⟨hp7, h7, ho.pos.ne'⟩, rfl⟩
  rw [hz, List.mem_cons] at hmem
  have ht := hmem.resolve_left (by simp)
  cases zs with
  | nil => simp at ht
  | cons x ys =>
    have hle : 5 ≤ x.1 := hlo x (by simp)
    have hwhole : x ∈ primeCoordinates n := by rw [hz]; simp
    have hodd := primeCoordinates_odd ho hwhole
    have hne : x.1 ≠ 5 := by
      obtain ⟨p, a⟩ := x
      exact fun hp => hn5 (hp ▸ Nat.dvd_of_mem_primeFactors (mem_primeCoordinates.mp hwhole).1)
    rw [List.mem_cons] at ht
    rcases ht with h | h
    · exact ⟨ys, by simpa only [← h] using hz⟩
    · have horder := primeCoordinates_pairwise n
      rw [hz, List.pairwise_cons, List.pairwise_cons] at horder
      have hlt : x.1 < 7 := horder.2.1 _ h
      have ⟨k, hk⟩ := hodd
      omega

/-- A certified closure of the roots beginning with 3² and 7 excludes all
primitive weird completions in this sector, with arbitrary exponents. -/
theorem noPrimitiveWeird_nine_seven_of_roots
    (roots : ∀ r, 2 ≤ r → r ≤ 3 → (⟨[⟨3, 2, false⟩, ⟨7, 1, false⟩], 9, r⟩ : Box).Closed)
    {n : ℕ} (ho : Odd n) (hw : n.Weird) (hcl : 4 ≤ n.primeFactors.card)
    (hcu : n.primeFactors.card ≤ 5) (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (h63 : 63 ∣ n) (hn5 : ¬ 5 ∣ n) : False := by
  have h9 : 9 ∣ n := (by decide : 9 ∣ 63).trans h63
  have h3 : 3 ∣ n := (by decide : 3 ∣ 9).trans h9
  have h7 : 7 ∣ n := (by decide : 7 ∣ 63).trans h63
  have hp3 : Nat.Prime 3 := by decide
  have hp7 : Nat.Prime 7 := by decide
  have ha : 2 ≤ n.factorization 3 := (hp3.pow_dvd_iff_le_factorization ho.pos.ne').mp h9
  have hb : 1 ≤ n.factorization 7 := hp7.factorization_pos_of_dvd ho.pos.ne' h7
  obtain ⟨ys, hys⟩ := primeCoordinates_three_seven ho h3 h7 hn5
  let xs := [(3, n.factorization 3), (7, n.factorization 7)]
  have heq : primeCoordinates n = xs ++ ys := hys
  have hnum : number (xs ++ ys) = n := by
    rw [← heq]
    exact primeCoordinates_prod ho.pos.ne'
  have hvalid : PrimeCoordinates (xs ++ ys) := by
    rw [← heq]
    exact ⟨fun _ hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise n⟩
  have hlen : ys.length + 2 = n.primeFactors.card := by
    simpa only [hys, List.length_cons, Nat.add_assoc] using primeCoordinates_length n
  have htail : TailFits 9 ys := by
    have hordered := primeCoordinates_pairwise n
    rw [hys, List.pairwise_cons, List.pairwise_cons] at hordered
    apply tailFits_of_sorted (by decide : 2 < 9) _ _ hordered.2.2
    · intro x hx
      have hf : x ∈ primeCoordinates n := by rw [hys]; simp [hx]
      have ⟨k, hk⟩ := primeCoordinates_odd ho hf
      have hlt : 7 < x.1 := hordered.2.1 x hx
      omega
    · intro x hx
      have hf : x ∈ primeCoordinates n := by rw [hys]; simp [hx]
      have h := primeCoordinates_prime_pos hf
      exact ⟨h.1, primeCoordinates_odd ho hf, h.2⟩
  have hfit : List.Forall₂ Slot.Fits [⟨3, 2, false⟩, ⟨7, 1, false⟩] xs :=
    .cons ⟨hp3, rfl, ha, by simp⟩ (.cons ⟨hp7, rfl, hb, by simp⟩ .nil)
  exact roots ys.length (by omega) (by omega) xs ys ⟨hfit, htail, rfl⟩ hvalid
    (hnum.symm ▸ hw) (hnum.symm ▸ hproper)

end OddWeirdSubproblems
