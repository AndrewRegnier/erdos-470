import Multi
open Internal470
namespace Cyclo223

theorem block {q d n : ℕ} (h : d ∣ n) :
    (∑ j ∈ Finset.range d, q^j) ∣ ∑ j ∈ Finset.range n, q^j := by
  obtain ⟨u,rfl⟩ := h
  induction u with
  | zero => simp
  | succ u ih =>
    rw [Nat.mul_succ, Finset.sum_range_add]
    apply dvd_add ih
    simp_rw [pow_add]
    rw [← Finset.mul_sum]
    exact dvd_mul_left _ _

theorem signedNorm {q a d C L s r : ℕ} (hp : q.Prime) (hf : ¬ q ∣ C)
    (hd : d ∣ a+1) (sq : C*q^a = L*s^2)
    (hr : r ∣ ∑ i ∈ Finset.range d, q^i)
    (F : ℤ) (he : F = (sig (C*q^a) : ℤ) - 2*((C*q^a : ℕ) : ℤ)) :
    (r : ℤ) ∣ (2*(L:ℤ)*s)^2 + 2*L*F := by
  have h : r ∣ sig (C*q^a) := by
    rw [sigPow hp hf]
    exact dvd_mul_of_dvd_right (hr.trans (block hd)) _
  have hz : (r : ℤ) ∣ (sig (C*q^a) : ℤ) := by exact_mod_cast h
  rw [sq] at he hz
  push_cast at he
  rw [he, show (2*(L:ℤ)*s)^2 + 2*L*((sig (L*s^2) : ℤ) - 2*((L:ℤ)*s^2)) =
      2*L*(sig (L*s^2) : ℤ) by ring]
  exact dvd_mul_of_dvd_right hz _

end Cyclo223
