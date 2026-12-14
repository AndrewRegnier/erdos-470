import Bridge209
import Merge210
open OddWeird Internal470
namespace Assembly210
noncomputable section
variable {m T L G B Q P a b : ℕ} {ys xs : List ℕ} {S U : Finset ℕ}

structure Panel (m T : ℕ) (ys : List ℕ) (S U : Finset ℕ) (xs : List ℕ) : Prop where
  nd : xs.Nodup
  mass : xs.sum = (∑ w ∈ S,w)*ys.sum + (∑ w ∈ U,w)*m
  mem : ∀ d ∈ xs, ∃ w x : ℕ, d=w*x ∧ w ∣ T ∧ x ∣ m ∧
    ((w ∈ S ∧ x<m) ∨ (w ∈ U ∧ w<T ∧ x=m))

theorem first (s : Seed m L G ys) : Panel m T ys {1} ∅ ys := by
  refine ⟨s.nd,by simp,?_⟩
  intro d hd
  obtain ⟨h,k⟩ := Nat.mem_properDivisors.mp (s.proper d hd)
  exact ⟨1,d,by simp,one_dvd _,h,.inl ⟨by simp,k⟩⟩

theorem uniq {w x z y : ℕ} (co : m.Coprime T) (ht : 0<T)
    (w1 : w ∣ T) (x1 : x ∣ m) (z1 : z ∣ T) (y1 : y ∣ m)
    (eq : w*x=z*y) : w=z ∧ x=y := by
  have u := (co.symm.of_dvd w1 y1).dvd_of_dvd_mul_right (show w ∣ z*y by rw [← eq];simp)
  have v := (co.symm.of_dvd z1 x1).dvd_of_dvd_mul_right (show z ∣ w*x by rw [eq];simp)
  obtain rfl := Nat.dvd_antisymm u v
  exact ⟨rfl,Nat.eq_of_mul_eq_mul_left (Nat.pos_of_dvd_of_pos w1 ht) eq⟩

theorem layer {z : ℕ} (co : m.Coprime T) (ht : 0<T) (s : Seed m L G ys)
    (h : Panel m T ys S U xs) (dv : z ∣ T) (fresh : z ∉ S) :
    Panel m T ys (insert z S) U (xs ++ ys.map (z * ·)) := by
  refine ⟨List.nodup_append.mpr ⟨h.nd,List.Nodup.map
    (fun _ _ e => Nat.eq_of_mul_eq_mul_left (Nat.pos_of_dvd_of_pos dv ht) e) s.nd,?_⟩,?_,?_⟩
  · intro d hd e he eq
    obtain ⟨w,x,rfl,w1,x1,alt⟩ := h.mem d hd
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp he
    obtain ⟨y1,y2⟩ := Nat.mem_properDivisors.mp (s.proper y hy)
    obtain ⟨rfl,rfl⟩ := uniq co ht w1 x1 dv y1 eq
    rcases alt with h|h
    · exact fresh h.1
    · -- Top coefficients are exactly m.
      exact False.elim (by omega)
  · rw [List.sum_append,scaledTotal,h.mass,Finset.sum_insert fresh]; ring
  intro d hd
  rcases List.mem_append.mp hd with h1|h1
  · obtain ⟨w,x,e,w1,x1,alt⟩ := h.mem d h1
    exact ⟨w,x,e,w1,x1,alt.imp (fun h => ⟨Finset.mem_insert_of_mem h.1,h.2⟩) id⟩
  obtain ⟨y,hy,rfl⟩ := List.mem_map.mp h1
  obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (s.proper y hy)
  exact ⟨z,y,rfl,dv,u,.inl ⟨by simp,v⟩⟩

theorem top {z : ℕ} (co : m.Coprime T) (ht : 0<T)
    (h : Panel m T ys S U xs) (dv : z ∣ T) (lt : z<T) (fresh : z ∉ U) :
    Panel m T ys S (insert z U) (z*m::xs) := by
  refine ⟨List.nodup_cons.mpr ⟨?_,h.nd⟩,?_,?_⟩
  · intro bad
    obtain ⟨w,x,e,w1,x1,alt⟩ := h.mem _ bad
    obtain ⟨rfl,rfl⟩ := uniq co ht w1 x1 dv (dvd_refl _) e.symm
    exact alt.elim (fun a => (lt_irrefl _) a.2) (fun a => fresh a.1)
  · rw [List.sum_cons,h.mass,Finset.sum_insert fresh];ring
  intro d hd
  rcases List.mem_cons.mp hd with rfl|h1
  · exact ⟨z,m,rfl,dv,dvd_refl _,.inr ⟨by simp,lt,rfl⟩⟩
  obtain ⟨w,x,e,w1,x1,alt⟩ := h.mem d h1
  exact ⟨w,x,e,w1,x1,alt.imp id (fun a => ⟨Finset.mem_insert_of_mem a.1,a.2⟩)⟩

