import Last235
open OddWeird Internal470
namespace Pool238

theorem trim {keep full : List ℕ} (sub : keep.Sublist full)
    {x : ℕ} (hit : Attains full x) :
    ∃ y ≤ x, x + keep.sum ≤ y + full.sum ∧ Attains keep y := by
  induction sub generalizing x with
  | slnil =>
    cases hit
    exact ⟨0, le_rfl, le_rfl, .empty⟩
  | cons a _ ih =>
    cases hit with
    | skip _ h =>
      obtain ⟨y, hy, bound, ok⟩ := ih h
      exact ⟨y, hy, by rw [List.sum_cons]; omega, ok⟩
    | take _ h =>
      obtain ⟨y, hy, bound, ok⟩ := ih h
      exact ⟨y, by omega, by rw [List.sum_cons]; omega, ok⟩
  | cons_cons a _ ih =>
    cases hit with
    | skip _ h =>
      obtain ⟨y, hy, bound, ok⟩ := ih h
      exact ⟨y, hy, by simp only [List.sum_cons]; omega, .skip a ok⟩
    | take _ h =>
      obtain ⟨y, hy, bound, ok⟩ := ih h
      exact ⟨a+y, by omega, by simp only [List.sum_cons]; omega, .take a ok⟩

theorem deletion {keep full : List ℕ} {B J : ℕ}
    (sub : keep.Sublist full) (mass : full.sum = keep.sum + J)
    (gap : Gap full B) : Gap keep (B+J) := by
  intro t ht
  obtain ⟨x, hx, lo, hit⟩ := gap t (by omega)
  obtain ⟨y, hy, bound, ok⟩ := trim sub hit
  exact ⟨y, by omega, by omega, ok⟩

theorem pool {xs keep full : List ℕ} {r B J K L : ℕ}
    (sub : keep.Sublist full) (mass : full.sum = keep.sum + J)
    (base : Covers full B) (bp : 0 < B) (wide : 2*B ≤ full.sum)
    (start : Covers xs L) (total : xs.sum = K + r*J)
    (rp : 0 < r) (fit : r*B + 2*L ≤ K+1) :
    Covers (xs ++ keep.map (r * ·)) L := by
  apply narrow start (deletion sub mass (Last235.spacing bp wide base)) rp
  rw [mul_add]
  omega

end Pool238
