import Multi

namespace Internal470
open OddWeird

private theorem joinSum {xs ys : List ℕ} {a b : ℕ} (ha : Attains xs a) (hb : Attains ys b) :
    Attains (xs ++ ys) (a+b) := by
  induction ha with
  | empty => simpa using hb
  | skip w _ ih => exact .skip w ih
  | take w _ ih => simpa [Nat.add_assoc] using Attains.take w ih

private theorem timesSum {xs : List ℕ} {a : ℕ} (q : ℕ) (ha : Attains xs a) :
    Attains (xs.map (q * ·)) (q*a) := by
  induction ha with
  | empty => simpa using Attains.empty
  | skip w _ ih => exact .skip (q*w) ih
  | take w _ ih => simpa [Nat.mul_add] using Attains.take (q*w) ih

/-- Tight paired insertion. Choose a digit just below the target.
    Toggling its unit fills the space between the two translates. -/
theorem pairedGap {xs ds : List ℕ} {V L z G : ℕ}
    (hc : Covers xs L) (hg : Gap (1 :: ds) G)
    (hz : 0 < z) (hgap : V + 2*L ≤ xs.sum + z + 1)
    (hw : z*G + 2*L ≤ V + xs.sum + 1)
    (hsmall : z + 2*L ≤ xs.sum + 1)
    (hspan : V + xs.sum ≤ z * (1 :: ds).sum) :
    Covers ((V :: xs) ++ (1 :: ds).map (z * ·)) L := by
  have low : ∀ t, L ≤ t → t ≤ z*(1 :: ds).sum + L →
      Attains ((V :: xs) ++ (1 :: ds).map (z * ·)) t := by
    intro t ht hb
    have join : ∀ i, Attains (1 :: ds) i → z*i+L ≤ t →
        t+L ≤ z*i+V+xs.sum → (t+L ≤ z*i+xs.sum ∨ z*i+V+L ≤ t) →
        Attains ((V :: xs) ++ (1 :: ds).map (z * ·)) t := by
      intro i hi h1 h2 h3
      have h : Attains (V :: xs) (t-z*i) := by
        rcases h3 with h|h
        · exact .skip V (hc _ (by omega) (by omega))
        · have a := Attains.take V (hc (t-z*i-V) (by omega) (by omega))
          rwa [show V+(t-z*i-V)=t-z*i by omega] at a
      have a := joinSum h (timesSum z hi)
      rwa [show t-z*i+z*i=t by omega] at a
    let y := (t-L)/z
    have h1 : z*y ≤ t-L := Nat.mul_div_le _ _
    have h2 : t-L < z*(y+1) := by
      rw [Nat.mul_comm]
      exact (Nat.div_lt_iff_lt_mul hz).mp (Nat.lt_succ_self _)
    obtain ⟨i,hi,hh,ai⟩ := hg y (Nat.le_of_mul_le_mul_left (by omega) hz)
    have a := Nat.mul_le_mul_left z hi
    have b := Nat.mul_le_mul_left z (show y+1 ≤ i+G from hh)
    rw [Nat.mul_add z i G] at b
    by_cases h : t+L ≤ z*i+xs.sum ∨ z*i+V+L ≤ t
    · exact join i ai (by omega) (by omega) h
    cases ai with
    | skip _ hj =>
      have eq : z*(1+i)=z+z*i := by ring
      apply join (1+i) (.take 1 hj) <;> omega
    | take _ hj =>
      rename_i j
      have eq : z*(1+j)=z+z*j := by ring
      apply join j (.skip 1 hj) <;> omega
  intro t ht hb
  by_cases h : t ≤ z*(1 :: ds).sum + L
  · exact low t ht h
  rw [List.sum_append,List.sum_cons,scaledTotal] at hb
  obtain ⟨u,hu,eq⟩ := complement (low (V+xs.sum+z*(1 :: ds).sum-t) (by omega) (by omega))
  simp only [List.sum_append,List.sum_cons,scaledTotal] at eq hb
  rwa [show u=t by omega] at hu

#print axioms pairedGap

/-- The paired rule at the exact constants used for the 3,7 branch.
    The same width test handles every exponent of the new prime. -/
