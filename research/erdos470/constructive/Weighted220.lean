import Floor209
open Floor209
namespace Weighted220
variable {C t a b g h : ℕ}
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

def under (n u : ℕ) := n.divisors.filter (· < u)
def Minimal (V h : ℕ) : Prop :=
  ∀ n, n ∣ V → n<V → ∀ u, u ∣ n → u<n →
    h*u ≤ D n + h*(∑ d ∈ under n u, d)

theorem charged (p : t.Prime) (f : ¬t ∣ C)
    (dv : b ∣ C*t^(a+1)) (lt : b<C*t^(a+1))
    (step : g + (∑ d ∈ under (C*t^(a+1)) b, d) ≤ b)
    (mini : Minimal (C*t^(a+1)) h)
    (nb : ¬b ∣ C) (A : Finset ℕ) (sub : A ⊆ C.divisors)
    (low : ∀ d ∈ A, d<b) :
    h*(g+∑ d ∈ A,d) ≤ t*D (C*t^a) := by
  have top : C*t^(a+1) = t*(C*t^a) := by rw [pow_succ]; ring
  have tb : t ∣ b := by
    by_contra nh
    exact nb (((p.coprime_iff_not_dvd.mpr nh).symm.pow_right _).dvd_of_dvd_mul_right dv)
  obtain ⟨x,hx⟩ := tb
  have dx : x ∣ C*t^a := Nat.dvd_of_mul_dvd_mul_left p.pos (by rwa [← hx,← top])
  have lx : x<C*t^a := (Nat.mul_lt_mul_left p.pos).mp (by rwa [← hx,← top])
  have nz : C*t^(a+1) ≠ 0 := by omega
  have prev : C*t^a ∣ C*t^(a+1) := by rw [top]; exact dvd_mul_left _ _
  have lp : C*t^a < C*t^(a+1) := by
    rw [top]
    exact lt_mul_of_one_lt_left (by omega) p.one_lt
  have bound := Nat.mul_le_mul_left t (mini _ prev lp x dx lx)
  let r := (under (C*t^a) x).image (t*·)
  have dis : Disjoint A r := by
    apply Finset.disjoint_left.mpr
    intro d hc hr
    obtain ⟨z, _, rfl⟩ := Finset.mem_image.mp hr
    exact f ((dvd_mul_right t z).trans (Nat.mem_divisors.mp (sub hc)).1)
  have ss : A ∪ r ⊆ under (C*t^(a+1)) b := by
    intro d hd
    rcases Finset.mem_union.mp hd with hc | hr
    · have dc := (Nat.mem_divisors.mp (sub hc)).1
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dc.trans (dvd_mul_right _ _), nz⟩,low d hc⟩
    obtain ⟨z, hm, rfl⟩ := Finset.mem_image.mp hr
    obtain ⟨zd, zl⟩ := Finset.mem_filter.mp hm
    exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨by
      rw [top]; exact Nat.mul_dvd_mul_left t (Nat.mem_divisors.mp zd).1, nz⟩,
      by rw [hx]; exact (Nat.mul_lt_mul_left p.pos).mpr zl⟩
  have total := Finset.sum_le_sum_of_subset (f := fun d => d) ss
  rw [Finset.sum_union dis, show (∑ d ∈ r, d) = t*(∑ d ∈ under (C*t^a) x, d) by
    unfold r
    rw [Finset.sum_image (fun _ _ _ _ e => Nat.mul_left_cancel p.pos e), Finset.mul_sum]] at total
  rw [mul_add,mul_left_comm t h,mul_left_comm t h,←hx] at bound
  have u := Nat.mul_le_mul_left h (show g+(∑ d ∈ A,d)+t*(∑ d ∈ under (C*t^a) x,d) ≤ b by omega)
  rw [mul_add h (g+_)] at u
  omega

theorem cutoff (p : t.Prime) (f : ¬t ∣ C) (pos : 0<C)
    (dv : b ∣ C*t^(a+1)) (lt : b<C*t^(a+1))
    (step : g + (∑ d ∈ under (C*t^(a+1)) b, d) ≤ b)
    (mini : Minimal (C*t^(a+1)) h) (hp : 1≤h)
    (hd : 0<D (C*t^(a+1))) (bad : D (C*t^(a+1))<h*g) : b≤C := by
  by_contra! l
  have u := charged p f dv lt step mini (fun d => l.not_ge (Nat.le_of_dvd pos d))
    C.divisors (Finset.Subset.refl _) (fun _ x => (Nat.le_of_dvd pos (Nat.mem_divisors.mp x).1).trans_lt l)
  rw [mul_add] at u
  have v := recurrence p f a hd
  have w := Nat.mul_le_mul_right (sig C) hp
  unfold sig at v w
  omega

private theorem cost {d R x v : ℕ} (ht : h<t) (hk : 4≤h)
    (a1 : h*R<C+R) (a2 : d+R=C)
    (a3 : d+t*d≤v+2*C) (a4 : g+x≤d)
    (a5 : C≤t*x) (a6 : v<h*g) : False := by
  have v1 := Nat.mul_le_mul_right R hk
  have v2 := Nat.mul_le_mul_left h a4
  rw [mul_add] at v2
  by_cases k : h+2≤t
  · have v3 := Nat.mul_le_mul_right d k
    rw [add_mul] at v3
    omega
  have eq : t=h+1 := by omega
  rw [eq,add_mul,one_mul] at a3 a5
  have v4 := Nat.mul_le_mul_right x hk
  omega

theorem deleteAway (p : t.Prime) (ot : Odd t) (oc : Odd C) (f : ¬t ∣ C)
    (pos : 0<C) (dv : b ∣ C*t^(a+1)) (lt : b<C*t^(a+1))
    (step : g + (∑ d ∈ under (C*t^(a+1)) b, d) ≤ b)
    (mini : Minimal (C*t^(a+1)) h) (hk : 4≤h) (ht : h<t)
    (hd : 0<D (C*t^(a+1))) (bad : D (C*t^(a+1))<h*g) (ne : b≠C) :
    b<C ∧ 2*C / D C = t ∧ 0 < 2*C % D C ∧ t*D (C*t^(a+1)) < 2*C := by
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
      cost ht hk (by omega) dr v (by omega) (lowerCost (by omega) ot small why) bad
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
end Weighted220
