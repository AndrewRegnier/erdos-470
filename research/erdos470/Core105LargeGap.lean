import RoughCoreGap

namespace OddWeird

def attainableBits : List ℕ → ℕ
  | [] => 1
  | v :: vs => let b := attainableBits vs; b ||| (b <<< v)

/-- A zero bit certifies a missing subset sum even when the list includes
extra eligible weights. -/
theorem missingSumOfZeroBit (ws : List ℕ) (e : ℕ)
    (hz : (attainableBits ws).testBit e = false) :
    ∀ s ⊆ ws.toFinset, (∑ d ∈ s, d) ≠ e := by
  intro s hs he
  subst e
  suffices h : (attainableBits ws).testBit (∑ d ∈ s, d) = true by simp [h] at hz
  clear hz
  induction ws generalizing s with
  | nil =>
    have hs' : s = ∅ := Finset.subset_empty.mp hs
    subst s
    decide
  | cons v vs ih =>
    rw [List.toFinset_cons] at hs
    simp only [attainableBits, Nat.testBit_or, Nat.testBit_shiftLeft,
      Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq]
    by_cases hv : v ∈ s
    · right
      have hrest : s.erase v ⊆ vs.toFinset := by
        intro d hd
        obtain ⟨hne, hd'⟩ := Finset.mem_erase.mp hd
        exact (Finset.mem_insert.mp (hs hd')).resolve_left hne
      have heq := Finset.add_sum_erase s (fun i : ℕ => i) hv
      change v + (∑ d ∈ s.erase v, d) = ∑ d ∈ s, d at heq
      rw [← heq]
      exact ⟨by omega, by simpa using ih _ hrest⟩
    · left
      apply ih
      intro d hd
      exact (Finset.mem_insert.mp (hs hd)).resolve_left (fun he => hv (he ▸ hd))

/-- Among the small primes at excess 198, 181 may occur in every palette.
The six-prime palettes cannot simultaneously include 97 and 101. -/
theorem core105Excess198Witness {k : ℕ} (hk : Odd k) (hc : Nat.Coprime 105 k)
    {P : Finset ℕ}
    (hP : P = {79,181} ∨ P = {97,103,107,109,113,181} ∨ P = {101,103,107,109,113,181})
    (hp : ∀ p : ℕ, p.Prime → p ∣ k → 198 < p ∨ p ∈ P)
    (he : 32 * (∑ d ∈ k.divisors, d) = 35 * k + 33) :
    (105*k).Weird ∧ Odd (105*k) := by
  have hs : (∑ d ∈ (105 : ℕ).divisors, d) = 192 := by decide
  apply oddWeirdOfSmallPrimePalette (e := 198) (S := P) (by decide) hk (by decide)
  · intro p hpr hd
    rcases hp p hpr hd with h | h
    · exact ⟨by omega, by omega⟩
    · have hlow : ∀ a ∈ P, 66 < a := by
        rcases hP with rfl | rfl | rfl <;> decide
      exact ⟨by have := hlow p h; omega, fun _ => h⟩
  · intro s hs heq
    have hsub := Finset.mem_powerset.mp hs
    rcases hP with rfl | rfl | rfl
    · exact missingSumOfZeroBit [1,3,5,7,15,21,35,105,79,181] 198 (by decide) s
        (hsub.trans (by decide)) heq
    · exact missingSumOfZeroBit [1,3,5,7,15,21,35,105,97,103,107,109,113,181] 198 (by decide) s
        (hsub.trans (by decide)) heq
    · exact missingSumOfZeroBit [1,3,5,7,15,21,35,105,101,103,107,109,113,181] 198 (by decide) s
        (hsub.trans (by decide)) heq
  · rw [hc.sum_divisors_mul, hs]
    omega

end OddWeird
