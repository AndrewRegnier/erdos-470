import Multi
open Internal470
namespace Rigid213
variable {p C E a : ℕ}
theorem step (pr : p.Prime) (fr : ¬p ∣ C) (i : ℕ) :
    sig (C*p^(i+1)) = p*sig (C*p^i)+sig C := by
  rw [sigPow pr fr,sigPow pr fr,Finset.sum_range_succ' (fun j => p^j) (i+1)]
  simp only [pow_succ',pow_zero,← Finset.mul_sum]
  ring

theorem rigid (pr : p.Prime) (fr : ¬p ∣ C) (ep : 0<E)
    (low : (p+2)*E<2*C)
    (eq : sig (C*p^(a+1))=2*(C*p^(a+1))+E) :
    E<2*C-sig C ∧
    (a=0 ∧ sig C/(2*C-sig C)=p ∨ 0<a ∧ 2*C/(2*C-sig C)=p) := by
  have lin : p*sig C+sig C ≤ 2*(C*p)+E := by
    by_contra! bad
    have all : ∀ i, 2*(C*p^(i+1))+E < sig (C*p^(i+1)) := by
      intro i
      induction i with
      | zero => rw [step pr fr]; simpa using bad
      | succ i ih =>
        rw [step pr fr]
        have hi := Nat.mul_lt_mul_of_pos_left ih pr.pos
        have h := Nat.le_mul_of_pos_left E pr.pos
        nlinarith only [hi,h,pow_succ' p (i+1),Nat.zero_le (sig C)]
    exact (all a).ne eq.symm
  have lt : sig C+E<2*C := by
    by_contra! bad
    nlinarith only [lin,low,bad,Nat.mul_le_mul_left p bad]
  let D := 2*C-sig C
  have de : E<D := by unfold D;omega
  have id : sig C+D=2*C := by unfold D;omega
  have dp : 0<D := by omega
  refine ⟨de,?_⟩
  cases a with
  | zero =>
    rw [step pr fr] at eq
    simp only [zero_add,pow_zero,mul_one,pow_one] at eq
    have ee : sig C=p*D+E := by nlinarith only [eq,congrArg (fun x : ℕ => x*p) id]
    exact .inl ⟨rfl,Nat.div_eq_of_lt_le (by change p*D ≤ sig C;omega)
      (by change sig C<(p+1)*D;rw [add_mul,one_mul];omega)⟩
  | succ i =>
    have below : sig C < p*D := by
      by_contra! bad
      have all : ∀ j, 2*(C*p^(j+1)) ≤ sig (C*p^(j+1)) := by
        intro j
        induction j with
        | zero =>
          rw [step pr fr]
          simp only [zero_add,pow_zero,mul_one,pow_one]
          nlinarith only [bad,congrArg (fun x : ℕ => p*x) id]
        | succ j ih =>
          rw [step pr fr,pow_succ' p (j+1)]
          nlinarith only [Nat.mul_le_mul_left p ih,Nat.zero_le (sig C)]
      rw [step pr fr,pow_succ' p (i+1)] at eq
      have cs : C≤sig C := by
        have cp : C≠0 := by omega
        exact Finset.single_le_sum (f:=fun d : ℕ => d) (fun _ _ => Nat.zero_le _)
          (Nat.mem_divisors.mpr ⟨dvd_refl C,cp⟩)
      nlinarith only [eq,Nat.mul_le_mul_left p (all i),cs,low,Nat.zero_le (p*E)]
    have sat := sigSat pr fr (i+1+1)
    rw [eq] at sat
    have pp := pr.one_lt
    have gt : 2*C*(p-1)<p*sig C := by
      apply Nat.lt_of_mul_lt_mul_right (a:=p^(i+1+1))
      nlinarith only [sat,Nat.mul_pos (by omega : 0<p-1) ep]
    have up : p*D<2*C := by
      have pe : p-1+1=p := by omega
      nlinarith only [gt,congrArg (fun x : ℕ => p*x) id,congrArg (fun x : ℕ => 2*C*x) pe]
    exact .inr ⟨by omega,Nat.div_eq_of_lt_le
      (by change p*D≤2*C;omega)
      (by change 2*C<(p+1)*D;rw [add_mul,one_mul];omega)⟩
#print axioms rigid
end Rigid213