theorem grow {D I : Finset ℕ} (f : Finset ℕ → Prop) (sub : I ⊆ D) (init : f I)
    (step : ∀ S, I ⊆ S → S ⊆ D → f S → ∀ z ∈ D, z ∉ S →
      (∀ w ∈ D, w<z → w ∈ S) → f (insert z S)) : f D := by
  classical
  let A := D.powerset.filter fun S => I ⊆ S ∧ f S
  obtain ⟨S,hs,maxi⟩ := Finset.exists_max_image A Finset.card
    ⟨I,Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr sub,Finset.Subset.refl _,init⟩⟩
  obtain ⟨h1,is,hf⟩ := Finset.mem_filter.mp hs
  have sd := Finset.mem_powerset.mp h1
  by_cases e : D ⊆ S
  · rwa [Finset.Subset.antisymm e sd]
  obtain ⟨z,hz,lo⟩ := Finset.exists_min_image (D \ S) id (Finset.sdiff_nonempty.mpr e)
  obtain ⟨zd,zs⟩ := Finset.mem_sdiff.mp hz
  have u := step S is sd hf z zd zs (by
    intro w wd wz
    by_contra h
    exact (not_le_of_gt wz) (lo w (Finset.mem_sdiff.mpr ⟨wd,h⟩)))
  have v := maxi (insert z S) (Finset.mem_filter.mpr
    ⟨Finset.mem_powerset.mpr (Finset.insert_subset zd sd),is.trans (Finset.subset_insert _ _),u⟩)
  rw [Finset.card_insert_of_notMem zs] at v
  omega

def Ready (m T B : ℕ) (ys : List ℕ) (S U : Finset ℕ) :=
  ∃ xs, Panel m T ys S U xs ∧ Covers xs B

theorem splitComposite {z : ℕ} (hz : 2 ≤ z) (np : ¬z.Prime) :
    ∃ u v w : ℕ, u.Prime ∧ v.Prime ∧ u≤v ∧ 0<w ∧ z=u*v*w := by
  obtain ⟨d,dz,hd,lt⟩ := (Nat.not_prime_iff_exists_dvd_lt hz).mp np
  obtain ⟨u,up,du⟩ := Nat.exists_prime_and_dvd (by omega : d≠1)
  obtain ⟨e,he⟩ := du.trans dz
  have ne : e ≠ 1 := by
    have := Nat.le_of_dvd (by omega : 0<d) du
    intro h; rw [h,mul_one] at he; omega
  obtain ⟨v,vp,w,hw⟩ := Nat.exists_prime_and_dvd ne
  rw [hw,← mul_assoc] at he
  have hw' : 0<w := by by_contra! h; rw [show w=0 by omega,mul_zero] at he; omega
  rcases le_total u v with h|h
  · exact ⟨u,v,w,up,vp,h,hw',he⟩
  · rw [mul_comm u] at he;exact ⟨v,u,w,vp,up,h,hw',he⟩

