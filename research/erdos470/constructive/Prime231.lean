import End230
import Primitive215
open Finset Internal470 End230 Primitive215
namespace Prime231

theorem scale {m k : ℕ} (pos : 0<m*k) : sig m*k ≤ sig (m*k) := by
  have kp := Nat.pos_of_mul_pos_left pos
  have sub : m.divisors.image (· * k) ⊆ (m*k).divisors := by
    intro x hx
    obtain ⟨d,hd,rfl⟩ := mem_image.mp hx
    exact Nat.mem_divisors.mpr ⟨Nat.mul_dvd_mul_right (Nat.mem_divisors.mp hd).1 k,pos.ne'⟩
  have h := sum_le_sum_of_subset (f:=fun i : ℕ => i) sub
  rw [sum_image,← Finset.sum_mul] at h
  · exact h
  · exact fun _ _ _ _ e => mul_right_cancel₀ kp.ne' e

theorem cofactor {R C p a : ℕ} {S : Finset ℕ}
    (rp : 0<R) (cp : 0<C) (hp : p.Prime)
    (pr : ∀ x ∈ S, x.Prime ∧ x ∣ C*p^a ∧ R<x)
    (big : 20*(R*R) ≤ S.card) :
    (R*R*R+2)*radius R < C := by
  have keys : ∀ t ∈ S.erase p, t.Prime ∧ t ∣ C ∧ R+1≤t := by
    intro t ht
    obtain ⟨ne,mem⟩ := mem_erase.mp ht
    obtain ⟨pt,dt,lt⟩ := pr t mem
    exact ⟨pt,(pt.dvd_mul.mp dt).resolve_right (fun h =>
      ne ((Nat.prime_dvd_prime_iff_eq pt hp).mp (pt.dvd_of_dvd_pow h))),lt⟩
  have rr := Nat.le_mul_of_pos_right R rp
  have h : 12 ≤ (S.erase p).card := by
    by_cases b : p ∈ S
    · rw [card_erase_of_mem b]; omega
    · rw [erase_eq_of_notMem b]; omega
  calc
    _ < (R+1)^12 := by unfold radius; ring_nf; omega
    _ ≤ (R+1)^(S.erase p).card := Nat.pow_le_pow_right (by omega) h
    _ ≤ C := Block225.size keys cp

theorem deletion {R N E p : ℕ} {S : Finset ℕ}
    (rp : 0<R) (hn : 0<N) (hp : p.Prime) (pd : p ∣ N)
    (pr : ∀ x ∈ S, x.Prime ∧ x ∣ N ∧ R<x)
    (big : 20*(R*R) ≤ S.card) (eq : sig N=2*N+E) (low : E<radius R) :
    sig (N/p)<2*(N/p) := by
  obtain ⟨C,a,f,pow⟩ := splitPower hn hp
  cases a with
  | zero => simp at pow; exact (f (pow ▸ pd)).elim
  | succ i =>
    subst N
    have cp := Nat.pos_of_mul_pos_right hn
    have co := cofactor rp cp hp pr big
    have ec := Nat.le_mul_of_pos_left (radius R) (show 0<R*R*R+2 by omega)
    have cs : C≤sig C := Finset.single_le_sum (f:=fun d : ℕ => d) (fun _ _ => Nat.zero_le _)
      (Nat.mem_divisors.mpr ⟨dvd_refl C,cp.ne'⟩)
    rw [Rigid213.step hp f] at eq
    rw [pow_succ,← mul_assoc,Nat.mul_div_cancel _ hp.pos]
    by_contra! ge
    nlinarith only [eq,cs,ec,low,co,Nat.mul_le_mul_left p ge,pow_succ p i]

theorem primitive {R N E : ℕ} {S : Finset ℕ} (rp : 0<R) (hw : N.Weird)
    (pr : ∀ x ∈ S, x.Prime ∧ x ∣ N ∧ R<x ∧ x≤R*R*R)
    (big : 20*(R*R) ≤ S.card) (eq : sig N=2*N+E)
    (pay : ∀ z ∈ N.properDivisors, z ∉ S →
      let A := S ∪ N.properDivisors.filter (· < z)
      z+2*radius R ≤ (∑ d ∈ A,d)+1 ∨ E+radius R ≤ ∑ d ∈ A,d) :
    Primitive N ∧ E < radius R := by
  have hn := hw.1.pos
  have low := lt_of_not_ge (fun ge => exclude rp hn pr big eq ge pay hw)
  refine ⟨?_,low⟩
  intro m dv lt
  obtain ⟨k,e⟩ := dv
  have kp : 1<k := by
    by_contra! h
    have := Nat.mul_le_mul_left m h
    omega
  obtain ⟨p,hp,pd⟩ := Nat.exists_prime_and_dvd kp.ne'
  have pn : p ∣ N := e.symm ▸ pd.trans (dvd_mul_left k m)
  have dh := deletion rp hn hp pn (S:=S)
    (fun t ht => ⟨(pr t ht).1,(pr t ht).2.1,(pr t ht).2.2.1⟩) big eq low
  obtain ⟨j,rfl⟩ := pd
  rw [e,mul_comm p,← mul_assoc,Nat.mul_div_cancel _ hp.pos] at dh
  have pos : 0<m*j := Nat.pos_of_mul_pos_right (show 0<m*j*p by
    rw [mul_assoc,mul_comm j,← e]; exact hn)
  by_contra! bad
  nlinarith only [dh,scale pos,Nat.mul_le_mul_right j bad]

theorem floors {R C p a E : ℕ} {S : Finset ℕ} (rp : 0<R)
    (hw : (C*p^(a+1)).Weird) (hp : p.Prime) (fr : ¬p ∣ C) (cap : p≤R*R*R)
    (pr : ∀ x ∈ S, x.Prime ∧ x ∣ C*p^(a+1) ∧ R<x ∧ x≤R*R*R)
    (big : 20*(R*R) ≤ S.card) (eq : sig (C*p^(a+1))=2*(C*p^(a+1))+E)
    (pay : ∀ z ∈ (C*p^(a+1)).properDivisors, z ∉ S →
      let A := S ∪ (C*p^(a+1)).properDivisors.filter (· < z)
      z+2*radius R ≤ (∑ d ∈ A,d)+1 ∨ E+radius R ≤ ∑ d ∈ A,d) :
    E<2*C-sig C ∧
    (a=0 ∧ sig C/(2*C-sig C)=p ∨ 0<a ∧ 2*C/(2*C-sig C)=p) := by
  have low := (primitive rp hw pr big eq pay).2
  have co := cofactor rp (Nat.pos_of_mul_pos_right hw.1.pos) hp (a:=a+1) (S:=S)
    (fun t ht => ⟨(pr t ht).1,(pr t ht).2.1,(pr t ht).2.2.1⟩) big
  have le := Nat.mul_le_mul (Nat.add_le_add_right cap 2) low.le
  have ab : 2*(C*p^(a+1))<sig (C*p^(a+1)) := Nat.abundant_iff_sum_divisors.mp hw.1
  exact Rigid213.rigid hp fr (by omega) (by omega) eq
end Prime231
