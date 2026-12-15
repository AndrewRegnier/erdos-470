import Weighted211
import Sparse210
open Weighted211 Sparse210
namespace Block225
variable {W p z m B : ℕ} {S : Finset ℕ}

theorem pay (pos : 0<W) (dz : z ∣ W) (one : 1<z) (comp : ¬z.Prime)
    (rangeW : ∀ t, Nat.Prime t → t ∣ W → p≤t ∧ t<p*p)
    (keys : ∀ t ∈ S, Nat.Prime t ∧ t ∣ W)
    (mass : W*(2*B) ≤ (∑ t ∈ S,W/t)*m) :
    z*(2*B) ≤ (∑ w ∈ pre W z,w)*m := by
  have zp := Nat.pos_of_dvd_of_pos dz pos
  obtain ⟨a,pa,da⟩ := Nat.exists_prime_and_dvd one.ne'
  obtain ⟨c,hc⟩ := da
  have cn : c ≠ 1 := by
    intro e
    rw [e,mul_one] at hc
    exact comp (hc.symm ▸ pa)
  obtain ⟨b,pb,db⟩ := Nat.exists_prime_and_dvd cn
  obtain ⟨v,hv⟩ := db
  have fact : ∃ x y, x.Prime ∧ y.Prime ∧ x≤y ∧ z=x*y*v := by
    rcases le_total a b with h|h
    · exact ⟨a,b,pa,pb,h,by rw [hc,hv,mul_assoc]⟩
    · exact ⟨b,a,pb,pa,h,by rw [hc,hv,mul_comm b a,mul_assoc]⟩
  obtain ⟨x,y,px,py,xy,eq⟩ := fact
  rw [eq] at dz zp ⊢
  have xr := rangeW x px ((dvd_mul_of_dvd_left (dvd_mul_right x y) v).trans dz)
  have yr := rangeW y py ((dvd_mul_of_dvd_left (dvd_mul_left y x) v).trans dz)
  have pairs : ∀ t ∈ S, Nat.Prime t ∧ t ∣ W ∧ y≤t*t ∧ t<x*y := by
    intro t ht
    obtain ⟨pt,dt⟩ := keys t ht
    obtain ⟨lo,hi⟩ := rangeW t pt dt
    exact ⟨pt,dt,yr.2.le.trans (Nat.mul_le_mul lo lo),hi.trans_le (Nat.mul_le_mul xr.1 yr.1)⟩
  obtain ⟨f,inj,ok⟩ := earlier px.pos xy (Nat.pos_of_mul_pos_left zp) dz pairs
  apply cost (ys := [m]) (S := pre W (x*y*v)) pos inj _ (by simpa using mass) |>.trans
  · simp
  intro t ht
  obtain ⟨dv,lt,le⟩ := ok t ht
  exact ⟨Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dv,pos.ne'⟩,lt⟩,le⟩

theorem size (keys : ∀ t ∈ S, Nat.Prime t ∧ t ∣ W ∧ p≤t) (pos : 0<W) :
    p^S.card ≤ W := by
  have dvd : (∏ t ∈ S,t) ∣ W := by
    induction S using Finset.induction_on with
    | empty => simp
    | @insert t S fresh ih =>
      have h := keys t (Finset.mem_insert_self _ _)
      have rest : ∀ i ∈ S, Nat.Prime i ∧ i ∣ W ∧ p≤i :=
        fun i hi => keys i (Finset.mem_insert_of_mem hi)
      rw [Finset.prod_insert fresh]
      have cop : t.Coprime (∏ i ∈ S,i) := by
        apply h.1.coprime_iff_not_dvd.mpr
        intro e
        obtain ⟨j,hj,dv⟩ := (h.1.prime.dvd_finsetProd_iff (fun i : ℕ => i)).mp e
        exact fresh (((Nat.prime_dvd_prime_iff_eq h.1 (rest j hj).1).mp dv).symm ▸ hj)
      exact cop.mul_dvd_of_dvd_of_dvd h.2.1 (ih rest)
  calc
    _ = ∏ _t ∈ S,p := by simp
    _ ≤ ∏ t ∈ S,t := Finset.prod_le_prod' (fun t ht => (keys t ht).2.2)
    _ ≤ W := Nat.le_of_dvd pos dvd

theorem relative {E N L Q : ℕ} (lp : 0<L) (mp : 0<m)
    (pos : 0<W) (prod : m*W ≤ N) (large : 4*L ≤ m*W)
    (del : E*(Q-1)<2*N) (escape : E<L ∨ m*W<2*L*Q) :
    E*(m*W) < 8*L*N := by
  rcases escape with small | jump
  · have h := Nat.mul_lt_mul_of_pos_right small (Nat.mul_pos mp pos)
    exact h.trans_le (Nat.mul_le_mul (by omega) prod)
  have q : 2≤Q := by
    by_contra! bad
    have := Nat.mul_le_mul_left (2*L) (show Q≤1 by omega)
    omega
  have h := Nat.mul_le_mul_left (2*L) (show Q≤2*(Q-1) by omega)
  calc
    _ ≤ E*(2*L*(2*(Q-1))) := Nat.mul_le_mul_left E (jump.le.trans h)
    _ = 4*L*(E*(Q-1)) := by ring
    _ < 4*L*(2*N) := Nat.mul_lt_mul_of_pos_left del (by omega)
    _ = _ := by ring
end Block225
