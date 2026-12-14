import Weighted211
open OddWeird Internal470 Assembly210 Weighted211
namespace Pairs212
variable {m T L G B Q P a b : ℕ} {ys xs : List ℕ} {S U : Finset ℕ}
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

theorem pair (c : Covers xs B) (d : Covers ys L) (ab : a<b)
    (len : 2*L≤ys.sum) (fit : b-a+2*B≤xs.sum+1) :
    Covers ((xs ++ ys.map (a * ·)) ++ ys.map (b * ·)) (B+a*ys.sum+(b-a)*L) := by
  intro t ht hu
  rw [List.sum_append,List.sum_append,scaledTotal,scaledTotal] at hu
  have split : b*ys.sum=a*ys.sum+(b-a)*ys.sum := by rw [← add_mul,Nat.add_sub_of_le ab.le]
  have endpt : (b-a)*(ys.sum-L)+(b-a)*L=(b-a)*ys.sum := by
    rw [← mul_add,Nat.sub_add_cancel (by omega)]
  obtain ⟨i,j,il,iu,jl,ju,eq⟩ :=
    intervalPlusMultiple (lo:=B) (hi:=xs.sum-B) (q:=b-a) (a:=L) (b:=ys.sum-L)
      (e:=t-a*ys.sum) (by omega) (by omega) (by omega) (by omega)
  have ax : a*(ys.sum-j)+a*j=a*ys.sum := by rw [← mul_add,Nat.sub_add_cancel (by omega)]
  have bx : b*j=a*j+(b-a)*j := by rw [← add_mul,Nat.add_sub_of_le ab.le]
  rw [show t=i+a*(ys.sum-j)+b*j by omega]
  exact append (append (c i il (by omega)) (scale a (d _ (by omega) (by omega))))
    (scale b (d j jl (by omega)))

inductive Pairs (T R L : ℕ) : Finset ℕ → ℕ → Prop where
 | base : Pairs T R L {1} L
 | add {I C a b} (prev : Pairs T R L I C)
    (da : a ∣ T) (db : b ∣ T) (ab : a<b) (lt : b<T)
    (fa : a ∉ I) (fb : b ∉ I)
    (fit : b-a+2*C≤(∑ i ∈ I,i)*R+1) :
    Pairs T R L (insert b (insert a I)) (C+a*R+(b-a)*L)

