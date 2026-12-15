import Target214
import Mathlib.Combinatorics.Pigeonhole
open Finset
namespace Window229

def Hit (S : Finset ℕ) (n : ℕ) := ∃ T ⊆ S, ∑ x ∈ T, x = n

def AP (S : Finset ℕ) (a d w : ℕ) := ∀ i ≤ w, Hit S (a+d*i)

private theorem plus {A B : Finset ℕ} {x y : ℕ} (ab : Disjoint A B)
    (u : Hit A x) (v : Hit B y) : Hit (A ∪ B) (x+y) := by
  obtain ⟨U,h,rfl⟩ := u
  obtain ⟨V,g,rfl⟩ := v
  exact ⟨U ∪ V,union_subset_union h g,sum_union (ab.mono h g)⟩

private theorem join {S : Finset ℕ} {a d w x y g : ℕ} (old : AP S a d w)
    (hx : x ∉ S) (hy : y ∉ S) (eq : y=x+d*g) (fit : g≤w+1) :
    AP (insert x (insert y S)) (x+a) d (w+g) := by
  intro i hi
  by_cases l : i ≤ w
  · obtain ⟨T,h,e⟩ := old i l
    refine ⟨insert x T,insert_subset_insert x (h.trans (subset_insert _ _)),?_⟩
    rw [sum_insert (fun u => hx (h u)),e,add_assoc]
  obtain ⟨T,h,e⟩ := old (i-g) (by omega)
  refine ⟨insert y T,(insert_subset_insert y h).trans (subset_insert _ _),?_⟩
  rw [sum_insert (fun u => hy (h u)),e,Nat.mul_sub]
  have := Nat.mul_le_mul_left d (show g≤i by omega)
  omega

def Supply (S : Finset ℕ) (d lo hi loss : ℕ) :=
  ∀ U : Finset ℕ, U.card ≤ loss →
    ∃ x ∈ S \ U, ∃ y ∈ S \ U, ∃ g, lo≤g ∧ g≤hi ∧ y=x+d*g

theorem grow {S U : Finset ℕ} {d lo hi loss a w : ℕ} (n : ℕ)
    (s : Supply S d lo hi loss) (budget : U.card+2*n≤loss)
    (old : AP U a d w) (sub : U ⊆ S) (fit : hi≤w+1) :
    ∃ V ⊆ S, V.card ≤ U.card+2*n ∧ ∃ b v, AP V b d v ∧ w+n*lo≤v := by
  induction n with
  | zero => exact ⟨U,sub,by simp,a,w,old,by simp⟩
  | succ n ih =>
    obtain ⟨V,h,c,b,v,f,k⟩ := ih (by omega)
    obtain ⟨x,hx,y,hy,g,l,r,e⟩ := s V (by omega)
    obtain ⟨xs,xn⟩ := mem_sdiff.mp hx
    obtain ⟨ys,yn⟩ := mem_sdiff.mp hy
    have cv := card_insert_le x (insert y V)
    have cy := card_insert_le y V
    have es : (n+1)*lo = n*lo+lo := by rw [add_mul,one_mul]
    exact ⟨_,insert_subset xs (insert_subset ys h),by omega,_,_,
      join f xn yn e (by omega),by omega⟩

theorem seed {S : Finset ℕ} {X R : ℕ} (bound : ∀ x ∈ S, x ≤ X)
    (rp : 0<R) (big : X/R+1 + R*(2*R) < S.card) :
    ∃ d ∈ Icc 1 R, Supply S d 1 1 (2*R) := by
  by_contra! bad
  unfold Supply at bad
  push Not at bad
  choose! U size avoid using bad
  let A := (Icc 1 R).biUnion U
  have ca : A.card ≤ R*(2*R) := by
    refine card_biUnion_le.trans ?_
    simpa using sum_le_card_nsmul (Icc 1 R) (fun i => (U i).card) (2*R) size
  have count : (range (X/R+1)).card < (S \ A).card := by
    rw [card_range]
    have := le_card_sdiff A S
    omega
  obtain ⟨x,hx,y,hy,ne,eq⟩ := exists_ne_map_eq_of_card_lt_of_maps_to count
    (f := fun x => x/R) (fun x h => mem_range.mpr (Nat.lt_succ_of_le
      (Nat.div_le_div_right (bound x (mem_sdiff.mp h).1))))
  wlog xy : x < y generalizing x y
  · exact this y hy x hx ne.symm eq.symm (by omega)
  have ey := Nat.div_add_mod y R
  rw [← eq] at ey
  have ex := Nat.div_add_mod x R
  have := Nat.mod_lt y rp
  have hd : y-x ∈ Icc 1 R := mem_Icc.mpr ⟨by omega,by omega⟩
  have keep (z) (h : z ∈ S \ A) : z ∈ S \ U (y-x) := by
    exact mem_sdiff.mpr ⟨(mem_sdiff.mp h).1,fun a =>
      (mem_sdiff.mp h).2 (mem_biUnion.mpr ⟨_,hd,a⟩)⟩
  exact avoid _ hd x (keep _ hx) y (keep _ hy) 1 le_rfl le_rfl (by omega)

