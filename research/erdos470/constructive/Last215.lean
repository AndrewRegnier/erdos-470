import Primitive215
open OddWeird Internal470 Assembly210 Primitive215
namespace Last215
variable {m p a B E N D : ℕ}

theorem last (hm : 1<m) (pr : p.Prime) (fr : ¬p ∣ m) (pow : N=m*p^(a+1))
    (prim : Primitive N) (window : Window m B) (defi : sig m+D=2*m)
    (large : D+2*B≤p) (room : 3*(D+2*B)≤m) (d2 : 2≤D)
    (eq : sig N=2*N+E) (ep : 0<E) (low : B≤E) : ¬N.Weird := by
  have hmN : m<N := by
    rw [pow]
    exact lt_mul_of_one_lt_right (by omega) (one_lt_pow₀ pr.one_lt (by omega))
  have hn : 0<N := by omega
  have dm : m ∣ N := pow.symm ▸ dvd_mul_right _ _
  have dp : p ∣ N := by rw [pow,pow_succ,← mul_assoc];exact dvd_mul_left _ _
  obtain ⟨top,_⟩ := deletionFull a hn prim pr fr pow eq
  obtain ⟨xs,nd,mem,mass,cov⟩ := window
  have tot := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=N)
  unfold sig at eq
  have sub : ∀ d ∈ xs, d ∈ N.properDivisors := by
    intro d hd
    obtain ⟨x,y⟩ := Nat.mem_properDivisors.mp (mem d hd)
    exact Nat.mem_properDivisors.mpr ⟨x.trans dm,y.trans hmN⟩
  have done : ∀ ys : List ℕ, ys.Nodup → (∀ d ∈ ys, d ∈ N.properDivisors) →
      Attains ys E → ¬N.Weird := by
    intro ys ny sy ay
    obtain ⟨t,ht,he⟩ := finsetOfAttains ay ny
    have s : t ⊆ N.properDivisors := fun d hd => sy d (ht d hd)
    have := Finset.sum_sdiff (f:=fun d : ℕ => d) s
    exact fun hw => hw.2 ⟨hn,N.properDivisors \ t,Finset.sdiff_subset,by omega⟩
  have add : ∀ x, x ∣ N → x<N → x ∉ xs → x+B≤E → E+B≤x+xs.sum → ¬N.Weird := by
    intro x dx lt nx le hi
    apply done (x::xs) (List.nodup_cons.mpr ⟨nx,nd⟩)
    · intro d hd
      rcases List.mem_cons.mp hd with rfl|e
      · exact Nat.mem_properDivisors.mpr ⟨dx,lt⟩
      exact sub d e
    have h := Attains.take x (cov (E-x) (by omega) (by omega))
    rwa [Nat.add_sub_of_le (by omega : x≤E)] at h
  by_cases first : E+B≤xs.sum
  · exact done _ nd sub (cov E low first)
  by_cases high : m+B≤E
  · exact add m dm hmN (fun h => (Nat.mem_properDivisors.mp (mem m h)).2.false) high (by omega)
  have bound : p+2*B≤xs.sum+1 := by
    by_contra! bad
    have hi : 2*m<3*p := by omega
    have lin := Rigid213.step pr fr 0
    simp only [zero_add,pow_zero,pow_one,mul_one] at lin
    cases a with
    | zero =>
      rw [pow] at eq
      simp only [zero_add,pow_one] at eq
      change sig (m*p)=2*(m*p)+E at eq
      have c : E+p*D=sig m := by nlinarith only [eq,lin,congrArg (fun x : ℕ => p*x) defi]
      nlinarith only [Nat.mul_le_mul_left p d2,c,bad,defi,mass,room,first,d2]
    | succ i =>
      have d : m*p ∣ N := by rw [pow,pow_succ,← mul_assoc,mul_comm];exact ⟨p^(i+1),by ring⟩
      have l : m*p<N := by
        rw [pow,pow_succ,mul_comm (p^(i+1)),← mul_assoc]
        exact lt_mul_of_one_lt_right (by have := pr.pos; positivity) (one_lt_pow₀ pr.one_lt (by omega))
      have h := prim _ d l
      have sat := sigSat pr fr (i+1+1)
      change sig N=2*N+E at eq
      rw [← pow,eq] at sat
      have pp := pr.one_lt
      have gt : 2*m*(p-1)<p*sig m := by
        apply Nat.lt_of_mul_lt_mul_right (a:=p^(i+1+1))
        rw [pow] at sat
        nlinarith only [sat,Nat.mul_pos (by omega : 0<p-1) ep]
      have pe : p-1+1=p := by omega
      have up : p*D<2*m := by
        nlinarith only [gt,congrArg (fun x : ℕ => p*x) defi,congrArg (fun x : ℕ => 2*m*x) pe]
      have dval : D=2 := by
        by_contra! e
        nlinarith only [up,hi,Nat.mul_le_mul_left p (show 3≤D by omega)]
      rw [dval] at up defi
      nlinarith only [h,lin,show p+1≤m by omega,congrArg (fun x : ℕ => p*x) defi,defi]
  exact add p dp (by omega) (fun h => fr (Nat.mem_properDivisors.mp (mem p h)).1) (by omega) (by omega)
#print axioms last
end Last215
