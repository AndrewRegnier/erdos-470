import Assembly210
import Reciprocal211
open OddWeird Internal470 Assembly210
namespace Weighted211
variable {m T L G B Q P a b M : ℕ} {ys xs : List ℕ} {S U : Finset ℕ}
theorem exchange {a b v t : ℕ} (ha : 0<a) (hab : a≤b) (hv : 0<v)
     (hb : b ≤ t*t) (small : t < a*b) :
    let w := if t < b then a*v*t else v*t
    w < a*b*v ∧ a*b*v ≤ t*w := by
  dsimp
  split
  next h =>
    constructor
    · simpa [mul_assoc,mul_comm,mul_left_comm] using Nat.mul_lt_mul_of_pos_left h (Nat.mul_pos ha hv)
    · have h' : b ≤ t*t := hb
      simpa [mul_assoc,mul_comm,mul_left_comm] using Nat.mul_le_mul_left (a*v) h'
  next h =>
    constructor
    · rw [mul_comm v t]; exact Nat.mul_lt_mul_of_pos_right small hv
    · have h' := Nat.mul_le_mul (hab.trans (show b≤t by omega)) (show b≤t by omega)
      simpa [mul_assoc,mul_comm,mul_left_comm] using Nat.mul_le_mul_right v h'

theorem earlier {T a b v : ℕ} {P : Finset ℕ}
    (ha : 0<a) (hab : a≤b) (hv : 0<v)
    (hz : a*b*v ∣ T) (ps : ∀ t ∈ P, Nat.Prime t ∧ t ∣ T ∧ b ≤ t*t ∧ t < a*b) :
    ∃ f : ℕ → ℕ, Set.InjOn f ↑P ∧
      ∀ t ∈ P, f t ∣ T ∧ f t < a*b*v ∧ a*b*v ≤ t*f t := by
  let z := a*b*v
  let u := fun t : ℕ => if t < b then a*v else v
  let f := fun t : ℕ => if t ∣ z then z/t else u t*t
  have ud (t) : u t ∣ z := by
    unfold u z
    split
    · exact ⟨b,by ring⟩
    · exact dvd_mul_left _ _
  have zp : 0 < z := Nat.mul_pos (Nat.mul_pos ha (ha.trans_le hab)) hv
  have newp {t s} (ht : t ∈ P) (hs : s ∈ P) (hn : ¬ t ∣ z) (eq : f t = f s) :
      t = s := by
    have dv : t ∣ f s := by rw [← eq]; simp [f,hn]
    unfold f at dv
    split at dv
    next hh => exact (hn (dv.trans (Nat.div_dvd_of_dvd hh))).elim
    next =>
      rcases (ps t ht).1.dvd_mul.mp dv with h|h
      · exact (hn (h.trans (ud s))).elim
      exact ((Nat.dvd_prime (ps s hs).1).mp h).resolve_left (ps t ht).1.ne_one
  have inj : Set.InjOn f ↑P := by
    intro t ht s hs eq
    by_cases t1 : t ∣ z
    · by_cases s1 : s ∣ z
      · simp only [f,if_pos t1,if_pos s1] at eq
        have pos : 0 < z/s := Nat.div_pos (Nat.le_of_dvd zp s1) (ps s hs).1.pos
        apply Nat.eq_of_mul_eq_mul_left pos
        rw [Nat.div_mul_cancel s1,← eq,Nat.div_mul_cancel t1]
      · exact (newp hs ht s1 eq.symm).symm
    · exact newp ht hs t1 eq
  refine ⟨f,inj,?_⟩
  intro t ht
  obtain ⟨pr,dt,tq,small⟩ := ps t ht
  unfold f
  split
  next h =>
    exact ⟨(Nat.div_dvd_of_dvd h).trans hz,Nat.div_lt_self zp pr.one_lt,
      (Nat.mul_div_cancel' h).symm.le⟩
  next h =>
    have cop := (pr.coprime_iff_not_dvd.mpr (show ¬t ∣ u t from fun e => h (e.trans (ud t)))).symm
    refine ⟨cop.mul_dvd_of_dvd_of_dvd ((ud t).trans hz) dt,?_⟩
    simpa [u,ite_mul] using exchange ha hab hv tq small


theorem cost {z : ℕ} {K : Finset ℕ} {f : ℕ → ℕ}
    (mp : 0<M) (inj : Set.InjOn f ↑K)
    (ok : ∀ t ∈ K, f t ∈ S ∧ z ≤ t*f t)
    (many : M*G ≤ (∑ t ∈ K,M/t)*ys.sum) :
    z*G ≤ (∑ w ∈ S,w)*ys.sum := by
  have sub : K.image f ⊆ S := by
    intro w hw
    obtain ⟨t,ht,rfl⟩ := Finset.mem_image.mp hw
    exact (ok t ht).1
  have le := Finset.sum_le_sum_of_subset (f:=fun w : ℕ => w) sub
  rw [Finset.sum_image inj] at le
  have h : z*(∑ t ∈ K,M/t) ≤ M*(∑ t ∈ K,f t) := by
    rw [Finset.mul_sum,Finset.mul_sum]
    apply Finset.sum_le_sum
    intro t ht
    calc
      _ ≤ t*f t*(M/t) := Nat.mul_le_mul_right _ (ok t ht).2
      _ = t*(M/t)*f t := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ (Nat.mul_div_le _ _)
  apply Nat.le_of_mul_le_mul_left _ mp
  calc
    _ = z*(M*G) := by ring
    _ ≤ z*((∑ t ∈ K,M/t)*ys.sum) := Nat.mul_le_mul_left _ many
    _ ≤ _ := by rw [← mul_assoc,← mul_assoc M];exact Nat.mul_le_mul_right _ (h.trans (Nat.mul_le_mul_left _ le))

theorem weightedFill {I K : Finset ℕ} (co : m.Coprime T) (ht : 0<T) (s : Seed m L G ys)
    (init : Ready m T B ys I U) (one : 1 ∈ I) (sub : I ⊆ T.divisors)
    (mp : 0<M) (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (small : Q<P*P) (many : M*G ≤ (∑ t ∈ K,M/t)*ys.sum)
    (wid : Q*G+2*B ≤ (∑ w ∈ I,w)*ys.sum+(∑ w ∈ U,w)*m+1)
    (res : 2*B ≤ (∑ w ∈ U,w)*m+1) : Ready m T B ys T.divisors U := by
  apply grow (fun S => Ready m T B ys S U) sub init
  rintro S is _ ⟨xs,h,hc⟩ z hz fresh prev
  have dv := (Nat.mem_divisors.mp hz).1
  have pos := Nat.pos_of_dvd_of_pos dv ht
  refine ⟨_,layer co ht s h dv fresh,?_⟩
  by_cases pr : z.Prime
  · apply narrow hc s.gap pos
    rw [h.mass]
    have le := Nat.mul_le_mul_right ys.sum (Finset.sum_le_sum_of_subset (f:=fun w : ℕ => w) is)
    have := Nat.mul_le_mul_right G (rangeP _ pr dv).2
    omega
  have ne : z≠1 := by intro eq; exact fresh (eq.symm ▸ is one)
  obtain ⟨u,v,w,hu,hv,uv,pw,rfl⟩ := splitComposite (by omega) pr
  have up := (rangeP _ hu ((dvd_mul_of_dvd_left (dvd_mul_right _ _) w).trans dv)).1
  have vp := rangeP _ hv ((dvd_mul_of_dvd_left (dvd_mul_left _ _) w).trans dv)
  obtain ⟨f,inj,ok⟩ := earlier (P:=K) hu.pos uv pw dv (by
    intro t tx
    obtain ⟨pr,td⟩ := keys _ tx
    obtain ⟨pt,tq⟩ := rangeP _ pr td
    exact ⟨pr,td,vp.2.trans (small.le.trans (Nat.mul_le_mul pt pt)),
      tq.trans_lt (small.trans_le (Nat.mul_le_mul up vp.1))⟩)
  have hcost := cost (S:=S) (z:=u*v*w) mp inj (by
    intro t tx
    obtain ⟨d,lt,le⟩ := ok t tx
    exact ⟨prev _ (Nat.mem_divisors.mpr ⟨d,ht.ne'⟩) lt,le⟩) many
  apply narrow hc s.gap pos
  rw [h.mass];omega

theorem weightedWindow {j : ℕ} {K : Finset ℕ}
    (co : m.Coprime T) (hm : 0<m) (s : Seed m L G ys)
    (aa : 1<a) (ab : a<b) (bt : b<T) (da : a ∣ T) (db : b ∣ T)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L≤j) (hi : j≤ys.sum)
    (join : a+2*L ≤ ys.sum+1+(b-a)*(j-2*L)) (eq : B=L+a*j+(b-a)*L)
    (w1 : m+2*B ≤ (1+a+b)*ys.sum+1)
    (w2 : a*m+2*B ≤ (1+a+b)*ys.sum+1+m)
    (w3 : b*m+2*B ≤ (1+a+b)*ys.sum+1+m+a*m)
    (mp : 0<M) (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (small : Q<P*P) (many : M*G ≤ (∑ t ∈ K,M/t)*ys.sum)
    (wid : Q*G+2*B ≤ (1+a+b)*ys.sum+(1+a+b)*m+1)
    (res : 2*B ≤ (1+a+b)*m+1) (pay : m ≤ P*ys.sum) : Window (m*T) B := by
  have ht : 0<T := by omega
  have sub : tri a b ⊆ T.properDivisors := by
    intro x hx
    apply Nat.mem_properDivisors.mpr
    simp [tri] at hx
    rcases hx with rfl|rfl|rfl <;> exact ⟨by first | assumption | exact one_dvd _,by omega⟩
  have sub' : tri a b ⊆ T.divisors := fun _ hx =>
    Nat.mem_divisors.mpr ⟨(Nat.mem_properDivisors.mp (sub hx)).1,ht.ne'⟩
  have init := start co s aa ab bt da db delta lo hi join eq w1 w2 w3
  rw [← massTri aa ab] at wid res
  have all := weightedFill co ht s init (by simp [tri]) sub' mp rangeP keys small many wid res
  exact assemble co ht hm s all sub res (payOfMin pay ht (fun t h d => (rangeP t h d).1))

theorem weighted {j : ℕ} {K : Finset ℕ}
    (co : m.Coprime T) (hm : 0<m) (s : Seed m L G ys)
    (aa : 1<a) (ab : a<b) (bt : b<T) (da : a ∣ T) (db : b ∣ T)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L≤j) (hi : j≤ys.sum)
    (join : a+2*L ≤ ys.sum+1+(b-a)*(j-2*L)) (eq : B=L+a*j+(b-a)*L)
    (w1 : m+2*B ≤ (1+a+b)*ys.sum+1)
    (w2 : a*m+2*B ≤ (1+a+b)*ys.sum+1+m)
    (w3 : b*m+2*B ≤ (1+a+b)*ys.sum+1+m+a*m)
    (mp : 0<M) (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (small : Q<P*P) (many : M*G ≤ (∑ t ∈ K,M/t)*ys.sum)
    (wid : Q*G+2*B ≤ (1+a+b)*ys.sum+(1+a+b)*m+1)
    (res : 2*B ≤ (1+a+b)*m+1) (pay : m ≤ P*ys.sum)
    (size : B ≤ m*T) (abun : 2*(m*T)+B ≤ sig (m*T)) : ¬ (m*T).Weird := by
  exact (weightedWindow co hm s aa ab bt da db delta lo hi join eq w1 w2 w3 mp rangeP keys
    small many wid res pay).exclude (Nat.mul_pos hm (by omega)) size abun

theorem automatic {j k : ℕ}
    (co : m.Coprime T) (hm : 0<m) (s : Seed m L G ys)
    (aa : 1<a) (ab : a<b) (bt : b<T) (da : a ∣ T) (db : b ∣ T)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L≤j) (hi : j≤ys.sum)
    (join : a+2*L ≤ ys.sum+1+(b-a)*(j-2*L)) (eq : B=L+a*j+(b-a)*L)
    (w1 : m+2*B ≤ (1+a+b)*ys.sum+1)
    (w2 : a*m+2*B ≤ (1+a+b)*ys.sum+1+m)
    (w3 : b*m+2*B ≤ (1+a+b)*ys.sum+1+m+a*m)
    (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (tail : Tail m (m*T) P k)
    (hd : sig m ≤ 2*m) (hg : 2*m*G ≤ (2*m-sig m)*ys.sum)
    (small : Q<P*P)
    (wid : Q*G+2*B ≤ (1+a+b)*ys.sum+(1+a+b)*m+1)
    (res : 2*B ≤ (1+a+b)*m+1) (pay : m ≤ P*ys.sum)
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
  exact weighted co hm s aa ab bt da db delta lo hi join eq w1 w2 w3 tp rangeP keys
    small many wid res pay size abun

#print axioms automatic
#print axioms weightedWindow
#print axioms weighted
end Weighted211
