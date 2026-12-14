import Mathlib.Data.Nat.Basic

namespace OddWeird

/-- Two selected endpoint scales cover the low fringe using full core
digits. Here `P + H` is the selected upper scale, and the digit predicate
may omit `2`, `14`, and `17` below the central gap. -/
theorem farEndpointDigits {Digit : ℕ → Prop} {m P H e : ℕ}
    (hTop : P + H + 17 ≤ 2 * m - 24) (hGap : 40 < H)
    (hCoreShift : H + 41 ≤ m) (hScaleShift : H + 41 ≤ P)
    (hCoreOffset : P - H + 41 ≤ m)
    (hSmall : ∀ u ≤ m - 24, u ≠ 2 → u ≠ 14 → u ≠ 17 → Digit u)
    (hUpper : ∀ u, m + 18 ≤ u → u ≤ 2 * m - 24 → Digit u)
    (heLower : 2 * m ≤ e) (heUpper : e ≤ P * (m - 23) + 17) :
    ∃ u v w : ℕ, Digit u ∧ Digit v ∧ Digit w ∧ e = u + P * v + (P + H) * w := by
  classical
  have hP : 0 < P := by omega
  let t := (e - 18) / P
  let r := (e - 18) % P + 18
  have he : e = r + P * t := by
    have h := Nat.mod_add_div (e - 18) P
    dsimp only [r, t]
    omega
  have htLower : 1 ≤ t := by
    exact (Nat.le_div_iff_mul_le hP).mpr (by simp; omega)
  have htUpper : t ≤ m - 24 := by
    have h : t < m - 23 := (Nat.div_lt_iff_lt_mul hP).mpr (by
      rw [Nat.mul_comm (m - 23) P]
      omega)
    omega
  have hrLower : 18 ≤ r := by dsimp only [r]; omega
  have hrUpper : r ≤ P + 17 := by
    have h := Nat.mod_lt (e - 18) hP
    dsimp only [r]
    omega
  have hzero : Digit 0 := hSmall _ (by omega) (by decide) (by decide) (by decide)
  have hone : Digit 1 := hSmall _ (by omega) (by decide) (by decide) (by decide)
  have predecessors {u : ℕ} (hu : u ≤ m - 24) (hbad : ¬ Digit u) :
      2 ≤ u ∧ Digit (u - 1) ∧ Digit (u - 2) := by
    have h : u = 2 ∨ u = 14 ∨ u = 17 := by
      by_contra hno
      exact hbad (hSmall _ hu (by omega) (by omega) (by omega))
    exact ⟨by omega, hSmall _ (by omega) (by omega) (by omega) (by omega),
      hSmall _ (by omega) (by omega) (by omega) (by omega)⟩
  have missingBand {u : ℕ} (huLower : 18 ≤ u) (huUpper : u ≤ 2 * m - 24)
      (hbad : ¬ Digit u) : m - 23 ≤ u ∧ u ≤ m + 17 := by
    have hlo : ¬ u ≤ m - 24 := fun h => hbad (hSmall _ h (by omega) (by omega) (by omega))
    have hhi : ¬ m + 18 ≤ u := fun h => hbad (hUpper _ h huUpper)
    omega
  have hstep : P * (t - 1) + P = P * t := by
    calc
      P * (t - 1) + P = P * (t - 1) + P * 1 := by rw [Nat.mul_one]
      _ = P * t := by rw [← Nat.mul_add, Nat.sub_add_cancel htLower]
  have hstep₂ (ht : 2 ≤ t) : P * (t - 2) + P * 2 = P * t := by
    rw [← Nat.mul_add, Nat.sub_add_cancel ht]
  by_cases ht : Digit t
  · by_cases hr : Digit r
    · exact ⟨r, t, 0, hr, ht, hzero, by simpa using he⟩
    obtain ⟨hr₁, hr₂⟩ := missingBand hrLower (by omega) hr
    by_cases hp : Digit (t - 1)
    · have hres : Digit (r - H) := hSmall _ (by omega) (by omega) (by omega) (by omega)
      exact ⟨r - H, t - 1, 1, hres, hp, hone, by simp only [Nat.mul_one]; omega⟩
    obtain ⟨ht₂, hp₂, _⟩ := predecessors (u := t - 1) (by omega) hp
    have hp' : Digit (t - 2) := by simpa [Nat.sub_sub] using hp₂
    have hres : Digit (r + P - H) := hUpper _ (by omega) (by omega)
    have hsum := hstep₂ (by omega)
    exact ⟨r + P - H, t - 2, 1, hres, hp', hone, by simp only [Nat.mul_one]; omega⟩
  · obtain ⟨ht₂, hp₁, hp₂⟩ := predecessors htUpper ht
    by_cases hr : H + 18 ≤ r
    · have hres : Digit (r - H) := hSmall _ (by omega) (by omega) (by omega) (by omega)
      exact ⟨r - H, t - 1, 1, hres, hp₁, hone, by simp only [Nat.mul_one]; omega⟩
    by_cases hres : Digit (r + P)
    · exact ⟨r + P, t - 1, 0, hres, hp₁, hzero, by simp only [Nat.mul_zero, Nat.add_zero]; omega⟩
    have hres' : Digit (r + P - H) := by
      by_contra hbad
      obtain ⟨h₁, h₂⟩ := missingBand (u := r + P) (by omega) (by omega) hres
      obtain ⟨h₃, h₄⟩ := missingBand (u := r + P - H) (by omega) (by omega) hbad
      omega
    have hsum := hstep₂ ht₂
    exact ⟨r + P - H, t - 2, 1, hres', hp₂, hone, by simp only [Nat.mul_one]; omega⟩

end OddWeird
