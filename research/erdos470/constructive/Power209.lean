import Propagate208
open OddWeird Internal470 Propagate208
namespace Power209

theorem persist {L G m n : ℕ} (c : Chain L G m n)
    (hs : 10*(G+1)*(2*m-sig m+2*L) ≤ sig m) :
    10*(G+1)*(2*n-sig n+2*L) ≤ sig n := by
  induction c with
  | nil => exact hs
  | @step m n p a hp _ hf _ _ ih =>
    apply ih
    have hz : 1 ≤ p^a := Nat.one_le_pow a p hp.pos
    have grow := sigGrow hp hf a
    have aux : 2*(m*p^a)-sig (m*p^a)+2*L ≤ (2*m-sig m+2*L)*p^a := by
      rw [add_mul,Nat.sub_mul, mul_assoc]
      have := Nat.mul_le_mul_left (2*L) hz
      omega
    exact (Nat.mul_le_mul_left _ aux).trans (by
      rw [← mul_assoc]; exact (Nat.mul_le_mul_right _ hs).trans grow)

theorem forcedWidth {G L D S h p : ℕ}
    (hg : 2 ≤ G) (gh : G ≤ h)
    (dh : h ∣ D) (sh : h ∣ S)
    (size : 10*(G+1)*(D+2*L) ≤ S)
    (low : S < p*D) (high : p*D < S+D) :
    p*(G+1)+2*L ≤ S := by
  have dv := Nat.dvd_sub (dvd_mul_of_dvd_right dh p) sh
  have a := Nat.le_of_dvd (by omega : 0 < p*D-S) dv
  have b := Nat.le_of_dvd (by omega : 0 < D-(p*D-S)) (Nat.dvd_sub dh dv)
  have c : 4*(G+1) ≤ 3*D := by omega
  have e := Nat.mul_le_mul_right (D+2*L) (show 10 ≤ 10*(G+1) by omega)
  linarith only [e,size,high,Nat.mul_le_mul_left p c]

theorem divides {L G m n} (c : Chain L G m n) : m ∣ n := by
  induction c with
  | nil => exact dvd_refl _
  | step _ _ _ _ _ ih => exact (dvd_mul_right _ _).trans ih

theorem coveredPower {L G m n h p a : ℕ} {ds} (c : Chain L G m n)
    (g : 2 ≤ G) (s : Seed m L G (1::ds))
    (hs : 10*(G+1)*(2*m-sig m+2*L) ≤ sig m)
    (h1 : h ∣ 2*m) (h2 : h ∣ sig m)
    (fr : ∀ e, 0 < e → e < L → h ∣ e → Attains (1::ds) e)
    (hd : sig n < 2*n) (pr : p.Prime) (hp3 : 3 ≤ p) (hf : ¬p ∣ n)
    (wid : p*(G+1)+2*L ≤ sig n)
    (ab : 2*(n*p^a) < sig (n*p^a)) : ¬ (n*p^a).Weird := by
  obtain ⟨ts,t⟩ := propagate c g hd s hs
  have ht := t.total
  have size := persist c hs
  obtain ⟨us,u⟩ := extendPower t (by omega) pr hp3 hf g (by omega)
    (by rw [ht]; rw [show n-(1::ts).sum = 2*n-sig n by omega]; exact size)
    (by omega) a
  let E := sig (n*p^a)-2*(n*p^a)
  have hu := u.total
  by_cases hl : L ≤ E
  · have hn : L ≤ n := by
      have := Nat.mul_le_mul_right (2*n-sig n+2*L) (show 1≤10*(G+1) by omega)
      omega
    exact notWeirdOfInterval (Nat.mul_pos (by omega) (pow_pos pr.pos a)) u.nd u.proper
      (show (1::us).sum=n*p^a+E by unfold E; omega) u.cov hl
      (hn.trans (Nat.le_mul_of_pos_right _ (pow_pos pr.pos a)))
  obtain ⟨ha,hb⟩ := chainDvd c h1 h2
  have he : h ∣ E := by
    apply Nat.dvd_sub
    · rw [sigPow pr hf]; exact dvd_mul_of_dvd_left hb _
    · rw [← mul_assoc]; exact dvd_mul_of_dvd_left ha _
  obtain ⟨z,sub,et⟩ := finsetOfAttains (fr E (by unfold E;omega) (by omega) he) s.nd
  intro hw
  have dd := (divides c).trans (dvd_mul_right n (p^a))
  have le := Nat.le_of_dvd hw.1.pos dd
  have hz : z ⊆ (n*p^a).properDivisors := by
    intro d mem
    obtain ⟨v,w⟩ := Nat.mem_properDivisors.mp (s.proper d (sub d mem))
    exact Nat.mem_properDivisors.mpr ⟨v.trans dd,w.trans_le le⟩
  apply hw.2
  refine ⟨hw.1.pos,(n*p^a).properDivisors \ z,Finset.sdiff_subset,?_⟩
  have aa := Finset.sum_sdiff (f := fun x : ℕ => x) hz
  have b := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n*p^a)
  change sig (n*p^a) = _ at b
  unfold E at et
  omega

