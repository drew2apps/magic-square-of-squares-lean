import LeanRank.RankZeroTwist
import LeanRank.EulerCrit
import LeanRank.E1RankGlue

/-!
# 2-isogeny descent certificates over `ℚ` for `y² = x(x² + ax + b)`

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proof of
`NoMSS719.lean`, on which the census counts (719,161) and (440,279) as closed (`docs/DECISIONS.md`).

`E1RankGlue.cover` reduces `rank (Wc a b)(ℚ) = 0` to two descent statements, `DescentW a b` (every
affine point with `x ≠ 0` has `x` or `b/x` a square) and `DescentW' a b` (the same on the isogenous
curve).  Here they are proved from certificates:
* `descent_isog`: a rational point with `x ≠ 0` has `x·e² = d·u²` with `d` a signed product of primes
  of `S ⊇ primes(b)`, `u, e` coprime, and `d(d²u⁴ + adu²e² + be⁴)` a square; with `d ∣ b` the quartic
  `d u⁴ + a u²e² + (b/d)e⁴` is a square (`qv_sq_of`).
* Local tests (`ITest`): residues modulo a prime power (`iexcl`), and two tests read with Euler's
  criterion (`euler_of_sq`, from Fermat's little theorem): `eulD p` (`p ∥ a² − 4b`, `p ∤ 2d`: `d`
  must be a residue mod `p`) and `eulV p` (`p ∥ d`, `p ∥ b/d`, `p ∤ a`: `a` must be a residue mod `p`),
  each by a valuation argument (`eulD_sound`, `eulV_sound`).
* `ICert.check` (evaluated by the kernel, class by class) and `descentW_of`.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen
open LeanRank.RankZero (int_sq_of_rat_sq)
open MagicSquareOfSquares.E1Rank (DescentW)
open LeanRank.EulerCrit (intCop euler_of_sq)

namespace LeanRank.RankZeroIsog

/-! ### 1. The descent -/

