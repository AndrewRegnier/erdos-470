import FangAnchor315
import FangAnchor1155
import RankFive315Open
import FangAnchorIncrements
import FangIntegration

namespace OddWeirdSubproblems

private theorem tailFits_lower {xs : Coordinates} {p : ℕ}
    (h : TailFits p xs) : ∀ x ∈ xs, p ≤ x.1 := by
  induction xs generalizing p with
  | nil => simp
  | cons y ys ih =>
    obtain ⟨q, e⟩ := y
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · exact h.1
    · exact h.1.trans ((Nat.le_add_right _ _).trans (ih h.2.2.2.2.2 x hx))

private theorem tailFits_first_of_mem {xs : Coordinates} {p a : ℕ}
    (h : TailFits p xs) (hmem : (p, a) ∈ xs) :
    ∃ ys : Coordinates, xs = (p, a) :: ys ∧ TailFits (p + 2) ys := by
  cases xs with
  | nil => simp at hmem
  | cons x ys =>
    obtain ⟨q, b⟩ := x
    rcases List.mem_cons.mp hmem with he | hm
    · cases he
      exact ⟨ys, rfl, h.2.2.2.2.2⟩
    · have hfirst : p ≤ q := h.1
      have hlater := tailFits_lower h.2.2.2.2.2 (p, a) hm
      simp only at hlater
      omega

private theorem threeTail_of_odd {n : ℕ} (ho : Odd n) (h3 : 3 ∣ n) :
    ∃ ys : Coordinates, primeCoordinates n = (3, n.factorization 3) :: ys ∧ TailFits 5 ys := by
  obtain ⟨ys, he, hmin⟩ := primeCoordinates_three ho h3
  have hp := primeCoordinates_pairwise n
  rw [he, List.pairwise_cons] at hp
  refine ⟨ys, he, tailFits_of_sorted (by decide) hmin (fun x hx => ?_) hp.2⟩
  have hm : x ∈ primeCoordinates n := he.symm ▸ List.mem_cons_of_mem _ hx
  obtain ⟨hp, ha⟩ := primeCoordinates_prime_pos hm
  exact ⟨hp, primeCoordinates_odd ho hm, ha⟩

private theorem coord_mem_of_anchor {n p a m : ℕ} (hn : n ≠ 0) (hm : m ∣ n)
    (hp : p.Prime) (hpm : p ∣ m) (he : n.factorization p = a) :
    (p, a) ∈ primeCoordinates n :=
  mem_primeCoordinates.mpr ⟨Nat.mem_primeFactors.mpr ⟨hp, hpm.trans hm, hn⟩, he.symm⟩

private theorem closeAnchorOfCoordinates {n : ℕ} {ss : List Slot} {xs ys : Coordinates}
    {p r : ℕ} (hclosed : (⟨ss, p, r⟩ : Box).Closed) (hfit : List.Forall₂ Slot.Fits ss xs)
    (htail : TailFits p ys) (hlen : ys.length = r)
    (he : primeCoordinates n = xs ++ ys) (hw : n.Weird)
    (hprim : ∀ d ∈ n.properDivisors, d.Deficient) : False := by
  have hv : PrimeCoordinates (xs ++ ys) := by
    rw [← he]
    exact ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise n⟩
  have hnum : number (xs ++ ys) = n := by
    rw [← he]
    exact primeCoordinates_prod hw.1.pos.ne'
  exact hclosed xs ys ⟨hfit, htail, hlen⟩ hv (hnum.symm ▸ hw) (hnum.symm ▸ hprim)

