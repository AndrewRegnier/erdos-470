import Mathlib.NumberTheory.FactorisationProperties

namespace OddWeird

theorem scalePseudoperfect {n k : ℕ} (hn : n.Pseudoperfect) (hk : 0 < k) :
    (n * k).Pseudoperfect := by
  obtain ⟨hnpos, s, hsub, hsum⟩ := hn
  refine ⟨Nat.mul_pos hnpos hk, s.image (· * k), ?_, ?_⟩
  · intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp (hsub ha)
    exact Nat.mem_properDivisors.mpr ⟨Nat.mul_dvd_mul_right hdvd k,
      Nat.mul_lt_mul_of_pos_right hlt hk⟩
  · rw [Finset.sum_image]
    · rw [← Finset.sum_mul, hsum]
    · intro a ha b hb hab
      exact mul_right_cancel₀ hk.ne' hab

theorem deficientDivisorsOfLeast {n : ℕ} (hn : n.Weird ∧ Odd n)
    (hleast : ∀ k < n, ¬ (k.Weird ∧ Odd k))
    {d : ℕ} (hd : d ∈ n.properDivisors) : d.Deficient := by
  obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp hd
  have hpos := Nat.pos_of_mem_properDivisors hd
  have hnp : ¬ d.Pseudoperfect := by
    intro h
    obtain ⟨k, hk⟩ := hdvd
    have hkpos : 0 < k := by
      by_contra! hz
      have : k = 0 := by omega
      simp [this] at hk
      omega
    exact hn.1.2 (hk ▸ scalePseudoperfect h hkpos)
  rcases Nat.deficient_or_perfect_or_abundant (Nat.ne_of_lt hpos) with h | h | h
  · exact h
  · exact False.elim (hleast d hlt ⟨⟨h, hnp⟩, hn.2.of_dvd_nat hdvd⟩)
  · exact False.elim (hnp h.pseudoperfect)

theorem primitiveReduction :
    (∃ n : ℕ, n.Weird ∧ Odd n) ↔
    ∃ n : ℕ, n.Weird ∧ Odd n ∧ ∀ d ∈ n.properDivisors, d.Deficient := by
  classical
  constructor
  · intro hex
    have h := Nat.find_spec hex
    exact ⟨Nat.find hex, h.1, h.2, fun _ hd =>
      deficientDivisorsOfLeast h (fun _ hlt => Nat.find_min hex hlt) hd⟩
  · rintro ⟨n, hw, ho, _⟩
    exact ⟨n, hw, ho⟩

end OddWeird

namespace OddWeird

/-- Abundance of a divisor of a weird number transfers weirdness down
to that divisor, with no least-witness or primitivity assumption. -/
theorem weirdOfAbundantDivisor {m n : ℕ} (hn : n.Weird) (hmn : m ∣ n)
    (ha : m.Abundant) : m.Weird := by
  refine ⟨ha, ?_⟩
  intro hp
  obtain ⟨k,rfl⟩ := hmn
  exact hn.2 (scalePseudoperfect hp (Nat.pos_of_mul_pos_left hn.1.pos))

end OddWeird
