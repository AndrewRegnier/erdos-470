import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Tactic.Linarith

namespace OddWeird

/-- A sum formed by taking each list entry at most once. -/
inductive Attains : List Nat → Nat → Prop where
  | empty : Attains [] 0
  | skip {xs s} (w : Nat) : Attains xs s → Attains (w :: xs) s
  | take {xs s} (w : Nat) : Attains xs s → Attains (w :: xs) (w + s)

theorem complement {xs : List Nat} {s : Nat} (h : Attains xs s) :
    ∃ t, Attains xs t ∧ s + t = xs.sum := by
  induction h with
  | empty => exact ⟨0, .empty, rfl⟩
  | skip w _ ih =>
    obtain ⟨t, ht, he⟩ := ih
    exact ⟨w + t, .take w ht, by simp only [List.sum_cons]; omega⟩
  | take w _ ih =>
    obtain ⟨t, ht, he⟩ := ih
    exact ⟨t, .skip w ht, by simp only [List.sum_cons]; omega⟩

def Covers (xs : List Nat) (low : Nat) : Prop :=
  ∀ x, low ≤ x → x + low ≤ xs.sum → Attains xs x

theorem extendInterval {xs : List Nat} {low w : Nat}
    (h : Covers xs low) (hw : w + 2 * low ≤ xs.sum + 1) :
    Covers (w :: xs) low := by
  intro x hlo hhi
  simp only [List.sum_cons] at hhi
  by_cases hleft : x + low ≤ xs.sum
  · exact .skip w (h x hlo hleft)
  · have hrepr := h (x-w) (by omega) (by omega)
    have he : w + (x-w) = x := by omega
    exact he ▸ Attains.take w hrepr

/-- The weights are supplied in insertion order. -/
def CanInsert (low : Nat) : Nat → List Nat → Prop
  | _, [] => True
  | total, w :: ws =>
      w + 2 * low ≤ total + 1 ∧ CanInsert low (w + total) ws

theorem extendMany {xs : List Nat} {low : Nat} (h : Covers xs low)
    (ws : List Nat) (hw : CanInsert low xs.sum ws) :
    Covers (ws.reverse ++ xs) low := by
  induction ws generalizing xs with
  | nil => simpa using h
  | cons w ws ih =>
    obtain ⟨hfirst, hrest⟩ := hw
    have hg := ih (xs := w :: xs) (extendInterval h hfirst) (by simpa using hrest)
    simpa [List.reverse_cons, List.append_assoc] using hg

/-- Applied to the list of proper divisors, the represented excess has a
complement summing to the original number. -/
theorem targetOfExcess {xs : List Nat} {n e low : Nat}
    (total : xs.sum = n + e) (h : Covers xs low) (he : low ≤ e)
    (hn : low ≤ n) : Attains xs n := by
  obtain ⟨t, ht, hsum⟩ := complement (h e he (by omega))
  have heq : t = n := by omega
  exact heq ▸ ht

theorem finsetOfAttains {xs : List Nat} {n : Nat} (h : Attains xs n)
    (hd : xs.Nodup) : ∃ t : Finset Nat, (∀ d ∈ t, d ∈ xs) ∧ ∑ d ∈ t, d = n := by
  induction h with
  | empty => exact ⟨∅, by simp, by simp⟩
  | skip w _ ih =>
    obtain ⟨t, hsub, hsum⟩ := ih (List.nodup_cons.mp hd).2
    exact ⟨t, fun d h => List.mem_cons_of_mem _ (hsub d h), hsum⟩
  | take w _ ih =>
    obtain ⟨hnmem, htail⟩ := List.nodup_cons.mp hd
    obtain ⟨t, hsub, hsum⟩ := ih htail
    have hw : w ∉ t := fun h => hnmem (hsub _ h)
    refine ⟨insert w t, ?_, ?_⟩
    · intro d h
      rcases Finset.mem_insert.mp h with rfl | h
      · exact List.mem_cons_self
      · exact List.mem_cons_of_mem _ (hsub d h)
    · rw [Finset.sum_insert hw, hsum]

