import LeanRank.RankZeroCensus

/-!
# `rank E(ℚ) = 0` for the curve of the ratio `195 : 28`

Written by an AI model (L4), not read by a person.

`E : y² = x(x − 2·197²)(x − 223²) = curve 77618 49729`. With `X = x − 223²` it is the Frey curve
`Y² = X(X + 223²)(X − 167²)` of `MagicSquareOfSquares.GaussDescent.quartic_b_frey` at `m : n =
195 : 28` (`m + n = 223`, `m − n = 167`, `223² + 167² = 2·197²`); `frey_195_28` is that change
of variable as an identity (the Frey algebra itself is in the main library, toolchain v4.33.1, and
is not imported here).

* `c_195_28`: the certificate (review z39, list (b)): `S₁ = [2, 197, 223]` (primes of `e₂e₃`),
  `S₂ = [2, 167, 197]` (primes of `e₂(e₂ − e₃) = 2·197²·167²`), the four classes `(1, 1)`,
  `(1, −1)`, `(2, 2)`, `(2, −2)`, and tables of squares modulo `4, 8, 16, 32, 167, 197`.
* `c_195_28_check`: `Cert.check`, assembled from the twelve classes of `heavy195` (each by
  `excludedAt_of_fast`, a bit-mask form of the local test with its soundness lemma) and one
  `decide +kernel` for the rest (`c_195_28_light`); `c_195_28_tables`: the tables are the squares.
* `finrank_195_28`: **`rank E(ℚ) = 0`**, by `finrank_eq_zero_of`, with the points of order 2
  `(0, 0)`, `(e₂, 0)`, `(e₃, 0)` in the classes `(2, −2)`, `(2, 2)`, `(1, −1)`.

That `E(ℚ)` is finite says nothing by itself about the five-form system at `195 : 28`: the map from a
solution to a point of `E` and the torsion are separate steps, in Lean since run 16 in `SecondDescent195.lean`
(`core_195`: the point `P` and `R = P + σP`; `points_195`: `E(ℚ)` is the four points `O`, `(0, 0)`, `(e₂, 0)`,
`(e₃, 0)`, by reduction at 3), assembled end to end with this theorem in `NoMSS195Final.lean`.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.RankZeroGen LeanRank.RankZeroCensus

namespace LeanRank.RankZero195

/-- The squares modulo `167`. -/
def sq167 : List ℤ := [
  0, 1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 14, 16, 18, 19, 21, 22, 24, 25, 27, 28, 29, 31, 32, 33, 36, 38,
  42, 44, 47, 48, 49, 50, 54, 56, 57, 58, 61, 62, 63, 64, 65, 66, 72, 75, 76, 77, 81, 84, 85, 87,
  88, 89, 93, 94, 96, 97, 98, 99, 100, 107, 108, 112, 114, 115, 116, 121, 122, 124, 126, 127, 128,
  130, 132, 133, 137, 141, 144, 147, 150, 152, 154, 157, 162]

/-- The squares modulo `197`. -/
def sq197 : List ℤ := [
  0, 1, 4, 6, 7, 9, 10, 15, 16, 19, 22, 23, 24, 25, 26, 28, 29, 33, 34, 36, 37, 39, 40, 41, 42, 43,
  47, 49, 51, 53, 54, 55, 59, 60, 61, 62, 63, 64, 65, 70, 76, 81, 83, 85, 88, 90, 92, 93, 96, 97,
  100, 101, 104, 105, 107, 109, 112, 114, 116, 121, 127, 132, 133, 134, 135, 136, 137, 138, 142,
  143, 144, 146, 148, 150, 154, 155, 156, 157, 158, 160, 161, 163, 164, 168, 169, 171, 172, 173,
  174, 175, 178, 181, 182, 187, 188, 190, 191, 193, 196]

/-- The certificate for `y² = x(x − 77618)(x − 49729)`. -/
def c_195_28 : Cert where
  e₂ := 77618
  e₃ := 49729
  S₁ := [2, 197, 223]
  S₂ := [2, 167, 197]
  good := [(1, 1), (1, -1), (2, 2), (2, -2)]
  tables := [(2, 4, sq4), (2, 8, sq8), (2, 16, sq16), (2, 32, sq32), (167, 167, sq167),
    (197, 197, sq197)]

