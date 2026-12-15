import Central216
open OddWeird Internal470
namespace Cluster219
variable {m B G p : ℕ} {xs ds atoms : List ℕ}

theorem dropOne (h : Gap (1::ds) G) : Gap ds (G+1) := by
  intro t ht
  obtain ⟨i,hi,hj,a⟩ := h t (by simp;omega)
  cases a with
  | skip _ b => exact ⟨_,hi,by omega,b⟩
  | take _ b => exact ⟨_,by omega,by omega,b⟩

theorem insertAll (c : Covers xs B)
    (fit : ∀ t ∈ atoms, t+2*B≤xs.sum+1) : Covers (atoms ++ xs) B := by
  induction atoms with
  | nil => exact c
  | cons t ts ih =>
    have a := fit t (by simp)
    exact extendInterval (w:=t) (ih (fun u h => fit u (by simp [h])))
      (by change t+2*B≤(ts ++ xs).sum+1; rw [List.sum_append]; omega)

/-- Reserve the unit at the first scale, then borrow the other
    prime digits to pay for all remaining coefficients. -/
theorem pooled (c : Covers xs B) (h : Gap (1::ds) G)
    (hp : 0<p) (a : p+2*B≤xs.sum+1) (b : m+2*B≤xs.sum+p+1)
    (fit : ∀ t ∈ atoms, t+2*B≤m+p+xs.sum+1)
    (pay : p*G+2*B≤m+xs.sum+atoms.sum+1) :
    Covers ((atoms ++ (m::p::xs)) ++ ds.map (p * ·)) B := by
  have u := extendInterval (w:=p) c a
  have v := extendInterval (w:=m) u (by simp only [List.sum_cons];omega)
  have w := insertAll (atoms:=atoms) v (by
    intro t ht
    have := fit t ht
    simp only [List.sum_cons]
    omega)
  exact narrow w (dropOne h) hp (by
    simp only [List.sum_append,List.sum_cons,Nat.mul_succ]
    omega)

/-- Batch tops may be delayed until the combined width pays each one. -/
theorem delayed {ys : List ℕ} {z : ℕ} (c : Covers xs B) (g : Gap ys G)
    (hz : 0<z) (pay : z*G+2*B≤xs.sum+1)
    (tops : ∀ t ∈ atoms, t+2*B≤xs.sum+z*ys.sum+1) :
    Covers (atoms ++ (xs ++ ys.map (z * ·))) B := by
  exact insertAll (narrow c g hz pay) (by rwa [List.sum_append,scaledTotal])
end Cluster219
