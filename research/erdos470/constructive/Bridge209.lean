import Multi
open OddWeird Internal470
namespace Bridge209

/-- A certificate with one distinct earlier scale per prime.
    The reserve pays the two endpoint losses only once. -/
theorem batch {xs ys : List ℕ} {B z G Q : ℕ} {F : Finset ℕ}
    (cov : Covers xs B) (gap : Gap ys G) (hz : 0 < z) (hq : 0 < Q)
    (inj : ∀ w ∈ F, z ≤ Q*w)
    (many : Q*G ≤ F.card*ys.sum)
    (reserve : (∑ w ∈ F, w)*ys.sum+2*B ≤ xs.sum+1) :
    Covers (xs ++ ys.map (z * ·)) B := by
  apply narrow cov gap hz
  have bound : F.card*z ≤ Q*(∑ w ∈ F, w) := by
    rw [Finset.mul_sum]
    simpa using (Finset.sum_le_sum inj)
  have fit : z*G ≤ (∑ w ∈ F, w)*ys.sum := by
    apply Nat.le_of_mul_le_mul_left _ hq
    calc
      _ = z*(Q*G) := by ring
      _ ≤ z*(F.card*ys.sum) := Nat.mul_le_mul_left _ many
      _ = F.card*z*ys.sum := by ring
      _ ≤ _ := by rw [← mul_assoc Q]; exact Nat.mul_le_mul_right _ bound
  omega

/-- At a composite scale z=abv, replace either b or ab by a new prime t. -/
theorem exchange {a b v t Q : ℕ} (ha : 0<a) (hab : a≤b) (hv : 0<v)
    (ht : 0<t) (hb : b ≤ Q) (small : t < a*b) :
    let w := if t < b then a*v*t else v*t
    w < a*b*v ∧ a*b*v ≤ Q*w := by
  dsimp
  split
  next h =>
    constructor
    · simpa [mul_assoc,mul_comm,mul_left_comm] using Nat.mul_lt_mul_of_pos_left h (Nat.mul_pos ha hv)
    · have h' : b ≤ Q*t := hb.trans (Nat.le_mul_of_pos_right _ ht)
      simpa [mul_assoc,mul_comm,mul_left_comm] using Nat.mul_le_mul_left (a*v) h'
  next h =>
    constructor
    · rw [mul_comm v t]; exact Nat.mul_lt_mul_of_pos_right small hv
    · have h' := Nat.mul_le_mul (hab.trans hb) (show b≤t by omega)
      simpa [mul_assoc,mul_comm,mul_left_comm] using Nat.mul_le_mul_right v h'

theorem earlier {T a b v Q : ℕ} {P : Finset ℕ}
    (ha : 0<a) (hab : a≤b) (hv : 0<v) (hb : b≤Q)
    (hz : a*b*v ∣ T) (ps : ∀ t ∈ P, Nat.Prime t ∧ t ∣ T ∧ t ≤ Q ∧ t < a*b) :
    ∃ F : Finset ℕ, F.card=P.card ∧
      ∀ w ∈ F, w ∣ T ∧ w < a*b*v ∧ a*b*v ≤ Q*w := by
  let z := a*b*v
  let u := fun t : ℕ => if t < b then a*v else v
  let f := fun t : ℕ => if t ∣ z then z/t else u t*t
  have ud (t) : u t ∣ z := by
    unfold u z
    split
    · exact ⟨b,by ring⟩
    · exact dvd_mul_left _ _
  have zp : 0 < z := Nat.mul_pos (Nat.mul_pos ha (ha.trans_le hab)) hv
  have newp {t s} (ht : t ∈ P) (hs : s ∈ P) (hn : ¬ t ∣ z) (eq : f t = f s) :
      t = s := by
    have dv : t ∣ f s := by rw [← eq]; simp [f,hn]
    unfold f at dv
    split at dv
    next hh => exact (hn (dv.trans (Nat.div_dvd_of_dvd hh))).elim
    next =>
      rcases (ps t ht).1.dvd_mul.mp dv with h|h
      · exact (hn (h.trans (ud s))).elim
      exact ((Nat.dvd_prime (ps s hs).1).mp h).resolve_left (ps t ht).1.ne_one
  have inj : Set.InjOn f ↑P := by
    intro t ht s hs eq
    by_cases t1 : t ∣ z
    · by_cases s1 : s ∣ z
      · simp only [f,if_pos t1,if_pos s1] at eq
        have pos : 0 < z/s := Nat.div_pos (Nat.le_of_dvd zp s1) (ps s hs).1.pos
        apply Nat.eq_of_mul_eq_mul_left pos
        rw [Nat.div_mul_cancel s1,← eq,Nat.div_mul_cancel t1]
      · exact (newp hs ht s1 eq.symm).symm
    · exact newp ht hs t1 eq
  refine ⟨P.image f,Finset.card_image_of_injOn inj,?_⟩
  intro w hw
  obtain ⟨t,ht,rfl⟩ := Finset.mem_image.mp hw
  obtain ⟨pr,dt,tq,small⟩ := ps t ht
  unfold f
  split
  next h =>
    exact ⟨(Nat.div_dvd_of_dvd h).trans hz,Nat.div_lt_self zp pr.one_lt,
      (Nat.mul_div_cancel' h).symm.le.trans (Nat.mul_le_mul_right _ tq)⟩
  next h =>
    have cop := (pr.coprime_iff_not_dvd.mpr (show ¬t ∣ u t from fun e => h (e.trans (ud t)))).symm
    refine ⟨cop.mul_dvd_of_dvd_of_dvd ((ud t).trans hz) dt,?_⟩
    simpa [u,ite_mul] using exchange ha hab hv pr.pos hb small

#print axioms batch
#print axioms exchange
#print axioms earlier
end Bridge209
