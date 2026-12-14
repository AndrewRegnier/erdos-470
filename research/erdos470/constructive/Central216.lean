import One216
import Sparse210
open OddWeird Internal470 Assembly210 Sparse210 Primitive215
namespace Central216
variable {m T B G E Q z : ℕ} {xs ys : List ℕ}

theorem central {L : ℕ} (c : Covers xs L) (d : Covers ys B)
    (sz : 2*B≤ys.sum) (fit : z+2*L≤xs.sum+1) :
    Covers (xs ++ ys.map (z * ·)) (L+z*B) := by
  intro t lo hi
  rw [List.sum_append,scaledTotal] at hi
  have h : z*(ys.sum-B)+z*B=z*ys.sum := by rw [← mul_add,Nat.sub_add_cancel (by omega)]
  exact attainsInTwoLayers (lo:=L) (hi:=xs.sum-L) (a:=B) (b:=ys.sum-B)
    (fun i a b => c i a (by omega)) (fun j a b => d j a (by omega))
    (by omega) (by omega) lo (by omega)

theorem panels (co : m.Coprime T) (ht : 1<T) (s : Seed m B G ys)
    (len : 2*B≤ys.sum) (path : Route (ys.sum-2*B) 1 0 T) :
    Ready m T ((∑ w ∈ T.properDivisors,w)*B) ys T.properDivisors ∅ := by
  obtain ⟨tp,budget⟩ := route path
  have init : Ready m T ((∑ w ∈ ({1} : Finset ℕ),w)*B) ys {1} ∅ := by
    simp only [Finset.sum_singleton,one_mul]
    exact ⟨_,first s,s.cov⟩
  have sub : ({1} : Finset ℕ) ⊆ T.properDivisors :=
    Finset.singleton_subset_iff.mpr (Nat.mem_properDivisors.mpr ⟨one_dvd _,ht⟩)
  apply grow (fun S => Ready m T ((∑ w ∈ S,w)*B) ys S ∅) sub init
  rintro S is _ ⟨xs,h,c⟩ z hz fresh prev
  obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp hz
  have two : 1<z := by
    have := Nat.pos_of_dvd_of_pos dv tp
    by_contra! e
    exact fresh (is (by simp;omega))
  have ss : pre T z ⊆ S := by
    intro w hw
    obtain ⟨d,e⟩ := Finset.mem_filter.mp hw
    exact prev w (Nat.mem_properDivisors.mpr ⟨(Nat.mem_divisors.mp d).1,e.trans lt⟩) e
  have u := (budget z two lt.le).trans
    (Nat.mul_le_mul_right _ (Finset.sum_le_sum_of_subset (f:=fun w : ℕ => w) ss))
  rw [mul_one,add_zero] at u
  have v := Nat.mul_le_mul_left (∑ w ∈ S,w) len
  rw [mul_left_comm] at v
  rw [Finset.sum_insert fresh,add_mul,add_comm (z*B)]
  refine ⟨_,layer co tp s h dv fresh,central c s.cov len ?_⟩
  rw [h.mass,Finset.sum_empty,zero_mul]
  rw [Nat.mul_sub,mul_left_comm _ 2] at u
  omega

theorem exclude (hm : 0<m) (ht : 1<T) (co : m.Coprime T) (s : Seed m B G ys)
    (room : m+4*B≤2*ys.sum) (path : Route (ys.sum-2*B) 1 0 T)
    (prim : Primitive (m*T)) (pr : Q.Prime) (dq : Q ∣ T)
    (two : 2*(T/Q)≤∑ w ∈ T.properDivisors,w)
    (eq : sig (m*T)=2*(m*T)+E) (ep : 0<E) (low : (∑ w ∈ T.properDivisors,w)*B≤E) :
    ¬(m*T).Weird := by
  let Z := ∑ w ∈ T.properDivisors,w
  have tp : 0<T := by omega
  have hn := Nat.mul_pos hm tp
  have de := deletion hn prim pr (dvd_mul_of_dvd_right dq m) eq
  rw [Nat.mul_div_assoc _ dq] at de
  have dv := Nat.div_dvd_of_dvd dq
  have lt := Nat.div_lt_self tp pr.one_lt
  obtain ⟨xs,h,c⟩ := panels co ht s (by omega) path
  have a := Nat.mul_le_mul_left Z (show m≤2*(ys.sum-2*B) by omega)
  have b := Nat.mul_le_mul_right m two
  change 2*(T/Q)*m ≤ Z*m at b
  rw [mul_assoc] at b
  have w : (T/Q)*m+2*(Z*B) ≤ Z*ys.sum := by
    rw [mul_left_comm,Nat.mul_sub,mul_left_comm Z 2] at a
    have g := Nat.mul_le_mul_left Z (show 2*B≤ys.sum by omega)
    rw [mul_left_comm] at g
    omega
  have v := top co tp h dv lt (by simp)
  have mass : xs.sum=Z*ys.sum := by simp [h.mass,Z]
  have cov := extendInterval (w:=(T/Q)*m) c (by rw [mass];exact w.trans (Nat.le_succ _))
  have fit : E+Z*B≤((T/Q)*m::xs).sum := by
    rw [List.sum_cons,mass]
    rw [mul_comm m] at de
    omega
  obtain ⟨t,st,tot⟩ := finsetOfAttains (cov E low fit) v.nd
  have sub : t ⊆ (m*T).properDivisors := by
    intro d hd
    obtain ⟨w,x,rfl,dw,dx,alt⟩ := v.mem d (st d hd)
    apply Nat.mem_properDivisors.mpr
    rw [mul_comm m]
    refine ⟨Nat.mul_dvd_mul dw dx,?_⟩
    rcases alt with hh|hh
    · exact (Nat.mul_lt_mul_of_pos_left hh.2 (Nat.pos_of_dvd_of_pos dw tp)).trans_le
        (Nat.mul_le_mul_right _ (Nat.le_of_dvd tp dw))
    rw [hh.2.2]; exact Nat.mul_lt_mul_of_pos_right hh.2.1 hm
  exact fun hw => (One216.excess hn ep eq).mp hw ⟨t,sub,tot⟩
