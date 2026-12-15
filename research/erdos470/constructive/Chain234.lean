import Mathlib.Tactic.Linarith

namespace Chain234

/-- The next copy has index multiplier (c+1)/c.  F bounds the
    positive error after clearing c, and vanishes for a deficient extension. -/
theorem omitted {W D c Y F : ℕ}
    (close : Y*D < 2*W)
    (extend : 2*W ≤ (c+1)*D + F)
    (small : Y*F ≤ 2*W) : Y ≤ c+1 := by
  by_contra! h
  have hh : c+2 ≤ Y := by omega
  have hp : 0<c+1 := by omega
  nlinarith only [Nat.mul_le_mul_left Y extend,small,
    Nat.mul_lt_mul_of_pos_left close hp, Nat.mul_le_mul_right (2*W) hh]

theorem cutoff {α : Type*} {A S : Set α} {cost : α → ℕ} {Y W D : ℕ}
    (sub : A ⊆ S) (close : Y*D < 2*W)
    (inside : ∀ x ∈ A, cost x + 1 < Y)
    (outside : ∀ x ∈ S, x ∉ A → ∃ c F : ℕ, c ≤ cost x ∧
      2*W ≤ (c+1)*D + F ∧ Y*F ≤ 2*W) :
    A = {x ∈ S | cost x + 1 < Y} := by
  ext x
  constructor
  · exact fun h => ⟨sub h,inside x h⟩
  · rintro ⟨hx,lt⟩
    by_contra no
    obtain ⟨c,F,le,e,s⟩ := outside x hx no
    have := omitted close e s
    omega

theorem chain {α : Type*} (S : Set α) (cost : α → ℕ) (Y Z : ℕ) :
    {x ∈ S | cost x + 1 < Y} ⊆ {x ∈ S | cost x + 1 < Z} ∨
    {x ∈ S | cost x + 1 < Z} ⊆ {x ∈ S | cost x + 1 < Y} := by
  rcases le_total Y Z with h|h
  · exact .inl fun _ hx => ⟨hx.1,hx.2.trans_le h⟩
  · exact .inr fun _ hx => ⟨hx.1,hx.2.trans_le h⟩

theorem exclude {W D c F h B G : ℕ} (extend : 2*W ≤ (c+1)*D + F)
    (room : (c+1)*(h*B) + F < 2*W) (gap : G ≤ B) : h*G ≤ D := by
  by_contra! bad
  have v := Nat.mul_le_mul_left h gap
  have := Nat.mul_le_mul_left (c+1) (show D ≤ h*B by omega)
  omega

end Chain234
