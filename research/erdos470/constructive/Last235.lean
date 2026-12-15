import Target214
open Finset OddWeird Internal470 Assembly210 Target214
namespace Last235

private theorem ends (xs : List ℕ) : Attains xs 0 ∧ Attains xs xs.sum := by
  induction xs with
  | nil => exact ⟨.empty,.empty⟩
  | cons x xs ih => exact ⟨.skip x ih.1,.take x ih.2⟩

theorem spacing {xs : List ℕ} {B : ℕ} (bp : 0<B)
    (wide : 2*B ≤ xs.sum) (cover : Covers xs B) : Gap xs B := by
  intro y hy
  by_cases lo : y<B
  · exact ⟨0,Nat.zero_le _,by omega,(ends xs).1⟩
  by_cases hi : y+B≤xs.sum
  · exact ⟨y,le_rfl,by omega,cover y (by omega) hi⟩
  by_cases top : y=xs.sum
  · exact ⟨xs.sum,by omega,by omega,(ends xs).2⟩
  exact ⟨xs.sum-B,by omega,by omega,cover _ (by omega) (by omega)⟩

/-- For small complementary divisors all the selected complementary
    digits occur earlier. Their total pays for the last insertions. -/
theorem cover {v P X B : ℕ} {I J : Finset ℕ}
    (pos : 0<P) (rough : ∀ u, u ∣ v → 1<u → P≤u)
    (sub : I ⊆ v.properDivisors) (start : ReadyAt I B)
    (digits : J ⊆ v.properDivisors)
    (small : ∀ w ∈ J, X*w≤v)
    (mass : v+P*(2*B) ≤ P*(∑ w ∈ J,w))
    (early : ∀ z ∈ v.properDivisors, z ∉ I → X*z≤v →
      z+2*B≤(∑ w ∈ I ∪ v.properDivisors.filter (· < z),w)+1) :
    ReadyAt v.properDivisors B := by
  apply grow (fun S => ReadyAt S B) sub start
  intro S is _ state z hz fresh prev
  have fit : z+2*B≤(∑ w ∈ S,w)+1 := by
    by_cases e : X*z≤v
    · have ss : I ∪ v.properDivisors.filter (· < z) ⊆ S := by
        intro w hw
        rcases mem_union.mp hw with hi|hl
        · exact is hi
        exact prev w (mem_filter.mp hl).1 (mem_filter.mp hl).2
      exact (early z hz (fun h => fresh (is h)) e).trans
        (Nat.add_le_add_right (sum_le_sum_of_subset (f:=fun w : ℕ => w) ss) 1)
    have js : J ⊆ S := by
      intro w hw
      apply prev w (digits hw)
      exact Nat.lt_of_mul_lt_mul_left ((small w hw).trans_lt (lt_of_not_ge e))
    obtain ⟨⟨u,eq⟩,lt⟩ := Nat.mem_properDivisors.mp hz
    have up : 1<u := by
      by_contra! h
      have := Nat.mul_le_mul_left z h
      omega
    have ge := rough u ⟨z,eq.trans (mul_comm _ _)⟩ up
    have le : P*z≤v := by rw [mul_comm,eq]; exact Nat.mul_le_mul_left z ge
    have k : z+2*B≤∑ w ∈ J,w := by
      apply Nat.le_of_mul_le_mul_left _ pos
      rw [mul_add]
      exact (Nat.add_le_add_right le _).trans mass
    exact Nat.le_succ_of_le (k.trans (sum_le_sum_of_subset (f:=fun w : ℕ => w) js))
  obtain ⟨xs,nd,mem,total,cov⟩ := state
  refine ⟨z::xs,List.nodup_cons.mpr ⟨fun h => fresh ((mem z).mp h),nd⟩,?_,?_,
    extendInterval cov (by omega)⟩
  · intro w; simp [mem]
  rw [List.sum_cons,total,sum_insert fresh]

theorem noJump {m Q B G p : ℕ} (pq : p≤Q) (gb : G≤B)
    (big : (Q+2)*B≤m) : p*G+2*B≤m := by
  rw [add_mul] at big
  exact (Nat.add_le_add_right (Nat.mul_le_mul pq gb) _).trans big
end Last235
