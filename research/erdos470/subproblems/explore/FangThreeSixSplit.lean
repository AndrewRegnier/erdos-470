import BoundedSearch

namespace OddWeirdSubproblems

/-- The two exponent-one sectors at three cover whether five divides the completion. -/
theorem fangThreeSixOnce_closed_of_sectors
    (hnoFive : (⟨[⟨3, 1, true⟩], 7, 5⟩ : Box).ClosedBelow (10 ^ 21))
    (hwithFive : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 4⟩ : Box).ClosedBelow (10 ^ 21)) :
    (⟨[⟨3, 1, true⟩], 5, 5⟩ : Box).ClosedBelow (10 ^ 21) :=
  closeBelow_split_next ⟨2, rfl⟩ hnoFive (fun _ => hwithFive)

/-- Once the exponent-one and late-second-prime branches are checked, the
support-six root needs only the multiples of 45 and the multiples of 63
whose second prime is seven. -/
theorem fangThreeSix_closed_of_sectors
    (honce : (⟨[⟨3, 1, true⟩], 5, 5⟩ : Box).ClosedBelow (10 ^ 21))
    (hlate : (⟨[⟨3, 1, false⟩], 11, 5⟩ : Box).ClosedBelow (10 ^ 21))
    (hfive : (⟨[⟨3, 2, false⟩, ⟨5, 1, false⟩], 7, 4⟩ : Box).ClosedBelow (10 ^ 21))
    (hseven : (⟨[⟨3, 2, false⟩, ⟨7, 1, false⟩], 9, 4⟩ : Box).ClosedBelow (10 ^ 21)) :
    (⟨[⟨3, 1, false⟩], 5, 5⟩ : Box).ClosedBelow (10 ^ 21) := by
  apply closeBelow_split_slot (i := 0) (s := ⟨3, 1, false⟩) rfl rfl
  · exact honce
  apply closeBelow_split_next (p := 5) ⟨2, rfl⟩ _ (fun _ => hfive)
  apply closeBelow_split_next (p := 7) ⟨3, rfl⟩ _ (fun _ => hseven)
  apply closeBelow_split_next (p := 9) ⟨4, rfl⟩ _ (fun h => ((by decide : ¬ (9 : ℕ).Prime) h).elim)
  intro xs ys ⟨hslots, htail, hlen⟩ hv hn hw hp
  change List.Forall₂ Slot.Fits [⟨3, 2, false⟩] xs at hslots
  simp only [List.forall₂_cons_left_iff, List.forall₂_nil_left_iff] at hslots
  obtain ⟨x, _, hx, rfl, rfl⟩ := hslots
  have hfit : Slot.Fits ⟨3, 1, false⟩ x :=
    ⟨hx.1, hx.2.1, (by decide : 1 ≤ 2).trans hx.2.2.1, by simp⟩
  exact hlate [x] ys ⟨.cons hfit .nil, htail, hlen⟩ hv hn hw hp

#print axioms fangThreeSixOnce_closed_of_sectors
#print axioms fangThreeSix_closed_of_sectors

end OddWeirdSubproblems