/-- The twelve classes that only a table at an odd prime excludes (`(1, ±167)`, `(2, ±334)` at
`197`; the others at `167`). Each is excluded by `excludedAt_of_fast` (one `decide +kernel` of `Cert.check` for all 256 classes
is about `9.3·10⁶` residue tests, almost all for these twelve, and runs out of memory here). -/
def heavy195 : List (ℤ × ℤ) :=
  [(1, 167), (1, -167), (2, 334), (2, -334), (197, 197), (197, 32899), (197, -197), (197, -32899), (394, 394), (394, 65798), (394, -394), (394, -65798)]

/-! ### A fast exclusion test (for the twelve classes that need `167` or `197`)

`excludedAt` scans `r` over the table for each pair `(s, q)` (`|L|³` steps: about `10⁶` for one
class at `197`, too much for the kernel here). `fastExcl` replaces the two scans by one bit test
each, in a mask `T` of the residues `d₂·r` and a mask `S` of the squares; `excludedAt_of_fast`:
if the masks contain those residues, `fastExcl` implies `excludedAt` (one direction is enough). -/

/-- Bit `x mod M` of the mask `S`. -/
def bitOf (S : ℕ) (x M : ℤ) : Bool := S.testBit (x % M).toNat

def fastExcl (e₂ e₃ d₁ d₂ p M : ℤ) (L : List ℤ) (S T : ℕ) : Bool :=
  L.all fun s => L.all fun q =>
    ((d₁ * s) % p == 0 && q % p == 0) || !bitOf T (d₁ * s - e₂ * q) M ||
      !bitOf S (d₁ * d₂ * (d₁ * s - e₃ * q)) M

theorem excludedAt_of_fast {e₂ e₃ d₁ d₂ p M : ℤ} {L : List ℤ} {S T : ℕ}
    (hT : ∀ r ∈ L, bitOf T (d₂ * r) M = true) (hS : ∀ r ∈ L, bitOf S r M = true)
    (h : fastExcl e₂ e₃ d₁ d₂ p M L S T = true) : excludedAt e₂ e₃ d₁ d₂ p M L = true := by
  unfold excludedAt
  have key : (L.any fun s => L.any fun q => RankZeroGen.pass e₂ e₃ d₁ d₂ p M s q L) = false := by
    rw [Bool.eq_false_iff]
    intro hany
    obtain ⟨s, hs, hs'⟩ := List.any_eq_true.mp hany
    obtain ⟨q, hq, hpass⟩ := List.any_eq_true.mp hs'
    have hp : RankZeroGen.pass e₂ e₃ d₁ d₂ p M s q L = true := hpass
    have hf : (((d₁ * s) % p == 0 && q % p == 0) || !bitOf T (d₁ * s - e₂ * q) M ||
        !bitOf S (d₁ * d₂ * (d₁ * s - e₃ * q)) M) = true :=
      List.all_eq_true.mp (List.all_eq_true.mp h s hs) q hq
    unfold RankZeroGen.pass at hp
    rw [Bool.and_eq_true, Bool.and_eq_true] at hp
    obtain ⟨⟨hc, h1⟩, h2⟩ := hp
    obtain ⟨r1, hr1, e1⟩ := List.any_eq_true.mp h1
    obtain ⟨r2, hr2, e2⟩ := List.any_eq_true.mp h2
    have e1' : (d₁ * s - e₂ * q) % M = (d₂ * r1) % M :=
      Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (beq_iff_eq.mp e1)
    have e2' : (d₁ * d₂ * (d₁ * s - e₃ * q)) % M = r2 % M :=
      Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (beq_iff_eq.mp e2)
    have b1 : bitOf T (d₁ * s - e₂ * q) M = true := by
      have k := hT r1 hr1
      unfold bitOf at k ⊢
      rw [e1']
      exact k
    have b2 : bitOf S (d₁ * d₂ * (d₁ * s - e₃ * q)) M = true := by
      have k := hS r2 hr2
      unfold bitOf at k ⊢
      rw [e2']
      exact k
    rw [b1, b2, Bool.not_true, Bool.or_false, Bool.or_false] at hf
    rw [hf] at hc
    exact absurd hc (by decide)
  rw [key, Bool.not_false]

/-- The squares modulo `167` and `197`, as masks. -/
def S167 : ℕ := 0x425492235d61d181f63b23907e7479453bb6d5bdf
def S197 : ℕ := 0x12d864fb1b7c55c7f082152b33352a1043f8ea8fb637c986d3

def T_1_167 : ℕ := 0xd279b04e483aa380f7dead4cccad5efbc07157049c836792d

theorem c_195_28_ok_1_167 : c_195_28.classOK 1 (167) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(197, 197, sq197), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S197) (T := T_1_167) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_1_m167 : ℕ := 0xd279b04e483aa380f7dead4cccad5efbc07157049c836792d

theorem c_195_28_ok_1_m167 : c_195_28.classOK 1 (-167) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(197, 197, sq197), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S197) (T := T_1_m167) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_2_334 : ℕ := 0x12d864fb1b7c55c7f082152b33352a1043f8ea8fb637c986d3