theorem fullPanels (co : m.Coprime T) (_ht : 1<T) (s : Seed m B G ys)
    (len : 2*B≤ys.sum) (path : Route (ys.sum-2*B) 1 0 T) :
    Ready m T ((∑ w ∈ T.divisors,w)*B) ys T.divisors ∅ := by
  obtain ⟨tp,budget⟩ := route path
  have init : Ready m T ((∑ w ∈ ({1} : Finset ℕ),w)*B) ys {1} ∅ := by
    simp only [Finset.sum_singleton,one_mul]
    exact ⟨_,first s,s.cov⟩
  have sub : ({1} : Finset ℕ) ⊆ T.divisors :=
    Finset.singleton_subset_iff.mpr (Nat.mem_divisors.mpr ⟨one_dvd _,tp.ne'⟩)
  apply grow (fun S => Ready m T ((∑ w ∈ S,w)*B) ys S ∅) sub init
  rintro S is _ ⟨xs,h,c⟩ z hz fresh prev
  have dv := (Nat.mem_divisors.mp hz).1
  have two : 1<z := by
    have := Nat.pos_of_dvd_of_pos dv tp
    by_contra! e
    exact fresh (is (by simp;omega))
  have ss : pre T z ⊆ S := by
    intro w hw
    obtain ⟨d,e⟩ := Finset.mem_filter.mp hw
    exact prev w d e
  have u := (budget z two (Nat.le_of_dvd tp dv)).trans
    (Nat.mul_le_mul_right _ (Finset.sum_le_sum_of_subset (f:=fun w : ℕ => w) ss))
  rw [mul_one,add_zero] at u
  have v := Nat.mul_le_mul_left (∑ w ∈ S,w) len
  rw [mul_left_comm] at v
  rw [Finset.sum_insert fresh,add_mul,add_comm (z*B)]
  refine ⟨_,layer co tp s h dv fresh,central c s.cov len ?_⟩
  rw [h.mass,Finset.sum_empty,zero_mul]
  rw [Nat.mul_sub,mul_left_comm _ 2] at u
  omega

theorem liftWindow (hm : 0<m) (ht : 1<T) (co : m.Coprime T) (s : Seed m B G ys)
    (len : 2*B≤ys.sum) (path : Route (ys.sum-2*B) 1 0 T)
    (pay : ∀ z ∈ T.properDivisors, z*m ≤ sig T*(ys.sum-2*B)) :
    Window (m*T) (sig T*B) := by
  have tp : 0<T := by omega
  have init := fullPanels co ht s len path
  have all : Ready m T (sig T*B) ys T.divisors T.properDivisors := by
    apply grow (Ready m T (sig T*B) ys T.divisors) (Finset.empty_subset _) init
    rintro V uv _ ⟨xs,h,c⟩ z zd fresh _
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp zd
    refine ⟨_,top co tp h dv lt fresh,extendInterval c ?_⟩
    have h1 := pay z zd
    have u := Nat.mul_le_mul_left (sig T) len
    rw [mul_left_comm] at u
    rw [Nat.mul_sub,mul_left_comm _ 2] at h1
    rw [h.mass]
    change z*m+2*(sig T*B) ≤ sig T*ys.sum+_+1
    omega
  obtain ⟨xs,h,c⟩ := all
  have total : sig (m*T) = m*T+xs.sum := by
    change (∑ w ∈ (m*T).divisors,w) = _
    rw [co.sum_divisors_mul,h.mass]
    have ht' := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=T)
    have hs := s.total
    unfold sig at hs
    rw [← hs,ht'];ring
  refine ⟨xs,h.nd,?_,total.symm,c⟩
  intro d hd
  obtain ⟨w,x,rfl,dw,dx,alt⟩ := h.mem d hd
  apply Nat.mem_properDivisors.mpr
  rw [mul_comm m]
  refine ⟨Nat.mul_dvd_mul dw dx,?_⟩
  rcases alt with h|h
  · exact (Nat.mul_lt_mul_of_pos_left h.2 (Nat.pos_of_dvd_of_pos dw tp)).trans_le
      (Nat.mul_le_mul_right _ (Nat.le_of_dvd tp dw))
  · rw [h.2.2]; exact Nat.mul_lt_mul_of_pos_right h.2.1 hm

#print axioms liftWindow
#print axioms central
#print axioms panels
#print axioms exclude
end Central216