theorem fill {I K : Finset ℕ} (co : m.Coprime T) (ht : 0<T) (s : Seed m L G ys)
    (init : Ready m T B ys I U) (one : 1 ∈ I) (sub : I ⊆ T.divisors)
    (hq : 0<Q) (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (small : Q<P*P) (many : Q*G ≤ K.card*ys.sum)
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
  obtain ⟨F,fc,fs⟩ := Bridge209.earlier (P:=K) hu.pos uv pw vp.2 dv (by
    intro t tx
    obtain ⟨pr,td⟩ := keys _ tx
    have tq := (rangeP _ pr td).2
    exact ⟨pr,td,tq,tq.trans_lt (small.trans_le (Nat.mul_le_mul up vp.1))⟩)
  apply Bridge209.batch hc s.gap pos hq (F:=F) (fun i hi => (fs i hi).2.2) (by rwa [fc])
  have sub' : F ⊆ S := fun i hi => prev i (Nat.mem_divisors.mpr ⟨(fs i hi).1,ht.ne'⟩) (fs i hi).2.1
  have := Nat.mul_le_mul_right ys.sum (Finset.sum_le_sum_of_subset (f:=fun w : ℕ => w) sub')
  rw [h.mass]; omega

def Window (n B : ℕ) : Prop :=
  ∃ xs : List ℕ, xs.Nodup ∧ (∀ d ∈ xs, d ∈ n.properDivisors) ∧
    n+xs.sum = sig n ∧ Covers xs B

theorem Window.exclude {n B} (w : Window n B) (hn : 0<n)
    (size : B≤n) (ab : 2*n+B≤sig n) : ¬n.Weird := by
  obtain ⟨xs,nd,pr,tot,c⟩ := w
  exact notWeirdOfInterval hn nd pr (show xs.sum=n+(xs.sum-n) by omega) c (by omega) size

theorem Window.toSeed {n B} (w : Window n B) (bp : 0<B)
    (len : n+2*B≤sig n) : ∃ xs, Seed n B B xs := by
  obtain ⟨xs,nd,pr,tot,c⟩ := w
  refine ⟨xs,pr,nd,tot,c,?_⟩
  have zero : ∀ l : List ℕ, Attains l 0 := by
    intro l
    induction l with
    | nil => exact .empty
    | cons u _ ih => exact .skip u ih
  intro y hy
  by_cases small : y<B
  · exact ⟨0,by omega,by omega,zero _⟩
  by_cases big : y=xs.sum
  · obtain ⟨t,h,e⟩ := complement (zero xs)
    exact ⟨t,by omega,by omega,h⟩
  exact ⟨min y (xs.sum-B),by omega,by omega,c _ (by omega) (by omega)⟩

theorem assemble {U : Finset ℕ} (co : m.Coprime T) (ht : 0<T) (hm : 0<m)
    (s : Seed m L G ys) (init : Ready m T B ys T.divisors U) (sub : U ⊆ T.properDivisors)
    (res : 2*B ≤ (∑ w ∈ U,w)*m+1)
    (pay : ∀ z ∈ T.properDivisors, z*m ≤ T*ys.sum) : Window (m*T) B := by
  have all : Ready m T B ys T.divisors T.properDivisors := by
    apply grow (Ready m T B ys T.divisors) sub init
    rintro V uv _ ⟨xs,h,c⟩ z zd fresh _
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp zd
    refine ⟨_,top co ht h dv lt fresh,extendInterval c ?_⟩
    have t1 := Nat.mul_le_mul_right m (Finset.sum_le_sum_of_subset (f:=fun w : ℕ => w) uv)
    have t2 : T ≤ ∑ w ∈ T.divisors,w :=
      Finset.single_le_sum (f:=fun w : ℕ => w) (fun _ _ => Nat.zero_le _) (Nat.mem_divisors.mpr ⟨dvd_refl _,ht.ne'⟩)
    have := (pay z zd).trans (Nat.mul_le_mul_right ys.sum t2)
    rw [h.mass];omega
  obtain ⟨xs,h,c⟩ := all
  have total : sig (m*T) = m*T+xs.sum := by
    change (∑ w ∈ (m*T).divisors,w) = _
    rw [co.sum_divisors_mul,h.mass]
    have ht' := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=T)
    have hs := s.total
    unfold sig at hs
    rw [← hs,ht'];ring
  refine ⟨xs,h.nd,?_,total.symm,c⟩
  intro d hd
  obtain ⟨w,x,rfl,dw,dx,alt⟩ := h.mem d hd
  apply Nat.mem_properDivisors.mpr
  rw [mul_comm m]
  refine ⟨Nat.mul_dvd_mul dw dx,?_⟩
  rcases alt with h|h
  · exact (Nat.mul_lt_mul_of_pos_left h.2 (Nat.pos_of_dvd_of_pos dw ht)).trans_le
      (Nat.mul_le_mul_right _ (Nat.le_of_dvd ht dw))
  · rw [h.2.2]; exact Nat.mul_lt_mul_of_pos_right h.2.1 hm

theorem finish {U : Finset ℕ} (co : m.Coprime T) (ht : 0<T) (hm : 0<m)
    (s : Seed m L G ys) (init : Ready m T B ys T.divisors U) (sub : U ⊆ T.properDivisors)
    (res : 2*B ≤ (∑ w ∈ U,w)*m+1)
    (pay : ∀ z ∈ T.properDivisors, z*m ≤ T*ys.sum)
    (size : B ≤ m*T) (ab : 2*(m*T)+B ≤ sig (m*T)) : ¬ (m*T).Weird := by
  exact (assemble co ht hm s init sub res pay).exclude (Nat.mul_pos hm ht) size ab

theorem payOfMin (hm : m ≤ P*ys.sum) (ht : 0<T)
    (lo : ∀ t, Nat.Prime t → t ∣ T → P≤t) :
    ∀ z ∈ T.properDivisors, z*m ≤ T*ys.sum := by
  intro z hz
  obtain ⟨⟨d,ed⟩,lt⟩ := Nat.mem_properDivisors.mp hz
  obtain ⟨t,pr,td⟩ := Nat.exists_prime_and_dvd (show d≠1 by intro h;rw [h,mul_one] at ed;omega)
  have pd := (lo t pr (td.trans (by rw [ed];simp))).trans (Nat.le_of_dvd
    (show 0<d by by_contra! h;rw [show d=0 by omega,mul_zero] at ed;omega) td)
  rw [ed,mul_assoc]
  exact Nat.mul_le_mul_left _ (hm.trans (Nat.mul_le_mul_right _ pd))

def tri (a b : ℕ) : Finset ℕ := insert b (insert a {1})

theorem massTri (aa : 1<a) (ab : a<b) : (∑ w ∈ tri a b,w)=1+a+b := by
  unfold tri
  rw [Finset.sum_insert (by simp;omega),Finset.sum_insert (by simp;omega),Finset.sum_singleton]
  omega

theorem start {j : ℕ} (co : m.Coprime T) (s : Seed m L G ys)
    (aa : 1<a) (ab : a<b) (bt : b<T) (da : a ∣ T) (db : b ∣ T)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L≤j) (hi : j≤ys.sum)
    (join : a+2*L ≤ ys.sum+1+(b-a)*(j-2*L)) (eq : B=L+a*j+(b-a)*L)
    (w1 : m+2*B ≤ (1+a+b)*ys.sum+1)
    (w2 : a*m+2*B ≤ (1+a+b)*ys.sum+1+m)
    (w3 : b*m+2*B ≤ (1+a+b)*ys.sum+1+m+a*m) :
    Ready m T B ys (tri a b) (tri a b) := by
  have ht : 0<T := by omega
  have d := layer co ht s (first s) da (by simp;omega)
  have e := layer co ht s d db (by simp;omega)
  have f := top co ht e (one_dvd T) (by omega) (by simp)
  have h := top co ht f da (by omega) (by simp;omega)
  have u := top co ht h db bt (by simp;omega)
  have r := Merge210.merge s.cov ab delta lo hi join eq
  have tot := e.mass
  change _ = (∑ w ∈ tri a b,w)*ys.sum + _ at tot
  rw [massTri aa ab,Finset.sum_empty,zero_mul,add_zero] at tot
  refine ⟨_,u,extendInterval (extendInterval (extendInterval r ?_) ?_) ?_⟩ <;>
    simp only [List.sum_cons,one_mul] <;> omega

theorem bridgeWindow {j : ℕ} {K : Finset ℕ}
    (co : m.Coprime T) (hm : 0<m) (s : Seed m L G ys)
    (aa : 1<a) (ab : a<b) (bt : b<T) (da : a ∣ T) (db : b ∣ T)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L≤j) (hi : j≤ys.sum)
    (join : a+2*L ≤ ys.sum+1+(b-a)*(j-2*L)) (eq : B=L+a*j+(b-a)*L)
    (w1 : m+2*B ≤ (1+a+b)*ys.sum+1)
    (w2 : a*m+2*B ≤ (1+a+b)*ys.sum+1+m)
    (w3 : b*m+2*B ≤ (1+a+b)*ys.sum+1+m+a*m)
    (hq : 0<Q) (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (small : Q<P*P) (many : Q*G ≤ K.card*ys.sum)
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
  have all := fill co ht s init (by simp [tri]) sub' hq rangeP keys small many wid res
  exact assemble co ht hm s all sub res (payOfMin pay ht (fun t h d => (rangeP t h d).1))

theorem bridge {j : ℕ} {K : Finset ℕ}
    (co : m.Coprime T) (hm : 0<m) (s : Seed m L G ys)
    (aa : 1<a) (ab : a<b) (bt : b<T) (da : a ∣ T) (db : b ∣ T)
    (delta : b-a+2*L ≤ ys.sum+1) (lo : 2*L≤j) (hi : j≤ys.sum)
    (join : a+2*L ≤ ys.sum+1+(b-a)*(j-2*L)) (eq : B=L+a*j+(b-a)*L)
    (w1 : m+2*B ≤ (1+a+b)*ys.sum+1)
    (w2 : a*m+2*B ≤ (1+a+b)*ys.sum+1+m)
    (w3 : b*m+2*B ≤ (1+a+b)*ys.sum+1+m+a*m)
    (hq : 0<Q) (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (small : Q<P*P) (many : Q*G ≤ K.card*ys.sum)
    (wid : Q*G+2*B ≤ (1+a+b)*ys.sum+(1+a+b)*m+1)
    (res : 2*B ≤ (1+a+b)*m+1) (pay : m ≤ P*ys.sum)
    (size : B ≤ m*T) (abun : 2*(m*T)+B ≤ sig (m*T)) : ¬ (m*T).Weird := by
  exact (bridgeWindow co hm s aa ab bt da db delta lo hi join eq w1 w2 w3 hq rangeP keys
    small many wid res pay).exclude (Nat.mul_pos hm (by omega)) size abun

#print axioms Window.toSeed
#print axioms bridgeWindow
#print axioms bridge
end
end Assembly210
