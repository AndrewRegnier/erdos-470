import Multi
import Repair207
open OddWeird Internal470
namespace Propagate208

inductive Chain (L G : ℕ) : ℕ → ℕ → Prop where
  | nil (m) : Chain L G m m
  | step {m n p a : ℕ} (prime : Nat.Prime p) (lower : 3 ≤ p) (fresh : ¬ p ∣ m)
    (width : p*(G+1)+2*L ≤ sig m) (tail : Chain L G (m*p^a) n) : Chain L G m n

theorem propagate {L G m n : ℕ} (c : Chain L G m n) (g : 2 ≤ G)
    (hd : sig n < 2*n) {ds} (s : Seed m L G (1::ds))
    (hs : 10*(G+1)*(2*m-sig m+2*L) ≤ sig m) :
    ∃ ts, Seed n L G (1::ts) := by
  induction c generalizing ds with
  | nil => exact ⟨_,s⟩
  | @step m n p a hp hl hf hw tail ih =>
    have back : ∀ {u v}, Chain L G u v → sig v < 2*v → sig u < 2*u := by
      intro u v path
      induction path with
      | nil => exact id
      | @step u v q b hq _ hfr _ _ hi =>
        intro h
        have hh := (sigGrow hq hfr b).trans_lt (hi h)
        rw [← mul_assoc] at hh
        exact lt_of_mul_lt_mul_right hh (Nat.zero_le _)
    have hnext := back tail hd
    have hm := back (.step hp hl hf hw tail) hd
    have ht := s.total
    obtain ⟨ts,t⟩ := extendPower s (by omega) hp hl hf g (by omega)
      (by rw [ht]; rw [show m-(1::ds).sum = 2*m-sig m by omega]; exact hs)
      (by omega) a
    apply ih hd t
    have hz : 1 ≤ p^a := Nat.one_le_pow a p hp.pos
    have grow := sigGrow hp hf a
    have aux : 2*(m*p^a)-sig (m*p^a)+2*L ≤ (2*m-sig m+2*L)*p^a := by
      rw [add_mul,Nat.sub_mul, mul_assoc]
      have := Nat.mul_le_mul_left (2*L) hz
      omega
    exact (Nat.mul_le_mul_left _ aux).trans (by
      rw [← mul_assoc]; exact (Nat.mul_le_mul_right _ hs).trans grow)

theorem chainDvd {L G m n h : ℕ} (c : Chain L G m n)
    (hm : h ∣ 2*m) (hs : h ∣ sig m) : h ∣ 2*n ∧ h ∣ sig n := by
  induction c with
  | nil => exact ⟨hm,hs⟩
  | @step m n p a hp _ hf _ _ ih =>
    apply ih
    · rw [← mul_assoc]; exact dvd_mul_of_dvd_left hm _
    · rw [sigPow hp hf]; exact dvd_mul_of_dvd_left hs _

private theorem zero (ds : List ℕ) : Attains ds 0 := by
  induction ds with
  | nil => exact .empty
  | cons x _ ih => exact .skip x ih

theorem notWeirdChain {L G m n h p E : ℕ} {ds} (c : Chain L G m n)
    (g : 2 ≤ G) (s : Seed m L G (1::ds))
    (hs : 10*(G+1)*(2*m-sig m+2*L) ≤ sig m)
    (h1 : h ∣ 2*m) (h2 : h ∣ sig m) (gh : G ≤ h) (lh : h ∣ E → L ≤ E)
    (hn : Odd n) (hd : sig n < 2*n) (big : 192*L*L ≤ n)
    (hp : Odd p) (hp3 : 3 ≤ p) (hf : ¬p ∣ n)
    (he : E+p*(2*n-sig n)=sig n) : ¬ (p*n).Weird := by
  obtain ⟨ts,t⟩ := propagate c g hd s hs
  obtain ⟨ha,hb⟩ := chainDvd c h1 h2
  have dv := Nat.dvd_sub ha hb
  have dh := Nat.le_of_dvd (show 0 < 2*n-sig n by omega) dv
  have ed : h ∣ E := by
    have := Nat.dvd_sub hb (dvd_mul_of_dvd_right dv p)
    rwa [show sig n - p*(2*n-sig n) = E by omega] at this
  have ht := t.total
  apply Repair207.notWeirdOfSquareMargin (xs := 1::ts) (d := 2*n-sig n)
    hn hp hp3 hf (by omega) (by omega) t.nd t.proper _ (by omega)
    (lh ed) big (.take 1 (zero ts)) t.cov
  apply Repair207.gapInsert _ (by omega)
  intro y hy
  obtain ⟨i,hi,hi',hit⟩ := t.gap y hy
  exact ⟨i,hi,by omega,hit⟩


theorem notWeirdFringe {L G m n h p E : ℕ} {ds} (c : Chain L G m n)
    (g : 2 ≤ G) (s : Seed m L G (1::ds))
    (hs : 10*(G+1)*(2*m-sig m+2*L) ≤ sig m)
    (h1 : h ∣ 2*m) (h2 : h ∣ sig m) (gh : G ≤ h)
    (fr : ∀ e, 0 < e → e < L → h ∣ e → Attains (1::ds) e)
    (hn : Odd n) (hd : sig n < 2*n) (big : 192*L*L ≤ n)
    (hp : Odd p) (hp3 : 3 ≤ p) (pr : p.Prime) (hf : ¬p ∣ n)
    (he : E+p*(2*n-sig n)=sig n) (pos : 0 < E) : ¬ (p*n).Weird := by
  by_cases hl : L ≤ E
  · exact notWeirdChain c g s hs h1 h2 gh (fun _ => hl) hn hd big hp hp3 hf he
  have hex : sig (p*n) = 2*(p*n)+E := by
    have hx := sigPow pr hf 1
    simp only [pow_one,Finset.sum_range_succ,Finset.sum_range_zero,pow_zero,zero_add] at hx
    rw [mul_comm p n,hx]
    nlinarith only [he,congrArg (p * ·) (Nat.sub_add_cancel hd.le)]
  have dv : m ∣ n := by
    clear s hs h1 h2 fr he hex hd big hf hn
    induction c with
    | nil => exact dvd_refl _
    | step _ _ _ _ _ ih => exact (dvd_mul_right _ _).trans ih
  have dd := dv.trans (dvd_mul_left n p)
  obtain ⟨ha,hb⟩ := chainDvd c h1 h2
  have ed : h ∣ E := by
    have := Nat.dvd_sub hb (dvd_mul_of_dvd_right (Nat.dvd_sub ha hb) p)
    rwa [show sig n - p*(2*n-sig n) = E by omega] at this
  obtain ⟨t,sub,et⟩ := finsetOfAttains (fr E pos (by omega) ed) s.nd
  intro hw
  have le := Nat.le_of_dvd hw.1.pos dd
  have ht : t ⊆ (p*n).properDivisors := by
    intro d mem
    obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (s.proper d (sub d mem))
    exact Nat.mem_properDivisors.mpr ⟨u.trans dd,v.trans_le le⟩
  apply hw.2
  refine ⟨hw.1.pos,(p*n).properDivisors \ t,Finset.sdiff_subset,?_⟩
  have a := Finset.sum_sdiff (f := fun x : ℕ => x) ht
  have b := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := p*n)
  unfold sig at hex
  omega

#print axioms propagate
#print axioms chainDvd
#print axioms notWeirdChain
#print axioms notWeirdFringe
end Propagate208
