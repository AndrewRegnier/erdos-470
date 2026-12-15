import Survive246
open Internal470
namespace Saturate247
variable {C p j E L : ℕ}

theorem margin (pr : p.Prime) (fr : ¬p ∣ C)
    (eq : sig (C*p^j)=2*(C*p^j)+E) (ep : 0<E) :
    p^j ≤ sig C+(p-1)*E := by
  have id : (p-1)*(∑ i ∈ Finset.range (j+1), p^i)+1=p*p^j := by
    clear eq
    induction j with
    | zero => simp; have := pr.two_le; omega
    | succ j ih =>
      rw [Finset.sum_range_succ,Nat.mul_add,pow_succ']
      have t : p-1+1=p := by have := pr.two_le; omega
      calc
        _ = (p-1+1)*(p*p^j) := by rw [add_mul,one_mul];omega
        _ = _ := by rw [t]
  have h : p*sig C*p^j=2*(p-1)*C*p^j+(sig C+(p-1)*E) := by
    rw [sigPow pr fr] at eq
    nlinarith only [congrArg (fun x : ℕ => sig C*x) id, congrArg (fun x : ℕ => (p-1)*x) eq]
  have pos := Nat.mul_pos (show 0<p-1 by have := pr.two_le; omega) ep
  have lt : 2*(p-1)*C < p*sig C := by
    by_contra! bad
    have := Nat.mul_le_mul_right (p^j) bad
    omega
  have := Nat.mul_le_mul_right (p^j) (show 2*(p-1)*C+1≤p*sig C by omega)
  rw [add_mul,one_mul] at this
  omega

theorem cofactor (pr : p.Prime) (fr : ¬p ∣ C)
    (eq : sig (C*p^j)=2*(C*p^j)+E) (ep : 0<E)
    (big : L*(2*L+p*E) < C*p^j) : L<C := by
  by_contra! bad
  have m := margin pr fr eq ep
  have s : sig C ≤ 2*C+E := by
    apply Nat.le_of_mul_le_mul_right _ (pow_pos pr.pos j)
    rw [add_mul,mul_assoc]
    have g := sigGrow pr fr j
    have := Nat.le_mul_of_pos_right E (pow_pos pr.pos j)
    omega
  have u : p^j ≤ 2*L+p*E := by
    have r := congrArg (fun x : ℕ => x*E) (show p-1+1=p by have := pr.two_le; omega)
    simp only [add_mul,one_mul] at r
    omega
  exact big.not_ge (Nat.mul_le_mul bad u)

theorem floors (pr : p.Prime) (fr : ¬p ∣ C)
    (eq : sig (C*p^(j+1))=2*(C*p^(j+1))+E) (ep : 0<E)
    (big : L*(2*L+p*E) < C*p^(j+1)) (room : (p+2)*E ≤ 2*L) :
    sig (C*p^j)<2*(C*p^j) ∧ E<2*C-sig C ∧
    (j=0 ∧ sig C/(2*C-sig C)=p ∨ 0<j ∧ 2*C/(2*C-sig C)=p) := by
  have c := cofactor pr fr eq ep big
  have low : (p+2)*E<2*C := by omega
  have ec : E<C := by rw [add_mul] at low; omega
  exact ⟨Survive246.deletion pr fr eq (Nat.mul_lt_mul_of_pos_right ec (pow_pos pr.pos _)),
    Rigid213.rigid pr fr ep low eq⟩
end Saturate247