/-- **Descent** on `y² = x(x² + ax + b)` over `ℚ`. -/
theorem descent_isog {a b : ℤ} (S : List ℕ) (hS : ∀ p ∈ S, p.Prime)
    (hd : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ b → p ∈ S) {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + a * x + b)) (hx0 : x ≠ 0) :
    ∃ e u d : ℤ, d ∈ classesOf S ∧ e ≠ 0 ∧ u ≠ 0 ∧ d ≠ 0 ∧ x * (e : ℚ) ^ 2 = d * u ^ 2 ∧
      IsCoprime u e ∧ ∃ M : ℤ, M ^ 2 = d * (d ^ 2 * u ^ 4 + a * d * u ^ 2 * e ^ 2 + b * e ^ 4) := by
  obtain ⟨n, q, hq0, hxq, hcop⟩ : ∃ n q : ℤ, 0 < q ∧ x * q = n ∧ IsCoprime n q :=
    ⟨x.num, x.den, by exact_mod_cast x.den_pos, by exact_mod_cast Rat.mul_den_eq_num x,
      Int.isCoprime_iff_gcd_eq_one.mpr x.reduced⟩
  obtain ⟨Y, hY⟩ : ∃ Y : ℤ, Y ^ 2 = q * (n * (n ^ 2 + a * n * q + b * q ^ 2)) := by
    apply int_sq_of_rat_sq (r := y * q ^ 2)
    push_cast
    linear_combination (q : ℚ) ^ 4 * h + (q : ℚ) * ((x * q) ^ 2 + x * q * n + n ^ 2 +
      a * q * (x * q + n) + b * q ^ 2) * hxq
  obtain ⟨u₀, v₀, huv⟩ := hcop
  have hcop2 : IsCoprime q (n * (n ^ 2 + a * n * q + b * q ^ 2)) := by
    have c1 : IsCoprime q n := ⟨v₀, u₀, by linear_combination huv⟩
    have c2 : IsCoprime q (n ^ 2 + a * n * q + b * q ^ 2) :=
      ⟨2 * v₀ - v₀ ^ 2 * q - u₀ ^ 2 * (a * n + b * q), u₀ ^ 2, by
        linear_combination (u₀ * n - v₀ * q + 1) * huv⟩
    exact c1.mul_right c2
  obtain ⟨e, he⟩ := Int.sq_of_gcd_eq_one (Int.isCoprime_iff_gcd_eq_one.mp hcop2) hY.symm
  have hqe : q = e ^ 2 := by
    rcases he with he | he
    · exact he
    · nlinarith [sq_nonneg e]
  have he0 : e ≠ 0 := by rintro rfl; rw [hqe] at hq0; norm_num at hq0
  have hne : IsCoprime n e := ⟨u₀, v₀ * e, by rw [hqe] at huv; linear_combination huv⟩
  have hxe : x * (e : ℚ) ^ 2 = n := by rw [← hxq, hqe]; push_cast; ring
  obtain ⟨Z, hZ⟩ : ∃ Z : ℤ, Z ^ 2 = n * (n ^ 2 + a * n * e ^ 2 + b * e ^ 4) := by
    apply int_sq_of_rat_sq (r := y * e ^ 3)
    push_cast
    linear_combination (e : ℚ) ^ 6 * h + ((x * e ^ 2) ^ 2 + x * e ^ 2 * n + n ^ 2 +
      a * e ^ 2 * (x * e ^ 2 + n) + b * (e : ℚ) ^ 4) * hxe
  have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he0
  have hn0 : n ≠ 0 := by
    intro h0
    have : x * (e : ℚ) ^ 2 = 0 := by rw [hxe, h0]; simp
    rcases mul_eq_zero.mp this with h1 | h1
    · exact hx0 h1
    · exact heQ (pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h1)
  have hpe : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ n → ¬ (p : ℤ) ∣ e := by
    intro p hp hpn hpe'
    have h1 : (p : ℤ) ∣ 1 := (hne.isUnit_of_dvd' hpn hpe').dvd
    have h1' : p ∣ 1 := by exact_mod_cast h1
    exact hp.one_lt.ne' (Nat.dvd_one.mp h1')
  obtain ⟨d, u, hdm, hnu⟩ := split_gen S hS (G := n ^ 2 + a * n * e ^ 2 + b * e ^ 4) hn0
    hZ.symm (by
      intro p hp hpn hpG
      have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
      apply hd p hp
      have h4 : (p : ℤ) ∣ b * e ^ 4 := by
        have := dvd_sub hpG (Dvd.dvd.mul_right hpn (n + a * e ^ 2))
        convert this using 1; ring
      rcases hpZ.dvd_or_dvd h4 with h5 | h5
      · exact h5
      · exact absurd (hpZ.dvd_of_dvd_pow h5) (hpe p hp hpn))
  have hu0 : u ≠ 0 := by rintro rfl; apply hn0; rw [hnu]; ring
  have hd0 : d ≠ 0 := by rintro rfl; apply hn0; rw [hnu]; ring
  have hue : IsCoprime u e := by
    rw [hnu, sq] at hne
    exact hne.of_mul_left_right.of_mul_left_left
  obtain ⟨M, hM⟩ : ∃ M : ℤ, M ^ 2 = d * (d ^ 2 * u ^ 4 + a * d * u ^ 2 * e ^ 2 + b * e ^ 4) := by
    apply int_sq_of_rat_sq (r := (Z : ℚ) / u)
    have hint : Z ^ 2 = d * (d ^ 2 * u ^ 4 + a * d * u ^ 2 * e ^ 2 + b * e ^ 4) * u ^ 2 := by
      rw [hZ, hnu]; ring
    have huQ : (u : ℚ) ≠ 0 := by exact_mod_cast hu0
    rw [div_pow, div_eq_iff (pow_ne_zero 2 huQ)]
    exact_mod_cast hint
  refine ⟨e, u, d, hdm, he0, hu0, hd0, ?_, hue, M, hM⟩
  rw [hxe, hnu]; push_cast; ring

