import Last215
open OddWeird Internal470 Assembly210 Primitive215
namespace Tail239
variable {m p a B E D : ℕ}

private theorem parity (op : Odd p) (a : ℕ) :
    (∑ i ∈ Finset.range a, p^i) % 2 = a % 2 := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [Finset.sum_range_succ]
    have h := Nat.odd_iff.mp (op.pow (n := a))
    omega

theorem square (om : Odd m) (os : Odd (sig m)) : ∃ x : ℕ, m=x*x := by
  induction m using Nat.strong_induction_on with
  | h m ih =>
    by_cases one : m=1
    · exact ⟨1, by omega⟩
    have pr := Nat.minFac_prime one
    have dv := Nat.minFac_dvd m
    obtain ⟨c,i,fr,eq⟩ := splitPower (show 0<m by
      have := Nat.odd_iff.mp om
      omega) pr
    have ip : 0<i := by
      by_contra! bad
      rw [show i=0 by omega,pow_zero,mul_one] at eq
      exact fr (eq ▸ dv : m.minFac ∣ c)
    have cp : 0<c := by
      by_contra! bad
      have := Nat.odd_iff.mp om
      rw [show c=0 by omega,zero_mul] at eq
      omega
    have lt : c<m := (lt_mul_of_one_lt_right cp (one_lt_pow₀ pr.one_lt ip.ne')).trans_eq eq.symm
    have oddc := om.of_dvd_nat (show c ∣ m from ⟨_,eq⟩)
    have step := sigPow pr fr i
    rw [← eq] at step
    rw [step,Nat.odd_mul] at os
    obtain ⟨x,hx⟩ := ih c lt oddc os.1
    have he := parity (om.of_dvd_nat dv) (i+1)
    have ho := Nat.odd_iff.mp os.2
    have ei : Even i := Nat.even_iff.mpr (by omega)
    obtain ⟨j,hj⟩ := ei
    exact ⟨x*m.minFac^j, by exact eq.trans (by rw [hx,hj,pow_add]; ring)⟩

theorem single (hm : 1<m) (pr : p.Prime) (fr : ¬p ∣ m)
    (prim : Primitive (m*p^(a+1))) (win : Window m B)
    (defi : sig m+D=2*m) (large : D+2*B≤p) (room : 3*(D+2*B)≤m)
    (eq : sig (m*p^(a+1))=2*(m*p^(a+1))+E) (ep : 0<E)
    (weird : (m*p^(a+1)).Weird) : a=0 ∧ (2≤D → E<B) := by
  have low : 2≤D → E<B := by
    intro d
    by_contra! bad
    exact Last215.last hm pr fr (a:=a) rfl prim win defi large room d eq ep bad weird
  refine ⟨?_,low⟩
  cases a with
  | zero => rfl
  | succ i =>
    have sat := sigSat pr fr (i+1+1)
    have pp := pr.one_lt
    rw [eq] at sat
    have gt : 2*m*(p-1)<p*sig m := by
      apply Nat.lt_of_mul_lt_mul_right (a:=p^(i+1+1))
      nlinarith only [sat,Nat.mul_pos (by omega : 0<p-1) ep]
    have up : p*D<2*m := by
      nlinarith only [gt,congrArg (fun x : ℕ => p*x) defi,
        congrArg (fun x : ℕ => 2*m*x) (show p-1+1=p by omega)]
    have div : m*p ∣ m*p^(i+1+1) := ⟨p^(i+1),by rw [pow_succ'];ring⟩
    have lt : m*p<m*p^(i+1+1) := by
      rw [pow_succ',← mul_assoc]
      exact lt_mul_of_one_lt_right (Nat.mul_pos (by omega) pr.pos)
        (one_lt_pow₀ pp (by omega))
    have hd := prim _ div lt
    have lin := Rigid213.step pr fr 0
    simp only [zero_add,pow_zero,pow_one,mul_one] at lin
    have h : sig (m*p)+p*D=2*(m*p)+sig m := by
      nlinarith only [lin,congrArg (fun x : ℕ => p*x) defi]
    have small := low (by omega)
    have ab : ∀ j : ℕ, 2*(m*p^(j+1+1))+B≤sig (m*p^(j+1+1)) := by
      intro j
      induction j with
      | zero =>
        rw [Rigid213.step pr fr, pow_succ, pow_one]
        nlinarith only [Nat.mul_le_mul_left p (show 2*(m*p)+1≤sig (m*p)+D by omega),
          up,defi,large]
      | succ j ih =>
        rw [Rigid213.step pr fr,pow_succ]
        nlinarith only [Nat.mul_le_mul_left p ih,Nat.le_mul_of_pos_left B pr.pos,
          Nat.zero_le (sig m)]
    have := ab i
    omega

theorem nonsquare (hm : 1<m) (om : Odd m) (ns : ¬∃ x : ℕ, m=x*x)
    (pr : p.Prime) (fr : ¬p ∣ m) (prim : Primitive (m*p^(a+1))) (win : Window m B)
    (defi : sig m+D=2*m) (large : D+2*B≤p) (room : 3*(D+2*B)≤m)
    (eq : sig (m*p^(a+1))=2*(m*p^(a+1))+E) (ep : 0<E)
    (weird : (m*p^(a+1)).Weird) : a=0 ∧ 2≤D ∧ E<B := by
  have even := Nat.even_iff.mp (Nat.not_odd_iff_even.mp (fun os => ns (square om os)))
  have hd := prim m (dvd_mul_right _ _) (lt_mul_of_one_lt_right (by omega)
    (one_lt_pow₀ pr.one_lt (by omega)))
  have d : 2≤D := by omega
  have res := single hm pr fr prim win defi large room eq ep weird
  exact ⟨res.1,d,res.2 d⟩

end Tail239
