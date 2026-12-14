import CarryLayers

/-! A central digit interval gives all ternary carry states below the limit. -/

namespace OddWeird

private theorem ternaryCarryIntervalStep {A : Finset ℕ} {u S l r : ℕ}
    (hzero : 0 ∈ A) (htop : S ∈ A)
    (hdigits : ∀ d, u ≤ d → d ≤ S - u → d ∈ A)
    (hwidth : l + u ≤ r) (hS : 2 * u ≤ S)
    (hcarry : ∀ b, l ≤ b → b ≤ r → ∃ a, RadixCarry A 3 a b) :
    ∀ c, (l + 2) / 3 ≤ c → c ≤ (r + S) / 3 → ∃ a, RadixCarry A 3 a c := by
  intro c hlo hhi
  have hsum : l ≤ 3 * c ∧ 3 * c ≤ r + S := by omega
  have hsplit : ∃ b d, l ≤ b ∧ b ≤ r ∧ d ∈ A ∧ b + d = 3 * c := by
    by_cases hlow : 3 * c ≤ r
    · exact ⟨3 * c, 0, hsum.1, hlow, hzero, by simp⟩
    by_cases hhigh : l + S ≤ 3 * c
    · exact ⟨3 * c - S, S, by omega, by omega, htop, by omega⟩
    let d := max u (3 * c - r)
    have hdlo : u ≤ d := le_max_left _ _
    have hdhi : d ≤ S - u := by dsimp [d]; omega
    exact ⟨3 * c - d, d, by dsimp [d]; omega, by dsimp [d]; omega,
      hdigits _ hdlo hdhi, by dsimp [d]; omega⟩
  obtain ⟨b, d, hbl, hbr, hd, heq⟩ := hsplit
  obtain ⟨a, ha⟩ := hcarry b hbl hbr
  exact ⟨a + 1, RadixCarry.next ha hd heq⟩

