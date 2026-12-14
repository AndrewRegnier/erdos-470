import Sparse210
open Internal470
namespace Boundary210

theorem reach {m n p k : ℕ} (tail : Tail m n p k) (hab : 2*n<sig n)
    (hm : 0<m) (hp : 2≤p) (hd : sig m<2*m) :
    (2*m-sig m)*(p-1)<k*sig m := by
  have hb := tail.bound
  apply lt_of_mul_lt_mul_right _ (Nat.zero_le n)
  have lt := Nat.mul_lt_mul_of_pos_right
    (Nat.mul_lt_mul_of_pos_left hab (show 0<p-1 by omega)) hm
  have he : 2*m-sig m+sig m=2*m := by omega
  linarith only [lt,hb,congrArg (fun x => x*(p-1)*n) he]

/-- A failed insertion forces small absolute deficiency, even after
    cancelling the full divisor sum of the previously inserted scales. -/
theorem bottleneck {m u n p k G F : ℕ} (co : m.Coprime u)
    (tail : Tail (m*u) n p k) (ab : 2*n<sig n)
    (pos : 0<m*u) (hp : 2≤p) (hd : sig (m*u)<2*(m*u)) (hg : 0<G)
    (fail : sig u*(sig m-m) < p*G+F) :
    (2*(m*u)-sig (m*u))*(sig m-m) <
      k*G*sig m+(F+G-1)*(2*m-sig m) := by
  have h := reach tail ab pos hp hd
  have mul : sig (m*u)=sig m*sig u := co.sum_divisors_mul
  have up : 0<u := Nat.pos_of_mul_pos_left pos
  have us : u ≤ sig u := Finset.single_le_sum (f:=fun w : ℕ => w) (fun _ _ => Nat.zero_le _)
    (Nat.mem_divisors.mpr ⟨dvd_refl _,up.ne'⟩)
  have d : 2*(m*u)-sig (m*u) ≤ (2*m-sig m)*sig u := by
    rw [Nat.sub_mul,mul]
    exact Nat.sub_le_sub_right (by rw [← mul_assoc]; exact Nat.mul_le_mul_left _ us) _
  have width : sig u*(sig m-m) ≤ (p-1)*G+(F+G-1) := by
    have e := congrArg (· * G) (show p-1+1=p by omega)
    rw [add_mul,one_mul] at e
    omega
  apply lt_of_mul_lt_mul_right _ (Nat.zero_le (sig u))
  have a := Nat.mul_le_mul_left (2*(m*u)-sig (m*u)) width
  have b := Nat.mul_lt_mul_of_pos_right h hg
  have c := Nat.mul_le_mul_right (F+G-1) d
  rw [mul] at a b c ⊢
  linarith only [a,b,c]

#print axioms reach
#print axioms bottleneck
end Boundary210