/-- The quartic of the class `d`: `d u⁴ + a u²e² + B e⁴` (`B = b/d`). -/
def qv (a B d u e : ℤ) : ℤ := d * (u ^ 2 * u ^ 2) + a * (u ^ 2 * e ^ 2) + B * (e ^ 2 * e ^ 2)

theorem qv_sq_of {a b d u e M : ℤ} (hdb : b = d * (b / d)) (hd0 : d ≠ 0)
    (hM : M ^ 2 = d * (d ^ 2 * u ^ 4 + a * d * u ^ 2 * e ^ 2 + b * e ^ 4)) :
    ∃ N : ℤ, N ^ 2 = qv a (b / d) d u e := by
  apply int_sq_of_rat_sq (r := (M : ℚ) / d)
  have hint : M ^ 2 = qv a (b / d) d u e * d ^ 2 := by
    unfold qv; linear_combination hM + d * e ^ 4 * hdb
  have hdQ : (d : ℚ) ≠ 0 := by exact_mod_cast hd0
  rw [div_pow, div_eq_iff (pow_ne_zero 2 hdQ)]
  exact_mod_cast hint

/-! ### 2. Local tests -/

/-- Excluded modulo `M` (a power of `p`; `L` the squares modulo `M`). -/
def iexcl (a B d p M : ℤ) (L : List ℤ) : Bool :=
  !(L.any fun s => L.any fun q => !(s % p == 0 && q % p == 0) &&
    L.any fun r => (d * (s * s) + a * (s * q) + B * (q * q) - r) % M == 0)