theorem noPrimitiveOddWeird_of_315_root {n r : ℕ}
    (root : (⟨[⟨3, 2, false⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 11, r⟩ : Box).Closed)
    (ho : Odd n) (hw : n.Weird) (hprim : ∀ d ∈ n.properDivisors, d.Deficient)
    (hc : n.primeFactors.card = r + 3) (h : 315 ∣ n) : False := by
  obtain ⟨h3, h5, h7⟩ := weird315_exact_anchor hw h
  obtain ⟨ys, he, ht⟩ := threeTail_of_odd ho ((by decide : 3 ∣ 315).trans h)
  rw [h3] at he
  have hm5 := coord_mem_of_anchor hw.1.pos.ne' h (by decide : (5 : ℕ).Prime) (by decide) h5
  rw [he, List.mem_cons] at hm5
  obtain ⟨zs, hy, hz⟩ := tailFits_first_of_mem ht (hm5.resolve_left (by decide))
  rw [hy] at he
  have hm7 := coord_mem_of_anchor hw.1.pos.ne' h (by decide : (7 : ℕ).Prime) (by decide) h7
  rw [he, List.mem_cons, List.mem_cons] at hm7
  obtain ⟨rest, hzs, hrest⟩ := tailFits_first_of_mem hz
    ((hm7.resolve_left (by decide)).resolve_left (by decide))
  rw [hzs] at he
  have hlen := primeCoordinates_length n
  rw [he, hc] at hlen
  simp only [List.length_cons] at hlen
  exact closeAnchorOfCoordinates (xs := [(3, 2), (5, 1), (7, 1)]) root
    (.cons (by unfold Slot.Fits; decide) (.cons (by unfold Slot.Fits; decide) (.cons (by unfold Slot.Fits; decide) .nil)))
    (tailFits_gap (p := 9) (q := 11) (by decide +kernel) hrest) (by omega) he hw hprim

/-- The unbounded rank-six sector containing 315. -/
theorem noPrimitiveOddWeird_six_of_315 {n : ℕ} (ho : Odd n) (hw : n.Weird)
    (hprim : ∀ d ∈ n.properDivisors, d.Deficient)
    (hc : n.primeFactors.card = 6) (h : 315 ∣ n) : False :=
  noPrimitiveOddWeird_of_315_root fangAnchor315_closed ho hw hprim hc h

/-- The unbounded rank-five sector containing 315. -/
theorem noPrimitiveOddWeird_five_of_315 {n : ℕ} (ho : Odd n) (hw : n.Weird)
    (hprim : ∀ d ∈ n.properDivisors, d.Deficient)
    (hc : n.primeFactors.card = 5) (h : 315 ∣ n) : False := by
  apply noPrimitiveOddWeird_of_315_root (r := 2) _ ho hw hprim hc h
  intro xs ys ⟨hf, ht, hlen⟩
  exact rankFive315Open_closed xs ys ⟨hf, tailFits_weaken (by decide) ht, hlen⟩

/-- A weird multiple of 315 cannot have a factor 11, since its exponent
at 3 is two and 3465 is pseudoperfect. -/
theorem weird315_not_eleven {n : ℕ} (hw : n.Weird) (h315 : 315 ∣ n) : ¬ 11 ∣ n := by
  intro h11
  exact hw.2 (pseudoperfectOfDvd hw.1.pos
    ((by decide : Nat.Coprime 315 11).mul_dvd_of_dvd_of_dvd h315 h11)
    anchor315_times_eleven_pseudoperfect)

/-- The unbounded rank-six sector containing 1155. -/
theorem noPrimitiveOddWeird_six_of_1155 {n : ℕ} (ho : Odd n) (hw : n.Weird)
    (hprim : ∀ d ∈ n.properDivisors, d.Deficient)
    (hc : n.primeFactors.card = 6) (h : 1155 ∣ n) : False := by
  obtain ⟨h3, h5, h7, h11⟩ := weird1155_exact_anchor hw h
  obtain ⟨ys, he, ht⟩ := threeTail_of_odd ho ((by decide : 3 ∣ 1155).trans h)
  rw [h3] at he
  have hm5 := coord_mem_of_anchor hw.1.pos.ne' h (by decide : (5 : ℕ).Prime) (by decide) h5
  rw [he, List.mem_cons] at hm5
  obtain ⟨zs, hy, hz⟩ := tailFits_first_of_mem ht (hm5.resolve_left (by decide))
  rw [hy] at he
  have hm7 := coord_mem_of_anchor hw.1.pos.ne' h (by decide : (7 : ℕ).Prime) (by decide) h7
  rw [he, List.mem_cons, List.mem_cons] at hm7
  obtain ⟨vs, hz', hv⟩ := tailFits_first_of_mem hz
    ((hm7.resolve_left (by decide)).resolve_left (by decide))
  rw [hz'] at he
  have hm11 := coord_mem_of_anchor hw.1.pos.ne' h (by decide : (11 : ℕ).Prime) (by decide) h11
  rw [he, List.mem_cons, List.mem_cons, List.mem_cons] at hm11
  obtain ⟨rest, hv', hrest⟩ := tailFits_first_of_mem
    (tailFits_gap (p := 9) (q := 11) (by decide +kernel) hv)
    (((hm11.resolve_left (by decide)).resolve_left (by decide)).resolve_left (by decide))
  rw [hv'] at he
  have hlen := primeCoordinates_length n
  rw [he, hc] at hlen
  simp only [List.length_cons] at hlen
  exact closeAnchorOfCoordinates (xs := [(3, 1), (5, 1), (7, 1), (11, 1)]) fangAnchor1155_closed
    (.cons (by unfold Slot.Fits; decide) (.cons (by unfold Slot.Fits; decide) (.cons (by unfold Slot.Fits; decide) (.cons (by unfold Slot.Fits; decide) .nil))))
    hrest (by omega) he hw hprim

#print axioms noPrimitiveOddWeird_six_of_315
#print axioms noPrimitiveOddWeird_five_of_315
#print axioms noPrimitiveOddWeird_six_of_1155

end OddWeirdSubproblems