theorem notWeirdPower {L G m n h p a : ℕ} {ds} (c : Chain L G m n)
    (g : 2 ≤ G) (s : Seed m L G (1::ds))
    (hs : 10*(G+1)*(2*m-sig m+2*L) ≤ sig m)
    (h1 : h ∣ 2*m) (h2 : h ∣ sig m) (gh : G ≤ h)
    (fr : ∀ e, 0 < e → e < L → h ∣ e → Attains (1::ds) e)
    (hd : sig n < 2*n) (pr : p.Prime) (hp3 : 3 ≤ p) (hf : ¬p ∣ n)
    (lo : sig (n*p) < 2*(n*p))
    (ab : 2*(n*p^a) < sig (n*p^a)) : ¬ (n*p^a).Weird := by
  apply coveredPower c g s hs h1 h2 fr hd pr hp3 hf _ ab
  obtain ⟨ha,hb⟩ := chainDvd c h1 h2
  apply forcedWidth g gh (Nat.dvd_sub ha hb) hb (persist c hs)
  · have hx := sigPow pr hf 1
    simp only [pow_one,Finset.sum_range_succ,Finset.sum_range_zero,pow_zero,zero_add] at hx
    nlinarith only [lo,hx,congrArg (p * ·) (Nat.sub_add_cancel hd.le)]
  · have v := (Nat.mul_lt_mul_of_pos_left ab (show 0 < p-1 by omega)).trans_le (sigSat pr hf a)
    have u : (p-1)*(2*n) < p*sig n := by
      apply lt_of_mul_lt_mul_right _ (Nat.zero_le (p^a))
      rwa [mul_assoc,mul_assoc 2]
    nlinarith only [u,congrArg (2*n * ·) (show p-1+1=p by omega),
      congrArg (p * ·) (Nat.sub_add_cancel hd.le),Nat.sub_add_cancel hd.le]

/-- For primitive abundance the second alternative follows from
    deficiency of the proper divisor np when a>1. -/
theorem allExponents {L G m n h p a : ℕ} {ds} (c : Chain L G m n)
    (g : 2 ≤ G) (s : Seed m L G (1::ds))
    (hs : 10*(G+1)*(2*m-sig m+2*L) ≤ sig m)
    (h1 : h ∣ 2*m) (h2 : h ∣ sig m) (gh : G ≤ h)
    (fr : ∀ e, 0 < e → e < L → h ∣ e → Attains (1::ds) e)
    (hn : Odd n) (hd : sig n < 2*n) (pr : p.Prime) (hp3 : 3 ≤ p) (hf : ¬p ∣ n)
    (cond : (a = 1 ∧ 192*L*L ≤ n) ∨ sig (n*p) < 2*(n*p))
    (ab : 2*(n*p^a) < sig (n*p^a)) : ¬ (n*p^a).Weird := by
  rcases cond with ⟨rfl,big⟩|lo
  · rw [pow_one] at ab ⊢
    have hp : Odd p := pr.odd_of_ne_two (by omega)
    have hx := sigPow pr hf 1
    simp only [pow_one,Finset.sum_range_succ,Finset.sum_range_zero,pow_zero,zero_add] at hx
    rw [mul_comm n p]
    apply notWeirdFringe (E := sig (n*p)-2*(n*p)) c g s hs h1 h2 gh fr hn hd big hp hp3 pr hf
    · nlinarith only [hx,Nat.sub_add_cancel ab.le,congrArg (p * ·) (Nat.sub_add_cancel hd.le)]
    · omega
  exact notWeirdPower c g s hs h1 h2 gh fr hd pr hp3 hf lo ab

#print axioms persist
#print axioms forcedWidth
#print axioms coveredPower
#print axioms notWeirdPower
#print axioms allExponents
end Power209
