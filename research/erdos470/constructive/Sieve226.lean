import Cyclo223
open Internal470
namespace Sieve226

theorem avoid {q C a E r : ℕ} (hp : q.Prime) (fresh : ¬q ∣ C)
    (odd : 2 ∣ a+1) (eq : sig (C*q^a) = 2*(C*q^a)+E)
    (hr : r.Prime) (ne : r ≠ 2) (re : r ∣ E) (ep : 0<E)
    (rough : ∀ d, d ∣ C*q^a → 1<d → E<d) : ¬ r ∣ q+1 := by
  intro bad
  have step : q+1 ∣ ∑ i ∈ Finset.range (a+1), q^i := by
    have h := Cyclo223.block (q := q) odd
    simpa [Finset.sum_range_succ,add_comm] using h
  have h : r ∣ sig (C*q^a) := by
    rw [sigPow hp fresh]
    exact dvd_mul_of_dvd_right (bad.trans step) _
  rw [eq] at h
  have main : r ∣ 2*(C*q^a) := (Nat.dvd_add_iff_left re).mpr h
  have rd : r ∣ C*q^a := (hr.dvd_mul.mp main).resolve_left
    (fun e => ne ((Nat.prime_dvd_prime_iff_eq hr Nat.prime_two).mp e))
  exact (rough r rd hr.one_lt).not_ge (Nat.le_of_dvd ep re)

theorem truncated {S A : Finset ℕ} (w : ℕ → ℚ) (u : ℚ)
    (allowed : ∀ i ∈ S, u < w i → i ∈ A) :
    (∑ i ∈ S, w i) ≤ S.card*u + ∑ i ∈ A, max (w i-u) 0 := by
  have h : (∑ i ∈ S, max (w i-u) 0) ≤ ∑ i ∈ A, max (w i-u) 0 := by
    have eq : (∑ i ∈ S, max (w i-u) 0) =
        ∑ i ∈ S ∩ A, max (w i-u) 0 := by
      symm
      apply Finset.sum_subset (Finset.inter_subset_left)
      intro i hi hn
      exact max_eq_right (sub_nonpos.mpr (le_of_not_gt
        (fun lt => hn (Finset.mem_inter.mpr ⟨hi,allowed i hi lt⟩))))
    rw [eq]
    exact Finset.sum_le_sum_of_subset_of_nonneg Finset.inter_subset_right
      (fun _ _ _ => le_max_right _ _)
  calc
    _ ≤ ∑ i ∈ S, (u + max (w i-u) 0) := by
      apply Finset.sum_le_sum
      intro i _
      rw [add_comm]
      exact sub_le_iff_le_add.mp (le_max_left _ _)
    _ ≤ _ := by rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul]; gcongr
end Sieve226