theorem c_195_28_ok_2_334 : c_195_28.classOK 2 (334) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(197, 197, sq197), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S197) (T := T_2_334) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_2_m334 : ℕ := 0x12d864fb1b7c55c7f082152b33352a1043f8ea8fb637c986d3

theorem c_195_28_ok_2_m334 : c_195_28.classOK 2 (-334) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(197, 197, sq197), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S197) (T := T_2_m334) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_197_197 : ℕ := 0x7bdab6ddca29e2e7e09c4dc6f818b86bac4492a421

theorem c_195_28_ok_197_197 : c_195_28.classOK 197 (197) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_197_197) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_197_32899 : ℕ := 0x1

theorem c_195_28_ok_197_32899 : c_195_28.classOK 197 (32899) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_197_32899) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_197_m197 : ℕ := 0x425492235d61d181f63b23907e7479453bb6d5bdf

theorem c_195_28_ok_197_m197 : c_195_28.classOK 197 (-197) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_197_m197) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_197_m32899 : ℕ := 0x1

theorem c_195_28_ok_197_m32899 : c_195_28.classOK 197 (-32899) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_197_m32899) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_394_394 : ℕ := 0x7bdab6ddca29e2e7e09c4dc6f818b86bac4492a421

theorem c_195_28_ok_394_394 : c_195_28.classOK 394 (394) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_394_394) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_394_65798 : ℕ := 0x1

theorem c_195_28_ok_394_65798 : c_195_28.classOK 394 (65798) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_394_65798) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_394_m394 : ℕ := 0x425492235d61d181f63b23907e7479453bb6d5bdf

theorem c_195_28_ok_394_m394 : c_195_28.classOK 394 (-394) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_394_m394) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

def T_394_m65798 : ℕ := 0x1

theorem c_195_28_ok_394_m65798 : c_195_28.classOK 394 (-65798) = true := by
  unfold Cert.classOK
  rw [Bool.or_eq_true]
  right
  rw [List.any_eq_true]
  refine ⟨(167, 167, sq167), by simp [c_195_28], ?_⟩
  exact excludedAt_of_fast (S := S167) (T := T_394_m65798) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-- The other classes, in one check (`||` does not evaluate its second argument on `true`). -/
theorem c_195_28_light : (classesOf c_195_28.S₁).all (fun d₁ => (classesOf c_195_28.S₂).all
    fun d₂ => decide ((d₁, d₂) ∈ heavy195) || c_195_28.classOK d₁ d₂) = true := by
  decide +kernel

