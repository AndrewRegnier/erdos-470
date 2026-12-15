import Persist236
open OddWeird Internal470 Assembly210
namespace Route237

/-- Each step records one fresh prime and all its copies. -/
inductive Route (B : ℕ) : ℕ → ℕ → Prop where
  | stop (w) : Route B w w
  | next {w q a n} (oddSize : 3≤q) (prime : Nat.Prime q) (fresh : ¬ q ∣ w)
      (pay : w+(q+2)*B ≤ sig w+1)
      (tail : Route B (w*q^(a+1)) n) : Route B w n

theorem copies {w q B : ℕ} (oddSize : 3≤q) (pr : q.Prime) (fr : ¬q ∣ w)
    (pos : 0<w) (bp : 0<B) (rich : 3*w≤2*sig w)
    (pay : w+(q+2)*B ≤ sig w+1) (seed : Window w B) (a : ℕ) :
    Window (w*q^a) B := by
  have qp := pr.two_le
  have qb := Nat.le_mul_of_pos_right q bp
  rw [add_mul] at pay
  have width : w+2*B≤sig w := by omega
  have top : w+2*B≤q*(sig w-w)+1 := by
    have main : 2*(sig w-w) ≥ w := by omega
    have extra := Nat.mul_le_mul_right (sig w-w) oddSize
    omega
  induction a with
  | zero => simpa using seed
  | succ j ih =>
    have jp := Nat.one_le_pow j q pr.pos
    have bound := sigGrow pr fr j
    refine Persist236.insertCopy pr fr pos ih seed bp width ?_ ?_
    · rw [pow_succ']
      have h := Nat.mul_le_mul_right (q^j) pay
      have g := Nat.mul_le_mul_left (2*B-1) jp
      have eq := congrArg (fun x : ℕ => x*q^j) (Nat.sub_add_cancel (show 1≤2*B by omega))
      nlinarith only [h,g,eq,bound, Nat.sub_add_cancel (show 1≤2*B by omega)]
    · rw [pow_succ']
      have h := Nat.mul_le_mul_right (q^j) top
      have g := Nat.mul_le_mul_left (2*B-1) jp
      have eq := congrArg (fun x : ℕ => x*q^j) (Nat.sub_add_cancel (show 1≤2*B by omega))
      nlinarith only [h,g,eq,Nat.sub_add_cancel (show 1≤2*B by omega)]

theorem persist {w n B : ℕ} (path : Route B w n) (pos : 0<w)
    (bp : 0<B) (rich : 3*w≤2*sig w) (seed : Window w B) : Window n B := by
  induction path with
  | stop => exact seed
  | @next w q a n oddSize pr fr pay _ ih =>
    apply ih (Nat.mul_pos pos (pow_pos pr.pos _)) _ (copies oddSize pr fr pos bp rich pay seed _)
    rw [← mul_assoc]
    exact (Nat.mul_le_mul_right _ rich).trans (by
      rw [mul_assoc]; exact Nat.mul_le_mul_left _ (sigGrow pr fr _))
theorem exclude {w n B : ℕ} (path : Route B w n) (pos : 0<w)
    (bp : 0<B) (rich : 3*w≤2*sig w) (seed : Window w B)
    (size : B≤n) (ab : 2*n+B≤sig n) : ¬n.Weird :=
  (persist path pos bp rich seed).exclude (by omega) size ab
end Route237
