import Last215
open OddWeird Internal470
namespace One216
variable {n m p s E : ℕ}
def Hit (n e : ℕ) := ∃ A ⊆ n.properDivisors, ∑ d ∈ A,d = e

theorem excess (hn : 0<n) (ep : 0<E) (eq : sig n=2*n+E) :
    n.Weird ↔ ¬Hit n E := by
  have tot := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=n)
  unfold sig at eq
  constructor
  · rintro hw ⟨a,ha,h⟩
    have := Finset.sum_sdiff (f:=fun x : ℕ => x) ha
    exact hw.2 ⟨hn,_,Finset.sdiff_subset (t:=a),by omega⟩
  intro h
  refine ⟨by unfold Nat.Abundant; omega,?_⟩
  rintro ⟨_,a,ha,e⟩
  have := Finset.sum_sdiff (f:=fun x : ℕ => x) ha
  exact h ⟨_,Finset.sdiff_subset (t:=a),by omega⟩

theorem below (hn : 0<n) (ep : 1<E) (eq : sig n=2*n+E)
    (rough : ∀ d, d ∣ n → 1<d → E<d) : n.Weird := by
  apply (excess hn (by omega) eq).mpr
  rintro ⟨a,ha,h⟩
  have sub : a ⊆ {1} := by
    intro d hd
    have le := Finset.single_le_sum (f:=fun x : ℕ => x) (fun _ _ => Nat.zero_le _) hd
    obtain ⟨dv,_⟩ := Nat.mem_properDivisors.mp (ha hd)
    have pos := Nat.pos_of_dvd_of_pos dv hn
    have := rough d dv
    simp only [Finset.mem_singleton]
    omega
  have bound := Finset.sum_le_sum_of_subset (f:=fun x : ℕ => x) sub
  rw [Finset.sum_singleton] at bound
  omega

theorem above (hm : 1<m) (defi : sig m+1=2*m) (pr : p.Prime)
    (off : p=m+s) (sp : 0<s) (room : s+1<m) :
    (m*p).Weird ↔ ¬Hit m s := by
  have hmp : m<p := by omega
  have fr : ¬p ∣ m := fun h => (Nat.le_of_dvd (by omega) h).not_gt hmp
  have hn : 0<m*p := Nat.mul_pos (by omega) pr.pos
  have tot := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=m)
  change sig m=_ at tot
  let e := m-1-s
  have rel : e+s+1=m := by unfold e;omega
  have eq : sig (m*p)=2*(m*p)+e := by
    have a := Rigid213.step pr fr 0
    simp only [zero_add,pow_one,pow_zero,mul_one] at a
    nlinarith only [a,defi,congrArg (fun x : ℕ => p*x) defi,off,rel]
  rw [excess hn (by omega) eq]
  apply not_congr
  constructor
  · rintro ⟨a,ha,h⟩
    have sub : a ⊆ m.properDivisors := by
      intro d hd
      have le := Finset.single_le_sum (f:=fun x : ℕ => x) (fun _ _ => Nat.zero_le _) hd
      obtain ⟨dv,_⟩ := Nat.mem_properDivisors.mp (ha hd)
      have dp := Nat.pos_of_dvd_of_pos dv hn
      have co := pr.coprime_iff_not_dvd.mpr (show ¬p ∣ d from fun x => by have := Nat.le_of_dvd dp x;omega)
      exact Nat.mem_properDivisors.mpr ⟨co.symm.dvd_of_dvd_mul_left (by rwa [mul_comm]),by omega⟩
    have := Finset.sum_sdiff (f:=fun x : ℕ => x) sub
    exact ⟨_,Finset.sdiff_subset (t:=a),by omega⟩
  rintro ⟨a,ha,h⟩
  have := Finset.sum_sdiff (f:=fun x : ℕ => x) ha
  refine ⟨m.properDivisors \ a,?_,by omega⟩
  intro d hd
  obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp (Finset.mem_sdiff.mp hd).1
  exact Nat.mem_properDivisors.mpr ⟨dv.trans (dvd_mul_right _ _),
    lt.trans_le (Nat.le_mul_of_pos_right _ pr.pos)⟩
#print axioms excess
#print axioms below
#print axioms above
end One216
