import Last235
open OddWeird Internal470 Assembly210
namespace Persist236

theorem insertCopy {C q j B G : ℕ} (pr : q.Prime) (fr : ¬q ∣ C) (cp : 0<C)
    (old : Window (C*q^j) B) (base : Window C G)
    (gp : 0<G) (width : C+2*G≤sig C)
    (pay : C*q^j+q^(j+1)*G+2*B≤sig (C*q^j)+1)
    (top : C*q^j+2*B≤q^(j+1)*(sig C-C)+1) :
    Window (C*q^(j+1)) B := by
  obtain ⟨xs,nx,mx,sx,hx⟩ := old
  obtain ⟨ys,ny,my,sy,hy⟩ := base
  let w := C*q^j
  let z := q^(j+1)
  have zp : 0<z := pow_pos pr.pos _
  have wp : 0<w := Nat.mul_pos cp (pow_pos pr.pos _)
  have nw : ¬z ∣ w := by
    intro h
    unfold z w at h
    rw [pow_succ, mul_comm C] at h
    exact fr (Nat.dvd_of_mul_dvd_mul_left (pow_pos pr.pos j) h)
  have scaled : ∀ d ∈ ys.map (z * ·), z ∣ d ∧ d ∈ (C*z).properDivisors := by
    intro d hd
    obtain ⟨x,h,rfl⟩ := List.mem_map.mp hd
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp (my x h)
    refine ⟨dvd_mul_right _ _,Nat.mem_properDivisors.mpr ?_⟩
    rw [mul_comm C]
    exact ⟨Nat.mul_dvd_mul_left z dv,Nat.mul_lt_mul_of_pos_left lt zp⟩
  have ww : w ∈ (C*z).properDivisors := by
    have eq : C*z=w*q := by unfold w z; rw [pow_succ,mul_assoc]
    rw [eq]
    exact Nat.mem_properDivisors.mpr ⟨dvd_mul_right _ _,
      lt_mul_of_one_lt_right wp pr.one_lt⟩
  have nd : (xs ++ ys.map (z * ·)).Nodup := by
    refine List.nodup_append.mpr ⟨nx, List.Nodup.map
      (fun _ _ h => Nat.eq_of_mul_eq_mul_left zp h) ny,?_⟩
    intro d h e k eq
    subst e
    exact nw ((scaled d k).1.trans (Nat.mem_properDivisors.mp (mx d h)).1)
  refine ⟨w :: (xs ++ ys.map (z * ·)),List.nodup_cons.mpr ⟨?_,nd⟩,?_,?_,?_⟩
  · intro h
    rcases List.mem_append.mp h with a|b
    · exact (lt_irrefl w) (Nat.mem_properDivisors.mp (mx w a)).2
    exact nw (scaled w b).1
  · intro d h
    rcases List.mem_cons.mp h with rfl|h
    · exact ww
    rcases List.mem_append.mp h with a|b
    · obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp (mx d a)
      obtain ⟨dw,lw⟩ := Nat.mem_properDivisors.mp ww
      exact Nat.mem_properDivisors.mpr ⟨dv.trans dw,lt.trans lw⟩
    exact (scaled d b).2
  · have step : sig (C*q^(j+1))=sig (C*q^j)+z*sig C := by
      rw [sigPow pr fr,sigPow pr fr,Finset.sum_range_succ]
      unfold z
      ring
    rw [List.sum_cons,List.sum_append,scaledTotal,step,←sx,←sy]
    change C*z+(w+(xs.sum+z*ys.sum))=w+xs.sum+z*(C+ys.sum)
    ring
  · have gap := Last235.spacing gp (by omega : 2*G≤ys.sum) hy
    apply extendInterval (narrow hx gap zp (by unfold z; omega))
    rw [List.sum_append,scaledTotal]
    rw [show sig C-C=ys.sum by omega] at top
    unfold w z
    omega
end Persist236
