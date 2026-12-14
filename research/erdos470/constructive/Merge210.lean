import Multi

open OddWeird Internal470
namespace Merge210

private theorem append {xs ys : List ℕ} {a b : ℕ}
    (ha : Attains xs a) (hb : Attains ys b) : Attains (xs ++ ys) (a+b) := by
  induction ha with
  | empty => simpa using hb
  | skip w _ ih => exact Attains.skip w ih
  | take w _ ih => simpa [Nat.add_assoc] using Attains.take w ih

private theorem scale {xs : List ℕ} {a : ℕ} (q : ℕ) (ha : Attains xs a) :
    Attains (xs.map (q * ·)) (q*a) := by
  induction ha with
  | empty => simpa using Attains.empty
  | skip w _ ih => exact Attains.skip (q*w) ih
  | take w _ ih => simpa [Nat.mul_add] using Attains.take (q*w) ih

/-- Keep the sum of the two scaled coefficients equal to i. -/
private theorem row {ys : List ℕ} {L a b i t : ℕ} (c : Covers ys L) (ab : a<b)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L ≤ i) (hi : i ≤ ys.sum)
    (lower : L+a*i+(b-a)*L ≤ t) (upper : t+L+(b-a)*L ≤ ys.sum+b*i) :
    Attains ((ys ++ ys.map (a * ·)) ++ ys.map (b * ·)) t := by
  have split : b*i = a*i+(b-a)*i := by rw [← add_mul, Nat.add_sub_of_le ab.le]
  have dist : (b-a)*(i-L)+(b-a)*L = (b-a)*i := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (by omega)]
  obtain ⟨u,y,hu,hu',hy,hy',he⟩ :=
    intervalPlusMultiple (lo:=L) (hi:=ys.sum-L) (a:=L) (b:=i-L) (q:=b-a) (e:=t-a*i)
      (by omega) (by omega) (by omega) (by omega)
  have ay : a*(i-y)+a*y = a*i := by rw [← Nat.mul_add, Nat.sub_add_cancel (by omega)]
  have by' : b*y = a*y+(b-a)*y := by rw [← add_mul, Nat.add_sub_of_le ab.le]
  rw [show t = u+a*(i-y)+b*y by omega]
  exact append (append (c _ hu (by omega)) (scale a (c _ (by omega) (by omega))))
    (scale b (c _ hy (by omega)))

theorem merge {ys : List ℕ} {L a b j B : ℕ} (c : Covers ys L) (ab : a<b)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L ≤ j) (hi : j ≤ ys.sum)
    (join : a+2*L ≤ ys.sum+1+(b-a)*(j-2*L)) (eq : B=L+a*j+(b-a)*L) :
    Covers ((ys ++ ys.map (a * ·)) ++ ys.map (b * ·)) B := by
  let zs := (ys ++ ys.map (a * ·)) ++ ys.map (b * ·)
  have low : ∀ i, j ≤ i → i ≤ ys.sum → ∀ t, B ≤ t → t+L+(b-a)*L ≤ ys.sum+b*i →
      Attains zs t := by
    intro i h
    induction i, h using Nat.le_induction with
    | base =>
      intro h t ht he
      exact row c ab delta lo h (by omega) he
    | succ i h ih =>
      intro h' t ht he
      by_cases done : t+L+(b-a)*L ≤ ys.sum+b*i
      · exact ih (by omega) t ht done
      have grow := Nat.mul_le_mul_left (b-a) (show j-2*L+L+L ≤ i by omega)
      rw [Nat.mul_add, Nat.mul_add] at grow
      have split : b*i = a*i+(b-a)*i := by rw [← add_mul, Nat.add_sub_of_le ab.le]
      apply row c ab delta (i:=i+1) (by omega) h' _ he
      rw [Nat.mul_succ]
      omega
  have total : zs.sum = ys.sum+a*ys.sum+b*ys.sum := by
    simp only [zs, List.sum_append, scaledTotal]
  have grow := Nat.mul_le_mul_left (b-a) (show L+L ≤ ys.sum by omega)
  rw [Nat.mul_add] at grow
  have split : b*ys.sum = a*ys.sum+(b-a)*ys.sum := by rw [← add_mul, Nat.add_sub_of_le ab.le]
  change Covers zs B
  intro t ht ht'
  by_cases done : t+L+(b-a)*L ≤ ys.sum+b*ys.sum
  · exact low _ hi le_rfl t ht done
  obtain ⟨u,hu,he⟩ := complement (low _ hi le_rfl (zs.sum-t) (by omega) (by omega))
  rwa [show u=t by omega] at hu

end Merge210