theorem notWeirdOfInterval {xs : List Nat} {n e low : Nat}
    (hn : 0 < n) (hd : xs.Nodup) (hdiv : ∀ d ∈ xs, d ∈ n.properDivisors)
    (total : xs.sum = n + e) (h : Covers xs low) (he : low ≤ e)
    (hlo : low ≤ n) : ¬ n.Weird := by
  obtain ⟨t, ht, hsum⟩ := finsetOfAttains (targetOfExcess total h he hlo) hd
  exact fun hw => hw.2 ⟨hn, t, fun d h => hdiv d (ht d h), hsum⟩

/-- In a primitive candidate mp with m deficient and p larger than m,
the small excess must lie in the few uncovered positions between
the two intervals furnished by m's proper divisors and by adding m. -/
theorem gapForLargePrime {xs : List Nat} {m p t s e : Nat}
    (hp : m < p) (hm : 0 < m) (ht : t < m) (hlow : 3 ≤ e)
    (hs : s = m + t) (hdef : 1 ≤ m - t)
    (hformula : e + (m-t)*p = s)
    (hcover : Covers xs 3) (htotal : xs.sum = t) (hd : xs.Nodup)
    (hproper : ∀ d ∈ xs, d ∈ m.properDivisors)
    (hmp : ∑ d ∈ (m*p).properDivisors, d = m*p + e)
    (hw : (m*p).Weird) : t - 2 ≤ e ∧ e ≤ m + 2 := by
  have hpD : p ≤ (m-t)*p := by simpa using Nat.mul_le_mul_right p hdef
  have hupper : e < t := by omega
  by_contra! h
  have hmid : e + 3 ≤ xs.sum := by omega
  obtain ⟨z, hz, hsum⟩ := finsetOfAttains (hcover e hlow hmid) hd
  have hsub : z ⊆ (m*p).properDivisors := by
    intro a ha
    obtain ⟨ha1, ha2⟩ := Nat.mem_properDivisors.mp (hproper a (hz a ha))
    have hmle : m ≤ m*p := by
      have := Nat.mul_le_mul_left m (show 1 ≤ p by omega)
      simpa using this
    exact Nat.mem_properDivisors.mpr ⟨ha1.trans (dvd_mul_right m p), by omega⟩
  have hc := Finset.sum_sdiff (f := fun x : Nat => x) hsub
  exact hw.2 ⟨Nat.mul_pos hm (by omega), (m*p).properDivisors \ z,
    Finset.sdiff_subset, by omega⟩

/-- Whenever successive translates of an interval touch or overlap,
every integer between the first and last endpoints has a decomposition. -/
theorem intervalPlusMultiple {lo hi a b q e : ℕ}
    (hab : a ≤ b) (hwidth : lo + q ≤ hi + 1)
    (hmin : lo + q*a ≤ e) (hmax : e ≤ hi + q*b) :
    ∃ i j, lo ≤ i ∧ i ≤ hi ∧ a ≤ j ∧ j ≤ b ∧ e = i + q*j := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hab
  induction k with
  | zero =>
    simp only [Nat.add_zero] at *
    exact ⟨e-q*a, a, by omega, by omega, le_rfl, le_rfl, by omega⟩
  | succ k ih =>
    by_cases h : e ≤ hi + q*(a+k)
    · obtain ⟨i,j,hi1,hi2,hj1,hj2,he⟩ := ih (by omega) h
      exact ⟨i,j,hi1,hi2,hj1,by omega,he⟩
    · have hstep : q*(a+(k+1)) = q*(a+k)+q := by rw [← Nat.add_assoc, Nat.mul_add, Nat.mul_one]
      refine ⟨e-q*(a+(k+1)), a+(k+1), ?_, ?_, by omega, le_rfl, ?_⟩ <;> omega