theorem iexcl_eq_false {a B d p : ℤ} {M : ℕ} {L : List ℤ} (hM : 0 < M) (hp : Prime p)
    (hpM : p ∣ (M : ℤ)) (hL : ∀ k : ℕ, k < M → ((k : ℤ) * k) % (M : ℤ) ∈ L) {u e N : ℤ}
    (hcop : IsCoprime u e) (hN : N ^ 2 = qv a B d u e) : iexcl a B d p M L = false := by
  have sqm : ∀ z : ℤ, z ^ 2 % (M : ℤ) ∈ L := sq_mem_of_table hM hL
  have md : ∀ z : ℤ, z ^ 2 % (M : ℤ) ≡ z ^ 2 [ZMOD (M : ℤ)] := fun z => Int.mod_modEq _ _
  have hprim : (!((u ^ 2 % (M : ℤ)) % p == 0 && (e ^ 2 % (M : ℤ)) % p == 0)) = true := by
    rw [Bool.not_eq_true', Bool.and_eq_false_iff]
    by_contra hc
    simp only [not_or, Bool.not_eq_false, beq_iff_eq] at hc
    have m1 : (u ^ 2 % (M : ℤ)) % p = u ^ 2 % p := (md u).of_dvd hpM
    have m2 : (e ^ 2 % (M : ℤ)) % p = e ^ 2 % p := (md e).of_dvd hpM
    have hu : p ∣ u := hp.dvd_of_dvd_pow (Int.dvd_of_emod_eq_zero (m1 ▸ hc.1))
    have he : p ∣ e := hp.dvd_of_dvd_pow (Int.dvd_of_emod_eq_zero (m2 ▸ hc.2))
    exact hp.not_isUnit (hcop.isUnit_of_dvd' hu he)
  have key : (d * ((u ^ 2 % (M : ℤ)) * (u ^ 2 % (M : ℤ))) + a * ((u ^ 2 % (M : ℤ)) *
      (e ^ 2 % (M : ℤ))) + B * ((e ^ 2 % (M : ℤ)) * (e ^ 2 % (M : ℤ))) - N ^ 2 % (M : ℤ)) %
      (M : ℤ) = 0 := by
    have := (((((md u).mul (md u)).mul_left d).add (((md u).mul (md e)).mul_left a)).add
      (((md e).mul (md e)).mul_left B)).sub (md N)
    have h0 : d * (u ^ 2 * u ^ 2) + a * (u ^ 2 * e ^ 2) + B * (e ^ 2 * e ^ 2) - N ^ 2 = 0 := by
      rw [hN]; unfold qv; ring
    rw [h0] at this
    exact this
  have hany : (L.any fun s => L.any fun q => !(s % p == 0 && q % p == 0) &&
      L.any fun r => (d * (s * s) + a * (s * q) + B * (q * q) - r) % (M : ℤ) == 0) = true := by
    refine List.any_eq_true.mpr ⟨_, sqm u, List.any_eq_true.mpr ⟨_, sqm e, ?_⟩⟩
    rw [Bool.and_eq_true]
    exact ⟨hprim, List.any_eq_true.mpr ⟨_, sqm N, by rw [beq_iff_eq]; exact key⟩⟩
  unfold iexcl
  rw [hany]
  rfl

/-- `eulD`: `p ∥ a² − 4b` and `p ∤ 2d` force `d` to be a residue modulo `p`. -/
theorem eulD_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {a b d u e N : ℤ}
    (hdb : b = d * (b / d)) (hcop : IsCoprime u e) (hN : N ^ 2 = qv a (b / d) d u e)
    (h1 : (p : ℤ) ∣ a * a - 4 * b) (h2 : ¬ (p : ℤ) * p ∣ a * a - 4 * b) (h3 : ¬ (p : ℤ) ∣ 2 * d) :
    (d % (p : ℤ)) ^ ((p - 1) / 2) % (p : ℤ) = 1 := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  obtain ⟨W, hW⟩ : ∃ W : ℤ, W = 2 * d * u ^ 2 + a * e ^ 2 := ⟨_, rfl⟩
  have hid : 4 * d * N ^ 2 = W ^ 2 - (a * a - 4 * b) * e ^ 4 := by
    rw [hN, hW]; unfold qv; linear_combination (-4 * e ^ 4) * hdb
  have h4d : ¬ (p : ℤ) ∣ 4 * d := by
    intro h
    rw [show (4 : ℤ) * d = 2 * (2 * d) by ring] at h
    rcases hP.dvd_or_dvd h with h' | h'
    · exact h3 (Dvd.dvd.mul_right h' d)
    · exact h3 h'
  have hN' : ¬ (p : ℤ) ∣ N := by
    intro hpN
    have hpW : (p : ℤ) ∣ W := by
      apply hP.dvd_of_dvd_pow (n := 2)
      have : (p : ℤ) ∣ 4 * d * N ^ 2 + (a * a - 4 * b) * e ^ 4 :=
        dvd_add (Dvd.dvd.mul_left (dvd_pow hpN two_ne_zero) _) (Dvd.dvd.mul_right h1 _)
      have e1 : W ^ 2 = 4 * d * N ^ 2 + (a * a - 4 * b) * e ^ 4 := by linear_combination -hid
      rw [e1]; exact this
    by_cases hpe : (p : ℤ) ∣ e
    · have : (p : ℤ) ∣ 2 * d * u ^ 2 := by
        have h5 := dvd_sub hpW (Dvd.dvd.mul_left (dvd_pow hpe two_ne_zero) a)
        have e2 : W - a * e ^ 2 = 2 * d * u ^ 2 := by rw [hW]; ring
        rwa [e2] at h5
      rcases hP.dvd_or_dvd this with h' | h'
      · exact h3 h'
      · exact hP.not_isUnit (hcop.isUnit_of_dvd' (hP.dvd_of_dvd_pow h') hpe)
    · apply h2
      have hp2W : (p : ℤ) * p ∣ W ^ 2 := by rw [sq]; exact mul_dvd_mul hpW hpW
      have hp2N : (p : ℤ) * p ∣ 4 * d * N ^ 2 := by
        rw [sq]; exact Dvd.dvd.mul_left (mul_dvd_mul hpN hpN) _
      have hdiv : (p : ℤ) * p ∣ (a * a - 4 * b) * e ^ 4 := by
        have h5 := dvd_sub hp2W hp2N
        have e3 : W ^ 2 - 4 * d * N ^ 2 = (a * a - 4 * b) * e ^ 4 := by linear_combination -hid
        rwa [e3] at h5
      have hc1 : IsCoprime (p : ℤ) e := (intCop hp hpe).symm
      have hc : IsCoprime ((p : ℤ) * p) (e ^ 4) := (hc1.mul_left hc1).pow_right
      exact hc.dvd_of_dvd_mul_right hdiv
  have hWp : ¬ (p : ℤ) ∣ W := by
    intro hpW
    have : (p : ℤ) ∣ 4 * d * N ^ 2 := by
      rw [hid]; exact dvd_sub (dvd_pow hpW two_ne_zero) (Dvd.dvd.mul_right h1 _)
    rcases hP.dvd_or_dvd this with h' | h'
    · exact h4d h'
    · exact hN' (hP.dvd_of_dvd_pow h')
  refine euler_of_sq hp hp2 (w := 2 * N) (m := W) ?_ hWp
  apply Int.modEq_iff_dvd.mpr
  have e4 : W ^ 2 - d * (2 * N) ^ 2 = (a * a - 4 * b) * e ^ 4 := by linear_combination -hid
  rw [e4]
  exact Dvd.dvd.mul_right h1 _

/-- `eulV`: `p ∥ d`, `p ∥ b/d` and `p ∤ a` force `a` to be a residue modulo `p`. -/
theorem eulV_sound {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {a B d u e N : ℤ}
    (hcop : IsCoprime u e) (hN : N ^ 2 = qv a B d u e)
    (h1 : (p : ℤ) ∣ d) (h2 : ¬ (p : ℤ) * p ∣ d) (h3 : (p : ℤ) ∣ B) (h4 : ¬ (p : ℤ) * p ∣ B)
    (h5 : ¬ (p : ℤ) ∣ a) : (a % (p : ℤ)) ^ ((p - 1) / 2) % (p : ℤ) = 1 := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hNq : N ^ 2 = d * (u ^ 2 * u ^ 2) + a * (u ^ 2 * e ^ 2) + B * (e ^ 2 * e ^ 2) := hN
  have cop : ∀ v : ℤ, ¬ (p : ℤ) ∣ v → IsCoprime ((p : ℤ) * p) (v ^ 2 * v ^ 2) := fun v hv => by
    have hc1 : IsCoprime (p : ℤ) v := (intCop hp hv).symm
    have hc2 : IsCoprime ((p : ℤ) * p) v := hc1.mul_left hc1
    exact hc2.pow_right.mul_right hc2.pow_right
  have hpu : ¬ (p : ℤ) ∣ u := by
    intro hpu
    have hpe : ¬ (p : ℤ) ∣ e := fun hpe => hP.not_isUnit (hcop.isUnit_of_dvd' hpu hpe)
    obtain ⟨u₁, rfl⟩ := hpu
    have hpN : (p : ℤ) ∣ N := by
      apply hP.dvd_of_dvd_pow (n := 2)
      rw [hNq]
      exact dvd_add (dvd_add (Dvd.dvd.mul_right h1 _)
        (Dvd.dvd.mul_left ⟨(p : ℤ) * u₁ ^ 2 * e ^ 2, by ring⟩ _)) (Dvd.dvd.mul_right h3 _)
    obtain ⟨N₁, rfl⟩ := hpN
    apply h4
    have : (p : ℤ) * p ∣ B * (e ^ 2 * e ^ 2) :=
      ⟨N₁ ^ 2 - (d * ((p : ℤ) * u₁ ^ 2 * ((p : ℤ) * u₁ ^ 2)) + a * (u₁ ^ 2 * e ^ 2)), by
        linear_combination -hNq⟩
    exact (cop e hpe).dvd_of_dvd_mul_right this
  have hpe : ¬ (p : ℤ) ∣ e := by
    intro hpe
    obtain ⟨e₁, rfl⟩ := hpe
    have hpN : (p : ℤ) ∣ N := by
      apply hP.dvd_of_dvd_pow (n := 2)
      rw [hNq]
      exact dvd_add (dvd_add (Dvd.dvd.mul_right h1 _)
        (Dvd.dvd.mul_left ⟨u ^ 2 * ((p : ℤ) * e₁ ^ 2), by ring⟩ _)) (Dvd.dvd.mul_right h3 _)
    obtain ⟨N₁, rfl⟩ := hpN
    apply h2
    have : (p : ℤ) * p ∣ d * (u ^ 2 * u ^ 2) :=
      ⟨N₁ ^ 2 - (a * (u ^ 2 * e₁ ^ 2) + B * ((p : ℤ) * e₁ ^ 2 * ((p : ℤ) * e₁ ^ 2))), by
        linear_combination -hNq⟩
    exact (cop u hpu).dvd_of_dvd_mul_right this
  have hpN : ¬ (p : ℤ) ∣ N := by
    intro hpN
    have : (p : ℤ) ∣ a * (u * e) ^ 2 := by
      have h0 : a * (u * e) ^ 2 = N ^ 2 - d * (u ^ 2 * u ^ 2) - B * (e ^ 2 * e ^ 2) := by
        rw [hNq]; ring
      rw [h0]
      exact dvd_sub (dvd_sub (dvd_pow hpN two_ne_zero) (Dvd.dvd.mul_right h1 _))
        (Dvd.dvd.mul_right h3 _)
    rcases hP.dvd_or_dvd this with h' | h'
    · exact h5 h'
    · rcases hP.dvd_or_dvd (hP.dvd_of_dvd_pow h') with h'' | h''
      · exact hpu h''
      · exact hpe h''
  refine euler_of_sq hp hp2 (w := u * e) (m := N) ?_ hpN
  apply Int.ModEq.symm
  apply Int.modEq_iff_dvd.mpr
  have h0 : a * (u * e) ^ 2 - N ^ 2 = -(d * (u ^ 2 * u ^ 2) + B * (e ^ 2 * e ^ 2)) := by
    rw [hNq]; ring
  rw [h0]
  exact (dvd_neg).mpr (dvd_add (Dvd.dvd.mul_right h1 _) (Dvd.dvd.mul_right h3 _))

/-! ### 3. Certificates -/

/-- A local test for the quartic of a class. -/
inductive ITest where
  | tab (p : ℤ) (M : ℕ) (L : List ℤ)
  | eulD (p : ℕ)
  | eulV (p : ℕ)

/-- The test excludes the class `d` of `y² = x(x² + ax + b)`. -/
def ITest.excl (a b d : ℤ) : ITest → Bool
  | .tab p M L => iexcl a (b / d) d p M L
  | .eulD p => (a * a - 4 * b) % (p : ℤ) == 0 && !((a * a - 4 * b) % ((p : ℤ) * p) == 0) &&
      !((2 * d) % (p : ℤ) == 0) && !((d % (p : ℤ)) ^ ((p - 1) / 2) % (p : ℤ) == 1)
  | .eulV p => d % (p : ℤ) == 0 && !(d % ((p : ℤ) * p) == 0) && (b / d) % (p : ℤ) == 0 &&
      !((b / d) % ((p : ℤ) * p) == 0) && !(a % (p : ℤ) == 0) &&
      !((a % (p : ℤ)) ^ ((p - 1) / 2) % (p : ℤ) == 1)

def ITest.OK : ITest → Prop
  | .tab p M L => Prime p ∧ 0 < M ∧ p ∣ (M : ℤ) ∧ ∀ k : ℕ, k < M → ((k : ℤ) * k) % (M : ℤ) ∈ L
  | .eulD p => p.Prime ∧ p ≠ 2
  | .eulV p => p.Prime ∧ p ≠ 2

theorem ITest.excl_eq_false {a b d u e N : ℤ} {T : ITest} (hT : T.OK) (hdb : b = d * (b / d))
    (hcop : IsCoprime u e) (hN : N ^ 2 = qv a (b / d) d u e) : T.excl a b d = false := by
  cases T with
  | tab p M L =>
    dsimp only [ITest.OK] at hT
    obtain ⟨hp, hM, hpM, hL⟩ := hT
    exact iexcl_eq_false hM hp hpM hL hcop hN
  | eulD p =>
    dsimp only [ITest.OK] at hT
    obtain ⟨hp, hp2⟩ := hT
    simp only [ITest.excl, Bool.and_eq_false_iff, Bool.not_eq_false', beq_iff_eq,
      beq_eq_false_iff_ne, ne_eq]
    by_cases h1 : (a * a - 4 * b) % (p : ℤ) = 0
    · by_cases h2 : (a * a - 4 * b) % ((p : ℤ) * p) = 0
      · exact Or.inl (Or.inl (Or.inr h2))
      · by_cases h3 : (2 * d) % (p : ℤ) = 0
        · exact Or.inl (Or.inr h3)
        · exact Or.inr (eulD_sound hp hp2 hdb hcop hN (Int.dvd_of_emod_eq_zero h1)
            (fun h => h2 (Int.emod_eq_zero_of_dvd h)) (fun h => h3 (Int.emod_eq_zero_of_dvd h)))
    · exact Or.inl (Or.inl (Or.inl h1))
  | eulV p =>
    dsimp only [ITest.OK] at hT
    obtain ⟨hp, hp2⟩ := hT
    simp only [ITest.excl, Bool.and_eq_false_iff, Bool.not_eq_false', beq_iff_eq,
      beq_eq_false_iff_ne, ne_eq]
    by_cases h1 : d % (p : ℤ) = 0
    · by_cases h2 : d % ((p : ℤ) * p) = 0
      · exact Or.inl (Or.inl (Or.inl (Or.inl (Or.inr h2))))
      · by_cases h3 : (b / d) % (p : ℤ) = 0
        · by_cases h4 : (b / d) % ((p : ℤ) * p) = 0
          · exact Or.inl (Or.inl (Or.inr h4))
          · by_cases h5 : a % (p : ℤ) = 0
            · exact Or.inl (Or.inr h5)
            · exact Or.inr (eulV_sound hp hp2 hcop hN (Int.dvd_of_emod_eq_zero h1)
                (fun h => h2 (Int.emod_eq_zero_of_dvd h)) (Int.dvd_of_emod_eq_zero h3)
                (fun h => h4 (Int.emod_eq_zero_of_dvd h)) (fun h => h5 (Int.emod_eq_zero_of_dvd h)))
        · exact Or.inl (Or.inl (Or.inl (Or.inr h3)))
    · exact Or.inl (Or.inl (Or.inl (Or.inl (Or.inl h1))))

/-- A certificate: the classes `d` of `S`, the allowed ones (`good`), the tests. -/
structure ICert where
  a : ℤ
  b : ℤ
  S : List ℕ
  good : List ℤ
  tests : List ITest

def ICert.classOK (c : ICert) (d : ℤ) : Bool :=
  c.b % d == 0 && (decide (d ∈ c.good) || (decide (d < 0) && decide (c.a * c.a < 4 * c.b)) ||
    c.tests.any fun T => T.excl c.a c.b d)

/-- **The certificate check** (proved class by class with `check_of_each`). -/
def ICert.check (c : ICert) : Bool := (classesOf c.S).all c.classOK

theorem ICert.check_of_each (c : ICert) (h : ∀ d ∈ classesOf c.S, c.classOK d = true) :
    c.check = true := List.all_eq_true.mpr h

theorem ICert.good_of_check (c : ICert) (hc : c.check = true) (hT : ∀ T ∈ c.tests, T.OK)
    {d u e M : ℤ} (hd : d ∈ classesOf c.S) (he : e ≠ 0) (hd0 : d ≠ 0) (hcop : IsCoprime u e)
    (hM : M ^ 2 = d * (d ^ 2 * u ^ 4 + c.a * d * u ^ 2 * e ^ 2 + c.b * e ^ 4)) : d ∈ c.good := by
  have hok := List.all_eq_true.mp hc d hd
  simp only [ICert.classOK, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq,
    decide_eq_true_eq] at hok
  obtain ⟨hdiv, hok⟩ := hok
  have hdb : c.b = d * (c.b / d) := eq_mul_ediv_of_emod hdiv
  obtain ⟨N, hN⟩ := qv_sq_of hdb hd0 hM
  rcases hok with (hg | ⟨hneg, hab⟩) | hx
  · exact hg
  · exfalso
    have he4 : 0 < e ^ 4 := by positivity
    have hpos : 0 < d ^ 2 * u ^ 4 + c.a * d * u ^ 2 * e ^ 2 + c.b * e ^ 4 := by
      nlinarith [sq_nonneg (2 * d * u ^ 2 + c.a * e ^ 2), mul_pos (by linarith : (0 : ℤ) <
        4 * c.b - c.a * c.a) he4]
    nlinarith [sq_nonneg M]
  · exfalso
    obtain ⟨T, hTm, hTx⟩ := List.any_eq_true.mp hx
    rw [ITest.excl_eq_false (hT T hTm) hdb hcop hN] at hTx
    exact Bool.false_ne_true hTx

/-- **`DescentW` from a certificate** whose allowed classes are `1` and `g`, with `b = g·k²`. -/
theorem descentW_of (c : ICert) (hc : c.check = true) (hT : ∀ T ∈ c.tests, T.OK)
    (hS : ∀ p ∈ c.S, p.Prime) (hd : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ c.b → p ∈ c.S) {g k : ℤ}
    (hgood : ∀ d ∈ c.good, d = 1 ∨ d = g) (hk : c.b = g * k ^ 2) :
    DescentW (c.a : ℚ) (c.b : ℚ) := by
  intro x y h hx
  obtain ⟨e, u, d, hdm, he, hu, hd0, hxe, hcop, M, hM⟩ := descent_isog c.S hS hd h hx
  have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he
  have huQ : (u : ℚ) ≠ 0 := by exact_mod_cast hu
  rcases hgood d (c.good_of_check hc hT hdm he hd0 hcop hM) with rfl | rfl
  · left
    refine ⟨u / e, ?_⟩
    rw [div_pow, eq_div_iff (pow_ne_zero 2 heQ), hxe]
    simp
  · right
    refine ⟨k * e / u, ?_⟩
    have e1 : x * ((k : ℚ) * e / u) ^ 2 = (x * (e : ℚ) ^ 2) * ((k : ℚ) / u) ^ 2 := by ring
    rw [hk]
    push_cast
    rw [e1, hxe, div_pow, mul_assoc, mul_div_assoc', mul_div_cancel_left₀ _ (pow_ne_zero 2 huQ)]

end LeanRank.RankZeroIsog

#print axioms LeanRank.RankZeroIsog.descent_isog
#print axioms LeanRank.RankZeroIsog.qv_sq_of
#print axioms LeanRank.RankZeroIsog.iexcl_eq_false
#print axioms LeanRank.RankZeroIsog.eulD_sound
#print axioms LeanRank.RankZeroIsog.eulV_sound
#print axioms LeanRank.RankZeroIsog.ITest.excl_eq_false
#print axioms LeanRank.RankZeroIsog.ICert.good_of_check
#print axioms LeanRank.RankZeroIsog.descentW_of
