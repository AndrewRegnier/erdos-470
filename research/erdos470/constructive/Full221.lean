import Weighted220
open Floor209 Weighted220
namespace Full221
variable {C t a b g h : ℕ}
private theorem scaled210 {k : ℕ} (hk : 0 < k) (s : Finset ℕ) :
    (∑ d ∈ s.image (k * ·), d) = k * ∑ d ∈ s, d := by
  rw [Finset.sum_image, Finset.mul_sum]
  exact fun _ _ _ _ e => Nat.eq_of_mul_eq_mul_left hk e

private theorem large210 {C t L : ℕ} (pos : 0<C) (lp : 0<L)
    (all : ∀ j, j ∣ C → j ≤ t → j ∣ L) :
    L * (∑ d ∈ C.divisors with ¬ t*d < C, d) ≤ C * sig L := by
  unfold sig
  rw [← scaled210 lp, ← scaled210 pos]
  apply Finset.sum_le_sum_of_subset
  intro z hz
  obtain ⟨d,hd,rfl⟩ := Finset.mem_image.mp hz
  obtain ⟨hd,ge⟩ := Finset.mem_filter.mp hd
  have dd := (Nat.mem_divisors.mp hd).1
  have dp := Nat.pos_of_dvd_of_pos dd pos
  obtain ⟨j,eq⟩ := dd
  have dj : j ∣ C := ⟨d,eq.trans (mul_comm _ _)⟩
  have jt : j ≤ t := le_of_mul_le_mul_left (by rw [← eq,mul_comm]; omega : d*j ≤ d*t) dp
  obtain ⟨u,eu⟩ := all j dj jt
  refine Finset.mem_image.mpr ⟨u,Nat.mem_divisors.mpr ⟨⟨j,eu.trans (mul_comm _ _)⟩,lp.ne'⟩,?_⟩
  rw [eq,eu]
  ring