private theorem attainsAppend {xs ys : List ℕ} {a b : ℕ}
    (ha : Attains xs a) (hb : Attains ys b) : Attains (xs ++ ys) (a+b) := by
  induction ha with
  | empty => simpa using hb
  | skip w _ ih => exact Attains.skip w ih
  | take w _ ih => simpa [Nat.add_assoc] using Attains.take w ih

private theorem attainsScale {xs : List ℕ} {a : ℕ} (q : ℕ) (ha : Attains xs a) :
    Attains (xs.map (q * ·)) (q*a) := by
  induction ha with
  | empty => simpa using Attains.empty
  | skip w _ ih => exact Attains.skip (q*w) ih
  | take w _ ih => simpa [Nat.mul_add] using Attains.take (q*w) ih

/-- Two disjoint layers of divisors realize every intermediate sum when the
lower layer covers a sufficiently long interval. -/
theorem attainsInTwoLayers {xs ys : List ℕ} {lo hi a b q e : ℕ}
    (hc : ∀ i, lo ≤ i → i ≤ hi → Attains xs i)
    (ht : ∀ j, a ≤ j → j ≤ b → Attains ys j)
    (hab : a ≤ b) (hwidth : lo + q ≤ hi + 1)
    (hmin : lo + q*a ≤ e) (hmax : e ≤ hi + q*b) :
    Attains (xs ++ ys.map (q * ·)) e := by
  obtain ⟨i,j,hi1,hi2,hj1,hj2,rfl⟩ := intervalPlusMultiple hab hwidth hmin hmax
  exact attainsAppend (hc i hi1 hi2) (attainsScale q (ht j hj1 hj2))

/-- Every integer in the interval has a divisor between half its size
and its size. -/
def HasDivisorInHalves (m a b : ℕ) : Prop :=
  ∀ x, a ≤ x → x ≤ b → ∃ d, d ∣ m ∧ d ≤ x ∧ x < 2*d

