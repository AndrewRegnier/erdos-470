import Mathlib.Combinatorics.Additive.CauchyDavenport
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Tactic.Linarith
open Finset
open scoped Pointwise
namespace Pair228

structure Pair where
  q : ℕ
  r : ℕ
  gain : ℕ

def Good (p J : ℕ) (a : Pair) : Prop :=
  a.r.Prime ∧ 0 < a.q ∧ a.q < a.r ∧ J < a.r ∧ (a.r / p + 1)*a.gain ≤ J

def Step (J : ℕ) (a : Pair) (d : ℕ) : Prop :=
  ∃ u ≤ J, ∃ v ≤ J, ∃ s ≤ J, ∃ t ≤ J, a.q*u + a.r*t = d + a.q*s + a.r*v

theorem short {p J : ℕ} (hp : p.Prime) (a : Pair) (ok : Good p J a) :
    ∃ A : Finset (ZMod p), a.gain < A.card ∧
      ∀ x ∈ A, ∃ d < p, (d : ZMod p) = x ∧ Step J a d := by
  obtain ⟨hr,hq,lt,jr,cap⟩ := ok
  let f := fun u => a.q*u % a.r
  have hf : ∀ u ∈ range (J+1), f u / p ∈ range (a.r/p+1) := by
    intro u _
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (Nat.mod_lt _ hr.pos).le))
  obtain ⟨i,_,hi⟩ := exists_lt_card_fiber_of_mul_lt_card_of_maps_to hf
    (n := a.gain) (by simp only [card_range]; omega)
  let S := (range (J+1)).filter (fun u => f u / p = i)
  have hs : S.Nonempty := card_pos.mp (by exact lt_of_le_of_lt (Nat.zero_le _) hi)
  obtain ⟨s,sm,low⟩ := exists_min_image S f hs
  have prop (u) (hu : u ∈ S) : u ≤ J ∧ a.q*u/a.r ≤ J ∧ f u - f s < p := by
    obtain ⟨h,g⟩ := mem_filter.mp hu
    have h' := Nat.le_of_lt_succ (mem_range.mp h)
    have gs := (mem_filter.mp sm).2
    have e := Nat.div_add_mod (f s) p
    have e' := Nat.div_add_mod (f u) p
    rw [gs] at e
    rw [g] at e'
    have := Nat.mod_lt (f u) hp.pos
    exact ⟨h',Nat.div_le_of_le_mul (Nat.mul_le_mul lt.le h'),by omega⟩
  let F := fun u => ((f u - f s : ℕ) : ZMod p)
  refine ⟨S.image F, ?_, ?_⟩
  · rw [card_image_of_injOn]
    · exact hi
    intro u hu v hv eq
    have e := ((ZMod.natCast_eq_natCast_iff _ _ p).mp eq).eq_of_lt_of_lt
      (prop u hu).2.2 (prop v hv).2.2
    have lu := low u hu
    have lv := low v hv
    have co := hr.coprime_iff_not_dvd.mpr (fun h => lt.not_ge (Nat.le_of_dvd hq h))
    have m : a.q*u ≡ a.q*v [MOD a.r] := show f u = f v by omega
    exact (m.cancel_left_of_coprime co).eq_of_lt_of_lt
      (lt_of_le_of_lt (prop u hu).1 jr) (lt_of_le_of_lt (prop v hv).1 jr)
  · intro x hx
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
    obtain ⟨uj,vj,dp⟩ := prop u hu
    obtain ⟨sj,tj,_⟩ := prop s sm
    refine ⟨_,dp,rfl,u,uj,_,vj,s,sj,_,tj,?_⟩
    have h := low u hu
    unfold f at *
    have := Nat.div_add_mod (a.q*u) a.r
    have := Nat.div_add_mod (a.q*s) a.r
    omega

def Pays (J : ℕ) : List Pair → ℕ → Prop
  | [], d => d = 0
  | a :: l, d => ∃ x y, Step J a x ∧ Pays J l y ∧ x+y=d

theorem pool {p J : ℕ} (hp : p.Prime) (l : List Pair) (ok : ∀ a ∈ l, Good p J a) :
    ∃ A : Finset (ZMod p), min p ((l.map Pair.gain).sum+1) ≤ A.card ∧
      ∀ x ∈ A, ∃ d ≤ l.length*p, (d : ZMod p) = x ∧ Pays J l d := by
  induction l with
  | nil =>
    refine ⟨{0},by simp,?_⟩
    intro x hx
    simp only [mem_singleton] at hx
    exact ⟨0,by simp,by simp [hx],rfl⟩
  | cons a l ih =>
    obtain ⟨A,ha,ra⟩ := short hp a (ok a (by simp))
    obtain ⟨B,hb,rb⟩ := ih (fun b h => ok b (by simp [h]))
    have pp := hp.pos
    have cd := ZMod.cauchy_davenport hp (s := A) (t := B)
      (card_pos.mp (by omega)) (card_pos.mp (by omega))
    refine ⟨A+B, ?_, ?_⟩
    · simp only [List.map_cons,List.sum_cons]
      omega
    intro x hx
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_add.mp hx
    obtain ⟨d,hd,rfl,sd⟩ := ra u hu
    obtain ⟨e,he,rfl,se⟩ := rb v hv
    exact ⟨d+e,by rw [List.length_cons, Nat.succ_mul]; omega,by simp,d,e,sd,se,rfl⟩

theorem start {p J L U n : ℕ} (hp : p.Prime) (l : List Pair)
    (ok : ∀ a ∈ l, Good p J a) (budget : p ≤ (l.map Pair.gain).sum+1)
    (lo : (L+l.length)*p ≤ n) (hi : n ≤ U*p) :
    ∃ c ∈ Set.Icc L U, ∃ d, Pays J l d ∧ c*p+d=n := by
  have : NeZero p := ⟨hp.ne_zero⟩
  obtain ⟨A,hA,rep⟩ := pool hp l ok
  rw [min_eq_left budget] at hA
  have all := eq_univ_of_card A (by
    have h := card_le_univ A
    rw [ZMod.card] at h ⊢
    omega)
  obtain ⟨d,hd,eq,step⟩ := rep n (by rw [all]; simp)
  have rem : d%p = n%p := (ZMod.natCast_eq_natCast_iff _ _ _).mp eq
  have ed := Nat.div_add_mod d p
  have en := Nat.div_add_mod n p
  rw [rem] at ed
  rw [add_mul] at lo
  have le : d/p ≤ n/p := Nat.div_le_div_right (by omega)
  have e : (n/p-d/p)*p+d=n := by rw [mul_comm,Nat.mul_sub]; omega
  refine ⟨n/p-d/p,⟨?_,?_⟩,d,step,e⟩
  · exact Nat.le_of_mul_le_mul_right (by omega) hp.pos
  · exact Nat.le_of_mul_le_mul_right (by omega) hp.pos
end Pair228