theorem c_195_28_check : c_195_28.check = true := by
  unfold Cert.check
  refine List.all_eq_true.mpr (fun d₁ hd₁ => List.all_eq_true.mpr (fun d₂ hd₂ => ?_))
  have hl := List.all_eq_true.mp (List.all_eq_true.mp c_195_28_light d₁ hd₁) d₂ hd₂
  simp only [Bool.or_eq_true, decide_eq_true_eq] at hl
  rcases hl with hm | hm
  · simp only [heavy195, List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hm
    rcases hm with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    exacts [c_195_28_ok_1_167, c_195_28_ok_1_m167, c_195_28_ok_2_334, c_195_28_ok_2_m334,
      c_195_28_ok_197_197, c_195_28_ok_197_32899, c_195_28_ok_197_m197, c_195_28_ok_197_m32899,
      c_195_28_ok_394_394, c_195_28_ok_394_65798, c_195_28_ok_394_m394, c_195_28_ok_394_m65798]
  · exact hm

theorem c_195_28_tables : c_195_28.TablesOK := by
  intro T hT
  simp only [c_195_28, List.mem_cons, List.not_mem_nil, or_false] at hT
  rcases hT with rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 2 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 167 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩
  · exact ⟨by simpa using int_prime 197 (by norm_num), by norm_num, by norm_num, by decide +kernel⟩

/-- **`rank = 0`** for `y² = x(x − 2·197²)(x − 223²)`, the translate `x ↦ x − 223²` of the Frey
curve `y² = x(x + 223²)(x − 167²)` of `GaussDescent.quartic_b_frey` at `195 : 28`. -/
theorem finrank_195_28 : Module.finrank ℤ (curve 77618 49729).Point = 0 :=
  finrank_eq_zero_of c_195_28 (by decide) (by decide) (by decide)
    (by norm_num [c_195_28]) (by norm_num [c_195_28])
    (cover_of_factor (F := [2, 197, 197, 223, 223]) (by norm_num) (by decide) (by decide))
    (cover_of_factor (F := [2, 167, 167, 197, 197]) (by norm_num) (by decide) (by decide))
    c_195_28_check c_195_28_tables (by decide) (by decide)
    ⟨(2, -2), by decide, (197 * 223 : ℚ), (197 : ℚ), (223 / 2 : ℚ), by norm_num, by norm_num,
      by norm_num, by norm_num [c_195_28], by norm_num [c_195_28], by norm_num [c_195_28]⟩
    ⟨(2, 2), by decide, (197 : ℚ), (197 * 167 : ℚ), (167 / 2 : ℚ), by norm_num, by norm_num,
      by norm_num, by norm_num [c_195_28], by norm_num [c_195_28], by norm_num [c_195_28]⟩
    ⟨(1, -1), by decide, (223 : ℚ), (167 : ℚ), (223 * 167 : ℚ), by norm_num, by norm_num,
      by norm_num, by norm_num [c_195_28], by norm_num [c_195_28], by norm_num [c_195_28]⟩

/-- The change of variable `x = X + 223²` from the Frey curve `y² = X(X + 223²)(X − 167²)` at
`195 : 28` to `y² = x(x − 77618)(x − 49729)`. -/
theorem frey_195_28 (X y : ℚ) :
    y ^ 2 = X * (X + 223 ^ 2) * (X - 167 ^ 2) ↔
      y ^ 2 = (X + 49729) * ((X + 49729) - 77618) * ((X + 49729) - 49729) := by
  constructor <;> intro h <;> linear_combination h

end LeanRank.RankZero195

#print axioms LeanRank.RankZero195.excludedAt_of_fast
#print axioms LeanRank.RankZero195.c_195_28_ok_1_167
#print axioms LeanRank.RankZero195.c_195_28_ok_1_m167
#print axioms LeanRank.RankZero195.c_195_28_ok_2_334
#print axioms LeanRank.RankZero195.c_195_28_ok_2_m334
#print axioms LeanRank.RankZero195.c_195_28_ok_197_197
#print axioms LeanRank.RankZero195.c_195_28_ok_197_32899
#print axioms LeanRank.RankZero195.c_195_28_ok_197_m197
#print axioms LeanRank.RankZero195.c_195_28_ok_197_m32899
#print axioms LeanRank.RankZero195.c_195_28_ok_394_394
#print axioms LeanRank.RankZero195.c_195_28_ok_394_65798
#print axioms LeanRank.RankZero195.c_195_28_ok_394_m394
#print axioms LeanRank.RankZero195.c_195_28_ok_394_m65798
#print axioms LeanRank.RankZero195.c_195_28_light
#print axioms LeanRank.RankZero195.c_195_28_check
#print axioms LeanRank.RankZero195.c_195_28_tables
#print axioms LeanRank.RankZero195.finrank_195_28
#print axioms LeanRank.RankZero195.frey_195_28
