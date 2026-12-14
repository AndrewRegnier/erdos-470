import Rigid213
import Target214
open OddWeird Internal470 Target214
namespace Primitive215
variable {N E p C L z Q : ℕ}
def Primitive (N : ℕ) := ∀ d, d ∣ N → d<N → sig d<2*d

theorem splitPower (hn : 0<N) (pr : p.Prime) :
    ∃ C a : ℕ, ¬p ∣ C ∧ N=C*p^a := by
  induction N using Nat.strong_induction_on with
  | h n ih =>
    by_cases d : p ∣ n
    · obtain ⟨m,a,f,eq⟩ := ih (n/p) (Nat.div_lt_self hn pr.one_lt)
        (Nat.div_pos (Nat.le_of_dvd hn d) pr.pos)
      exact ⟨m,a+1,f,by rw [pow_succ,← mul_assoc,← eq,Nat.div_mul_cancel d]⟩
    exact ⟨n,0,d,by simp⟩

theorem deletionFull (a : ℕ) (hn : 0<N) (prim : Primitive N) (pr : p.Prime)
    (fr : ¬p ∣ C) (pow : N=C*p^(a+1)) (eq : sig N=2*N+E) :
    E+p≤sig C ∧ sig C<2*C := by
  have rew : N=C*p^a*p := by rw [pow,pow_succ,mul_assoc]
  have hp : 0<C*p^a := Nat.pos_of_mul_pos_right (rew ▸ hn : 0<C*p^a*p)
  have lt : C*p^a<N := by
    rw [rew]
    simpa using Nat.mul_lt_mul_of_pos_left pr.one_lt hp
  have div : C*p^a ∣ N := by rw [rew];exact dvd_mul_right _ _
  have hd := prim _ div lt
  have hc := prim _ ((dvd_mul_right C (p^a)).trans div)
    (lt_of_le_of_lt (Nat.le_mul_of_pos_right _ (pow_pos pr.pos _)) lt)
  have e := Rigid213.step pr fr a
  rw [← pow,eq] at e
  have b := Nat.mul_le_mul_left p (show sig (C*p^a)+1≤2*(C*p^a) by omega)
  refine ⟨?_,hc⟩
  rw [rew] at e
  nlinarith only [e,b]

theorem deletion (hn : 0<N) (prim : Primitive N) (pr : p.Prime)
    (dv : p ∣ N) (eq : sig N=2*N+E) : E+p < 2*(N/p) := by
  obtain ⟨c,a,f,e⟩ := splitPower hn pr
  cases a with
  | zero => simp at e; exact (f (e ▸ dv)).elim
  | succ a =>
    obtain ⟨u,v⟩ := deletionFull a hn prim pr f e eq
    have le := Nat.le_mul_of_pos_right c (pow_pos pr.pos a)
    rw [e,pow_succ,← mul_assoc,Nat.mul_div_cancel _ pr.pos]
    omega

#print axioms deletionFull
#print axioms deletion

theorem four (hn : 0<N) (prim : Primitive N) (pr : Q.Prime) (dq : Q ∣ N)
    (eq : sig N=2*N+E) (low : L≤E) {A K : Finset ℕ}
    (count : 4≤K.card)
    (anchors : ∀ p ∈ K, p ∣ N ∧ p≤Q ∧ N/p ∈ A) :
    E+L≤∑ d ∈ A,d := by
  have inj : Set.InjOn (fun p => N/p) ↑K := by
    intro p hp q hq same
    change N/p=N/q at same
    have pd := (anchors p hp).1
    have qd := (anchors q hq).1
    have pos := Nat.div_pos (Nat.le_of_dvd hn pd) (Nat.pos_of_dvd_of_pos pd hn)
    apply Nat.eq_of_mul_eq_mul_left pos
    rw [Nat.div_mul_cancel pd,same,Nat.div_mul_cancel qd]
  have sub : K.image (fun p => N/p) ⊆ A := by
    intro d hd
    obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hd
    exact (anchors p hp).2.2
  have earlier := Finset.sum_le_sum_of_subset (f:=fun d : ℕ => d) sub
  rw [Finset.sum_image inj] at earlier
  have gain : K.card*(N/Q) ≤ ∑ p ∈ K,N/p := by
    rw [← smul_eq_mul,← Finset.sum_const]
    exact Finset.sum_le_sum fun i hi =>
      Nat.div_le_div_left (anchors i hi).2.1 (Nat.pos_of_dvd_of_pos (anchors i hi).1 hn)
  have b := deletion hn prim pr dq eq
  have a := Nat.mul_le_mul_right (N/Q) count
  omega

/-- Just four distinct divisors in [X,Q] discharge all insertion tests after N/X. -/
theorem early {X : ℕ} {K I : Finset ℕ} (hn : 0<N) (prim : Primitive N)
    (pr : Q.Prime) (dq : Q ∣ N) (eq : sig N=2*N+E) (low : L≤E)
    (count : 4≤K.card)
    (anchors : ∀ p ∈ K, p ∣ N ∧ 1<p ∧ X≤p ∧ p≤Q)
    (sub : I ⊆ N.properDivisors) (start : ReadyAt I L)
    (budget : ∀ z ∈ N.properDivisors, z ∉ I → z≤N/X →
      let A := I ∪ N.properDivisors.filter (· < z)
      z+2*L≤(∑ d ∈ A,d)+1 ∨ E+L≤∑ d ∈ A,d) (xp : 0<X) : ¬N.Weird := by
  have tot := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=N)
  have ed := deletion hn prim pr dq eq
  have le : 2*(N/Q)≤N := (Nat.mul_le_mul_right _ pr.two_le).trans (Nat.mul_div_le _ _)
  apply target (I:=I) (L:=L) (E:=E) hn (by unfold sig at eq;omega) low (by omega) sub start
  intro z hz fresh
  by_cases small : z≤N/X
  · exact budget z hz fresh small
  right
  apply four hn prim pr dq eq low count
  intro p hp
  obtain ⟨pd,po,px,pq⟩ := anchors _ hp
  refine ⟨pd,pq,Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨?_,?_⟩)⟩
  · exact Nat.mem_properDivisors.mpr ⟨Nat.div_dvd_of_dvd pd,Nat.div_lt_self hn po⟩
  exact (Nat.div_le_div_left px xp).trans_lt (lt_of_not_ge small)
#print axioms four
#print axioms early
end Primitive215
