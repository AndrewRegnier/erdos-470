import One216
import Last235
open OddWeird Internal470 Primitive215
namespace Unequal245
variable {C q i E M r G : ℕ} {xs ys : List ℕ}

theorem growth (pr : q.Prime) (fr : ¬q ∣ C) (hi : 4 ≤ i)
    (eq : sig (C*q^i)=2*(C*q^i)+E) (ep : 0<E) :
    q^3+sig C ≤ E+2*C := by
  have sat := sigSat pr fr i
  rw [eq] at sat
  have qp := pr.one_lt
  have gt : 2*C*(q-1)<q*sig C := by
    apply Nat.lt_of_mul_lt_mul_right (a:=q^i)
    nlinarith only [sat,Nat.mul_pos (by omega : 0<q-1) ep]
  have inc : 2*C*q+1≤q*sig C+2*C := by
    nlinarith only [gt,congrArg (fun x : ℕ => 2*C*x) (show q-1+1=q by omega)]
  have aux : ∀ j : ℕ, 2*(C*q^(j+1))+q^j+sig C ≤ sig (C*q^(j+1))+2*C := by
    intro j
    induction j with
    | zero =>
      rw [Rigid213.step pr fr, pow_zero, pow_one,mul_one]
      nlinarith only [inc]
    | succ j ih =>
      rw [Rigid213.step pr fr (j+1), pow_succ q (j+1)]
      have g := Nat.mul_le_mul_left q ih
      rw [pow_succ q j] at g ⊢
      nlinarith only [g,inc]
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le hi
  have a := aux (3+j)
  rw [show 3+j+1=i by omega,eq] at a
  have b := Nat.pow_le_pow_right pr.pos (show 3≤3+j by omega)
  omega

theorem join (cv : Covers xs M) (gp : Gap ys G) (rp : 0<r)
    (fit : r^2*G+2*M ≤ xs.sum+1) :
    Covers ((xs ++ ys.map (r * ·)) ++ ys.map (r^2 * ·)) M := by
  have h := Nat.mul_le_mul_right G (show r≤r^2 by
    simpa [pow_two] using Nat.mul_le_mul_left r rp)
  apply narrow (narrow cv gp rp (by omega)) gp (pow_pos rp _)
  rw [List.sum_append]
  omega

theorem exclude (pr : q.Prime) (fr : ¬q ∣ C) (hi : 4 ≤ i)
    (eq : sig (C*q^i)=2*(C*q^i)+E) (ep : 0<E)
    (prim : Primitive (C*q^i)) (cp : 0<C)
    (room : 2*C+M ≤ q^3+sig C)
    (cv : Covers xs M) (gp : Gap ys G) (rp : 0<r)
    (fit : r^2*G+2*M ≤ xs.sum+1)
    (top : sig C+M ≤ xs.sum+r*ys.sum+r^2*ys.sum)
    (nd : ((xs ++ ys.map (r * ·)) ++ ys.map (r^2 * ·)).Nodup)
    (sub : ∀ d ∈ ((xs ++ ys.map (r * ·)) ++ ys.map (r^2 * ·)),
      d ∈ (C*q^i).properDivisors) : ¬(C*q^i).Weird := by
  have low := growth pr fr hi eq ep
  have up : E+q≤sig C := by
    cases i with
    | zero => omega
    | succ j => exact (deletionFull j (Nat.mul_pos cp (pow_pos pr.pos _)) prim pr fr rfl eq).1
  have hit := join cv gp rp fit E (by omega) (by
    rw [List.sum_append,List.sum_append,scaledTotal,scaledTotal]
    omega)
  obtain ⟨s,ss,tot⟩ := finsetOfAttains hit nd
  intro hw
  exact (One216.excess (Nat.mul_pos cp (pow_pos pr.pos _)) ep eq).mp hw
    ⟨s,fun d h => sub d (ss d h),tot⟩
end Unequal245
