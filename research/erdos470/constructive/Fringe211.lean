import Multi
open OddWeird Internal470
namespace Fringe211

theorem fringe {m T B G h r E : ℕ} {ys}
    (s : Seed m B G ys) (hm : 0<m) (ht : 1<T)
    (co : m.Coprime T) (odd : Odd T) (dh : sig m+h=2*m)
    (sr : sig m=4*r*h) (radius : 2*B≤h)
    (he : sig (m*T)=2*(m*T)+E) (pos : 0<E) (low : E≤sig m) :
    ¬ (m*T).Weird := by
  have mul : sig (m*T)=sig m*sig T := co.sum_divisors_mul
  have eq : h*(4*r*sig T)=h*((4*r+1)*T)+E := by
    calc
      _ = sig m*sig T := by rw [sr];ring
      _ = 2*(m*T)+E := mul.symm.trans he
      _ = _ := by rw [← mul_assoc 2,← dh,sr];ring
  have hp : 0<h := by by_contra! hh;rw [show h=0 by omega,mul_zero] at sr;omega
  have dv : h ∣ E := (Nat.dvd_add_right (dvd_mul_right h ((4*r+1)*T))).mp
    (by rw [← eq];exact dvd_mul_right _ _)
  obtain ⟨e,hn⟩ := dv
  rw [hn,← mul_add] at eq
  have small := Nat.eq_of_mul_eq_mul_left hp eq
  obtain ⟨k,hk⟩ := odd
  have line : 4*(r*sig T)=2*((4*r+1)*k)+4*r+1+e := by
    rw [hk] at small ⊢
    linarith only [small]
  have ep : 0<e := by by_contra! bad;rw [show e=0 by omega,mul_zero] at hn;omega
  have eu : e≤4*r := Nat.le_of_mul_le_mul_left (by rw [← hn,mul_comm h,← sr];exact low) hp
  have d1 := Nat.mul_le_mul_left h (show 1≤e by omega)
  have d2 := Nat.mul_le_mul_left h (show e+1≤4*r by omega)
  rw [mul_one,← hn] at d1
  rw [mul_add,mul_one,← hn,mul_comm h,← sr] at d2
  have total := s.total
  have hit : Attains (m::ys) E := by
    by_cases mid : e<2*r
    · have u := Nat.mul_le_mul_right h (show 2*e+2≤4*r by omega)
      rw [add_mul,mul_assoc 2 e,mul_comm e,← hn,← sr] at u
      exact .skip _ (s.cov E (by omega) (by omega))
    have u := Nat.mul_le_mul_right h (show 4*r+2≤2*e by omega)
    rw [add_mul,← sr,mul_assoc 2 e,mul_comm e,← hn] at u
    have a := Attains.take m (s.cov (E-m) (by omega) (by omega))
    rwa [show m+(E-m)=E by omega] at a
  have nd : (m::ys).Nodup := List.nodup_cons.mpr
    ⟨fun h => (lt_irrefl _) (Nat.mem_properDivisors.mp (s.proper m h)).2,s.nd⟩
  obtain ⟨A,sub,et⟩ := finsetOfAttains hit nd
  have ins : A ⊆ (m*T).properDivisors := by
    intro d hd
    have ml : m<m*T := by simpa using Nat.mul_lt_mul_of_pos_left ht hm
    apply Nat.mem_properDivisors.mpr
    rcases List.mem_cons.mp (sub d hd) with rfl|mem
    · exact ⟨dvd_mul_right _ _,ml⟩
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp (s.proper d mem)
    exact ⟨dv.trans (dvd_mul_right _ _),lt.trans ml⟩
  intro hw
  apply hw.2
  refine ⟨hw.1.pos,(m*T).properDivisors \ A,Finset.sdiff_subset,?_⟩
  have a := Finset.sum_sdiff (f:=fun d : ℕ => d) ins
  have b := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=m*T)
  unfold sig at he
  omega

#print axioms fringe
end Fringe211
