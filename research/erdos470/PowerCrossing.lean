import CarryBoundary

/-! Reductions to an odd weird integer that becomes pseudoperfect upon squaring
or multiplication by a prime already dividing it. -/

namespace OddWeird

/-- A pseudoperfect power of an odd weird integer gives a first pseudoperfect
term in the sequence of repeated squarings. -/
theorem repeatedSquareCrossing {n a : ℕ} (hw : n.Weird) (ho : Odd n)
    (ha : (n ^ a).Pseudoperfect) :
    ∃ k : ℕ, (n ^ (2 ^ k)).Weird ∧ Odd (n ^ (2 ^ k)) ∧
      ((n ^ (2 ^ k)) ^ 2).Pseudoperfect := by
  classical
  have hex : ∃ j : ℕ, (n ^ (2 ^ j)).Pseudoperfect := by
    have hle : a ≤ 2 ^ a := (Nat.lt_pow_self (by decide : 1 < (2 : ℕ))).le
    obtain ⟨c, hc⟩ := pow_dvd_pow n hle
    have hpos : 0 < n ^ (2 ^ a) := pow_pos hw.1.pos _
    exact ⟨a, hc ▸ scalePseudoperfect ha (Nat.pos_of_mul_pos_left (hc ▸ hpos))⟩
  have hfind := Nat.find_spec hex
  cases h : Nat.find hex with
  | zero => exact False.elim (hw.2 (by simpa [h] using hfind))
  | succ k =>
      have hlt : k < Nat.find hex := h.symm ▸ Nat.lt_succ_self k
      have hdiv : n ∣ n ^ (2 ^ k) := dvd_pow_self n (pow_ne_zero _ (by decide))
      have hab := hw.1.of_dvd hdiv (pow_ne_zero _ hw.1.pos.ne')
      refine ⟨k, ⟨hab, Nat.find_min hex hlt⟩, ho.pow, ?_⟩
      rw [← pow_mul, ← pow_succ]
      exact h ▸ hfind

/-- Under the eventual-power hypothesis, a weird integer can be sought at the
last step before a pseudoperfect square. -/
theorem existsOddWeird_iff_existsPseudoperfectSquare
    (eventual : ∀ n : ℕ, n.Abundant → Odd n → ∃ a : ℕ, 0 < a ∧ (n ^ a).Pseudoperfect) :
    (∃ n : ℕ, n.Weird ∧ Odd n) ↔
      ∃ w : ℕ, w.Weird ∧ Odd w ∧ (w ^ 2).Pseudoperfect := by
  constructor
  · rintro ⟨n, hw, ho⟩
    obtain ⟨a, _, ha⟩ := eventual n hw.1 ho
    obtain ⟨k, hk⟩ := repeatedSquareCrossing hw ho ha
    exact ⟨n ^ (2 ^ k), hk⟩
  · rintro ⟨w, hw, ho, _⟩
    exact ⟨w, hw, ho⟩

/-- The square implication is equivalent to excluding all odd weird numbers
when the eventual-power hypothesis holds. -/
theorem noOddWeird_iff_pseudoperfect_of_pseudoperfectSquare
    (eventual : ∀ n : ℕ, n.Abundant → Odd n → ∃ a : ℕ, 0 < a ∧ (n ^ a).Pseudoperfect) :
    (¬ ∃ n : ℕ, n.Weird ∧ Odd n) ↔
      ∀ n : ℕ, n.Abundant → Odd n → (n ^ 2).Pseudoperfect → n.Pseudoperfect := by
  classical
  constructor
  · intro hnone n hab ho _
    by_contra hnp
    exact hnone ⟨n, ⟨hab, hnp⟩, ho⟩
  · intro hroot hex
    obtain ⟨w, hw, ho, hsquare⟩ :=
      (existsOddWeird_iff_existsPseudoperfectSquare eventual).mp hex
    exact hw.2 (hroot w hw.1 ho hsquare)

/-- A pseudoperfect power of an odd weird integer gives a pseudoperfect
multiple reached by adjoining one more copy of a prime already present. -/
theorem internalPrimeCrossing {n a : ℕ} (hw : n.Weird) (ho : Odd n)
    (ha : 0 < a) (hpower : (n ^ a).Pseudoperfect) :
    ∃ w p : ℕ, w.Weird ∧ Odd w ∧ p.Prime ∧ p ∣ w ∧ (w * p).Pseudoperfect := by
  obtain ⟨w, p, hw', ho', hp, hd, _, hstep⟩ :=
    weirdPrimeStepOfPseudoperfectPower hw ho ha hpower
  exact ⟨w, p, hw', ho', hp, hd, hstep⟩

/-- The existence of an odd weird number reduces to a one-prime crossing
under the eventual-power hypothesis. -/
theorem existsOddWeird_iff_existsPseudoperfectInternalPrime
    (eventual : ∀ n : ℕ, n.Abundant → Odd n → ∃ a : ℕ, 0 < a ∧ (n ^ a).Pseudoperfect) :
    (∃ n : ℕ, n.Weird ∧ Odd n) ↔
      ∃ w p : ℕ, w.Weird ∧ Odd w ∧ p.Prime ∧ p ∣ w ∧ (w * p).Pseudoperfect := by
  constructor
  · rintro ⟨n, hw, ho⟩
    obtain ⟨a, ha, hpower⟩ := eventual n hw.1 ho
    exact internalPrimeCrossing hw ho ha hpower
  · rintro ⟨w, _, hw, ho, _⟩
    exact ⟨w, hw, ho⟩

end OddWeird