private theorem cost210 {C t a g : ℕ} (p : t.Prime) (f : ¬ t ∣ C) (pos : 0 < C)
    (step : g + (∑ d ∈ under (C*t^(a+1)) C, d) ≤ C) :
    g + t * (∑ d ∈ C.divisors with t*d < C, d) ≤ D C := by
  let A := C.divisors.erase C
  let B := (C.divisors.filter (fun d => t*d<C)).image (t * ·)
  have dis : Disjoint A B := by
    rw [Finset.disjoint_left]
    intro d hd hb
    have dd := (Nat.mem_divisors.mp (Finset.mem_erase.mp hd).2).1
    obtain ⟨u,_,rfl⟩ := Finset.mem_image.mp hb
    exact f (dvd_trans (dvd_mul_right _ _) dd)
  have nz : C*t^(a+1) ≠ 0 := (Nat.mul_pos pos (pow_pos p.pos _)).ne'
  have sub : A ∪ B ⊆ under (C*t^(a+1)) C := by
    intro d hd
    rcases Finset.mem_union.mp hd with h|h
    · obtain ⟨ne,mem⟩ := Finset.mem_erase.mp h
      have dd := (Nat.mem_divisors.mp mem).1
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr
        ⟨dvd_trans dd (dvd_mul_right _ _),nz⟩,(Nat.le_of_dvd pos dd).lt_of_ne ne⟩
    · obtain ⟨u,hu,rfl⟩ := Finset.mem_image.mp h
      obtain ⟨mem,lt⟩ := Finset.mem_filter.mp hu
      refine Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨?_,nz⟩,lt⟩
      rw [mul_comm t u,pow_succ]
      exact Nat.mul_dvd_mul (Nat.mem_divisors.mp mem).1 (dvd_mul_left _ _)
  have le := Finset.sum_le_sum_of_subset (f := fun d => d) sub
  rw [Finset.sum_union dis] at le
  unfold B at le
  rw [scaled210 p.pos] at le
  have eq : (∑ d ∈ A, d) + C = sig C :=
    Finset.sum_erase_add _ (fun d => d) (Nat.mem_divisors.mpr ⟨dvd_refl _,pos.ne'⟩)
  unfold D
  omega

private theorem sparse (ot : Odd t) (oc : Odd C) (f : ¬t ∣ C) (pos : 0<C)
    (ht : 2≤t)
    (none : ∀ j, j ∣ C → 1<j → 2*j≤t → False) :
    2*(∑ d ∈ C.divisors with ¬t*d<C,d) ≤ 3*C := by
  let s := C.divisors.filter (fun d => ¬t*d<C)
  let u := s.erase C
  have mem : C ∈ s := Finset.mem_filter.mpr
    ⟨Nat.mem_divisors.mpr ⟨dvd_refl _,pos.ne'⟩, by nlinarith⟩
  have info (d) (hd : d ∈ u) :
      1<C/d ∧ C/d<t ∧ t<2*(C/d) ∧ Odd (C/d) ∧ C/d*d=C := by
    obtain ⟨ne,m⟩ := Finset.mem_erase.mp hd
    obtain ⟨dc,n⟩ := Finset.mem_filter.mp m
    have dd := (Nat.mem_divisors.mp dc).1
    have dp := Nat.pos_of_dvd_of_pos dd pos
    have eq := Nat.div_mul_cancel dd
    have dv := Nat.div_dvd_of_dvd dd
    have l : 1<C/d := by
      apply (Nat.mul_lt_mul_right dp).mp
      rw [one_mul,eq]
      exact lt_of_le_of_ne (Nat.le_of_dvd pos dd) ne
    have ub : C/d≤t := (Nat.mul_le_mul_right_iff dp).mp (by rw [eq];omega)
    exact ⟨l,lt_of_le_of_ne ub (fun e => f (e ▸ dv)),by by_contra! a;exact none _ dv l a,
      oc.of_dvd_nat dv,eq⟩
  have bound : u.card ≤ (t-1)/4 := by
    rw [← Finset.card_range ((t-1)/4)]
    apply Finset.card_le_card_of_injOn (fun d => (t-C/d)/2-1)
    · intro d hd
      obtain ⟨_,a,b,o,_⟩ := info d hd
      obtain ⟨w,hw⟩ := o
      obtain ⟨v,hv⟩ := ot
      apply Finset.mem_range.mpr
      dsimp; omega
    intro d hd e he eq
    obtain ⟨lo,x,_,o,dx⟩ := info d hd
    obtain ⟨_,y,_,o',ey⟩ := info e he
    obtain ⟨w,hw⟩ := o
    obtain ⟨v,hv⟩ := o'
    dsimp at eq
    obtain ⟨k,hk⟩ := ot
    have q : C/d=C/e := by omega
    rw [← q] at ey
    exact Nat.eq_of_mul_eq_mul_left (by omega : 0<C/d) (dx.trans ey.symm)
  have z : t*(∑ d ∈ u,d) ≤ u.card*(2*C) := by
    rw [Finset.mul_sum]
    apply le_trans (Finset.sum_le_card_nsmul u (fun d => t*d) (2*C) ?_) (by simp)
    intro d hd
    obtain ⟨_,_,a,_,eq⟩ := info d hd
    have x := Nat.mul_le_mul_right d a.le
    rwa [mul_assoc,eq] at x
  have y := Nat.mul_le_mul_right C (show 4*u.card≤t by omega)
  have v : 2*(∑ d ∈ u,d)≤C := by
    apply Nat.le_of_mul_le_mul_left _ (by omega : 0<t)
    nlinarith only [y,z]
  have e := Finset.sum_erase_add s (fun d => d) mem
  change 2*(∑ d ∈ s,d)≤_
  change (∑ d ∈ u,d)+C=_ at e
  omega
private theorem common (_ht : 1<t) (pos : 0<C) (f : ¬ t ∣ C)
    (skip : ∀ j, j ∣ C → t<j → t*t<2*j)
    (e : ℕ) (ed : e ∣ C) (ep : 1<e) (small : 2*e≤t) :
    ∃ L, 1<L ∧ L<t ∧ L ∣ C ∧ ∀ j, j ∣ C → j ≤ t → j ∣ L := by
  let s := under C t
  have em : e ∈ s := Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨ed,pos.ne'⟩,by omega⟩
  let L := s.max' ⟨e,em⟩
  have el : e≤L := Finset.le_max' s _ em
  have mem : L ∈ s := s.max'_mem _
  obtain ⟨mem,lt⟩ := Finset.mem_filter.mp mem
  have dl := (Nat.mem_divisors.mp mem).1
  have lp : 0<L := by omega
  have fits (x) (dx : x ∣ C) (_l : x≤t) (upper : 2*(L.lcm x)≤t*t) : x ∣ L := by
    have dv := Nat.lcm_dvd dl dx
    have u : L.lcm x<t := by
      rcases lt_trichotomy (L.lcm x) t with a|a|a
      · exact a
      · exact (f (a ▸ dv)).elim
      · exact ((skip _ dv a).not_ge upper).elim
    have le : L.lcm x≤L := Finset.le_max' s _ (Finset.mem_filter.mpr
      ⟨Nat.mem_divisors.mpr ⟨dv,pos.ne'⟩,u⟩)
    have eq := le.antisymm (Nat.le_of_dvd (Nat.pos_of_dvd_of_pos dv pos) (Nat.dvd_lcm_left _ _))
    exact eq ▸ Nat.dvd_lcm_right L x
  have de : e ∣ L := fits e ed (by omega) (by
    nlinarith only [Nat.lcm_le_mul lp (by omega : 0<e), Nat.mul_le_mul lt.le small])
  refine ⟨L,by omega,lt,dl,?_⟩
  intro j dj jt
  have jp := Nat.pos_of_dvd_of_pos dj pos
  have ej' : e ∣ e.lcm j := Nat.dvd_lcm_left _ _
  have near : e.lcm j ≤ t := by
    by_contra! bad
    have := skip _ (Nat.lcm_dvd ed dj) bad
    nlinarith only [this,Nat.lcm_le_mul (by omega : 0<e) jp,Nat.mul_le_mul small jt]
  have d := Nat.le_of_dvd (Nat.gcd_pos_of_pos_left (e.lcm j) lp) (Nat.dvd_gcd de ej')
  have h := fits _ (Nat.lcm_dvd ed dj) near (by
    nlinarith only [Nat.mul_le_mul_right (L.lcm (e.lcm j)) (show 2≤L.gcd (e.lcm j) by omega),
      Nat.gcd_mul_lcm L (e.lcm j),Nat.mul_le_mul lt.le near])
  exact (Nat.dvd_lcm_right e j).trans h

private theorem equalImpossible {A : ℕ} (oc : Odd C) (ot : Odd t)
    (pos : 0<C) (f : ¬t ∣ C) (ht : h<t) (hk : 2≤h)
    (rough : ∀ j, j ∣ C → 1<j → h<j)
    (small : ∀ L, L ∣ C → 1<L → h≤D L)
    (ea : A+h=t+1)
    (Y : ℕ) (ey : Y=∑ d ∈ C.divisors with t*d<C,d)
    (price : A*(D C+Y)<2*C) (tail : t*(t*Y)<2*C) : False := by
  let Z := ∑ d ∈ C.divisors with ¬ t*d<C,d
  have split : Y+Z=sig C := by rw [ey];exact Finset.sum_filter_add_sum_filter_not _ _ _
  have lower : 2*C≤D C+Y+Z := by unfold D;omega
  have skip (j) (dj : j ∣ C) (tj : t<j) : t*t<2*j := by
    have dp := Nat.pos_of_dvd_of_pos dj pos
    have dd := Nat.div_dvd_of_dvd dj
    have eq := Nat.mul_div_cancel' dj
    have cp := Nat.pos_of_dvd_of_pos dd pos
    have hit : C/j≤Y := by
      rw [ey]
      exact Finset.single_le_sum (f:=fun d => d) (fun _ _ => Nat.zero_le _)
        (Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dd,pos.ne'⟩,
          (Nat.mul_lt_mul_of_pos_right tj cp).trans_eq eq⟩)
    apply (Nat.mul_lt_mul_right cp).mp
    rw [mul_assoc,mul_assoc,eq]
    exact (Nat.mul_le_mul_left t (Nat.mul_le_mul_left t hit)).trans_lt tail
  by_cases short : A<4
  · have all (j) (dj : j ∣ C) (jt : j≤t) : j ∣ 1 := by
      have op := oc.of_dvd_nat dj
      have jp := Nat.pos_of_dvd_of_pos dj pos
      have ne : j≠t := fun e => f (e ▸ dj)
      obtain ⟨u,hu⟩ := op
      obtain ⟨v,hv⟩ := ot
      have := rough j dj
      have : j=1 := by omega
      simp [this]
    have u := large210 pos (by decide : 0<1) all
    change 1*Z ≤ _ at u
    simp [sig] at u
    have v := Nat.mul_le_mul_right (D C+Y) (show 2≤A by omega)
    omega
  by_cases hit : ∃ e, e ∣ C ∧ 1<e ∧ 2*e≤t
  · obtain ⟨e,ed,ep,es⟩ := hit
    obtain ⟨L,lp,lt,dl,all⟩ := common (by omega) pos f skip e ed ep es
    have d := small L dl lp
    have le := large210 pos (by omega : 0<L) all
    change L*Z≤_ at le
    have bound : C*h≤L*(D C+Y) := by
      have ds : sig L+h≤2*L := by unfold D at d;omega
      nlinarith only [Nat.mul_le_mul_left C ds,le,Nat.mul_le_mul_left L lower]
    have ah : 2*L≤A*h := by
      nlinarith only [Nat.mul_le_mul (show 2≤A by omega) hk,ea,lt,
        Nat.sub_add_cancel (show 2≤A by omega),Nat.sub_add_cancel hk,
        Nat.zero_le ((A-2)*(h-2)),
        Nat.mul_sub A h 2,Nat.sub_mul A 2 (h-2),Nat.mul_sub 2 h 2]
    nlinarith only [Nat.mul_le_mul_left C ah, Nat.mul_le_mul_left A bound,
      Nat.mul_lt_mul_of_pos_left price (by omega : 0<L)]
  push Not at hit
  have v : 2*Z≤3*C := sparse ot oc f pos (by omega) (fun j d l a => (hit j d l).not_ge a)
  have w := Nat.mul_le_mul_right (D C+Y) (show 4≤A by omega)
  omega
private theorem sigmaStep (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ) :
    sig (C*t^(a+1)) = t*sig (C*t^a) + sig C := by
  have powSig (i : ℕ) : sig (C*t^i) = sig C * ∑ j ∈ Finset.range (i+1), t^j := by
    unfold sig
    rw [((p.coprime_iff_not_dvd.mpr f).symm.pow_right i).sum_divisors_mul,
      Nat.sum_divisors_prime_pow p]
  rw [powSig, powSig, Finset.sum_range_succ' (fun j => t^j) (a+1)]
  simp only [pow_succ', pow_zero, ← Finset.mul_sum]
  ring

private theorem recurrence (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ)
    (hd : 0 < D (C*t^(a+1))) :
    D (C*t^(a+1)) + sig C = t * D (C*t^a) := by
  unfold D at *
  rw [sigmaStep p f, pow_succ', show C*(t*t^a) = t*(C*t^a) by ring,
    show 2*(t*(C*t^a)) = t*(2*(C*t^a)) by ring] at hd ⊢
  rw [Nat.mul_sub]
  omega

private theorem firstBound (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ)
    (hd : 0 < D (C*t^(a+1))) (h : 2*C ≤ t*D C) :
    D C + t*D C ≤ D (C*t^(a+1)) + 2*C := by
  have hs : sig C + D C = 2*C := by
    have := p.pos
    have : 0 < D C := Nat.pos_of_mul_pos_left (by
      have hc : C ≠ 0 := fun e => f (e ▸ dvd_zero t)
      exact lt_of_lt_of_le (by omega : 0 < 2*C) h)
    unfold D at *
    omega
  induction a with
  | zero =>
    have e := recurrence p f 0 hd
    simp only [pow_zero,mul_one] at e
    omega
  | succ a ih =>
    have e := recurrence p f (a+1) hd
    have hprev : 0 < D (C*t^(a+1)) := Nat.pos_of_mul_pos_left (by omega : 0 < t*D (C*t^(a+1)))
    have hh := ih hprev
    have := Nat.mul_le_mul_left t (by omega : D C ≤ D (C*t^(a+1)))
    omega

private theorem lowerCost {b x : ℕ} (ht : 3 ≤ t) (odd : Odd t) (hb : b < C)
    (hx : b = t*x ∨ ∃ j : ℕ, Odd j ∧ t < j ∧ b*j = t*C) :
    C ≤ t*(C-b+x) := by
  have sub : C-b+b = C := Nat.sub_add_cancel hb.le
  have split := congrArg (t * ·) sub
  rcases hx with e | ⟨j,oj,lt,eq⟩
  · nlinarith only [sub, split, e, Nat.mul_le_mul_right (C-b) ht, Nat.zero_le (C-b)]
  · have hj : t+2 ≤ j := by
      obtain ⟨u,hu⟩ := odd
      obtain ⟨v,hv⟩ := oj
      omega
    have h2 : 2*b ≤ t*(C-b) := by
      nlinarith only [split, eq, Nat.mul_le_mul_left b hj]
    nlinarith only [sub, h2, Nat.mul_le_mul_right (C-b) ht, Nat.zero_le (t*x)]

private theorem descend (p : t.Prime) (f : ¬ t ∣ C) (a : ℕ)
    (hd : 0 < D (C*t^(a+1))) (h : t*D C < 2*C) :
    2*C < (t+1)*D C ∧ D (C*t^(a+1)) ≤ D C := by
  have hs : 2*C ≤ sig C + D C := by unfold D; omega
  induction a with
  | zero =>
    have e := recurrence p f 0 hd
    simp only [pow_zero,mul_one] at e
    rw [add_mul,one_mul]
    omega
  | succ a ih =>
    have e := recurrence p f (a+1) hd
    have hprev : 0 < D (C*t^(a+1)) := Nat.pos_of_mul_pos_left (by omega : 0 < t*D (C*t^(a+1)))
    obtain ⟨lo,hi⟩ := ih hprev
    have := Nat.mul_le_mul_left t hi
    exact ⟨lo,by omega⟩


private theorem notEqual (p : t.Prime) (ot : Odd t) (oc : Odd C) (f : ¬t ∣ C)
    (pos : 0<C) (step : g + (∑ d ∈ under (C*t^(a+1)) C, d) ≤ C)
    (mini : Minimal (C*t^(a+1)) h) (hk : 2≤h) (ht : h<t)
    (rough : ∀ j, j ∣ C → 1<j → h<j)
    (hd : 0<D (C*t^(a+1))) (bad : D (C*t^(a+1))<h*g) : False := by
  have small (L) (dl : L ∣ C) (lp : 1<L) : h≤D L := by
    have div := dl.trans (dvd_mul_right C (t^(a+1)))
    have lt := (Nat.le_of_dvd pos dl).trans_lt (lt_mul_of_one_lt_right pos
      (one_lt_pow₀ p.one_lt (by omega : a+1≠0)))
    have v := mini L div lt 1 (one_dvd _) lp
    have empty : under L 1 = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro d hd
      obtain ⟨mem,le⟩ := Finset.mem_filter.mp hd
      exact (Nat.pos_of_dvd_of_pos (Nat.mem_divisors.mp mem).1 (by omega)).not_ge (by omega)
    simpa [empty] using v
  let Y := ∑ d ∈ C.divisors with t*d<C,d
  let A := t+1-h
  have ea : A+h=t+1 := by unfold A;omega
  have cost : g+t*Y≤D C := cost210 p f pos step
  have gp : 0<g := Nat.pos_of_mul_pos_left (by omega : 0<h*g)
  apply equalImpossible oc ot pos f ht hk rough small ea Y rfl
  · by_cases ge : 2*C≤t*D C
    · have v := firstBound p f a hd ge
      have w := Nat.mul_le_mul_left h cost
      have x : A≤h*t := by
        have := Nat.mul_le_mul_right t hk
        omega
      nlinarith only [v,w,bad,congrArg (· * D C) ea, Nat.mul_le_mul_right Y x]
    have u := Nat.mul_le_mul_left t cost
    have x : A+1≤t := by omega
    nlinarith only [Nat.mul_le_mul_right (D C+Y) x,cost,not_le.mp ge,Nat.zero_le g,Nat.zero_le Y]
  · by_cases ge : 2*C≤t*D C
    · have v := firstBound p f a hd ge
      have w := Nat.mul_le_mul_left h cost
      have u : A*D C+h*(t*Y)<2*C := by
        nlinarith only [v,w,bad,congrArg (· * D C) ea]
      apply (Nat.mul_lt_mul_left (by omega : 0<h)).mp
      nlinarith only [Nat.mul_lt_mul_of_pos_left u p.pos,Nat.mul_le_mul_left A ge,
        congrArg (· * (2*C)) ea,Nat.zero_le C]
    exact (Nat.mul_le_mul_left t (show t*Y≤D C by omega)).trans_lt (not_le.mp ge)

private theorem cost {d R x v : ℕ} (ht : h<t) (hk : 2≤h) (ot : Odd t)
    (ge : 2*C≤t*d)
    (a1 : h*R<C+R) (a2 : d+R=C)
    (a3 : d+t*d≤v+2*C) (a4 : g+x≤d)
    (a5 : C≤t*x) (a6 : v<h*g) : False := by
  rcases (show h=2 ∨ h=3 ∨ 4≤h by omega) with rfl|rfl|big
  · have u : t*d+2*x < 2*C+d := by omega
    have u' := Nat.mul_lt_mul_of_pos_left u (by omega : 0<t)
    have z := Nat.mul_le_mul_left (t-1) ge
    rw [Nat.sub_mul,Nat.sub_mul,one_mul,one_mul] at z
    have e := Nat.mul_le_mul_right (2*C) (show 1≤t by omega)
    have e' := Nat.mul_le_mul_right (t*d) (show 1≤t by omega)
    rw [one_mul] at e e'
    rw [Nat.sub_le_iff_le_add] at z
    have l : t*(t*d)-t*d+t*d=t*(t*d) := Nat.sub_add_cancel e'
    nlinarith only [u',z,l,a5]
  · obtain ⟨j,hj⟩ := ot
    by_cases l : 7≤t
    · have := Nat.mul_le_mul_right d l
      omega
    have e : t=5 := by omega
    rw [e] at a3 a5
    omega
  have v1 := Nat.mul_le_mul_right R big
  have v2 := Nat.mul_le_mul_left h a4
  rw [mul_add] at v2
  by_cases k : h+2≤t
  · have v3 := Nat.mul_le_mul_right d k
    rw [add_mul] at v3
    omega
  have eq : t=h+1 := by omega
  rw [eq,add_mul,one_mul] at a3 a5
  have v4 := Nat.mul_le_mul_right x big
  omega
theorem deletion (p : t.Prime) (ot : Odd t) (oc : Odd C) (f : ¬t ∣ C)
    (pos : 0<C) (dv : b ∣ C*t^(a+1)) (lt : b<C*t^(a+1))
    (step : g + (∑ d ∈ under (C*t^(a+1)) b, d) ≤ b)
    (mini : Minimal (C*t^(a+1)) h) (hk : 2≤h) (ht : h<t)
    (hd : 0<D (C*t^(a+1))) (bad : D (C*t^(a+1))<h*g) (rough : ∀ j, j ∣ C → 1<j → h<j) :
    b<C ∧ 2*C / D C = t ∧ 0 < 2*C % D C ∧ t*D (C*t^(a+1)) < 2*C := by
  have ne : b≠C := by
    rintro rfl
    exact notEqual p ot oc f pos step mini hk ht rough hd bad
  have small := lt_of_le_of_ne (cutoff p f pos dv lt step mini (by omega) hd bad) ne
  have goal : t*D C<2*C := by
    by_contra! ge
    have v := firstBound p f a hd ge
    have top : C*t^(a+1) = t*(C*t^a) := by rw [pow_succ]; ring
    have nz : C*t^(a+1) ≠ 0 := by omega
    have sub : C ∣ C*t^(a+1) := dvd_mul_right _ _
    have scaled (h : ¬ b ∣ C) : ∃ x, b = t*x ∧ x ∣ C*t^a ∧ x < C*t^a := by
      have tb : t ∣ b := by
        by_contra nh
        exact h (((p.coprime_iff_not_dvd.mpr nh).symm.pow_right _).dvd_of_dvd_mul_right dv)
      obtain ⟨x, hx⟩ := tb
      rw [top, hx] at dv lt
      exact ⟨x, hx, Nat.dvd_of_mul_dvd_mul_left p.pos dv, (Nat.mul_lt_mul_left p.pos).mp lt⟩
    have incl {d : ℕ} (dc : d ∣ C) (db : d < b) : d ∈ under (C*t^(a+1)) b :=
      Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dc.trans sub, nz⟩, db⟩
    let s := C.properDivisors.filter (b ≤ ·)
    by_cases hn : s.Nonempty
    ·
      let u := s.min' hn
      obtain ⟨mem, bu⟩ := Finset.mem_filter.mp (s.min'_mem hn)
      obtain ⟨uc, lo⟩ := Nat.mem_properDivisors.mp mem
      have lc : C < C*t^(a+1) := by
        exact lt_mul_of_one_lt_right pos (one_lt_pow₀ p.one_lt (by omega))
      have bound := mini C sub lc u uc lo
      have ss : under C u ⊆ under (C*t^(a+1)) b := by
        intro d hd
        obtain ⟨dd, du⟩ := Finset.mem_filter.mp hd
        have dc := (Nat.mem_divisors.mp dd).1
        apply incl dc
        by_contra! bd
        exact du.not_ge (s.min'_le d (Finset.mem_filter.mpr
          ⟨Nat.mem_properDivisors.mpr ⟨dc, du.trans lo⟩, bd⟩))
      have := Finset.sum_le_sum_of_subset (f := id) ss
      simp only [id_eq] at this
      change b ≤ u at bu
      have l := Nat.mul_le_mul_left h (show g+(∑ d ∈ under C u,d) ≤ u by omega)
      rw [mul_add] at l
      omega
    have below {d : ℕ} (hd : d ∈ C.properDivisors) : d < b := by
      by_contra! bd
      exact hn ⟨d, Finset.mem_filter.mpr ⟨hd, bd⟩⟩
    have ss : C.properDivisors ⊆ under (C*t^(a+1)) b :=
      fun _ hd => incl (Nat.mem_properDivisors.mp hd).1 (below hd)
    obtain ⟨x, hx, dx, _⟩ := scaled (fun bc =>
      (lt_irrefl b) (below (Nat.mem_properDivisors.mpr ⟨bc, small⟩)))
    have bound := charged p f dv lt step mini
      (fun bc => (lt_irrefl b) (below (Nat.mem_properDivisors.mpr ⟨bc,small⟩)))
      C.properDivisors (fun _ z => Nat.mem_divisors.mpr
        ⟨(Nat.mem_properDivisors.mp z).1,pos.ne'⟩) (fun _ z => below z)
    rw [mul_add] at bound
    have recu := recurrence p f a hd
    have hs : sig C = (∑ d ∈ C.properDivisors, d) + C :=
      Nat.sum_divisors_eq_sum_properDivisors_add_self
    have hp : 0<D C := Nat.pos_of_mul_pos_left (by omega : 0<t*D C)
    have dr : D C+(∑ d ∈ C.properDivisors,d)=C := by unfold D at hp ⊢; omega
    have finish (y : ℕ) (ab : g+C+y≤D C+b)
        (why : b=t*y ∨ ∃ j : ℕ, Odd j ∧ t<j ∧ b*j=t*C) : False :=
      cost ht hk ot ge (by omega) dr v (by omega) (lowerCost (by omega) ot small why) bad
    by_cases xc : x ∣ C
    · obtain ⟨j, hj⟩ := xc
      have bj : b*j = t*C := by rw [hx, mul_assoc, ← hj]
      have tj : t < j := by
        apply (Nat.mul_lt_mul_right pos).mp
        rw [← bj, mul_comm j]
        exact Nat.mul_lt_mul_of_pos_right small (Nat.pos_of_dvd_of_pos
          (show j ∣ C from ⟨x, by rw [mul_comm, ← hj]⟩) pos)
      refine finish 0 ?_ (.inr ⟨j, oc.of_dvd_nat ⟨x, by rw [mul_comm, ← hj]⟩, tj, bj⟩)
      have := Finset.sum_le_sum_of_subset (f := fun d => d) ss
      omega
    refine finish x ?_ (.inl hx)
    have xm : x ∈ under (C*t^(a+1)) b := by
      have xb : x ∣ b := ⟨t, by rw [mul_comm, ← hx]⟩
      have xp := Nat.pos_of_dvd_of_pos (xb.trans dv) (by omega)
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨xb.trans dv, nz⟩,
        by rw [hx]; exact lt_mul_of_one_lt_left xp p.one_lt⟩
    have h := Finset.sum_le_sum_of_subset (f := fun d => d) (Finset.insert_subset xm ss)
    rw [Finset.sum_insert (fun h => xc (Nat.mem_properDivisors.mp h).1)] at h
    omega
  obtain ⟨lo,hi⟩ := descend p f a hd goal
  have q : 2*C / D C = t := Nat.div_eq_of_lt_le goal.le lo
  have rem := Nat.mod_add_div (2*C) (D C)
  rw [q, mul_comm (D C)] at rem
  exact ⟨small,q,by omega,(Nat.mul_le_mul_left t hi).trans_lt goal⟩
end Full221
