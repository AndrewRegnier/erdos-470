import Pairs212
open OddWeird Internal470 Assembly210 Weighted211
namespace Exchange213
variable {T z t h b v Q P : ℕ} {K : Finset ℕ}
def Good (z t : ℕ) := t ∣ z ∨ ∃ d, d ∣ z ∧ t<d ∧ d≤t*t

theorem large (tp : 0<t) (small : t<z) (bad : ¬ Good z t) :
    ∃ v, v.Prime ∧ v ∣ z ∧ t*t<v := by
  induction z using Nat.strong_induction_on with
  | h z ih =>
    have one : 1<z := by omega
    obtain ⟨p,pr,pd⟩ := Nat.exists_prime_and_dvd one.ne'
    by_cases big : t*t<p
    · exact ⟨p,pr,pd,big⟩
    have pt : p≤t := le_of_not_gt fun e => bad (.inr ⟨p,pd,e,by omega⟩)
    have dz := Nat.div_dvd_of_dvd pd
    have lt : t<z/p := by
      by_contra! e
      exact bad (.inr ⟨z,dvd_refl _,small,by
        simpa [Nat.mul_div_cancel' pd] using Nat.mul_le_mul pt e⟩)
    obtain ⟨v,hv,dv,hi⟩ := ih _ (Nat.div_lt_self (by omega) pr.one_lt) lt (by
      rintro (a|⟨d,dd,u,w⟩)
      · exact bad (.inl (a.trans dz))
      · exact bad (.inr ⟨d,dd.trans dz,u,w⟩))
    exact ⟨v,hv,dv.trans dz,hi⟩

def Hit (T z t w : ℕ) := w ∣ T ∧ w<z ∧ z≤t*w
def Tag (z h t w : ℕ) := (t ∣ z ∧ w=z/t) ∨
    (¬t ∣ z ∧ t ∣ w ∧ w ∣ z*h*t)

theorem normal (dz : z ∣ T) (zp : 0<z) (pr : t.Prime) (dt : t ∣ T)
    (g : Good z t) : ∃ w, Hit T z t w ∧ Tag z h t w := by
  by_cases d : t ∣ z
  · exact ⟨z/t,⟨(Nat.div_dvd_of_dvd d).trans dz,Nat.div_lt_self zp pr.one_lt,
      (Nat.mul_div_cancel' d).symm.le⟩,.inl ⟨d,rfl⟩⟩
  obtain ⟨a,da,ta,at'⟩ := g.resolve_left d
  obtain ⟨u,rfl⟩ := da
  have up : 0<u := Nat.pos_of_mul_pos_left zp
  have du : u ∣ a*u := dvd_mul_left _ _
  have co := pr.coprime_iff_not_dvd.mpr (fun e : t ∣ u => d (e.trans du))
  refine ⟨u*t,⟨co.symm.mul_dvd_of_dvd_of_dvd (du.trans dz) dt,?_,?_⟩,
    .inr ⟨d,dvd_mul_left _ _,mul_dvd_mul_right (dvd_mul_of_dvd_left du _) _⟩⟩
  · rw [mul_comm u]; exact Nat.mul_lt_mul_of_pos_right ta up
  · simpa [mul_assoc,mul_comm,mul_left_comm] using Nat.mul_le_mul_right u at'

theorem collision {s w : ℕ} (pt : t.Prime) (ps : s.Prime) (th : t≠h)
    (ph : h.Prime) (d : ¬t ∣ z) (tw : t ∣ w) (sw : Tag z h s w) : t=s := by
  rcases sw with ⟨ds,rfl⟩|⟨_,_,dw⟩
  · exact (d (tw.trans (Nat.div_dvd_of_dvd ds))).elim
  have nd := mt (Nat.prime_dvd_prime_iff_eq pt ph).mp th
  exact (Nat.prime_dvd_prime_iff_eq pt ps).mp
    ((pt.dvd_mul.mp (tw.trans dw)).resolve_left (fun e => (pt.dvd_mul.mp e).elim d nd))

theorem distinct {s w : ℕ} (zp : 0<z) (pt : t.Prime) (ps : s.Prime)
    (th : t≠h) (sh : s≠h) (ph : h.Prime) (u : Tag z h t w) (v : Tag z h s w) : t=s := by
  by_cases d : t ∣ z
  · by_cases e : s ∣ z
    · have a := (u.resolve_right (fun x => x.1 d)).2
      have b := (v.resolve_right (fun x => x.1 e)).2
      have wp : 0<w := a.symm ▸ Nat.div_pos (Nat.le_of_dvd zp d) pt.pos
      apply Nat.eq_of_mul_eq_mul_left wp
      rw [a,Nat.div_mul_cancel d,← a,b,Nat.div_mul_cancel e]
    exact (collision ps pt sh ph e (v.resolve_left (fun x => e x.1)).2.1 u).symm
  exact collision pt ps th ph d (u.resolve_left (fun x => d x.1)).2.1 v

def Extra (z h b w : ℕ) := w ∣ z*h*b ∧ (h ∣ w ∨ b ∣ w)
theorem separate {w : ℕ} (ph : h.Prime) (pb : b.Prime) (nh : ¬h ∣ z) (nb : ¬b ∣ z)
    (pr : t.Prime) (th : t≠h) (tb : t≠b) (u : Tag z h t w) (e : Extra z h b w) : False := by
  rcases u with ⟨d,rfl⟩|⟨nd,tw,_⟩
  · have dv := Nat.div_dvd_of_dvd d
    exact e.2.elim (fun x => nh (x.trans dv)) (fun x => nb (x.trans dv))
  rcases pr.dvd_mul.mp (tw.trans e.1) with l|r
  · exact (pr.dvd_mul.mp l).elim nd (fun x => th ((Nat.prime_dvd_prime_iff_eq pr ph).mp x))
  exact tb ((Nat.prime_dvd_prime_iff_eq pr pb).mp r)

theorem combine (zp : 0<z) (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (ph : h.Prime) (pb : b.Prime) (nh : ¬h ∣ z) (nb : ¬b ∣ z)
    (rest : ∀ t ∈ K, t≠h → t≠b → ∃ w, Hit T z t w ∧ Tag z h t w)
    (two : ∃ x y, Hit T z h x ∧ Hit T z b y ∧ Extra z h b x ∧ Extra z h b y ∧ x≠y) :
    ∃ f : ℕ → ℕ, Set.InjOn f ↑K ∧ ∀ t ∈ K, Hit T z t (f t) := by
  obtain ⟨x,y,hx,hy,ex,ey,ne⟩ := two
  have ch : ∀ t ∈ K, ∃ w, Hit T z t w ∧
      (t=h ∧ w=x ∨ t=b ∧ w=y ∨ t≠h ∧ t≠b ∧ Tag z h t w) := by
    intro t ht
    by_cases a : t=h
    · subst t; exact ⟨_,hx,.inl ⟨rfl,rfl⟩⟩
    by_cases c : t=b
    · subst t; exact ⟨_,hy,.inr (.inl ⟨rfl,rfl⟩)⟩
    obtain ⟨w,u,v⟩ := rest t ht a c
    exact ⟨_,u,.inr (.inr ⟨a,c,v⟩)⟩
  choose! f hf using ch
  refine ⟨f,?_,fun t ht => (hf t ht).1⟩
  intro t ht s hs eq
  have i := (hf t ht).2
  rw [eq] at i
  have j := (hf s hs).2
  have pt := (keys t ht).1
  have ps := (keys s hs).1
  rcases i with ⟨a,c⟩|⟨a,c⟩|⟨a,c,u⟩ <;> rcases j with ⟨d,e⟩|⟨d,e⟩|⟨d,e,w⟩
  · exact a.trans d.symm
  · exact (ne (c.symm.trans e)).elim
  · exact (separate ph pb nh nb ps d e w (c.symm ▸ ex)).elim
  · exact (ne (e.symm.trans c)).elim
  · exact a.trans d.symm
  · exact (separate ph pb nh nb ps d e w (c.symm ▸ ey)).elim
  · exact (separate ph pb nh nb pt a c u (e.symm ▸ ex)).elim
  · exact (separate ph pb nh nb pt a c u (e.symm ▸ ey)).elim
  · exact distinct zp pt ps a d ph u w

theorem hitMul {u w : ℕ} (up : 0<u) (dv : u*w ∣ T) (lt : w<v) (pay : v ≤ t*w) :
    Hit T (v*u) t (u*w) := by
  refine ⟨dv,by rw [mul_comm v];exact Nat.mul_lt_mul_of_pos_left lt up,?_⟩
  simpa [mul_assoc,mul_left_comm,mul_comm] using Nat.mul_le_mul_right u pay

theorem swap {u : ℕ} (up : 0<u) (hb : h<b) (bv : b<v) (bb : v≤b*b) (dh : u*h ∣ T)
    (db : u*b ∣ T) (both : u*h*b ∣ T) (pay : v≤h*(h*b)) :
    ∃ x y, Hit T (v*u) h x ∧ Hit T (v*u) b y ∧ Extra (v*u) h b x ∧ Extra (v*u) h b y ∧ x≠y := by
  have d := show u ∣ v*u from dvd_mul_left _ _
  have eh : Extra (v*u) h b (u*h) := ⟨dvd_mul_of_dvd_left (mul_dvd_mul_right d _) _,.inl (dvd_mul_left _ _)⟩
  have eb : Extra (v*u) h b (u*b) := ⟨mul_dvd_mul_right (dvd_mul_of_dvd_left d _) _,.inr (dvd_mul_left _ _)⟩
  by_cases fit : v≤h*b
  · exact ⟨_,_,hitMul up db bv fit,hitMul up dh (hb.trans bv) (by rwa [mul_comm]),
      eb,eh,(Nat.mul_lt_mul_of_pos_left hb up).ne'⟩
  have h1 : 1<h := by
    by_contra! hn
    have le := Nat.mul_le_mul_right b hn
    have le' := Nat.mul_le_mul hn le
    simp only [one_mul] at le'
    omega
  refine ⟨_,_,hitMul up (show u*(h*b) ∣ T by rwa [← mul_assoc]) (by omega) pay,
    hitMul up db bv bb,⟨?_,.inr (dvd_mul_of_dvd_right (dvd_mul_left _ _) _)⟩,eb,?_⟩
  · rw [← mul_assoc]; exact mul_dvd_mul_right (mul_dvd_mul_right d _) _
  exact (Nat.mul_lt_mul_of_pos_left (show b<h*b by simpa using Nat.mul_lt_mul_of_pos_right h1 (by omega : 0<b)) up).ne'

theorem exchangeAll (zp : Q<z) (dz : z ∣ T)
    (rangeP : ∀ t, Nat.Prime t → t ∣ T → P≤t ∧ t≤Q)
    (keys : ∀ t ∈ K, Nat.Prime t ∧ t ∣ T)
    (pb : b.Prime) (db : b ∣ T) (lo : b≤P*P) (hi : Q≤b*P) :
    ∃ f : ℕ → ℕ, Set.InjOn f ↑K ∧ ∀ t ∈ K, Hit T z t (f t) := by
  classical
  have pos : 0<z := by omega
  let A := K.filter (fun t => ¬Good z t)
  by_cases non : A.Nonempty
  case neg =>
    have ch : ∀ t ∈ K, ∃ w, Hit T z t w ∧ Tag z 1 t w := by
      intro t ht
      have g : Good z t := by
        by_contra e;exact non ⟨t,Finset.mem_filter.mpr ⟨ht,e⟩⟩
      exact normal dz pos (keys t ht).1 (keys t ht).2 g
    choose! f hf using ch
    refine ⟨f,?_,fun t ht => (hf t ht).1⟩
    intro t ht s hs eq
    have pt := (keys t ht).1
    have ps := (keys s hs).1
    obtain ⟨l,pl,gt⟩ := Nat.exists_infinite_primes (z+1)
    have tag : ∀ i ∈ K, Tag z l i (f i) := by
      intro i hi
      rcases (hf i hi).2 with u|⟨u,v,w⟩
      · exact .inl u
      rw [mul_one] at w
      exact .inr ⟨u,v,w.trans (mul_dvd_mul_right (dvd_mul_right _ _) _)⟩
    have := (rangeP t pt (keys t ht).2).2
    have := (rangeP s ps (keys s hs).2).2
    exact distinct pos pt ps (by omega) (by omega) gt (eq ▸ tag t ht : Tag z l t (f s)) (tag s hs)
  obtain ⟨h,ha,maxi⟩ := Finset.exists_max_image A id non
  obtain ⟨hk,bad⟩ := Finset.mem_filter.mp ha
  obtain ⟨ph,dh⟩ := keys h hk
  obtain ⟨hp,hq⟩ := rangeP h ph dh
  obtain ⟨v,pv,dv,vg⟩ := large ph.pos (by omega : h<z) bad
  have vq := (rangeP v pv (dv.trans dz)).2
  have bp := (rangeP b pb db).1
  have hb : h<b := by
    by_contra! e
    have := Nat.mul_le_mul e hp
    omega
  have bs := lo.trans (Nat.mul_le_mul hp hp)
  have bv : b<v := by omega
  have nb : ¬b ∣ z := fun x => bad (.inr ⟨b,x,hb,bs⟩)
  have nh : ¬h ∣ z := fun x => bad (.inl x)
  have bb := vq.trans (hi.trans (Nat.mul_le_mul_left b bp))
  have cube : v≤P*P*P := vq.trans (hi.trans (Nat.mul_le_mul_right P lo))
  apply combine pos keys ph pb nh nb
  · intro t tk th tb
    obtain ⟨pt,dt⟩ := keys t tk
    by_cases g : Good z t
    · exact normal dz pos pt dt g
    have nt : ¬t ∣ z := fun x => g (.inl x)
    have lt : t<h := lt_of_le_of_ne (maxi t (Finset.mem_filter.mpr ⟨tk,g⟩)) th
    have tp := (rangeP t pt dt).1
    obtain ⟨u,rfl⟩ := dv
    have du : u ∣ v*u := dvd_mul_left _ _
    have ch := ph.coprime_iff_not_dvd.mpr (fun e : h ∣ u => nh (e.trans du))
    have ct := pt.coprime_iff_not_dvd.mpr (show ¬t ∣ u*h from fun e =>
      (pt.dvd_mul.mp e).elim (fun a => nt (a.trans du)) (fun a => th ((Nat.prime_dvd_prime_iff_eq pt ph).mp a)))
    have dw := ct.symm.mul_dvd_of_dvd_of_dvd (ch.symm.mul_dvd_of_dvd_of_dvd (du.trans dz) dh) dt
    have pay := cube.trans (Nat.mul_le_mul (Nat.mul_le_mul tp hp) tp)
    rw [mul_assoc] at dw pay
    refine ⟨_,hitMul (Nat.pos_of_mul_pos_left pos) dw ((Nat.mul_le_mul_left _ lt.le).trans_lt vg) pay,
      .inr ⟨nt,dvd_mul_of_dvd_right (dvd_mul_left _ _) _,?_⟩⟩
    rw [← mul_assoc]; exact mul_dvd_mul_right (mul_dvd_mul_right du _) _
  · obtain ⟨u,rfl⟩ := dv
    have du : u ∣ v*u := dvd_mul_left _ _
    have ch := ph.coprime_iff_not_dvd.mpr (fun e : h ∣ u => nh (e.trans du))
    have cb := pb.coprime_iff_not_dvd.mpr (fun e : b ∣ u => nb (e.trans du))
    have cf := pb.coprime_iff_not_dvd.mpr (show ¬b ∣ u*h from fun e =>
      (pb.dvd_mul.mp e).elim (fun a => nb (a.trans du)) (fun a => hb.ne' ((Nat.prime_dvd_prime_iff_eq pb ph).mp a)))
    have uh := ch.symm.mul_dvd_of_dvd_of_dvd (du.trans dz) dh
    have pay := cube.trans (Nat.mul_le_mul (Nat.mul_le_mul hp hp) bp)
    rw [mul_assoc] at pay
    exact swap (Nat.pos_of_mul_pos_left pos) hb bv bb uh
      (cb.symm.mul_dvd_of_dvd_of_dvd (du.trans dz) db) (cf.symm.mul_dvd_of_dvd_of_dvd uh db) pay
#print axioms exchangeAll
end Exchange213
