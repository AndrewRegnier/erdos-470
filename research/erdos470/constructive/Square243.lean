import Parity242
open Internal470 Assembly210 Primitive215
namespace Square243
variable {m p a B D E z : ℕ}

theorem last (hm : 1<m) (pr : p.Prime) (fr : ¬p ∣ m)
    (prim : Primitive (m*p^(a+1))) (win : Window m B)
    (defi : sig m+D=2*m) (large : D+2*B≤p) (room : 3*(D+2*B)≤m)
    (eq : sig (m*p^(a+1))=2*(m*p^(a+1))+E) (ep : 0<E)
    (sq : m*p^(a+1)=z^2) : ¬(m*p^(a+1)).Weird := by
  intro hw
  obtain ⟨rfl,_⟩ := Tail239.single hm pr fr prim win defi large room eq ep hw
  simp only [zero_add,pow_one] at sq
  have dv : p ∣ z^2 := sq ▸ dvd_mul_left p m
  obtain ⟨t,ht⟩ := pr.dvd_of_dvd_pow dv
  rw [ht] at sq
  apply fr
  refine ⟨t^2,Nat.eq_of_mul_eq_mul_right pr.pos ?_⟩
  rw [sq]
  ring

theorem evenTail (hm : 1<m) (pr : p.Prime) (fr : ¬p ∣ m)
    (prim : Primitive (m*p^(a+1))) (win : Window m B)
    (defi : sig m+D=2*m) (large : D+2*B≤p) (room : 3*(D+2*B)≤m)
    (eq : sig (m*p^(a+1))=2*(m*p^(a+1))+E) (ep : 0<E)
    (even : Even (a+1)) : ¬(m*p^(a+1)).Weird := by
  intro hw
  have := (Tail239.single hm pr fr prim win defi large room eq ep hw).1
  have := Nat.even_iff.mp even
  omega

theorem oddDefect (oz : Odd z) (defi : sig (z^2)+D=2*z^2) :
    Odd D ∧ (D≠1 → 3≤D) := by
  have h := Nat.odd_iff.mp (Parity242.oddSigma oz)
  rw [Nat.odd_iff]
  omega
end Square243
