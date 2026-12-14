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
