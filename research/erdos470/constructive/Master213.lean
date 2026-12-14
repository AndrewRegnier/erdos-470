import Exchange213
open OddWeird Internal470 Assembly210 Weighted211 Pairs212 Exchange213
namespace Master213
variable {m T L G B Q P a b M : ℕ} {ys xs : List ℕ} {S U : Finset ℕ}
theorem fill {I K : Finset ℕ} (co : m.Coprime T) (ht : 0<T) (s : Seed m L G ys)
    (init : Ready m T B ys I U) (_one : 1 ∈ I) (sub : I ⊆ T.divisors)
    (mp : 0<M) (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (pb : b.Prime) (db : b ∣ T) (lo : b≤P*P) (hi : Q≤b*P) (many : M*G ≤ (∑ t ∈ K,M/t)*ys.sum)
    (wid : Q*G+2*B ≤ (∑ w ∈ I,w)*ys.sum+(∑ w ∈ U,w)*m+1)
    (res : 2*B ≤ (∑ w ∈ U,w)*m+1) : Ready m T B ys T.divisors U := by
  apply grow (fun S => Ready m T B ys S U) sub init
  rintro S is _ ⟨xs,h,hc⟩ z hz fresh prev
  have dv := (Nat.mem_divisors.mp hz).1
  have pos := Nat.pos_of_dvd_of_pos dv ht
  refine ⟨_,layer co ht s h dv fresh,?_⟩
  by_cases pr : z≤Q
  · apply narrow hc s.gap pos
    rw [h.mass]
    have le := Nat.mul_le_mul_right ys.sum (Finset.sum_le_sum_of_subset (f:=fun w : ℕ => w) is)
    have := Nat.mul_le_mul_right G pr
    omega
  obtain ⟨f,inj,ok⟩ := exchangeAll (by omega : Q<z) dv rangeP keys pb db lo hi
  have hcost := cost (S:=S) (z:=z) mp inj (by
    intro t tx
    obtain ⟨d,lt,le⟩ := ok t tx
    exact ⟨prev _ (Nat.mem_divisors.mpr ⟨d,ht.ne'⟩) lt,le⟩) many
  apply narrow hc s.gap pos
  rw [h.mass];omega

theorem window213 {K : Finset ℕ}
    (co : m.Coprime T) (hm : 0<m) (ht : 1<T) (s : Seed m L G ys)
    (len : 2*L≤ys.sum) (c : Pairs T ys.sum L S B)
    (room : ∀ w ∈ S, w*m+2*B≤(∑ z ∈ S,z)*ys.sum+1)
    (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (pb : b.Prime) (db : b ∣ T) (lo : b≤P*P) (hi : Q≤b*P) (many : T*G ≤ (∑ t ∈ K,T/t)*ys.sum)
    (wid : Q*G+2*B ≤ (∑ z ∈ S,z)*ys.sum+(∑ z ∈ S,z)*m+1)
    (res : 2*B ≤ (∑ z ∈ S,z)*m+1) (pay : m ≤ P*ys.sum) : Window (m*T) B := by
  have tp : 0<T := by omega
  obtain ⟨h,sub,one⟩ := startPairs co ht s len c
  have init := tops co tp h sub room
  have sub' : S ⊆ T.divisors := fun _ hx =>
    Nat.mem_divisors.mpr ⟨(Nat.mem_properDivisors.mp (sub hx)).1,tp.ne'⟩
  have all := fill co tp s init one sub' tp rangeP keys pb db lo hi many wid res
  exact assemble co tp hm s all sub res (payOfMin pay tp (fun t h d => (rangeP t h d).1))

theorem master {k : ℕ}
    (co : m.Coprime T) (hm : 0<m) (ht : 1<T) (s : Seed m L G ys)
    (len : 2*L≤ys.sum) (c : Pairs T ys.sum L S B)
    (room : ∀ w ∈ S, w*m+2*B≤(∑ z ∈ S,z)*ys.sum+1)
    (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (tail : Tail m (m*T) P k)
    (hd : sig m ≤ 2*m) (hg : 2*m*G ≤ (2*m-sig m)*ys.sum)
    (pb : b.Prime) (db : b ∣ T) (lo : b≤P*P) (hi : Q≤b*P)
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
  exact (window213 co hm ht s len c room rangeP keys pb db lo hi many wid res pay).exclude
    (Nat.mul_pos hm tp) size abun


#print axioms fill
#print axioms window213
#print axioms master
end Master213