theorem bins {S : Finset ℕ} {X d g L loss : ℕ} (bound : ∀ x ∈ S, x ≤ X)
    (dp : 0<d) (gp : 0<g) (lp : 0<L)
    (big : (X/d/L+1)*(d*g)+loss < S.card) : Supply S d g L loss := by
  intro U hu
  have cnt : ((range (X/d/L+1)) ×ˢ (range d ×ˢ range g)).card < (S \ U).card := by
    simp only [card_product,card_range]
    have := le_card_sdiff U S
    omega
  obtain ⟨x,hx,y,hy,ne,e⟩ := exists_ne_map_eq_of_card_lt_of_maps_to cnt
    (f := fun x => (x/d/L,x%d,x/d%g)) (by
      intro x h
      exact mem_product.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right
        (Nat.div_le_div_right (bound x (mem_sdiff.mp h).1)))),
        mem_product.mpr ⟨mem_range.mpr (Nat.mod_lt _ dp),mem_range.mpr (Nat.mod_lt _ gp)⟩⟩)
  wlog xy : x < y generalizing x y
  · exact this y hy x hx ne.symm e.symm (by omega)
  simp only [Prod.mk.injEq] at e
  obtain ⟨el,ed,eg⟩ := e
  have ex := Nat.div_add_mod x d
  have ey := Nat.div_add_mod y d
  have ql : x/d < y/d := by
    by_contra! bad
    have := Nat.mul_le_mul_left d bad
    omega
  have lower : g ≤ y/d-x/d := Nat.le_of_dvd (by omega)
    ((Nat.modEq_iff_dvd' ql.le).mp eg)
  have xl := Nat.div_add_mod (x/d) L
  have yl := Nat.div_add_mod (y/d) L
  rw [el] at xl
  have := Nat.mod_lt (y/d) lp
  exact ⟨x,hx,y,hy,_,lower,by omega,by rw [Nat.mul_sub]; omega⟩

private theorem congrSum (T : Finset ℕ) (x d : ℕ) (h : ∀ y ∈ T, y%d=x%d) :
    (∑ y ∈ T, y) ≡ x*T.card [MOD d] := by
  induction T using Finset.induction_on with
  | empty => simp [Nat.ModEq]
  | @insert a T ha ih =>
    rw [sum_insert ha,card_insert_of_notMem ha,Nat.mul_succ,add_comm a]
    exact (ih (fun y hy => h y (mem_insert_of_mem hy))).add (h a (mem_insert_self _ _))

theorem pool {S : Finset ℕ} {d X : ℕ} (dp : 0<d) (big : d*d<S.card)
    (pr : ∀ x ∈ S, x.Prime ∧ d<x ∧ x≤X) :
    ∃ A ⊆ S, A.card=d ∧ ∀ n : ℕ, ∃ t ≤ d*X, Hit A t ∧ t ≡ n [MOD d] := by
  obtain ⟨r,_,h⟩ := exists_lt_card_fiber_of_mul_lt_card_of_maps_to
    (s := S) (t := range d) (n := d) (f := fun x => x%d)
    (fun _ _ => mem_range.mpr (Nat.mod_lt _ dp)) (by simpa)
  obtain ⟨A,sub,c⟩ := exists_subset_card_eq h.le
  have ss := sub.trans (filter_subset _ _)
  obtain ⟨x,hx⟩ := card_pos.mp (show 0<A.card by omega)
  obtain ⟨px,lt,_⟩ := pr x (ss hx)
  have cop := (px.coprime_iff_not_dvd.mpr (fun e => lt.not_ge (Nat.le_of_dvd dp e))).symm
  let f := fun i => x*i%d
  have all : (range d).image f = range d := by
    apply eq_of_subset_of_card_le
    · intro i hi
      obtain ⟨j,_,rfl⟩ := mem_image.mp hi
      exact mem_range.mpr (Nat.mod_lt _ dp)
    rw [card_image_of_injOn]
    intro i hi j hj eq
    have m : x*i ≡ x*j [MOD d] := eq
    exact (m.cancel_left_of_coprime cop).eq_of_lt_of_lt (mem_range.mp hi) (mem_range.mp hj)
  refine ⟨A,ss,c,?_⟩
  intro n
  obtain ⟨i,hi,eq⟩ := mem_image.mp (show n%d ∈ (range d).image f by
    rw [all]; exact mem_range.mpr (Nat.mod_lt _ dp))
  have il := mem_range.mp hi
  obtain ⟨T,ta,ct⟩ := exists_subset_card_eq (show i≤A.card by omega)
  have le := sum_le_card_nsmul T id X (fun y hy => (pr y (ss (ta hy))).2.2)
  simp only [id_eq,smul_eq_mul,ct] at le
  refine ⟨_,le.trans (Nat.mul_le_mul_right _ il.le),⟨T,ta,rfl⟩,?_⟩
  have e := congrSum T x d (fun y hy =>
    (mem_filter.mp (sub (ta hy))).2.trans (mem_filter.mp (sub hx)).2.symm)
  rw [ct] at e
  exact e.trans eq

theorem lift {A V : Finset ℕ} {X a d w : ℕ} (dp : 0<d) (ap : AP V a d w)
    (dis : Disjoint A V) (res : ∀ n : ℕ, ∃ t ≤ d*X, Hit A t ∧ t ≡ n [MOD d])
    (n : ℕ) (lo : a+d*X≤n) (hi : n≤a+d*w) : Hit (A ∪ V) n := by
  obtain ⟨t,le,h,m⟩ := res (n-a)
  obtain ⟨i,eq⟩ := (Nat.modEq_iff_dvd' (by omega : t ≤ n-a)).mp m
  have iv : i ≤ w := Nat.le_of_mul_le_mul_left (by omega) dp
  have u := plus dis h (ap i iv)
  rwa [show t+(a+d*i)=n by omega] at u

private theorem append {V T : Finset ℕ} {X L H : ℕ} (sep : Disjoint V T)
    (small : ∀ x ∈ T, x≤X) (wide : L+X≤H)
    (base : ∀ n, L≤n → n≤H → Hit V n) :
    ∀ n, L≤n → n≤H+∑ x ∈ T,x → Hit (V ∪ T) n := by
  induction T using Finset.induction_on with
  | empty => simpa using base
  | @insert x T hx ih =>
    intro n lo hi
    rw [sum_insert hx] at hi
    have xs := small x (mem_insert_self _ _)
    specialize ih (sep.mono_right (subset_insert _ _)) (fun y hy => small y (mem_insert_of_mem hy))
    rw [union_insert]
    by_cases le : n ≤ H+∑ y ∈ T,y
    · obtain ⟨B,h,e⟩ := ih n lo le
      exact ⟨B,h.trans (subset_insert _ _),e⟩
    obtain ⟨B,h,e⟩ := ih (n-x) (by omega) (by omega)
    have fresh : x ∉ B := fun a => (mem_union.mp (h a)).elim
      (fun xv => disjoint_left.mp sep xv (mem_insert_self _ _)) hx
    exact ⟨insert x B,insert_subset_insert x h,by rw [sum_insert fresh,e]; omega⟩

/-- X is an upper bound for all primes. R controls the ratio X / card.
The two bin counts measure the supplies for the two growth phases. -/
theorem window {S : Finset ℕ} {X R t loss : ℕ}
    (rp : 0<R) (time : 2*X ≤ t*R) (cost : 2*(R+R*R+t) ≤ loss)
    (pr : ∀ x ∈ S, x.Prime ∧ R<x ∧ x≤X)
    (seedSize : X/R+1+R*(2*R)<S.card)
    (size : R*R+loss<S.card)
    (first : ∀ d ∈ Icc 1 R, (X/d/R+1)*(d*1)+loss < S.card)
    (second : ∀ d ∈ Icc 1 R, (X/d/(R*R)+1)*(d*R)+loss < S.card) :
    ∀ n, (loss+R)*X≤n → n+(loss+R)*X≤∑ x ∈ S,x → Hit S n := by
  have bd : ∀ x ∈ S, x≤X := fun x hx => (pr x hx).2.2
  obtain ⟨d,hd,s⟩ := seed bd rp seedSize
  obtain ⟨dp,dr⟩ := mem_Icc.mp hd
  have init : AP ∅ 0 d 0 := by
    intro i hi
    exact ⟨∅,by simp,by simp [show i=0 by omega]⟩
  obtain ⟨U,u,cu,a,w,f,h⟩ := grow R s (by simp) init (empty_subset S) le_rfl
  simp only [card_empty,zero_add,mul_one] at cu h
  obtain ⟨V,v,cv,b,j,g,hj⟩ := grow (R*R) (bins bd dp Nat.one_pos rp (first d hd))
    (by omega) f u (by omega)
  rw [mul_one] at hj
  obtain ⟨W,ws,cw,c,k,ap,hk⟩ := grow t (bins bd dp rp (Nat.mul_pos rp rp) (second d hd))
    (by omega) g v (by omega)
  have budget : W.card ≤ loss := by omega
  have room : d*d < (S \ W).card := by
    have := Nat.mul_le_mul dr dr
    have := le_card_sdiff W S
    omega
  obtain ⟨A,as,ca,res⟩ := pool dp room (X:=X) (by
    intro x hx
    obtain ⟨px,lt,le⟩ := pr x (mem_sdiff.mp hx).1
    exact ⟨px,by omega,le⟩)
  have dis : Disjoint A W := disjoint_left.mpr (fun _ ha => (mem_sdiff.mp (as ha)).2)
  have sub : A ∪ W ⊆ S := union_subset (as.trans sdiff_subset) ws
  have mass : (∑ x ∈ A ∪ W,x) ≤ (loss+R)*X := by
    have e := sum_le_card_nsmul (A ∪ W) id X (fun y hy => bd y (sub hy))
    simp only [id_eq,smul_eq_mul] at e
    exact e.trans (Nat.mul_le_mul_right _ (by rw [card_union_of_disjoint dis]; omega))
  have left : c+d*X ≤ (loss+R)*X := by
    obtain ⟨T,tw,eq⟩ := ap 0 (Nat.zero_le _)
    have e := sum_le_card_nsmul T id X (fun y hy => bd y (ws (tw hy)))
    simp only [id_eq,smul_eq_mul,eq,mul_zero,add_zero] at e
    rw [add_mul]
    exact Nat.add_le_add (e.trans (Nat.mul_le_mul_right _ ((card_le_card tw).trans budget)))
      (Nat.mul_le_mul_right _ dr)
  have wide : c+d*X+X ≤ c+d*k := by
    have e := Nat.mul_le_mul_left d (show X+X≤k by omega)
    rw [mul_add] at e
    have := Nat.mul_le_mul_right X dp
    omega
  intro n lo hi
  have e := sum_sdiff (f := fun x : ℕ => x) sub
  have sep : Disjoint (A ∪ W) (S \ (A ∪ W)) := disjoint_left.mpr (fun _ h a => (mem_sdiff.mp a).2 h)
  have done := append sep
    (fun x hx => bd x (mem_sdiff.mp hx).1) wide (lift dp ap dis res) n
    (by omega) (by omega)
  rwa [union_sdiff_of_subset sub] at done

theorem cube {S : Finset ℕ} {R : ℕ} (rp : 0<R)
    (pr : ∀ x ∈ S, x.Prime ∧ R<x ∧ x≤R*R*R)
    (big : 20*(R*R) ≤ S.card) :
    ∀ n, (8*(R*R)+R)*(R*R*R)≤n → n+(8*(R*R)+R)*(R*R*R)≤∑ x ∈ S,x → Hit S n := by
  have rr : R≤R*R := Nat.le_mul_of_pos_right _ rp
  have h : R*R*R/R ≤ R*R := by rw [Nat.mul_div_cancel _ rp]
  apply window (t:=2*(R*R)) rp (by rw [←mul_assoc 2]) (by omega) pr
    (by rw [show R*(2*R)=2*(R*R) by ring]; omega) (by omega)
  · intro d hd
    obtain ⟨p,l⟩ := mem_Icc.mp hd
    have v := Nat.mul_le_mul_left d (Nat.mul_div_le (R*R*R/d) R)
    have z := v.trans (Nat.mul_div_le (R*R*R) d)
    rw [show d*(R*(R*R*R/d/R)) = (R*R*R/d/R*d)*R by ring] at z
    have := Nat.le_of_mul_le_mul_right z rp
    rw [mul_one,add_mul,one_mul]
    omega
  · intro d hd
    obtain ⟨p,l⟩ := mem_Icc.mp hd
    have v := Nat.mul_le_mul_left d (Nat.mul_div_le (R*R*R/d) (R*R))
    have z := v.trans (Nat.mul_div_le (R*R*R) d)
    rw [show d*(R*R*(R*R*R/d/(R*R))) = (R*R*R/d/(R*R)*(d*R))*R by ring] at z
    have := Nat.le_of_mul_le_mul_right z rp
    have := Nat.mul_le_mul_right R l
    rw [add_mul,one_mul]
    omega
end Window229
