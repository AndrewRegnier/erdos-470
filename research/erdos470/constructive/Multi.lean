import Internal

namespace Internal470
open OddWeird
def sig (m : ℕ) := ∑ d ∈ m.divisors, d

theorem sigPow {m p : ℕ} (hp : p.Prime) (hf : ¬ p ∣ m) (a : ℕ) :
    sig (m*p^a) = sig m * ∑ i ∈ Finset.range (a+1), p^i := by
  unfold sig
  rw [((hp.coprime_iff_not_dvd.mpr hf).symm.pow_right a).sum_divisors_mul,
    Nat.sum_divisors_prime_pow hp]

theorem sigGrow {m p : ℕ} (hp : p.Prime) (hf : ¬ p ∣ m) (a : ℕ) :
    sig m * p^a ≤ sig (m*p^a) := by
  rw [sigPow hp hf,Finset.sum_range_succ]
  exact Nat.mul_le_mul_left _ (by omega)

theorem sigSat {m p : ℕ} (hp : p.Prime) (hf : ¬ p ∣ m) (a : ℕ) :
    (p-1)*sig (m*p^a) ≤ p*sig m*p^a := by
  have aux : (p-1)*(∑ i ∈ Finset.range (a+1), p^i)+1 = p*p^a := by
    induction a with
    | zero => simp; have := hp.two_le; omega
    | succ a ih =>
      rw [Finset.sum_range_succ, Nat.mul_add, pow_succ']
      have t : p-1+1=p := by have := hp.two_le; omega
      calc
        _ = (p-1+1)*(p*p^a) := by rw [add_mul,one_mul];omega
        _ = _ := by rw [t]
  rw [sigPow hp hf]
  calc
    _ = sig m * ((p-1)*∑ i ∈ Finset.range (a+1), p^i) := by ring
    _ ≤ sig m * (p*p^a) := Nat.mul_le_mul_left _ (by omega)
    _ = _ := by ring

/-- Ordered fresh prime powers, indexed by their lower prime bound and remaining count. -/
inductive Tail : ℕ → ℕ → ℕ → ℕ → Prop where
 | nil (m l) : Tail m m l 0
 | cons {m n l k p a} (prime : Nat.Prime p) (fresh : ¬p ∣ m)
    (lower : l ≤ p) (pos : 0 < a) (rest : Tail (m*p^a) n (p+1) k) :
    Tail m n l (k+1)

theorem Tail.divides {m n l k} (t : Tail m n l k) : m ∣ n := by
  induction t with
  | nil => exact dvd_refl _
  | cons _ _ _ _ _ ih => exact (dvd_mul_right _ _).trans ih

theorem Tail.bound {m n l k} (t : Tail m n l k) :
    (l-1)*sig n*m ≤ (l-1+k)*sig m*n := by
  induction t with
  | nil => simp
  | @cons m n l k p a hp hf hl ha rest ih =>
    simp only [Nat.add_sub_cancel] at ih
    have t1 := Nat.mul_le_mul_right (p-1) ih
    have t2 := Nat.mul_le_mul_left ((p+k)*n) (sigSat hp hf a)
    have key : (p-1)*sig n*m ≤ (p+k)*sig m*n := by
      apply Nat.le_of_mul_le_mul_right _ (show 0 < p*p^a from Nat.mul_pos hp.pos (pow_pos hp.pos _))
      calc
        _ = p*sig n*(m*p^a)*(p-1) := by ring
        _ ≤ _ := t1
        _ = (p+k)*n*((p-1)*sig (m*p^a)) := by ring
        _ ≤ _ := t2
        _ = _ := by ring
    have pos := hp.two_le
    have h : (l-1)*(p+k) ≤ (l-1+(k+1))*(p-1) := by
      have hu := Nat.mul_le_mul_right (k+1) (show l-1 ≤ p-1 by omega)
      conv => lhs; arg 2; rw [show p+k=p-1+(k+1) by omega]
      rw [mul_add,add_mul,mul_comm (k+1)]
      omega
    apply Nat.le_of_mul_le_mul_left _ (show 0<p-1 by omega)
    calc
      _ = (l-1)*((p-1)*sig n*m) := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ key
      _ = (l-1)*(p+k)*(sig m*n) := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ h
      _ = _ := by ring

private theorem appendA {xs ys : List ℕ} {a b : ℕ}
    (ha : Attains xs a) (hb : Attains ys b) : Attains (xs ++ ys) (a+b) := by
  induction ha with
  | empty => simpa using hb
  | skip w _ ih => exact Attains.skip w ih
  | take w _ ih => simpa [Nat.add_assoc] using Attains.take w ih

private theorem scaleA {xs : List ℕ} {a : ℕ} (q : ℕ) (ha : Attains xs a) :
    Attains (xs.map (q * ·)) (q*a) := by
  induction ha with
  | empty => simpa using Attains.empty
  | skip w _ ih => exact Attains.skip (q*w) ih
  | take w _ ih => simpa [Nat.mul_add] using Attains.take (q*w) ih

theorem scaledTotal (z : ℕ) (ys : List ℕ) :
    (ys.map (z * ·)).sum = z*ys.sum := by
  induction ys with
  | nil => simp
  | cons _ _ ih => simp only [List.map_cons,List.sum_cons,ih,Nat.mul_add]

theorem narrow {xs ys : List ℕ} {L z G : ℕ}
    (hc : Covers xs L) (hg : Gap ys G) (hz : 0<z)
    (hfit : z*G+2*L ≤ xs.sum+1) :
    Covers (xs ++ ys.map (z * ·)) L := by
  intro t ht hhi
  rw [List.sum_append,scaledTotal] at hhi
  by_cases h : z*ys.sum+L ≤ t
  · have full : Attains ys ys.sum := by
      clear hg hhi h
      induction ys with
      | nil => exact .empty
      | cons w ws ih =>
        rw [List.sum_cons]
        exact .take _ ih
    have a := appendA (hc (t-z*ys.sum) (by omega) (by omega)) (scaleA z full)
    rwa [show t-z*ys.sum+z*ys.sum=t by omega] at a
  let y := (t-L)/z
  have h1 : z*y ≤ t-L := Nat.mul_div_le _ _
  have h2 : t-L < z*(y+1) := by
    rw [Nat.mul_comm]
    exact (Nat.div_lt_iff_lt_mul hz).mp (Nat.lt_succ_self _)
  obtain ⟨i,hi,hg',ai⟩ := hg y (Nat.le_of_mul_le_mul_left (by omega) hz)
  have m1 := Nat.mul_le_mul_left z hi
  have m2 := Nat.mul_le_mul_left z hg'
  rw [Nat.mul_succ] at h2 m2
  rw [Nat.mul_add] at m2
  have a := appendA (hc (t-z*i) (by omega) (by omega)) (scaleA z ai)
  rwa [show t-z*i+z*i=t by omega] at a

theorem swapA {a b t : ℕ} {xs : List ℕ} (h : Attains (a::b::xs) t) :
    Attains (b::a::xs) t := by
  cases h with
  | skip _ h =>
    cases h with
    | skip _ ht => exact .skip _ (.skip _ ht)
    | take _ ht => exact .take _ (.skip _ ht)
  | take _ h =>
    cases h with
    | skip _ ht => exact .skip _ (.take _ ht)
    | take _ ht => rw [Nat.add_left_comm]; exact .take _ (.take _ ht)

theorem retainGap {xs ys : List ℕ} {G L : ℕ} (hg : Gap xs G)
    (hl : L ≤ xs.sum) (hy : 2*L ≤ ys.sum) (hc : Covers ys L)
    (keep : ∀ i, Attains xs i → Attains ys i) : Gap ys G := by
  obtain ⟨_,_,hh,_⟩ := hg 0 (by omega)
  intro y h
  by_cases h1 : y ≤ L
  · obtain ⟨i,hi,hi',a⟩ := hg y (by omega)
    exact ⟨i,hi,hi',keep i a⟩
  by_cases h2 : y+L ≤ ys.sum
  · exact ⟨y,le_rfl,by omega,hc _ (by omega) h2⟩
  by_cases h3 : ys.sum-y+G ≤ L
  · obtain ⟨i,hi,hi',a⟩ := hg (ys.sum-y+G-1) (by omega)
    obtain ⟨j,aj,hj⟩ := complement (keep i a)
    exact ⟨j,by omega,by omega,aj⟩
  obtain ⟨j,aj,hj⟩ := complement (hc L le_rfl (by omega))
  exact ⟨j,by omega,by omega,aj⟩

structure Seed (m L G : ℕ) (xs : List ℕ) : Prop where
  proper : ∀ d ∈ xs, d ∈ m.properDivisors
  nd : xs.Nodup
  total : m + xs.sum = sig m
  cov : Covers xs L
  gap : Gap xs G

theorem powerWidth {m p z R L G T : ℕ}
    (hp : 3 ≤ p) (hz : 1 ≤ z) (hG : 2 ≤ G)
    (hdef : R < m) (hsize : 10*(G+1)*(m-R+2*L) ≤ m+R)
    (hwidth : p*(G+1)+2*L ≤ m+R)
    (hl : R*z ≤ T) (hu : 2*(m*z+T) ≤ 3*(m+R)*z) :
    (z*p*G+2*L ≤ T+1 ∧ m*z+2*L ≤ T+z*p*R+1) ∨
    (m*z+2*L ≤ T+z*p ∧ z*p*(G+1)+2*L ≤ m*z+T+1 ∧
      z*p+2*L ≤ T+1 ∧ m*z+T ≤ z*p*R) := by
  have h0 := Nat.mul_le_mul_right (m-R+2*L) (show 30 ≤ 10*(G+1) by omega)
  have hs : m+2*L ≤ p*R := by
    have := Nat.mul_le_mul_right R hp
    omega
  have hL : 2*L ≤ 2*L*z := Nat.le_mul_of_pos_right _ hz
  have up : z*p+2*L ≤ T+1 := by
    have hw := Nat.mul_le_mul_left p (show 3 ≤ G+1 by omega)
    have h : p+2*L ≤ R := by omega
    linarith only [hl,hL,Nat.mul_le_mul_right z h]
  by_cases hn : p*G+2*L ≤ R
  · left
    constructor
    · linarith only [hl,hL,Nat.mul_le_mul_right z hn]
    · linarith only [hL,Nat.mul_le_mul_right z hs,Nat.zero_le T]
  right
  have hx : m-R+2*L ≤ p := by
    by_contra! h
    have h1 := Nat.mul_le_mul_right (G+1) h.le
    have h2 := Nat.mul_le_mul_right (m-R+2*L) (show 1 ≤ G+1 by omega)
    rw [Nat.mul_add p,Nat.mul_comm (m-R+2*L)] at h1
    rw [Nat.mul_assoc 10] at hsize
    omega
  have hx' : m+2*L ≤ R+p := by omega
  have hp4 : 4 ≤ p := by
    by_contra! h
    have h1 := Nat.mul_le_mul_right G h.le
    have h2 := Nat.mul_le_mul_left (10*(G+1)) (show 1 ≤ m-R+2*L by omega)
    omega
  have hu' : 3*(m+R) ≤ 2*p*R := by
    have := Nat.mul_le_mul_right R hp4
    linarith only [this,show 3*(m+R) ≤ 8*R by omega]
  refine ⟨?_,?_,up,?_⟩
  · linarith only [hl,hL,Nat.mul_le_mul_right z hx']
  · linarith only [hl,hL,Nat.mul_le_mul_right z hwidth]
  · linarith only [hu,Nat.mul_le_mul_right z hu']

theorem extendPower {m L G p : ℕ} {ds : List ℕ}
    (seed : Seed m L G (1::ds)) (hm : 0 < m)
    (hp : p.Prime) (hp3 : 3 ≤ p) (hf : ¬ p ∣ m)
    (hG : 2 ≤ G) (hd : (1::ds).sum < m)
    (size : 10*(G+1)*(m-(1::ds).sum+2*L) ≤ m+(1::ds).sum)
    (wid : p*(G+1)+2*L ≤ m+(1::ds).sum) (a : ℕ) :
    ∃ ts, Seed (m*p^a) L G (1::ts) := by
  induction a with
  | zero => simpa using (show ∃ ts, Seed m L G (1::ts) from ⟨ds,seed⟩)
  | succ a ih =>
    obtain ⟨ts,b⟩ := ih
    let z := p^a
    let V := m*z
    let xs := 1::ts
    let ys := 1::ds
    let layer := ys.map (z*p * ·)
    have hz : 1 ≤ z := pow_pos hp.pos _
    have hz' : 0 < z*p := Nat.mul_pos hz hp.pos
    have st : m+ys.sum = sig m := seed.total
    have bt : V+xs.sum = sig V := b.total
    have hl : ys.sum*z ≤ xs.sum := by
      have h := sigGrow hp hf a
      rw [← st,add_mul,← b.total] at h
      exact Nat.le_of_add_le_add_left h
    have hu : 2*(V+xs.sum) ≤ 3*(m+ys.sum)*z := by
      rw [bt,st]
      have h := sigSat hp hf a
      apply Nat.le_of_mul_le_mul_left _ (show 0<p-1 by omega)
      have aux : 2*p ≤ (p-1)*3 := by omega
      change (p-1)*(2*sig (m*p^a)) ≤ (p-1)*(3*sig m*p^a)
      linarith only [h,Nat.mul_le_mul_right (sig m*p^a) aux]
    have cov : Covers ((V::xs) ++ layer) L := by
      rcases powerWidth hp3 hz hG hd size wid hl hu with ⟨hn,hm'⟩|⟨ha,hb,hs,ht⟩
      · apply extendInterval (narrow b.cov seed.gap hz' hn)
        rw [List.sum_append,scaledTotal]
        exact hm'
      · exact twoWindowLift b.cov seed.gap hz' ha hb hs ht
    have base : ∀ d ∈ V::xs, d ∣ V ∧ d ≤ V := by
      intro d h
      rcases List.mem_cons.mp h with rfl|h
      · exact ⟨dvd_refl _,le_rfl⟩
      obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (b.proper d h)
      exact ⟨u,v.le⟩
    have fresh : ¬ z*p ∣ V := by
      unfold V
      rw [Nat.mul_comm m, Nat.mul_dvd_mul_iff_left hz]
      exact hf
    have nd : ((V::xs) ++ layer).Nodup := by
      apply List.nodup_append.mpr
      refine ⟨List.nodup_cons.mpr ⟨?_,b.nd⟩,List.Nodup.map
        (fun _ _ h => Nat.eq_of_mul_eq_mul_left hz' h) seed.nd,?_⟩
      · exact fun h => (Nat.lt_irrefl V) (Nat.mem_properDivisors.mp (b.proper V h)).2
      · intro u hu v hv he
        obtain ⟨y,_,hy⟩ := List.mem_map.mp hv
        exact fresh (dvd_trans (show z*p ∣ u from ⟨y,he.trans hy.symm⟩) (base u hu).1)
    have eq : m*p^(a+1)=V*p := by rw [pow_succ,← mul_assoc]
    have prop : ∀ d ∈ (V::xs) ++ layer, d ∈ (m*p^(a+1)).properDivisors := by
      intro d h
      apply Nat.mem_properDivisors.mpr
      rcases List.mem_append.mp h with h|h
      · rw [eq]
        obtain ⟨u,v⟩ := base d h
        exact ⟨dvd_trans u (dvd_mul_right _ _),v.trans_lt (by
          simpa using Nat.mul_lt_mul_of_pos_left hp.one_lt (show 0<V from Nat.mul_pos hm hz))⟩
      obtain ⟨y,hy,rfl⟩ := List.mem_map.mp h
      obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (seed.proper y hy)
      rw [pow_succ,Nat.mul_comm m]
      exact ⟨Nat.mul_dvd_mul_left _ u,Nat.mul_lt_mul_of_pos_left v hz'⟩
    have tot : m*p^(a+1)+((V::xs) ++ layer).sum=sig (m*p^(a+1)) := by
      rw [sigPow hp hf,Finset.sum_range_succ,mul_add,← sigPow hp hf,← bt,← st]
      unfold layer
      rw [List.sum_append,List.sum_cons,scaledTotal,pow_succ]
      unfold z
      ring
    have len : 2*L ≤ ys.sum := by
      have := Nat.mul_le_mul_right (m-ys.sum+2*L) (show 30≤10*(G+1) by omega)
      change ys.sum < m at hd
      change 10*(G+1)*(m-ys.sum+2*L) ≤ m+ys.sum at size
      omega
    have len' : 2*L ≤ xs.sum := len.trans ((Nat.le_mul_of_pos_right _ hz).trans hl)
    have gap : Gap ((V::xs) ++ layer) G := by
      apply retainGap b.gap (show L≤xs.sum by omega) _ cov
      · intro i hi
        have zero : ∀ l : List ℕ, Attains l 0 := by
          intro l
          induction l with
          | nil => exact .empty
          | cons w _ ih => exact .skip w ih
        exact appendA (Attains.skip V hi) (zero layer)
      · rw [List.sum_append,List.sum_cons]; omega
    have perm : ((V::xs) ++ layer).Perm (1::V::(ts++layer)) := List.Perm.swap _ _ _
    refine ⟨V::(ts++layer), fun d h => prop d (perm.mem_iff.mpr h),perm.nodup_iff.mp nd,?_,?_,?_⟩
    · rwa [← perm.sum_eq]
    · intro t ht h
      exact swapA (cov t ht (by rwa [perm.sum_eq]))
    · intro y h
      obtain ⟨i,hi,hi',a⟩ := gap y (by rwa [perm.sum_eq])
      exact ⟨i,hi,hi',swapA a⟩
private theorem scaleTarget {n k : ℕ} (hn : n.Pseudoperfect) (hk : 0 < k) :
    (n * k).Pseudoperfect := by
  obtain ⟨hnpos, s, hsub, hsum⟩ := hn
  refine ⟨Nat.mul_pos hnpos hk, s.image (· * k), ?_, ?_⟩
  · intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp (hsub ha)
    exact Nat.mem_properDivisors.mpr ⟨Nat.mul_dvd_mul_right hdvd k,
      Nat.mul_lt_mul_of_pos_right hlt hk⟩
  · rw [Finset.sum_image]
    · rw [← Finset.sum_mul, hsum]
    · intro a ha b hb hab
      exact mul_right_cancel₀ hk.ne' hab

theorem prefixDeficient {m n L G h : ℕ} {ds : List ℕ}
    (seed : Seed m L G ds) (hm : 0<m) (hd : m ∣ n)
    (hh : h ∣ 2*m) (hs : h ∣ sig m) (hl : L ≤ h) (hlm : L ≤ m)
    (hn : n.Weird) : ds.sum < m := by
  by_contra! hge
  have rep : Attains ds m := by
    by_cases eq : ds.sum = m
    · rw [← eq]
      clear * - ds
      induction ds with
      | nil => exact .empty
      | cons w _ ih => rw [List.sum_cons]; exact .take _ ih
    have div : h ∣ ds.sum-m := by
      rw [show ds.sum-m=sig m-2*m by have := seed.total;omega]
      exact Nat.dvd_sub hs hh
    have he := Nat.le_of_dvd (show 0<ds.sum-m by omega) div
    exact seed.cov m hlm (by omega)
  obtain ⟨s,hsub,hsum⟩ := finsetOfAttains rep seed.nd
  have pseudo : m.Pseudoperfect :=
    ⟨hm,s,fun d hd => seed.proper d (hsub d hd),hsum⟩
  obtain ⟨q,hq⟩ := hd
  have pos : 0<q := Nat.pos_of_mul_pos_left (hq ▸ hn.1.pos : 0<m*q)
  exact hn.2 (hq.symm ▸ scaleTarget pseudo pos)

theorem headWidth {m n p k G h L a : ℕ}
    (hm : 0<m) (hp : 3 ≤ p) (pr : Nat.Prime p) (hf : ¬p ∣ m) (ha : 0<a)
    (rest : Tail (m*p^a) n (p+1) k)
    (hn : n.Weird) (hdef : sig m < 2*m) (hmul : h ∣ 2*m) (hs : h ∣ sig m)
    (hcount : (k+1)*(G+1)<h) (hsz : h*(G+1+2*L) ≤ sig m) :
    p*(G+1)+2*L ≤ sig m := by
  have tail : Tail m n p (k+1) := .cons pr hf le_rfl ha rest
  have hb := tail.bound
  have hab : 2*n<sig n := Nat.abundant_iff_sum_divisors.mp hn.1
  have hsat : (2*m-sig m)*(p-1)<(k+1)*sig m := by
    apply lt_of_mul_lt_mul_right _ (Nat.zero_le n)
    have lt := Nat.mul_lt_mul_of_pos_right
      (Nat.mul_lt_mul_of_pos_left hab (show 0<p-1 by omega)) hm
    have he : 2*m-sig m+sig m=2*m := by omega
    linarith only [lt,hb,congrArg (fun x => x*(p-1)*n) he]
  have hmin := Nat.le_of_dvd (show 0<2*m-sig m by omega) (Nat.dvd_sub hmul hs)
  have hp' := Nat.mul_le_mul_right (p-1) hmin
  have h1 := Nat.mul_le_mul_right (G+1) (hp'.trans hsat.le)
  have h2 := Nat.mul_le_mul_right (sig m) hcount
  apply Nat.le_of_mul_le_mul_left _ (show 0<h by omega)
  have eq : p-1+1=p := by omega
  linarith only [h1,h2,hsz,congrArg (fun x => h*x*(G+1)) eq]

/-- Dynamic all-exponent exclusion from a certified seed. The tail carries
    only fresh primes in increasing order and their positive exponents. -/
theorem notWeirdMulti {m n l k L G h : ℕ} {ds : List ℕ}
    (tail : Tail m n l k) (lower : 3 ≤ l)
    (seed : Seed m L G (1::ds)) (hm : 0<m) (hlm : L ≤ m) (hl : L ≤ h)
    (hG : 2 ≤ G) (hmul : h ∣ 2*m) (hs : h ∣ sig m)
    (hcount : k*(G+1)<h)
    (hsz : h*(G+1+2*L) ≤ sig m)
    (size : 10*(G+1)*(m-(1::ds).sum+2*L) ≤ sig m) : ¬ n.Weird := by
  intro hn
  induction tail generalizing ds with
  | nil =>
    have hd := prefixDeficient seed hm (dvd_refl _) hmul hs hl hlm hn
    have hab := Nat.abundant_iff_sum_divisors.mp hn.1
    unfold sig at *
    have := seed.total
    unfold sig at this
    omega
  | @cons m n l k p a pr hf lo ha rest ih =>
    have hp := lower.trans lo
    have hd := prefixDeficient seed hm ((dvd_mul_right m (p^a)).trans rest.divides)
      hmul hs hl hlm hn
    have st := seed.total
    have wid := headWidth hm hp pr hf ha rest hn (by omega) hmul hs hcount hsz
    obtain ⟨ts,b⟩ := extendPower seed hm pr hp hf hG hd
      (by rwa [st]) (by rwa [st]) a
    have hz : 1 ≤ p^a := pow_pos pr.pos _
    have grow := sigGrow pr hf a
    have up : sig m ≤ sig (m*p^a) := (Nat.le_mul_of_pos_right _ hz).trans grow
    have aux : m*p^a-(1::ts).sum ≤ (m-(1::ds).sum)*p^a := by
      rw [Nat.sub_mul]
      rw [← st,add_mul,← b.total] at grow
      omega
    refine ih (ds:=ts) (by omega) b (Nat.mul_pos hm hz)
      (hlm.trans (Nat.le_mul_of_pos_right _ hz)) ?_ ?_ ?_ ?_ ?_ hn
    · rw [← mul_assoc]
      exact dvd_mul_of_dvd_left hmul _
    · rw [sigPow pr hf]
      exact dvd_mul_of_dvd_left hs _
    · rw [Nat.succ_mul] at hcount;omega
    · exact hsz.trans up
    · apply le_trans _ grow
      apply le_trans _ (Nat.mul_le_mul_right (p^a) size)
      rw [mul_assoc (10*(G+1)) _ (p^a),add_mul _ (2*L) (p^a)]
      apply Nat.mul_le_mul_left
      exact Nat.add_le_add aux (Nat.le_mul_of_pos_right _ hz)

#print axioms notWeirdMulti
end Internal470

namespace Internal470
open OddWeird

/-- At a unitary prefix, every common divisor of twice the prefix
    and its divisor sum divides the ultimate excess. -/
theorem prefixDvdExcess {m u E h : ℕ} (hc : m.Coprime u)
    (hm : h ∣ 2*m) (hs : h ∣ sig m)
    (he : sig (m*u) = 2*(m*u)+E) : h ∣ E := by
  have hv : h ∣ sig (m*u) := by
    unfold sig at *
    rw [hc.sum_divisors_mul]
    exact dvd_mul_of_dvd_left hs _
  have hw : h ∣ 2*(m*u) := by
    rw [← mul_assoc]
    exact dvd_mul_of_dvd_left hm _
  rw [he] at hv
  exact (Nat.dvd_add_right hw).mp hv

/-- The radius of a covered prefix in a weird number must exceed
    every low excess up to half the total of its proper digits. -/
theorem radiusEscape {m n E G L : ℕ} {xs : List ℕ}
    (seed : Seed m L G xs) (hd : m ∣ n)
    (hn : n.Weird) (hex : sig n = 2*n+E) (low : 2*E ≤ xs.sum) :
    E < L := by
  by_contra! h
  obtain ⟨t,sub,he⟩ := finsetOfAttains (seed.cov E h (by omega)) seed.nd
  have le := Nat.le_of_dvd hn.1.pos hd
  have ht : t ⊆ n.properDivisors := by
    intro d mem
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp (seed.proper d (sub d mem))
    exact Nat.mem_properDivisors.mpr ⟨dv.trans hd,lt.trans_le le⟩
  apply hn.2
  refine ⟨hn.1.pos,n.properDivisors \ t,Finset.sdiff_subset,?_⟩
  have a := Finset.sum_sdiff (f := fun x : ℕ => x) ht
  have b := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
  unfold sig at hex
  omega
#print axioms prefixDvdExcess
#print axioms radiusEscape
end Internal470

namespace Internal470
open OddWeird
private theorem moveA {xs ys : List ℕ} (p : xs.Perm ys) {t} (h : Attains xs t) :
    Attains ys t := by
  induction p generalizing t with
  | nil => exact h
  | cons w _ ih =>
    cases h with
    | skip _ a => exact .skip _ (ih a)
    | take _ a => exact .take _ (ih a)
  | swap => exact swapA h
  | trans _ _ ih jh => exact jh (ih h)

private theorem moveC {xs ys : List ℕ} (p : xs.Perm ys) {L} (h : Covers xs L) :
    Covers ys L := fun _ a b => moveA p (h _ a (by rwa [p.sum_eq]))

private theorem keepA {xs ys : List ℕ} {t} (h : Attains xs t) : Attains (xs ++ ys) t := by
  induction h with
  | empty =>
    simp only [List.nil_append]
    induction ys with
    | nil => exact .empty
    | cons w _ ih => exact .skip w ih
  | skip w _ ih => exact .skip w ih
  | take w _ ih => exact .take w ih

private theorem dropUnit {xs : List ℕ} (h : Gap (1::xs) 3) : Gap xs 4 := by
  intro t ht
  obtain ⟨i,hi,hj,a⟩ := h t (by simp;omega)
  cases a with
  | skip _ b => exact ⟨_,hi,by omega,b⟩
  | take _ b => exact ⟨_,by omega,by omega,b⟩

private structure Dig (m : ℕ) (xs : List ℕ) : Prop where
  proper : ∀ d ∈ xs, d ∈ m.properDivisors
  nd : xs.Nodup
  total : m + xs.sum = sig m

private theorem digits {m L G xs} (s : Seed m L G xs) : Dig m xs :=
  ⟨s.proper,s.nd,s.total⟩

private theorem finish {m n L ds ys} (s : Seed m L 3 (1::ds))
    (d : Dig n ys) (c : Covers ys L) (len : 2*L ≤ (1::ds).sum)
    (sz : (1::ds).sum ≤ ys.sum)
    (keep : ∀ t, Attains (1::ds) t → Attains ys t) :
    ∃ ts, Seed n L 3 (1::ts) := by
  have g := retainGap s.gap (by omega) (len.trans sz) c keep
  have mem : 1 ∈ ys := by
    have h := keep 1 (by
      have a : ∀ xs, Attains xs 0 := by
        intro xs
        induction xs with
        | nil => exact .empty
        | cons w _ ih => exact .skip w ih
      exact .take 1 (a ds))
    suffices ∀ xs t, Attains xs t → t=1 → 1 ∈ xs from this _ _ h rfl
    intro xs t a
    induction a with
    | empty => simp
    | skip _ _ ih => exact fun e => List.mem_cons_of_mem _ (ih e)
    | @take xs t w _ ih =>
      intro e
      by_cases hw : w = 1
      · simp [hw]
      exact List.mem_cons_of_mem _ (ih (by omega))
  have p := List.perm_cons_erase mem
  refine ⟨ys.erase 1,fun x h => d.proper x (p.mem_iff.mpr h),p.nodup_iff.mp d.nd,?_,moveC p c,?_⟩
  · rw [← p.sum_eq,d.total]
  intro t h
  obtain ⟨i,hi,hj,a⟩ := g t (by rwa [p.sum_eq])
  exact ⟨i,hi,hj,moveA p a⟩

private theorem fullMem {m xs} (d : Dig m xs) {x} (h : x ∈ m::xs) : x ∣ m ∧ x ≤ m := by
  rcases List.mem_cons.mp h with rfl|h
  · exact ⟨dvd_refl _,le_rfl⟩
  obtain ⟨a,b⟩ := Nat.mem_properDivisors.mp (d.proper x h)
  exact ⟨a,b.le⟩

private theorem growDig {m p a xs ys} (d : Dig m xs) (old : Dig (m*p^a) ys)
    (hm : 0<m) (hp : Nat.Prime p) (hf : ¬p ∣ m) :
    Dig (m*p^(a+1)) (((m*p^a)::ys) ++ xs.map (p^(a+1) * ·)) := by
  have hz := pow_pos hp.pos (a+1)
  have fresh : ¬ p^(a+1) ∣ m*p^a := by
    rw [pow_succ',Nat.mul_dvd_mul_iff_right (pow_pos hp.pos a)]
    exact hf
  refine ⟨?_,?_,?_⟩
  · intro x h
    apply Nat.mem_properDivisors.mpr
    rcases List.mem_append.mp h with h|h
    · obtain ⟨u,v⟩ := fullMem old h
      rw [pow_succ,← mul_assoc]
      exact ⟨u.trans (dvd_mul_right _ _),v.trans_lt (by
        simpa using Nat.mul_lt_mul_of_pos_left hp.one_lt (Nat.mul_pos hm (pow_pos hp.pos a)))⟩
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp h
    obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (d.proper y hy)
    rw [Nat.mul_comm m]
    exact ⟨Nat.mul_dvd_mul_left _ u,Nat.mul_lt_mul_of_pos_left v hz⟩
  · apply List.nodup_append.mpr
    refine ⟨List.nodup_cons.mpr ⟨?_,old.nd⟩,List.Nodup.map
      (fun _ _ h => Nat.eq_of_mul_eq_mul_left hz h) d.nd,?_⟩
    · exact fun h => (Nat.lt_irrefl _) (Nat.mem_properDivisors.mp (old.proper _ h)).2
    · intro u hu v hv he
      obtain ⟨y,_,hy⟩ := List.mem_map.mp hv
      exact fresh (dvd_trans (show p^(a+1) ∣ u from ⟨y,he.trans hy.symm⟩) (fullMem old hu).1)
  · rw [sigPow hp hf,Finset.sum_range_succ,mul_add,← sigPow hp hf,← old.total,← d.total]
    rw [List.sum_append,List.sum_cons,scaledTotal]
    ring

private theorem slice {m q b xs} (d : Dig m xs) (hm : 0<m) (hq : Nat.Prime q)
    (hf : ¬q ∣ m) :
    ∃ ts, Dig (m*q^b) ts := by
  induction b with
  | zero => exact ⟨xs,by simpa using d⟩
  | succ b ih =>
    obtain ⟨ts,u⟩ := ih
    exact ⟨_,growDig d u hm hq hf⟩

private theorem smallAppend {xs ys : List ℕ} {L} (c : Covers xs L)
    (h : ∀ y ∈ ys, y+2*L ≤ xs.sum+1) : Covers (xs++ys) L := by
  induction ys generalizing xs with
  | nil => simpa using c
  | cons y ys ih =>
    have e := extendInterval c (h y (by simp))
    have f := ih e (by
      intro i hi
      have := h i (by simp [hi])
      rw [List.sum_cons];omega)
    apply moveC _ f
    simpa using (List.perm_middle (a:=y) (l₁:=xs) (l₂:=ys)).symm

private theorem permD {m xs ys} (d : Dig m xs) (p : xs.Perm ys) : Dig m ys :=
  ⟨fun x h => d.proper x (p.mem_iff.mpr h),p.nodup_iff.mp d.nd,by rw [← p.sum_eq,d.total]⟩

private theorem strip {m q b xs} (d : Dig m xs) (hm : 0<m) (hq : Nat.Prime q)
    (hf : ¬q ∣ m) :
    ∃ ts, Dig (m*q^b) (xs.map (q^b * ·) ++ ts) ∧ ∀ x ∈ ts, x ≤ m*q^b := by
  cases b with
  | zero => exact ⟨[],by simpa using d,by simp⟩
  | succ b =>
    obtain ⟨ys,u⟩ := slice (b:=b) d hm hq hf
    have v := growDig d u hm hq hf
    refine ⟨_,permD v List.perm_append_comm,?_⟩
    intro x h
    exact (Nat.mem_properDivisors.mp (v.proper x (List.mem_append_left _ h))).2.le

private theorem addOne {xs ys : List ℕ} {L w : ℕ}
    (c : Covers (xs++ys) L) (hw : w+2*L ≤ xs.sum+ys.sum+1) :
    Covers (xs++w::ys) L := by
  apply moveC List.perm_middle.symm
  exact extendInterval c (by rw [List.sum_append];exact hw)

private theorem flatMapMul (x y : ℕ) (xs : List ℕ) :
    (xs.map (y * ·)).map (x * ·) = xs.map (x*y * ·) := by
  simp [List.map_map,Function.comp_def,mul_assoc]

private theorem pairBounds {m R L p q : ℕ}
    (large : 600 ≤ m) (lo : 49*m ≤ 100*p) (ord : p ≤ q) (up : 10*q ≤ 11*m)
    (defic : R < m) (width : p+2*L ≤ R+1) (near : 98*m ≤ 100*R) (rad : 100*L ≤ m) :
    m+2*L ≤ p+R+1 ∧ q+2*L ≤ m+p+R+1 ∧
    p*4+2*L ≤ q+m+p+R+1 ∧
    q*4+2*L ≤ q+m+p+R+p*(R-1)+1 ∧
    m*p+2*L ≤ m+R+(p+q)*R+1 ∧ m*q+2*L ≤ m+R+(p+q)*R+1 ∧
    p*q*3+2*L ≤ (m+R)*(1+p+q)+1 := by
  have h1 : 100 ≤ p := by omega
  have h2 := Nat.mul_le_mul_right (R-1) h1
  have h3 : R-1+1=R := by omega
  have h4 : q ≤ 3*p := by omega
  have h5 := Nat.mul_le_mul_right m h4
  have h6 := Nat.mul_le_mul_left (p+q) near
  have h7 := Nat.mul_le_mul_left m ord
  have h8 := Nat.mul_le_mul_right p up
  have h9 := Nat.mul_le_mul_left m (show 1 ≤ p by omega)
  refine ⟨by omega,by omega,by omega,by omega,?_,?_,?_⟩ <;>
    linarith only [h5,h6,h7,h8,h9,rad,Nat.zero_le R,Nat.zero_le m]

private theorem pairBase {m L p q ds} (s : Seed m L 3 (1::ds))
    (large : 600 ≤ m) (lo : 49*m ≤ 100*p) (ord : p < q) (up : 10*q ≤ 11*m)
    (hp : Nat.Prime p) (hq : Nat.Prime q) (fp : ¬p ∣ m) (fq : ¬q ∣ m)
    (defic : (1::ds).sum < m) (width : p+2*L ≤ (1::ds).sum+1) (near : 98*m ≤ 100*(1::ds).sum)
    (rad : 100*L ≤ m) :
    ∃ ts, Seed (m*p*q) L 3 (1::ts) := by
  let xs := 1::ds
  have hm : 0<m := by omega
  have d := digits s
  have a : Dig (m*p) ((m::xs) ++ xs.map (p * ·)) := by
    have h := growDig (a:=0) d (by simpa using d) hm hp fp
    simpa [xs] using h
  have f : ¬ q ∣ m*p := by
    rw [hq.dvd_mul, Nat.prime_dvd_prime_iff_eq hq hp]
    exact fun h => h.elim fq ord.ne'
  have dd : Dig (m*p*q) ((m*p::((m::xs) ++ xs.map (p * ·))) ++
      (((m::xs) ++ xs.map (p * ·)).map (q * ·))) := by
    have h := growDig (a:=0) a (by simpa using a) (Nat.mul_pos hm hp.pos) hq f
    simpa using h
  rw [List.map_append,flatMapMul] at dd
  obtain ⟨b1,b2,b3,b4,b5,b6,b7⟩ := pairBounds large lo ord.le up defic width near rad
  have c1 := extendInterval s.cov width
  have c2 := extendInterval c1 (w:=m) (by rw [List.sum_cons];omega)
  have c3 := extendInterval c2 (w:=q) (by rw [List.sum_cons,List.sum_cons];omega)
  have c4 := narrow c3 (dropUnit s.gap) hp.pos (by
    simp only [List.sum_cons] at b3 ⊢;omega)
  have c5 := narrow c4 (dropUnit s.gap) hq.pos (by
    simp only [List.sum_append,List.sum_cons,scaledTotal] at b4 ⊢
    rw [show 1+ds.sum-1=ds.sum by omega] at b4
    omega)
  let A := (m::xs) ++ xs.map (p * ·)
  let B := xs.map (q * ·)
  have c6 : Covers (A++B) L := by
    apply moveC _ c5
    simp only [A,B,xs,List.map_cons,mul_one,List.cons_append,List.append_assoc]
    apply List.Perm.trans (List.Perm.cons q (List.Perm.cons m
      (List.perm_middle (a:=p) (l₁:=1::ds) (l₂:=ds.map (p * ·) ++ ds.map (q * ·))).symm))
    have pm := (List.perm_middle (a:=q) (l₁:=m::1::(ds++p::ds.map (p * ·))) (l₂:=ds.map (q * ·))).symm
    simpa only [List.cons_append,List.append_assoc] using pm
  have sm : A.sum+B.sum = m+xs.sum+(p+q)*xs.sum := by
    unfold A B
    rw [List.sum_append,List.sum_cons,scaledTotal,scaledTotal];ring
  have c7 := addOne (w:=q*m) c6 (by rw [sm,mul_comm q m];exact b6)
  have c8 := extendInterval c7 (w:=m*p) (by
    rw [List.sum_append,List.sum_cons]
    unfold xs at sm
    omega)
  have c9 := narrow c8 s.gap (Nat.mul_pos hq.pos hp.pos) (by
    rw [List.sum_cons,List.sum_append,List.sum_cons]
    change p*q*3+2*L ≤ (m+xs.sum)*(1+p+q)+1 at b7
    linarith only [b7,sm])
  rw [List.map_cons,← List.append_assoc,← List.cons_append] at dd
  refine finish s dd c9 (by omega) ?_ ?_
  · unfold xs
    simp only [List.sum_append,List.sum_cons,List.map_cons]
    omega
  intro t h
  exact keepA (.skip _ (keepA (keepA (.skip _ h))))

private theorem raiseBounds {m R L p q w Y : ℕ}
    (large : 600 ≤ m) (near : 98*m ≤ 100*R) (rad : 100*L ≤ m)
    (p3 : 3 ≤ p) (q3 : 3 ≤ q) (pw : 0<w)
    (lp : 49*m ≤ 100*p) (lq : 49*m ≤ 100*q)
    (up : 10*p ≤ 11*m) (uq : 10*q ≤ 11*m)
    (grow : R*(w*q) ≤ Y) :
    w*p*3+2*L ≤ Y+1 ∧ m*(w*q)+2*L ≤ Y+w*p*R+1 ∧
    w*p*m+2*L ≤ m*(w*q)+Y+w*p*R+1 ∧
    w*p*q*3+2*L ≤ w*p*m+(m*(w*q)+Y+w*p*R)+1 := by
  have n1 := Nat.mul_le_mul_right (w*p) near
  have n2 := Nat.mul_le_mul_right (w*q) near
  have n3 := Nat.mul_le_mul_right (w*p) large
  have n4 := Nat.mul_le_mul_right (w*q) large
  have r1 := Nat.mul_le_mul_right (m*w) (show p ≤ 3*q by omega)
  have r2 := Nat.mul_le_mul_right (m*w) (show q ≤ 3*p by omega)
  have x1 := Nat.mul_le_mul_left (w*q) up
  have x2 := Nat.mul_le_mul_left (w*p) uq
  have h := Nat.le_mul_of_pos_right m (Nat.mul_pos pw (show 0<p by omega))
  refine ⟨?_,?_,?_,?_⟩ <;>
    linarith only [n1,n2,n3,n4,r1,r2,x1,x2,h,grow,rad,Nat.zero_le m]

/-- Raise the exponent of p in a two-prime rectangle. Place the
    new p^(a+1) q^b layer first, then the two available top digits.
    Smaller scales fit individually before the final proper layer. -/
private theorem raisePair {m L p q a b ds ts}
    (s : Seed m L 3 (1::ds))
    (large : 600 ≤ m) (near : 98*m ≤ 100*(1::ds).sum) (rad : 100*L ≤ m)
    (hp : Nat.Prime p) (hq : Nat.Prime q) (fp : ¬p ∣ m) (fq : ¬q ∣ m) (neq : p ≠ q)
    (lp : 49*m ≤ 100*p) (lq : 49*m ≤ 100*q)
    (up : 10*p ≤ 11*m) (uq : 10*q ≤ 11*m)
    (old : Seed (m*q^(b+1)*p^a) L 3 (1::ts)) :
    ∃ us, Seed (m*q^(b+1)*p^(a+1)) L 3 (1::us) := by
  let xs := 1::ds
  let ys := 1::ts
  let w := p^a*q^b
  let u := m*q^(b+1)*p^a
  have hm : 0<m := by omega
  have ha := pow_pos hp.pos a
  have hb := pow_pos hq.pos (b+1)
  have fw : ¬p ∣ m*q^(b+1) := by
    rw [hp.dvd_mul]
    exact fun h => h.elim fp (hp.coprime_iff_not_dvd.mp (((Nat.coprime_primes hp hq).mpr neq).pow_right _))
  have eu : u=m*(w*q) := by unfold u w;rw [pow_succ];ring
  have grow : xs.sum*(w*q) ≤ ys.sum := by
    have a1 := Nat.mul_le_mul_right (p^a) (sigGrow hq fq (b+1))
    have a2 := a1.trans (sigGrow hp fw a)
    rw [← old.total,← s.total] at a2
    change (m+xs.sum)*q^(b+1)*p^a ≤ u+ys.sum at a2
    rw [eu,pow_succ] at a2
    unfold w at *
    linarith only [a2]
  have hwp : 0<w := Nat.mul_pos ha (pow_pos hq.pos _)
  have hp3 : 3≤p := by omega
  have hq3 : 3≤q := by omega
  obtain ⟨b1,b2,b3,b4⟩ := raiseBounds large near rad hp3 hq3 hwp lp lq up uq grow
  obtain ⟨zs,d,hz⟩ := strip (b:=b) (digits s) hm hq fq
  have co := growDig (digits s) d hm hq fq
  have out := growDig co (digits old) (Nat.mul_pos hm hb) hp fw
  have ep : p^(a+1)*q^b=w*p := by unfold w;rw [pow_succ];ring
  have et : p^(a+1)*q^(b+1)=w*p*q := by rw [pow_succ q,← mul_assoc,ep]
  have em : p^(a+1)*(m*q^b)=w*p*m := by rw [← ep];ring
  let Z := zs.map (p^(a+1) * ·)
  let A := xs.map (w*p * ·)
  have c1 : Covers (ys++A) L := narrow old.cov s.gap (Nat.mul_pos hwp hp.pos) b1
  have c2 : Covers ((u::ys)++A) L := by
    apply extendInterval c1
    unfold A
    rw [List.sum_append,scaledTotal,eu]
    exact b2
  have c3 := addOne (w:=w*p*m) c2 (by
    rw [List.sum_cons,eu]
    unfold A
    rw [scaledTotal];exact b3)
  have c4 := smallAppend (ys:=Z) c3 (by
    intro x h
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h
    have le := Nat.mul_le_mul_left (p^(a+1)) (hz i hi)
    rw [em] at le
    rw [List.sum_append,List.sum_cons]
    change _ ≤ u+ys.sum+(w*p*m+A.sum)+1
    have hlen : 2*L ≤ u := by
      rw [eu]
      exact (show 2*L ≤ m by omega).trans (Nat.le_mul_of_pos_right _ (Nat.mul_pos hwp hq.pos))
    omega)
  have c5 := narrow c4 s.gap (Nat.mul_pos (Nat.mul_pos hwp hp.pos) hq.pos) (by
    rw [List.sum_append,List.sum_append,List.sum_cons,eu]
    change _ ≤ m*(w*q)+ys.sum+(w*p*m+A.sum)+Z.sum+1
    unfold A
    rw [scaledTotal]
    change w*p*q*3+2*L ≤ w*p*m+(m*(w*q)+ys.sum+w*p*xs.sum)+1 at b4
    omega)
  rw [List.map_append,List.map_cons,List.map_append,flatMapMul,flatMapMul,ep,et,em] at out
  change Dig _ ((u::ys) ++ ((w*p*m :: (A ++ Z)) ++ xs.map (w*p*q * ·))) at out
  rw [← List.append_assoc,← List.cons_append,← List.append_assoc] at out
  refine finish old out c5 ?_ ?_ ?_
  · have h := Nat.le_mul_of_pos_right xs.sum (Nat.mul_pos hwp hq.pos)
    change 98*m ≤ 100*xs.sum at near
    change 2*L ≤ ys.sum
    omega
  · simp only [List.sum_append,List.sum_cons,ys];omega
  intro t h
  exact keepA (keepA (keepA (.skip _ h)))

theorem pairPowers {m L p q ds} (s : Seed m L 3 (1::ds))
    (large : 600 ≤ m) (lo : 49*m ≤ 100*p) (ord : p < q) (up : 10*q ≤ 11*m)
    (hp : Nat.Prime p) (hq : Nat.Prime q) (fp : ¬p ∣ m) (fq : ¬q ∣ m)
    (defic : (1::ds).sum < m) (width : p+2*L ≤ (1::ds).sum+1)
    (near : 98*m ≤ 100*(1::ds).sum) (rad : 100*L ≤ m)
    (a b : ℕ) (ha : 0<a) (hb : 0<b) :
    ∃ ts, Seed (m*p^a*q^b) L 3 (1::ts) := by
  have lq : 49*m ≤ 100*q := by omega
  have up' : 10*p ≤ 11*m := by omega
  have first : ∃ ts, Seed (m*p^a*q^1) L 3 (1::ts) := by
    cases a with
    | zero => omega
    | succ a =>
      induction a with
      | zero => simpa using pairBase s large lo ord up hp hq fp fq defic width near rad
      | succ a ih =>
        obtain ⟨ts,old⟩ := ih (by omega)
        rw [mul_right_comm] at old ⊢
        exact raisePair s large near rad hp hq fp fq ord.ne lo lq up' up old
  cases b with
  | zero => omega
  | succ b =>
    induction b with
    | zero => exact first
    | succ b ih =>
      obtain ⟨ts,old⟩ := ih (by omega)
      cases a with
      | zero => omega
      | succ a => exact raisePair s large near rad hq hp fq fp ord.ne' lq lo up up' old

private theorem reach {m n p k} (tail : Tail m n p k) (hn : n.Weird)
    (hm : 0<m) (hp : 3≤p) (hd : sig m<2*m) :
    (2*m-sig m)*(p-1)<k*sig m := by
  have hb := tail.bound
  have hab : 2*n<sig n := Nat.abundant_iff_sum_divisors.mp hn.1
  apply lt_of_mul_lt_mul_right _ (Nat.zero_le n)
  have lt := Nat.mul_lt_mul_of_pos_right
    (Nat.mul_lt_mul_of_pos_left hab (show 0<p-1 by omega)) hm
  have he : 2*m-sig m+sig m=2*m := by omega
  linarith only [lt,hb,congrArg (fun x => x*(p-1)*n) he]

private theorem jumpBounds {m n p a k L h} (hm : 100*h ≤ m) (hh : 6≤h)
    (rad : h*(h+2*L) ≤ 2*m) (hd : h ≤ 2*m-sig m)
    (hp : Nat.Prime p) (hf : ¬p ∣ m) (hp3 : 3≤p) (ha : 0<a)
    (t : Tail (m*p^a) n (p+1) k) (hn : n.Weird)
    (count : 2*(k+1)+2 ≤ h) (jump : 49*m ≤ 100*p) :
    p+2*L+(2*m-sig m) ≤ m ∧
    ∃ q b j, Nat.Prime q ∧ ¬q ∣ (m*p^a) ∧ p<q ∧ 0<b ∧
      Tail (m*p^a*q^b) n (q+1) j ∧ k=j+1 ∧ 10*q ≤ 11*m := by
  have t0 : Tail m n p (k+1) := .cons hp hf le_rfl ha t
  have r := reach t0 hn (by omega) hp3 (by omega)
  have eq : 2*m-sig m+sig m=2*m := by omega
  have h1 : (2*m-sig m)*p < 2*(k+1)*m := by
    have more := Nat.le_mul_of_pos_left (2*m-sig m) (show 0<k+1 by omega)
    linarith only [r,more,congrArg (fun z => (2*m-sig m)*z) (show p-1+1=p by omega),
      congrArg (fun z => (k+1)*z) eq]
  have h2 := Nat.mul_le_mul_right m count
  have h3 := Nat.mul_le_mul_right p hd
  have h4 := Nat.mul_le_mul_left p hh
  constructor
  · apply Nat.le_of_mul_le_mul_left _ (show 0<h by omega)
    have g := Nat.mul_le_mul_right (p-h) hd
    rw [Nat.mul_sub,Nat.mul_sub] at g
    rw [Nat.mul_comm (2*m-sig m) h,Nat.mul_comm (2*m-sig m) p] at g
    rw [Nat.mul_comm h p] at g
    have diff : h*p+h*(2*m-sig m) ≤ (2*m-sig m)*p+h*h := by
      have c := Nat.mul_le_mul_left h (show h≤p by omega)
      have d := Nat.mul_le_mul_left (2*m-sig m) (show h≤p by omega)
      rw [mul_comm h p] at c
      rw [mul_comm (2*m-sig m) h,mul_comm (2*m-sig m) p] at d
      rw [mul_comm h p,mul_comm (2*m-sig m) p]
      omega
    linarith only [h1,h2,diff,rad]
  cases t with
  | nil => linarith only [h1,h3,h4,jump,hm,hh]
  | @cons _ _ _ j q b hq fq low hb rest =>
    refine ⟨q,b,j,hq,fq,low,hb,rest,rfl,?_⟩
    have pos : 0<m := by omega
    have p1 : 0<p-1 := by omega
    have x := sigSat hp hf a
    have eint := congrArg (fun x => p*x*p^a) eq
    have lower : 2*m < h*p := by linarith only [jump,h4,hm,hh]
    have dd : sig (m*p^a)<2*(m*p^a) := by
      apply lt_of_mul_lt_mul_left _ (Nat.zero_le (p-1))
      have y := Nat.mul_lt_mul_of_pos_right (lower.trans_le h3) (pow_pos hp.pos a)
      linarith only [x,eint,y,congrArg (fun z => z*m*p^a) (show p-1+1=p by omega)]
    have t1 : Tail (m*p^a) n q (j+1) := .cons hq fq le_rfl hb rest
    have rt := reach t1 hn (Nat.mul_pos pos (pow_pos hp.pos _)) (by omega) dd
    have dEq : 2*(m*p^a)-sig (m*p^a)+sig (m*p^a)=2*(m*p^a) := by omega
    have core : (q-1)*(h*p) < (q-1)*(2*m)+(j+1)*(2*m)*p := by
      apply lt_of_mul_lt_mul_right _ (Nat.zero_le (p^a))
      have aa := Nat.mul_le_mul_left (q-1+(j+1)) x
      have bb := Nat.mul_lt_mul_of_pos_left rt p1
      have cc := Nat.mul_le_mul_right ((q-1)*p^a) h3
      have dd' := Nat.mul_le_mul_right ((j+1)*p*p^a) (show sig m ≤ 2*m by omega)
      linarith only [aa,bb,cc,dd',congrArg (fun z => (p-1)*(q-1)*z) dEq,
        congrArg (fun z => (q-1)*p*z*p^a) eq,
        congrArg (fun z => (q-1)*z*m*p^a) (show p-1+1=p by omega)]
    by_contra! big
    have t2 := Nat.mul_le_mul_right (h*p-2*m) (show 11*m ≤ 10*(q-1)+10 by omega)
    have e : h*p-2*m+2*m=h*p := by omega
    have y1 := Nat.mul_le_mul_right (m*p) count
    have y2 := Nat.mul_le_mul_right m jump
    have y3 := Nat.mul_le_mul_right (m*p) hh
    have y4 := Nat.mul_le_mul_right p hm
    linarith only [t2,core,y1,y2,y3,y4,congrArg (fun z => 11*m*z) e,
      congrArg (fun z => (10*(q-1)+10)*z) e,Nat.zero_le m,Nat.zero_le (m*p)]

/-- Two-prime repair. The common divisor need not be maximal and
    the extra hypothesis m ≥ h² is unnecessary. -/
theorem notWeirdHalf {m n l k L h : ℕ} {ds : List ℕ}
    (tail : Tail m n l k) (lower : 3 ≤ l)
    (seed : Seed m L 3 (1::ds)) (hh : 6 ≤ h) (hl : L ≤ h)
    (hmul : h ∣ 2*m) (hs : h ∣ sig m)
    (large : 100*h ≤ m) (rad : h*(h+2*L) ≤ 2*m)
    (near : 50*(2*m-sig m) ≤ m)
    (count : 2*k+2 ≤ h) : ¬ n.Weird := by
  intro hn
  induction k using Nat.strong_induction_on generalizing m l ds with
  | h k ih =>
    have hm : 0<m := by omega
    have hd := prefixDeficient seed hm tail.divides hmul hs hl (by omega) hn
    have st := seed.total
    have hmin := Nat.le_of_dvd (show 0<2*m-sig m by omega) (Nat.dvd_sub hmul hs)
    have go : ∀ {z j r us}, j<k → 3≤r → 0<z → Tail (m*z) n r j →
        Seed (m*z) L 3 (1::us) → sig m*z ≤ sig (m*z) → h ∣ sig (m*z) → False := by
      intro z j r us hj hr hz t s grow div
      have inc := Nat.le_mul_of_pos_right m hz
      apply ih j hj t hr s (by rw [← mul_assoc]; exact dvd_mul_of_dvd_left hmul _) div
        (large.trans inc) (rad.trans (Nat.mul_le_mul_left _ inc)) _ (by omega)
      have up := Nat.mul_le_mul_right z near
      have eq := congrArg (fun x => x*z) (show 2*m-sig m+sig m=2*m by omega)
      by_cases h : 2*(m*z) ≤ sig (m*z)
      · rw [Nat.sub_eq_zero_of_le h];simp
      have eq' : 2*(m*z)-sig (m*z)+sig (m*z)=2*(m*z) := by omega
      linarith only [up,grow,eq,eq']
    cases tail with
    | nil =>
      have hab := Nat.abundant_iff_sum_divisors.mp hn.1
      unfold sig at st
      omega
    | @cons m n l k p a hp hf low ha rest =>
      have hp3 := lower.trans low
      have grow := sigGrow hp hf a
      have div : h ∣ sig (m*p^a) := by
        rw [sigPow hp hf];exact dvd_mul_of_dvd_left hs _
      have hz := pow_pos hp.pos a
      by_cases small : p*(3+1)+2*L ≤ m+(1::ds).sum
      · obtain ⟨ys,b⟩ := extendPower seed hm hp hp3 hf (by decide) hd (by omega) small a
        exact go (by omega) (by omega) hz rest b grow div
      have jump : 49*m ≤ 100*p := by omega
      obtain ⟨fit,q,b,j,hq,fq,ord,hb,t,hk,uq⟩ :=
        jumpBounds large hh rad hmin hp hf hp3 ha rest hn count jump
      have fqm : ¬q ∣ m := fun h => fq (dvd_mul_of_dvd_left h _)
      obtain ⟨ys,c⟩ := pairPowers seed (by omega) jump ord uq hp hq hf fqm hd
        (by omega) (by omega) (by omega) a b ha hb
      have grow' := (Nat.mul_le_mul_right (q^b) grow).trans (sigGrow hq fq b)
      have div' : h ∣ sig (m*p^a*q^b) := by
        rw [sigPow hq fq];exact dvd_mul_of_dvd_left div _
      rw [mul_assoc m] at c t div'
      rw [mul_assoc m,mul_assoc (sig m)] at grow'
      exact go (by omega) (by omega) (Nat.mul_pos hz (pow_pos hq.pos b)) t c grow' div'

#print axioms pairPowers
#print axioms notWeirdHalf
end Internal470
