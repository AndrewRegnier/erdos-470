import Multi
open Internal470
namespace Norm222

theorem factor (q a : ℕ) :
    q^2+q+1 ∣ ∑ i ∈ Finset.range (3*(a+1)), q^i := by
  induction a with
  | zero =>
    simp [Finset.sum_range_succ]
    exact dvd_of_eq (by ring)
  | succ a ih =>
    rw [Nat.mul_succ 3 (a+1), Finset.sum_range_add]
    apply dvd_add ih
    refine ⟨q^(3*(a+1)), ?_⟩
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, pow_add]
    ring

theorem obstruction {q a C L s r : ℕ} (hp : q.Prime) (hf : ¬ q ∣ C)
    (sq : C*q^(3*a+2) = L*s^2) (hr : r ∣ q^2+q+1)
    (F : ℤ) (he : F = (sig (C*q^(3*a+2)) : ℤ) - 2*((C*q^(3*a+2) : ℕ) : ℤ)) :
    (r : ℤ) ∣ (2*(L:ℤ)*s)^2 + 2*L*F := by
  have h : r ∣ sig (C*q^(3*a+2)) := by
    rw [sigPow hp hf, show 3*a+2+1 = 3*(a+1) by omega]
    exact dvd_mul_of_dvd_right (hr.trans (factor q a)) _
  have hz : (r : ℤ) ∣ (sig (C*q^(3*a+2)) : ℤ) := by exact_mod_cast h
  rw [sq] at he hz
  push_cast at he
  rw [he, show (2*(L:ℤ)*s)^2 + 2*L*((sig (L*s^2) : ℤ) - 2*((L:ℤ)*s^2)) =
      2*L*(sig (L*s^2) : ℤ) by ring]
  exact dvd_mul_of_dvd_right hz _

end Norm222