theorem pairedPower {m q L : ℕ} {ds : List ℕ}
    (seed : Seed m L 3 (1::ds)) (hm : 0<m) (hq : q.Prime)
    (hf : ¬q ∣ m) (hq3 : 3 ≤ q)
    (hw : 75*m + 200*L ≤ 100*((1::ds).sum+1))
    (hl : 1 ≤ L) (fit : 3*q + 2*L ≤ m+(1::ds).sum+1) (a : ℕ) :
    ∃ ts, Seed (m*q^a) L 3 (1::ts) := by
  induction a with
  | zero => simpa using (show ∃ ts, Seed m L 3 (1::ts) from ⟨ds,seed⟩)
  | succ a ih =>
    obtain ⟨ts,b⟩ := ih
    let xs := 1::ds
    let ys := 1::ts
    let layer := ys.map (q * ·)
    have hq0 := hq.pos
    have hz : 1 ≤ q^a := pow_pos hq0 _
    have st : m+xs.sum=sig m := seed.total
    have bt : m*q^a+ys.sum=sig (m*q^a) := b.total
    change 75*m + 200*L ≤ 100*(xs.sum+1) at hw
    change 3*q + 2*L ≤ m+xs.sum+1 at fit
    have grow := sigGrow hq hf a
    rw [← st,← bt,add_mul] at grow
    have hy : xs.sum ≤ ys.sum := (Nat.le_mul_of_pos_right _ hz).trans (by omega)
    have span : m+xs.sum ≤ q*ys.sum := by
      have := Nat.mul_le_mul_right ys.sum hq3
      omega
    have cov : Covers ((m::xs) ++ layer) L := by
      by_cases h : q*3+2*L ≤ xs.sum+1
      · apply extendInterval (narrow seed.cov b.gap hq0 h)
        rw [List.sum_append,scaledTotal]
        change m + 2*L ≤ xs.sum + q*ys.sum + 1
        omega
      · exact pairedGap seed.cov b.gap hq0 (by omega) (by omega) (by omega) span
    have base : ∀ d ∈ m::xs, d ∣ m ∧ d ≤ m := by
      intro d h
      rcases List.mem_cons.mp h with rfl|h
      · exact ⟨dvd_refl _,le_rfl⟩
      obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (seed.proper d h)
      exact ⟨u,v.le⟩
    have nd : ((m::xs) ++ layer).Nodup := by
      apply List.nodup_append.mpr
      refine ⟨List.nodup_cons.mpr ⟨?_,seed.nd⟩,List.Nodup.map
        (fun _ _ h => Nat.eq_of_mul_eq_mul_left hq0 h) b.nd,?_⟩
      · exact fun h => (Nat.lt_irrefl m) (Nat.mem_properDivisors.mp (seed.proper m h)).2
      · intro u hu v hv he
        obtain ⟨y,_,hy'⟩ := List.mem_map.mp hv
        exact hf (dvd_trans (show q ∣ u from ⟨y,he.trans hy'.symm⟩) (base u hu).1)
    have eq : m*q^(a+1)=q*(m*q^a) := by rw [pow_succ];ring
    have prop : ∀ d ∈ (m::xs) ++ layer, d ∈ (m*q^(a+1)).properDivisors := by
      intro d h
      apply Nat.mem_properDivisors.mpr
      rcases List.mem_append.mp h with h|h
      · obtain ⟨u,v⟩ := base d h
        refine ⟨dvd_trans u (dvd_mul_right _ _),v.trans_lt ?_⟩
        rw [eq]
        exact (Nat.le_mul_of_pos_right m hz).trans_lt (by
          simpa using Nat.mul_lt_mul_of_pos_right hq.one_lt (Nat.mul_pos hm hz))
      obtain ⟨y,hy',rfl⟩ := List.mem_map.mp h
      obtain ⟨u,v⟩ := Nat.mem_properDivisors.mp (b.proper y hy')
      rw [eq]
      exact ⟨Nat.mul_dvd_mul_left _ u,Nat.mul_lt_mul_of_pos_left v hq0⟩
    have tot : m*q^(a+1)+((m::xs) ++ layer).sum=sig (m*q^(a+1)) := by
      have recu : sig (m*q^(a+1)) = sig m + q*sig (m*q^a) := by
        rw [sigPow hq hf,sigPow hq hf,Finset.sum_range_succ']
        simp only [pow_succ',pow_zero,← Finset.mul_sum]
        ring
      rw [recu,← st,← bt,eq,List.sum_append,List.sum_cons,scaledTotal]
      ring
    have gap : Gap ((m::xs) ++ layer) 3 := by
      apply retainGap seed.gap (show L≤xs.sum by omega) _ cov
      · intro i hi
        have zero : ∀ l : List ℕ, Attains l 0 := by
          intro l
          induction l with
          | nil => exact .empty
          | cons w _ ih => exact .skip w ih
        exact joinSum (Attains.skip m hi) (zero layer)
      · rw [List.sum_append,List.sum_cons]; omega
    have perm : ((m::xs) ++ layer).Perm (1::m::(ds++layer)) := List.Perm.swap _ _ _
    refine ⟨m::(ds++layer), fun d h => prop d (perm.mem_iff.mpr h),perm.nodup_iff.mp nd,?_,?_,?_⟩
    · rwa [← perm.sum_eq]
    · intro t ht h
      exact swapA (cov t ht (by rwa [perm.sum_eq]))
    · intro y h
      obtain ⟨i,hi,hi',a⟩ := gap y (by rwa [perm.sum_eq])
      exact ⟨i,hi,hi',swapA a⟩
#print axioms pairedPower
end Internal470

namespace Internal470
open OddWeird

/-- Only the actual full-power prefixes have to pass these inequalities.
    Deficiencies 11, 7 and 4 suffice for 3, 2 and 1 remaining primes. -/
inductive CheckedTail : ℕ → ℕ → ℕ → ℕ → Prop where
 | nil (m l) : CheckedTail m m l 0
 | cons {m n l k p a} (prime : Nat.Prime p) (fresh : ¬p ∣ m)
    (lower : l ≤ p) (pos : 0 < a)
    (deficit : 24*(k+1) ≤ 7*(2*m-sig m))
    (rest : CheckedTail (m*p^a) n (p+1) k) : CheckedTail m n l (k+1)

theorem CheckedTail.forget {m n l k : ℕ} (t : CheckedTail m n l k) :
    Tail m n l k := by
  induction t with
  | nil => exact .nil _ _
  | cons hp hf h ha _ _ ih => exact .cons hp hf h ha ih

theorem pairedFringe {m n l k L E : ℕ} {ds : List ℕ}
    (t : CheckedTail m n l k) (lo : 3 ≤ l)
    (seed : Seed m L 3 (1::ds)) (hm : 0<m) (hl : 1 ≤ L) (hlm : L ≤ m)
    (hw : 75*m + 200*L ≤ 100*((1::ds).sum+1))
    (hn : n.Weird) (he : sig n = 2*n+E) : E < L := by
  induction t generalizing ds with
  | nil =>
    by_contra! h
    have st := seed.total
    rename_i M l
    obtain ⟨s,sub,eq⟩ := finsetOfAttains (seed.cov M hlm (by omega)) seed.nd
    exact hn.2 ⟨hm,s,fun d hd => seed.proper d (sub d hd),eq⟩
  | @cons m n l k p a hp hf low ha deficit rest ih =>
    have h3 := lo.trans low
    have htail : Tail m n p (k+1) := .cons hp hf le_rfl ha rest.forget
    have hb := htail.bound
    have hab : 2*n<sig n := Nat.abundant_iff_sum_divisors.mp hn.1
    have hd : sig m < 2*m := by omega
    have hs : (2*m-sig m)*(p-1)<(k+1)*sig m := by
      apply lt_of_mul_lt_mul_right _ (Nat.zero_le n)
      have lt := Nat.mul_lt_mul_of_pos_right
        (Nat.mul_lt_mul_of_pos_left hab (show 0<p-1 by omega)) hm
      have eq : 2*m-sig m+sig m=2*m := by omega
      linarith only [lt,hb,congrArg (fun x => x*(p-1)*n) eq]
    have upper : (2*m-sig m)*p < (k+1)*(2*m) := by
      have hh := Nat.le_mul_of_pos_left (2*m-sig m) (show 0<k+1 by omega)
      have eq : 2*m-sig m+sig m=2*m := by omega
      linarith only [hs,hh,congrArg (fun x => (2*m-sig m)*x) (show p-1+1=p by omega),
        congrArg (fun x => (k+1)*x) eq]
    have fit : 3*p+2*L ≤ m+(1::ds).sum+1 := by
      have j : 12*p ≤ 7*m := by
        apply Nat.le_of_mul_le_mul_left _ (show 0<2*(k+1) by omega)
        linarith only [upper,Nat.mul_le_mul_right p deficit]
      omega
    obtain ⟨ts,b⟩ := pairedPower seed hm hp hf h3 hw hl fit a
    have hz : 1 ≤ p^a := pow_pos hp.pos _
    have grow := sigGrow hp hf a
    rw [← seed.total,← b.total,add_mul] at grow
    refine ih (ds:=ts) (by omega) b (Nat.mul_pos hm hz) (hlm.trans (Nat.le_mul_of_pos_right _ hz)) ?_ hn he
    have h1 := Nat.mul_le_mul_right (p^a) hw
    have h2 := Nat.le_mul_of_pos_right (200*L-100) hz
    have h3' : 200*L-100+100=200*L := by omega
    linarith only [h1,h2,grow,h3',congrArg (fun x => x*p^a) h3']

#print axioms pairedFringe
end Internal470