/-- An overlapping translated divisor interval extends when a prime
is multiplied in, even when the prime already divides the starting integer. -/
theorem extendDivisorInHalves {m p a b : ℕ} (hp : 0 < p)
    (overlap : p*a ≤ b+1) (h : HasDivisorInHalves m a b) :
    HasDivisorInHalves (p*m) a (p*b) := by
  intro x hx hx'
  by_cases small : x ≤ b
  · obtain ⟨d,hd,hlo,hhi⟩ := h x hx small
    exact ⟨d,hd.trans (dvd_mul_left m p),hlo,hhi⟩
  · have hax : p*a ≤ x := by omega
    have hlo : a ≤ x/p := (Nat.le_div_iff_mul_le hp).2 (by simpa [Nat.mul_comm] using hax)
    have hhi : x/p ≤ b := Nat.div_le_of_le_mul (by simpa [Nat.mul_comm] using hx')
    obtain ⟨d,hd,hdlo,hdhi⟩ := h (x/p) hlo hhi
    refine ⟨p*d, Nat.mul_dvd_mul_left p hd, ?_, ?_⟩
    · have := (Nat.le_div_iff_mul_le hp).1 hdlo
      simpa [Nat.mul_comm] using this
    · have hxlt := (Nat.div_lt_iff_lt_mul hp).1 hdhi
      simpa [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using hxlt

/-- A covered interval with width at least twice the last inserted
weight persists along a list whose consecutive ratios are at most two. -/
theorem insertUpToDouble {c last total : ℕ} (h : 2*last+2*c ≤ total+1)
    (xs : List ℕ) (hstep : (last :: xs).IsChain (fun a b => b ≤ 2*a)) :
    CanInsert c total xs := by
  induction xs generalizing last total with
  | nil => trivial
  | cons w ws ih =>
    obtain ⟨hw,ht⟩ := List.isChain_cons_cons.mp hstep
    have hfit : w + 2*c ≤ total+1 := by omega
    exact ⟨hfit,ih (last := w) (by omega) ht⟩

/-- Every multiple of the stride up to the total is a proper-divisor subset sum. -/
def CoversProperMultiples (m stride : ℕ) : Prop :=
  ∀ i, stride * i ≤ ∑ d ∈ m.properDivisors, d →
    ∃ t ⊆ m.properDivisors, ∑ d ∈ t, d = stride * i

/-- Coverage at a common divisor of the base and its divisor sum suffices
for every abundant extension by a fresh prime. -/
theorem pseudoperfectFreshPrimeOfCoversProperMultiples {m p g : ℕ}
    (hp : p.Prime) (hc : m.Coprime p) (hgp : 0 < g)
    (hgm : g ∣ m) (hgs : g ∣ ∑ d ∈ m.divisors, d)
    (hdef : m.Deficient) (hab : (m * p).Abundant)
    (hcover : CoversProperMultiples m g) : (m * p).Pseudoperfect := by
  let s := ∑ d ∈ m.properDivisors, d
  let d := m - s
  let e := (∑ x ∈ (m * p).properDivisors, x) - m * p
  change s < m at hdef
  have hm : 0 < m := by omega
  have hd : 0 < d := by dsimp [d]; omega
  have hms : m = s + d := by dsimp [d]; omega
  have hexcess : ∑ x ∈ (m * p).properDivisors, x = m * p + e := by
    unfold Nat.Abundant at hab
    dsimp [e]
    omega
  have hσp : ∑ x ∈ p.divisors, x = 1 + p := by
    rw [hp.divisors, Finset.sum_insert (by simpa using hp.ne_one.symm), Finset.sum_singleton]
  have htotal : (s + m) * (1 + p) = m * p + e + m * p := by
    calc
      _ = ∑ x ∈ (m * p).divisors, x := by
        rw [hc.sum_divisors_mul, hσp, Nat.sum_divisors_eq_sum_properDivisors_add_self]
      _ = _ := by rw [Nat.sum_divisors_eq_sum_properDivisors_add_self, hexcess]
  have hformula : e + (p - 1) * d = 2 * s := by
    rw [hms] at htotal
    have hp1 : p - 1 + 1 = p := Nat.sub_add_cancel hp.one_lt.le
    have hpd := congrArg (· * d) hp1
    nlinarith only [htotal, hpd]
  have hgs' : g ∣ s := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at hgs
    have heq : s = (s + m) - m := by omega
    rw [heq]
    exact Nat.dvd_sub hgs hgm
  obtain ⟨b, hb⟩ := hgs'
  obtain ⟨c, hdc⟩ := Nat.dvd_sub hgm (show g ∣ s from ⟨b, hb⟩)
  change d = g * c at hdc
  have hcpos : 0 < c := by
    by_contra! hz
    have : c = 0 := by omega
    simp [this] at hdc
    omega
  have hge : g ∣ e := by
    have heq : e = 2 * s - (p - 1) * d := by omega
    rw [heq]
    exact Nat.dvd_sub (dvd_mul_of_dvd_right ⟨b, hb⟩ 2)
      (dvd_mul_of_dvd_right ⟨c, hdc⟩ (p - 1))
  obtain ⟨k, hk⟩ := hge
  have hscaled : k + (p - 1) * c = 2 * b := by
    apply Nat.eq_of_mul_eq_mul_left hgp
    simpa only [hb, hk, hdc, mul_add, mul_left_comm] using hformula
  obtain ⟨i, j, hib, hjb, hsplit⟩ : ∃ i j, i ≤ b ∧ j ≤ b ∧ k = i + p * j := by
    by_cases hsmall : k ≤ b
    · exact ⟨k, 0, hsmall, Nat.zero_le _, by simp⟩
    · have hfit : p ≤ b + 1 := by
        have hmul : p - 1 ≤ (p - 1) * c := by
          simpa using Nat.mul_le_mul_left (p - 1) (show 1 ≤ c by omega)
        omega
      have htop : k ≤ b + p * b := by
        have hmul : b ≤ p * b := by
          simpa using Nat.mul_le_mul_right b hp.one_lt.le
        omega
      obtain ⟨i, j, _, hib, _, hjb, hsplit⟩ :=
        intervalPlusMultiple (a := 0) (lo := 0) (Nat.zero_le b)
          (by simpa using hfit) (by simp) htop
      exact ⟨i, j, hib, hjb, hsplit⟩
  obtain ⟨a, ha, hsum_a⟩ := hcover i (by
    change g * i ≤ s
    rw [hb]
    exact Nat.mul_le_mul_left g hib)
  obtain ⟨b', hb', hsum_b⟩ := hcover j (by
    change g * j ≤ s
    rw [hb]
    exact Nat.mul_le_mul_left g hjb)
  have hsub_a : a ⊆ (m * p).properDivisors := by
    intro x hx
    obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp (ha hx)
    exact Nat.mem_properDivisors.mpr ⟨hdvd.trans (dvd_mul_right m p),
      hlt.trans_le (by simpa using Nat.mul_le_mul_left m hp.one_lt.le)⟩
  have hsub_b : b'.image (p * ·) ⊆ (m * p).properDivisors := by
    intro x hx
    obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp (hb' hy)
    rw [mul_comm m p]
    exact Nat.mem_properDivisors.mpr
      ⟨Nat.mul_dvd_mul_left p hdvd, Nat.mul_lt_mul_of_pos_left hlt hp.pos⟩
  have hdis : Disjoint a (b'.image (p * ·)) := by
    rw [Finset.disjoint_left]
    intro x hx hpx
    obtain ⟨y, _, rfl⟩ := Finset.mem_image.mp hpx
    have hdiv := (Nat.mem_properDivisors.mp (ha hx)).1
    exact (hp.coprime_iff_not_dvd.mp hc.symm) ((dvd_mul_right p y).trans hdiv)
  have hsub : a ∪ b'.image (p * ·) ⊆ (m * p).properDivisors :=
    Finset.union_subset hsub_a hsub_b
  have hsum : ∑ x ∈ a ∪ b'.image (p * ·), x = e := by
    rw [Finset.sum_union hdis, Finset.sum_image (fun _ _ _ _ h => Nat.eq_of_mul_eq_mul_left hp.pos h),
      ← Finset.mul_sum, hsum_a, hsum_b, hk, hsplit, mul_add, mul_left_comm p g]
  refine ⟨Nat.mul_pos hm hp.pos, (m * p).properDivisors \ (a ∪ b'.image (p * ·)),
    Finset.sdiff_subset, ?_⟩
  have hz := Finset.sum_sdiff (f := fun x : ℕ => x) hsub
  omega

/-- A weird fresh-prime extension has a missing multiple of the base's
gcd with its divisor sum. -/
theorem missingProperMultipleOfWeirdFreshPrime {m p : ℕ} (hp : p.Prime)
    (hc : m.Coprime p) (hdef : m.Deficient) (hw : (m * p).Weird) :
    let g := Nat.gcd m (∑ d ∈ m.divisors, d)
    ∃ i, g * i ≤ ∑ d ∈ m.properDivisors, d ∧
      ¬ ∃ t ⊆ m.properDivisors, ∑ d ∈ t, d = g * i := by
  intro g
  by_contra! h
  have hm : 0 < m := Nat.pos_of_ne_zero (by
    rintro rfl
    simp [Nat.Deficient] at hdef)
  exact hw.2 (pseudoperfectFreshPrimeOfCoversProperMultiples hp hc
    (Nat.gcd_pos_of_pos_left _ hm) (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)
    hdef hw.1 h)

end OddWeird
