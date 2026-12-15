import Prime231
open Internal470
namespace Survive246
variable {C p a E M : ℕ}

theorem deletion (pr : p.Prime) (fr : ¬p ∣ C)
    (eq : sig (C*p^(a+1))=2*(C*p^(a+1))+E)
    (low : E*p^(a+1)<C*p^(a+1)) :
    sig (C*p^a)<2*(C*p^a) := by
  have ec := Nat.lt_of_mul_lt_mul_right low
  have cs : C≤sig C := Finset.single_le_sum (f:=fun d : ℕ => d) (fun _ _ => Nat.zero_le _)
    (Nat.mem_divisors.mpr ⟨dvd_refl C,by omega⟩)
  rw [Rigid213.step pr fr] at eq
  by_contra! ge
  nlinarith only [eq,cs,ec,Nat.mul_le_mul_left p ge,pow_succ p a]

theorem survive (pr : p.Prime) (fr : ¬p ∣ C)
    (eq : sig (C*p^(a+1))=2*(C*p^(a+1))+E)
    (low : E*p^(a+1)<C*p^(a+1))
    (dv : M ∣ C*p^(a+1)) (ab : 2*M≤sig M) :
    p^(a+1) ∣ M := by
  obtain ⟨k,hk⟩ := dv
  have pos : 0<C*p^(a+1) := by omega
  have free : ¬p ∣ k := by
    rintro ⟨j,rfl⟩
    have h : C*p^a=M*j := by
      apply Nat.eq_of_mul_eq_mul_right pr.pos
      rw [mul_assoc,← pow_succ,hk,mul_assoc,mul_comm j]
    have mp : 0<M*j := by
      rw [← h]
      exact Nat.mul_pos (Nat.pos_of_mul_pos_right pos) (pow_pos pr.pos _)
    have d := deletion pr fr eq low
    rw [h] at d
    nlinarith only [d,Prime231.scale mp,Nat.mul_le_mul_right j ab]
  have cop := (pr.coprime_iff_not_dvd.mpr free).pow_left (a+1)
  exact cop.dvd_of_dvd_mul_right (hk ▸ dvd_mul_left (p^(a+1)) C : p^(a+1) ∣ M*k)

end Survive246
