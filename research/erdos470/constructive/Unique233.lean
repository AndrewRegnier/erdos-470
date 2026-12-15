import Full221
import Rigid213
open Floor209 Weighted220
namespace Unique233
variable {p t a b C W V E P : ℕ}

theorem lower (pr : p.Prime) (fr : ¬p ∣ C) (ep : 0<E)
    (low : (p+2)*E<2*C)
    (eq : sig (C*p^(a+1))=2*(C*p^(a+1))+E) :
    2*C*(p-2)<p*(p*D (C*p^a)) := by
  have he : E<2*C-sig C ∧
      (a=0 ∧ sig C/(2*C-sig C)=p ∨ 0<a ∧ 2*C/(2*C-sig C)=p) :=
    Rigid213.rigid pr fr ep low eq
  have fl : p*(2*C-sig C) ≤ 2*C := by
    rcases he.2 with h|h
    · have u := Nat.div_mul_le_self (sig C) (2*C-sig C)
      rw [h.2] at u
      omega
    · have u := Nat.div_mul_le_self (2*C) (2*C-sig C)
      rwa [h.2] at u
  have step : sig (C*p^(a+1)) = p*sig (C*p^a)+sig C := Rigid213.step pr fr a
  rw [step,pow_succ' p a] at eq
  have h := he.1
  have hd : sig C + (2*C-sig C) = 2*C := by omega
  have le : sig C ≤ p*D (C*p^a)+E := by
    unfold D
    rw [Nat.mul_sub]
    have i : p*sig (C*p^a)+sig C=p*(2*(C*p^a))+E := by
      rw [eq]; ring
    omega
  have pp := pr.two_le
  nlinarith only [Nat.mul_le_mul_left p le, congrArg (fun x => p*x) hd,
    fl,low,Nat.zero_le E,congrArg (fun x => 2*C*x) (Nat.sub_add_cancel pp)]

theorem separate (pr : p.Prime) (fr : ¬p ∣ C) (ep : 0<E)
    (low : (p+2)*E<2*C)
    (eq : sig (C*p^(a+1))=2*(C*p^(a+1))+E)
    (pt : P≤t) (pp : P≤p) (big : 2<P)
    (bound : t^(b+1)*D (C*p^a)<2*(C*p^a)) :
    (P-2)*t^b < p^(a+1) := by
  have lo := lower pr fr ep low eq
  by_contra! bad
  have cross : p*p*p^a ≤ (p-2)*t^(b+1) := by
    rw [pow_succ'] at bad
    rw [pow_succ']
    have u : p*(P-2)≤(p-2)*t := by
      have k := Nat.mul_le_mul_left (p-2) pt
      nlinarith only [k,pp,congrArg (fun x => x*P) (Nat.sub_add_cancel (show 2≤p by omega)),
        congrArg (fun x => p*x) (Nat.sub_add_cancel big.le)]
    nlinarith only [Nat.mul_le_mul_left p bad,Nat.mul_le_mul_right (t^b) u]
  nlinarith only [Nat.mul_le_mul_left (2*C) cross,
    Nat.mul_le_mul_right (t^(b+1)) lo.le,
    Nat.mul_lt_mul_of_pos_left bound (Nat.mul_pos pr.pos pr.pos)]

theorem unique {x y : ℕ} (big : 2<P)
    (left : (P-2)*x<y) (right : (P-2)*y<x) : False := by
  have pos : 0<P-2 := by omega
  have := Nat.le_mul_of_pos_left x pos
  have := Nat.le_mul_of_pos_left y pos
  omega
end Unique233
