import Window229
import Block225
open Finset OddWeird Internal470 Target214
namespace End230

def radius (R : ℕ) := (8*(R*R)+R)*(R*R*R)

theorem realize {xs : List ℕ} {T : Finset ℕ} (nd : xs.Nodup)
    (sub : ∀ x ∈ T, x ∈ xs) : Attains xs (∑ x ∈ T,x) := by
  induction xs generalizing T with
  | nil =>
    have h : T=∅ := eq_empty_of_forall_notMem (fun x hx => by simpa using sub x hx)
    rw [h,sum_empty]
    exact .empty
  | cons a xs ih =>
    have nd' := (List.nodup_cons.mp nd).2
    by_cases h : a ∈ T
    · rw [← add_sum_erase T _ h]
      exact .take a (ih nd' (fun x hx => (List.mem_cons.mp
        (sub x (mem_of_mem_erase hx))).resolve_left (mem_erase.mp hx).1))
    · exact .skip a (ih nd' (fun x hx => (List.mem_cons.mp (sub x hx)).resolve_left
        (fun e => h (e ▸ hx))))

theorem ready {R : ℕ} {S : Finset ℕ} (rp : 0<R)
    (pr : ∀ x ∈ S, x.Prime ∧ R<x ∧ x≤R*R*R)
    (big : 20*(R*R) ≤ S.card) : ReadyAt S (radius R) := by
  have mass : S.toList.sum = ∑ x ∈ S,x := by
    simp
  refine ⟨S.toList,S.nodup_toList,fun _ => mem_toList,mass,?_⟩
  intro n lo hi
  rw [mass] at hi
  obtain ⟨T,h,rfl⟩ := Window229.cube rp pr big n lo hi
  exact realize S.nodup_toList (fun x hx => mem_toList.mpr (h hx))

theorem exclude {R N E : ℕ} {S : Finset ℕ} (rp : 0<R) (hn : 0<N)
    (pr : ∀ x ∈ S, x.Prime ∧ x ∣ N ∧ R<x ∧ x≤R*R*R)
    (big : 20*(R*R) ≤ S.card) (eq : sig N=2*N+E) (lo : radius R ≤ E)
    (pay : ∀ z ∈ N.properDivisors, z ∉ S →
      let A := S ∪ N.properDivisors.filter (· < z)
      z+2*radius R ≤ (∑ d ∈ A,d)+1 ∨ E+radius R ≤ ∑ d ∈ A,d) : ¬N.Weird := by
  have rr := Nat.le_mul_of_pos_right R rp
  have size := Block225.size (S:=S) (p:=R+1)
    (fun t ht => ⟨(pr t ht).1,(pr t ht).2.1,(pr t ht).2.2.1⟩) hn
  have b : 10 ≤ S.card := by omega
  have up : radius R < N := by
    calc
      _ < (R+1)^10 := by unfold radius; ring_nf; omega
      _ ≤ (R+1)^S.card := Nat.pow_le_pow_right (by omega) b
      _ ≤ N := size
  have small : R*R*R ≤ radius R := by
    unfold radius
    exact Nat.le_mul_of_pos_left _ (by omega)
  have tot := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=N)
  unfold sig at eq
  exact target hn (by omega) lo up.le (fun t ht => Nat.mem_properDivisors.mpr
    ⟨(pr t ht).2.1,lt_of_le_of_lt ((pr t ht).2.2.2.trans small) up⟩)
    (ready rp (fun t ht => ⟨(pr t ht).1,(pr t ht).2.2⟩) big) pay
end End230