/-- Digits `0`, `S` and every integer from `u` through `S-u` suffice to
reach every ternary carry strictly below `S/2` if `S ≥ 5*u + 12`. -/
theorem ternaryCarryOfCentralDigitInterval {A : Finset ℕ} {u S : ℕ}
    (hzero : 0 ∈ A) (htop : S ∈ A) (hsize : 5 * u + 12 ≤ S)
    (hdigits : ∀ d, u ≤ d → d ≤ S - u → d ∈ A)
    {c : ℕ} (hc : 2 * c < S) : ∃ a, RadixCarry A 3 a c := by
  let B := (S - 1) / 2
  have hgrow (k : ℕ) : ∀ l r : ℕ, l + (B - r) = k → l + u ≤ r → r ≤ B →
      (∀ b, l ≤ b → b ≤ r → ∃ a, RadixCarry A 3 a b) →
      ∀ b, 0 < b → b ≤ B → ∃ a, RadixCarry A 3 a b := by
    induction k using Nat.strong_induction_on with
    | h k ih =>
      intro l r hk hwidth hr hcarry b hb hB
      by_cases hdone : l ≤ 1 ∧ r = B
      · exact hcarry b (by omega) (by omega)
      let l' := (l + 2) / 3
      let r' := (r + S) / 3
      have hsmall : l' + (B - r') < k := by dsimp [l', r', B] at *; omega
      have hwidth' : l' + u ≤ r' := by dsimp [l', r', B] at *; omega
      have hr' : r' ≤ B := by dsimp [r', B] at *; omega
      have hcarry' := ternaryCarryIntervalStep hzero htop hdigits hwidth (by omega) hcarry
      exact ih _ hsmall l' r' rfl hwidth' hr' hcarry' b hb hB
  by_cases hcz : c = 0
  · exact ⟨0, hcz.symm ▸ RadixCarry.zero⟩
  let l := (u + 2) / 3
  let r := (S - u) / 3
  have hwidth : l + u ≤ r := by dsimp [l, r]; omega
  have hr : r ≤ B := by dsimp [r, B]; omega
  have hcB : c ≤ B := by dsimp [B]; omega
  apply hgrow _ l r rfl hwidth hr ?_ c (Nat.pos_of_ne_zero hcz) hcB
  intro b hblo hbhi
  have hd : 3 * b ∈ A := hdigits _ (by dsimp [l] at hblo; omega)
    (by dsimp [r] at hbhi; omega)
  exact ⟨1, RadixCarry.next RadixCarry.zero hd (by simp)⟩

private theorem ternaryShiftedIntervalFill {A : Finset ℕ} {S L l r z : ℕ}
    (hfill : ∀ t ≤ S + L, ∃ d ∈ A, ∃ b ≤ L, t = d + b)
    (hlr : l + L ≤ r) (hzl : l ≤ z) (hzr : z ≤ S + r) :
    ∃ d ∈ A, ∃ b, l ≤ b ∧ b ≤ r ∧ z = d + b := by
  let a := max l (z - (S + L))
  have ha : l ≤ a := le_max_left _ _
  have haz : a ≤ z := max_le hzl (Nat.sub_le ..)
  have har : a + L ≤ r := by
    dsimp [a]
    omega
  obtain ⟨d, hd, b, hb, he⟩ := hfill (z - a) (by dsimp [a]; omega)
  exact ⟨d, hd, a + b, by omega, by omega, by omega⟩

/-- A new optional weight below three times the old total preserves the
strict ternary carry interval when the old digits fill after adding an
interval of length one less than the old maximum carry. -/
theorem ternaryCarryOfOptionalWeight {A : Finset ℕ} {S x : ℕ}
    (hS : 3 ≤ S) (hx : x < 3 * S)
    (hfill : ∀ t ≤ S + ((S - 1) / 2 - 1), ∃ d ∈ A, ∃ b ≤ (S - 1) / 2 - 1,
      t = d + b)
    (hcarry : ∀ c, 2 * c < S → ∃ a, RadixCarry A 3 a c)
    {c : ℕ} (hc : 2 * c < S + x) :
    ∃ a, RadixCarry (A ∪ A.image (x + ·)) 3 a c := by
  let B := (S - 1) / 2
  let D := A ∪ A.image (x + ·)
  let E := (S + x - 1) / 2
  let h := (x + 2) / 3
  let u₀ := (x + S + B) / 3
  have hlow (b : ℕ) (hb : b ≤ B) : ∃ a, RadixCarry D 3 a b := by
    obtain ⟨a, ha⟩ := hcarry b (by dsimp [B] at hb; omega)
    refine ⟨a, ?_⟩
    clear hb
    induction ha with
    | zero => exact .zero
    | next _ hd he ih => exact .next ih (Finset.mem_union_left _ hd) he
  have hstep (d b t : ℕ) (hd : d ∈ A) (hb : ∃ a, RadixCarry D 3 a b)
      (he : b + x + d = 3 * t) : ∃ a, RadixCarry D 3 a t := by
    obtain ⟨a, ha⟩ := hb
    exact ⟨a+1, .next ha (Finset.mem_union_right _ (Finset.mem_image_of_mem _ hd))
      (by omega)⟩
  have hseed (t : ℕ) (hht : h ≤ t) (htu : t ≤ u₀) : ∃ a, RadixCarry D 3 a t := by
    have hz : x ≤ 3 * t ∧ 3 * t ≤ x + S + B := by dsimp [h,u₀] at *; omega
    obtain ⟨d, hd, b, _, hb, he⟩ :=
      ternaryShiftedIntervalFill hfill (l := 0) (r := B) (z := 3*t-x)
        (by dsimp [B]; omega) (Nat.zero_le _) (by omega)
    exact hstep d b t hd (hlow b hb) (by omega)
  have hw : h + (B-1) ≤ u₀ := by dsimp [h,B,u₀]; omega
  have hE : u₀ ≤ E := by dsimp [u₀,B,E]; omega
  have hmerge {u : ℕ} (huw : h + (B-1) ≤ u)
      (hhigh : ∀ t, h ≤ t → t ≤ u → ∃ a, RadixCarry D 3 a t)
      {z : ℕ} (hz : z ≤ S + max B u) :
      ∃ d ∈ A, ∃ b, (∃ a, RadixCarry D 3 a b) ∧ z = d + b := by
    by_cases hz₀ : z ≤ S+B
    · obtain ⟨d, hd, b, _, hb, he⟩ := ternaryShiftedIntervalFill hfill
        (l := 0) (r := B) (z := z) (by dsimp [B]; omega) (Nat.zero_le _) hz₀
      exact ⟨d, hd, b, hlow b hb, he⟩
    · have hzu : z ≤ S+u := by omega
      have hhz : h ≤ z := by dsimp [h] at *; omega
      obtain ⟨d, hd, b, hb₁, hb₂, he⟩ := ternaryShiftedIntervalFill hfill huw hhz hzu
      exact ⟨d, hd, b, hhigh b hb₁ hb₂, he⟩
  have hgrow (v : ℕ) : ∀ u, E-u = v → u₀ ≤ u → u ≤ E →
      (∀ t, h ≤ t → t ≤ u → ∃ a, RadixCarry D 3 a t) →
      ∀ t, h ≤ t → t ≤ E → ∃ a, RadixCarry D 3 a t := by
    induction v using Nat.strong_induction_on with
    | h v ih =>
      intro u hv hu huE hh
      by_cases he : u = E
      · simpa only [he] using hh
      have hn (t : ℕ) (hht : h ≤ t) (htu : t ≤ u+1) : ∃ a, RadixCarry D 3 a t := by
        have hz : x ≤ 3*t ∧ 3*t ≤ x + S + max B u := by dsimp [h,E] at *; omega
        obtain ⟨d, hd, b, hb, heq⟩ := hmerge (hw.trans hu) hh (z := 3*t-x) (by omega)
        exact hstep d b t hd hb (by omega)
      exact ih (E-(u+1)) (by omega) (u+1) rfl (by omega) (by omega) hn
  have hhigh := hgrow (E-u₀) u₀ rfl le_rfl hE hseed
  have hz : 3*c ≤ x + S + E := by dsimp [E]; omega
  have hBE : B ≤ E := by dsimp [B,E]; omega
  by_cases hcase : 3*c < x
  · obtain ⟨d, hd, b, ⟨a, ha⟩, heq⟩ := hmerge (hw.trans hE) hhigh
      (z := 3*c) (by rw [max_eq_right hBE]; dsimp [E]; omega)
    exact ⟨a+1, .next ha (Finset.mem_union_left _ hd) (by omega)⟩
  · obtain ⟨d, hd, b, hb, heq⟩ := hmerge (hw.trans hE) hhigh
      (z := 3*c-x) (by rw [max_eq_right hBE]; omega)
    exact hstep d b c hd hb (by omega)

end OddWeird
