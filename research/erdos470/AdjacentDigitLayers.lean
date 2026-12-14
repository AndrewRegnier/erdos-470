import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith

namespace OddWeird

open Finset

private theorem adjacentPairCovers {A B : Finset ℕ} {L U m p k z : ℕ}
    (hfirst : ∀ x, L ≤ x → x ≤ U → x ∈ A)
    (hsecond : ∀ x, L ≤ x → x ≤ U → m + x ∈ A)
    (hp : L + p ≤ U + 1) (hmp : L + m ≤ U + p + 1)
    (hk : k ∈ B) (hk' : k + 1 ∈ B)
    (hzlo : L + p * k ≤ z) (hzhi : z ≤ m + U + p * (k + 1)) :
    ∃ x ∈ A, ∃ y ∈ B, z = x + p * y := by
  let v := z - p * k
  have hsplit : v + p * k = z := Nat.sub_add_cancel (by omega)
  rw [Nat.mul_succ] at hzhi
  have hvlo : L ≤ v := by omega
  have hvhi : v ≤ m + U + p := by omega
  by_cases h₀ : v ≤ U
  · exact ⟨v, hfirst v hvlo h₀, k, hk, hsplit.symm⟩
  by_cases h₁ : v ≤ U + p
  · refine ⟨v - p, hfirst _ (by omega) (by omega), k + 1, hk', ?_⟩
    rw [Nat.mul_succ]
    omega
  by_cases h₂ : v ≤ m + U
  · exact ⟨m + (v - m), hsecond _ (by omega) (by omega), k, hk, by omega⟩
  · refine ⟨m + (v - m - p), hsecond _ (by omega) (by omega), k + 1, hk', ?_⟩
    rw [Nat.mul_succ]
    omega

/-- Two translated low intervals connect consecutive high digits.
Isolated omissions between runs of at least two high digits leave no gap
in the resulting sumset. -/
theorem adjacentDigitLayersCover {A B : Finset ℕ} {L T m p S : ℕ}
    (hLT : 2 * L ≤ T)
    (hfirst : ∀ x, L ≤ x → x ≤ T - L → x ∈ A)
    (hsecond : ∀ x, L ≤ x → x ≤ T - L → m + x ∈ A)
    (hB : ∀ k ∈ B, k ≤ S) (h0 : 0 ∈ B) (hS : S ∈ B)
    (hmissing : ∀ k < S, k ∉ B → k + 1 ∈ B)
    (hneighbors : ∀ k ∈ B, (0 < k ∧ k - 1 ∈ B) ∨ k + 1 ∈ B)
    (hpm : p ≤ m) (hpW : p ≤ T - 2 * L + 1) (hmW : m - p ≤ T - 2 * L + 1)
    {z : ℕ} (hzlo : L ≤ z) (hzhi : z ≤ m + T + p * S - L) :
    ∃ x ∈ A, ∃ y ∈ B, z = x + p * y := by
  let U := T - L
  have hp : L + p ≤ U + 1 := by dsimp [U]; omega
  have hmp : L + m ≤ U + p + 1 := by dsimp [U]; omega
  have hzU : z ≤ m + U + p * S := by dsimp [U]; omega
  have hright (k : ℕ) (hk : k ∈ B) (hleft : k - 1 ∉ B) : k + 1 ∈ B := by
    exact (hneighbors k hk).resolve_left (fun h => hleft h.2)
  have h1 : 1 ∈ B := by
    rcases hneighbors 0 h0 with h | h
    · omega
    · simpa only [Nat.zero_add] using h
  have hpairFrom (k : ℕ) (hkS : k < S) :
      ∃ j, k ≤ j ∧ j ≤ k + 2 ∧ j ∈ B ∧ j + 1 ∈ B := by
    by_cases hk : k ∈ B
    · by_cases hk' : k + 1 ∈ B
      · exact ⟨k, le_rfl, by omega, hk, hk'⟩
      · have hk'S : k + 1 < S := by
          have hne : k + 1 ≠ S := fun he => hk' (he ▸ hS)
          omega
        have hk'' := hmissing (k + 1) hk'S hk'
        exact ⟨k + 2, by omega, le_rfl, hk'', hright (k + 2) hk'' (by simpa using hk')⟩
    · have hk' := hmissing k hkS hk
      exact ⟨k + 1, by omega, by omega, hk', hright _ hk' (by simpa using hk)⟩
  let starts := (range (S + 1)).filter (fun k => k ∈ B ∧ k + 1 ∈ B ∧ L + p * k ≤ z)
  have startsNonempty : starts.Nonempty := by
    refine ⟨0, mem_filter.mpr ⟨mem_range.mpr (Nat.zero_lt_succ _), h0, ?_, ?_⟩⟩
    · simpa using h1
    · simpa using hzlo
  let k := starts.max' startsNonempty
  have hkMem := starts.max'_mem startsNonempty
  have ⟨_, hk, hk', hlow⟩ := mem_filter.mp hkMem
  change k ∈ B at hk
  change k + 1 ∈ B at hk'
  change L + p * k ≤ z at hlow
  have hhi : z ≤ m + U + p * (k + 1) := by
    by_contra! hlate
    have hkS : k + 1 < S := by
      have hle := hB (k + 1) hk'
      have hne : k + 1 ≠ S := fun he => hlate.not_ge (he.symm ▸ hzU)
      omega
    obtain ⟨j, hjlo, hjhi, hj, hj'⟩ := hpairFrom (k + 1) hkS
    have hstep : p * j ≤ p * (k + 1) + 2 * p := by
      have hle := Nat.mul_le_mul_left p hjhi
      rw [Nat.mul_add p (k + 1), Nat.mul_comm p 2] at hle
      exact hle
    have hjz : L + p * j ≤ z := by omega
    have hjStart : j ∈ starts :=
      mem_filter.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le (hB _ hj)), hj, hj', hjz⟩
    have hjk : j ≤ k := starts.le_max' j hjStart
    omega
  exact adjacentPairCovers hfirst hsecond hp hmp hk hk' hlow hhi

end OddWeird