theorem startPairs (co : m.Coprime T) (ht : 1<T) (s : Seed m L G ys)
    (len : 2*L≤ys.sum) (c : Pairs T ys.sum L S B) :
    Ready m T B ys S ∅ ∧ S ⊆ T.properDivisors ∧ 1 ∈ S := by
  induction c with
  | base =>
    exact ⟨⟨ys,first s,s.cov⟩,Finset.singleton_subset_iff.mpr
      (Nat.mem_properDivisors.mpr ⟨one_dvd _,ht⟩),by simp⟩
  | @add I C a b _ da db ab lt fa fb fit ih =>
    obtain ⟨⟨xs,h,c⟩,sub,one⟩ := ih
    have tp : 0<T := by omega
    have u := layer co tp s h da fa
    have v := layer co tp s u db (by simp [fb,ab.ne'])
    have mass := h.mass
    rw [Finset.sum_empty,zero_mul,add_zero] at mass
    refine ⟨⟨_,v,pair c s.cov ab len (by rwa [mass])⟩,?_,by simp [one]⟩
    exact Finset.insert_subset (Nat.mem_properDivisors.mpr ⟨db,lt⟩)
      (Finset.insert_subset (Nat.mem_properDivisors.mpr ⟨da,ab.trans lt⟩) sub)

theorem tops (co : m.Coprime T) (ht : 0<T) (init : Ready m T B ys S ∅)
    (sub : S ⊆ T.properDivisors) (room : ∀ w ∈ S, w*m+2*B≤(∑ z ∈ S,z)*ys.sum+1) :
    Ready m T B ys S S := by
  apply grow (Ready m T B ys S) (Finset.empty_subset S) init
  rintro U _ _ ⟨xs,h,hc⟩ z hz fresh _
  obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp (sub hz)
  refine ⟨_,top co ht h dv lt fresh,extendInterval hc ?_⟩
  have := room z hz
  rw [h.mass];omega

theorem multiWindow {K : Finset ℕ}
    (co : m.Coprime T) (hm : 0<m) (ht : 1<T) (s : Seed m L G ys)
    (len : 2*L≤ys.sum) (c : Pairs T ys.sum L S B)
    (room : ∀ w ∈ S, w*m+2*B≤(∑ z ∈ S,z)*ys.sum+1)
    (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (small : Q<P*P) (many : T*G ≤ (∑ t ∈ K,T/t)*ys.sum)
    (wid : Q*G+2*B ≤ (∑ z ∈ S,z)*ys.sum+(∑ z ∈ S,z)*m+1)
    (res : 2*B ≤ (∑ z ∈ S,z)*m+1) (pay : m ≤ P*ys.sum) : Window (m*T) B := by
  have tp : 0<T := by omega
  obtain ⟨h,sub,one⟩ := startPairs co ht s len c
  have init := tops co tp h sub room
  have sub' : S ⊆ T.divisors := fun _ hx =>
    Nat.mem_divisors.mpr ⟨(Nat.mem_properDivisors.mp (sub hx)).1,tp.ne'⟩
  have all := weightedFill co tp s init one sub' tp rangeP keys small many wid res
  exact assemble co tp hm s all sub res (payOfMin pay tp (fun t h d => (rangeP t h d).1))

theorem multi {k : ℕ}
    (co : m.Coprime T) (hm : 0<m) (ht : 1<T) (s : Seed m L G ys)
    (len : 2*L≤ys.sum) (c : Pairs T ys.sum L S B)
    (room : ∀ w ∈ S, w*m+2*B≤(∑ z ∈ S,z)*ys.sum+1)
    (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (tail : Tail m (m*T) P k)
    (hd : sig m ≤ 2*m) (hg : 2*m*G ≤ (2*m-sig m)*ys.sum)
    (small : Q<P*P)
    (wid : Q*G+2*B ≤ (∑ z ∈ S,z)*ys.sum+(∑ z ∈ S,z)*m+1)
    (res : 2*B ≤ (∑ z ∈ S,z)*m+1) (pay : m ≤ P*ys.sum)
    (size : B ≤ m*T) (bp : 0<B) (abun : 2*(m*T)+B ≤ sig (m*T)) : ¬ (m*T).Weird := by
  let K := Reciprocal211.support m (m*T)
  have keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T := by
    intro t tx
    obtain ⟨h,nd⟩ := Finset.mem_filter.mp tx
    obtain ⟨pr,dv,_⟩ := Nat.mem_primeFactors.mp h
    exact ⟨pr,(pr.dvd_mul.mp dv).resolve_left nd⟩
  have tp : 0<T := by omega
  have ub := Reciprocal211.deficientBudget tail tp (fun t tx => (keys t tx).2) hd (by omega)
  have many : T*G ≤ (∑ t ∈ K,T/t)*ys.sum := by
    apply Nat.le_of_mul_le_mul_left _ (by omega : 0<2*m)
    calc
      _ = 2*m*G*T := by ring
      _ ≤ (2*m-sig m)*ys.sum*T := Nat.mul_le_mul_right T hg
      _ = (2*m-sig m)*T*ys.sum := by ring
      _ ≤ _ := by rw [← mul_assoc (2*m)]; exact Nat.mul_le_mul_right _ ub.le
  exact (multiWindow co hm ht s len c room rangeP keys small many wid res pay).exclude
    (Nat.mul_pos hm tp) size abun

#print axioms pair
#print axioms multiWindow
#print axioms multi
end Pairs212
