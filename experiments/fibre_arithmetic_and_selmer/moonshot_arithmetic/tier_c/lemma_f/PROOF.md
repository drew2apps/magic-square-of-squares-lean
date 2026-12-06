Written by an AI model (Claude), not read by a person; proposed tier C pending separate review.
Revised 5 Dec 2026 to address the gaps of the separate AI review r1 (`../../reviews/r1/REVIEW.md`); see `../FIXES.md`.

# Lemma F (R-085-LEMMAF): 20 isotypic classes, 39 atoms, 16 elliptic — written proof and second program

Folder: `tier-promotions/w1/lemma_f/`. Programs (Python 3.13 standard library, exact rational
arithmetic only; written from the prose of `LEMMA_F_NOTE.md` §1–§3, not from the repository's scripts):

| file | what it does | output | time |
|---|---|---|---|
| `qpoly.py` | exact polynomials over Q, over Q[r][t], resultants, F_p point counts | (library) | – |
| `lf_model.py` | the five forms, the group action on index sets, the 26 pieces, the 39 atom models, the 20 classes | (library) | – |
| `lf_symbolic.py` | checks S1–S6 over K = Q(r) | `lf_symbolic.out` | 9.7 s |
| `lf_frob.py` | Frobenius data at r0 = 12201/7360, checks (a)–(d) | `lf_frob.out` | 10.3 s |
| `lf_frob18.sh` | `lf_frob.py` at the 18 rows of the repository's `atoms_18` table | `lf_frob18.out` | 190 s |

"Tier E" marks a result taken from the literature, not reproved here.

## 0. Statement

Let `r = m/n`, put `n = 1`, `m = r`, `S = r² + 1`, `W = r⁸ + 14r⁴ + 1`, and

    F0 = r² + t²,   F8 = 1 + r²t²,   FL = (r+1)²(t−1)² + (r−1)²(t+1)² = 2S t² − 8r t + 2S,
    FU = (r−1)²(t−1)² + (r+1)²(t+1)² = 2S t² + 8r t + 2S,   F4 = 2S(t² + 1),

each a binary form of formal degree 2 in `t`. For a field `k ⊇ Q` and `r ∈ k` let `C = C_r` be the smooth
projective curve with function field `k(t)(y0, y8, yL, yU, y4)`, `y_j² = F_j(t)`. Call `r` *good* if
`r(r⁴ − 1)W(r) ≠ 0`; over Q this excludes exactly `r ∈ {0, ∞, 1, −1}` (`W ≥ 1` on R).

For `T ⊆ {0, 8, L, U, 4}` let `P_T = ∏_{j∈T} F_j` (formal degree `2|T|`) and `C_T : y² = P_T(t)`.
The *atoms* are the 39 curves listed in `lf_symbolic.out` (section S4), obtained from the 26 pieces `C_T`,
`|T| ≥ 2`, by the quotient recipes of §2 below; the *classes* are the 20 groups of atoms of
`lf_model.CLASSES` (table in §3).

**Theorem LF.** Let `K = Q(r)`, `r` transcendental.

1. (Structure.) `C_η` is a smooth projective geometrically integral curve of genus 49 over K, and
   `J(C_η) ~_K ∏_{T, |T|≥2} J(C_T) ~_K ∏_{39 atoms} J(atom)`; 29 atoms have genus 1 and 10 have genus 2;
   atoms in one class are isomorphic over K (curves for genus 2, Jacobians for genus 1).
2. (F1, every good specialisation.) For every good `r0 ∈ Q` the same statements hold over Q for
   `C_{r0}`: all 26 pieces and 39 atoms are smooth of the stated genera, `J(C_{r0}) ~_Q ∏ J(atom_{r0})`,
   and atoms of one class are isomorphic over Q. Hence `C_{r0}` has over Q at least `k` independent
   maps (the composites `C → C_T → atom`) to each class, `k` = its number of atoms.
3. (F2, exactness over K.) The 16 elliptic classes are pairwise non-isogenous over K; the 4 genus-2
   classes (A₂, B(LU04), B(08L4), B(all)) have K-simple Jacobians (simple over `K = Q(m/n)`; geometric simplicity,
   over `K̄`, is **not** claimed) and are pairwise non-isogenous over K.
   Hence, by Poincaré reducibility,

       J(C_η) ~_K E_0L⁴ × E_04² × E_L4² × E_08 × E_LU × E′² × E″² × E_1² × E_2² × E_τ1² × E_τ2² × A₂⁴
                 × E(08LU) × E_a × E_b × E(LU04)² × B(LU04)² × E(08L4)² × B(08L4)² × B(all)²,

   with 20 pairwise non-isogenous K-simple factors, 39 factors counted with multiplicity, and this
   is the isotypic decomposition of `J(C_η)` over K (the multiplicities are exact).
4. (Exactness at 18 rational ratios.) At each of the 18 ratios of the repository's `atoms_18` table
   (`12201/7360` is one of them) the conclusion of 3 holds over Q for `J(C_{r0})` (same 20 classes, Q-simple,
   pairwise non-Q-isogenous, same multiplicities). (An earlier version said "19 ratios", counting `12201/7360`
   twice; corrected after review r1.)
5. (Hidden identities over K.) `j(E_08) = j(E_LU)` and `E_LU` is the quadratic twist of `E_08` by −1
   (not K-isomorphic to it); `E_L4` is the quadratic twist by −2 of the curve 2-isogenous to `E_04` through
   the 2-torsion point with abscissa `e = −12(r² + 1)²` (on the Jacobian model of §5); and
   `j(E′) = 256(r² − r + 1)³(r² + r + 1)³ / (r⁴(r² + 1)²)`.

**Not covered here (stays as in the repository):** §4 of `LEMMA_F_NOTE.md` (exceptional parameters: no
rational `r` with `Φ_N(j_X, j_Y) = 0`, CM exclusions) and the "Pythagorean family Q(s)" clause of
`MS.md` §12.3. The names `E_a`, `E_b` are attached here to the two τ-quotients `08LU/si/t`, `08LU/si/ti`; this
matches the repository's labelling (`experiments/research-pairing/moonshot_ms/item16/atoms.py` uses the same recipe
and names them `Ea(08LU)`, `Eb(08LU)`; checked by review r1 and re-read here).
**Label clash (warning).** `docs/G1_FULL_SYSTEM.md` (Result 4 table and its 0.7.0 list) uses "`E_a`" for the curve
`f0·g4·f8`, i.e. the genus-1 quotient of the piece `F0·F8·F4`, which is this file's **E′** (class of `084/s`, `084/si`),
not Lemma F's `E_a`. The two must not be conflated.

**Remark on a description seen outside the repository.** "Lemma F = 4/2/2/1/1" describes only the
five classes coming from the ten genus-1 pieces `|T| = 2` (multiplicities of `E_0L, E_04, E_L4, E_08, E_LU`);
that is `MS.md` §12.3's original form. The full statement is 20 classes / 39 atoms / 16 elliptic, as above.

## 1. The curve, its genus, the group

**1.1 (S1).** `lf_symbolic.py` S1 computes, for the five forms, the leading coefficient and the
t-discriminant, and all ten pairwise t-resultants, and factors each into a constant times powers of
`r, r−1, r+1, r²+1, W` (exact division; the cofactor is a non-zero constant). Results: `disc F0 = disc F8 = −4r²`,
`disc FL = disc FU = −16(r−1)²(r+1)²`, `disc F4 = −16(r²+1)²`, `Res(F0,F8) = (r−1)²(r+1)²(r²+1)²`,
`Res(F0,FL) = Res(F0,FU) = Res(F8,FL) = Res(F8,FU) = 4W`, `Res(F0,F4) = Res(F8,F4) = 4(r−1)²(r+1)²(r²+1)²`,
`Res(FL,FU) = 1024r²(r²+1)²`, `Res(FL,F4) = Res(FU,F4) = 256r²(r²+1)²`, leading coefficients `1, r², 2S, 2S, 2S`.
So for good `r` (and for `r` transcendental) the ten roots of the five forms on P¹ are distinct.

**1.2 Genus and geometric integrality.** For good `r` and nonempty `T`, `P_T` is a squarefree binary form of
degree `2|T|`, not a constant times a square over `k̄(t)`; so the 31 non-trivial characters of
`A = (Z/2)⁵` give 31 distinct quadratic subextensions of `k̄(t)(y_j)`, the extension has degree 32 over
`k̄(t)`, and `C` is geometrically integral. `C → P¹` is Galois with group A, branched at the ten roots, each
with inertia of order 2; Riemann–Hurwitz gives `2g − 2 = 32(−2) + 10·16`, `g = 49`. `C_T` is the
hyperelliptic curve `y² = P_T`, of genus `|T| − 1`, and `C → C_T`, `y ↦ y_T := ∏_{j∈T} y_j` is the quotient by
`ker χ_T` (`χ_T` the character of A trivial exactly on the sign changes of an even number of `y_j`, `j ∈ T`).

**1.3 (S2).** `F_L(−t) = F_U(t)`, `F_j(−t) = F_j(t)` for `j = 0, 8, 4`, `t²F0(1/t) = F8(t)`, `t²F_j(1/t) = F_j(t)` for
`j = L, U, 4` (polynomial identities, S2). Hence `σ: t ↦ −t, yL ↔ yU` (others fixed) and
`τ: t ↦ 1/t, y0 ↦ y8/t, y8 ↦ y0/t, y_j ↦ y_j/t (j = L, U, 4)` are automorphisms of C over `Q(r)` (and over Q at
every good `r0`), normalising A; `H = ⟨A, σ, τ⟩/A ≅ (Z/2)²` acts on index sets by `σ = (L U)`, `τ = (0 8)`.
For each `h ∈ {σ, τ, στ}` and each `T`, `h` induces an isomorphism `C_T → C_{hT}`: `σ: (t, y) ↦ (−t, y)`,
`τ: (t, y) ↦ (1/t, y/t^{|T|})` (because `P_{σT}(t) = P_T(−t)` and `P_{τT}(t) = t^{2|T|} P_T(1/t)`; all 26 such
identities are checked in S3).

**1.4 Conjugation signs (proof by substitution; S3 re-checks the sign on each stable piece).**
Write `ι` for the hyperelliptic involution `y ↦ −y`, `k = |T|`.
(i) If `T` is stable under σ and τ: `τ̄σ̄τ̄ (t, y) = τ̄σ̄(1/t, y/t^k) = τ̄(−1/t, y/t^k) = (−t, (y/t^k)/(−1/t)^k) = (−t, (−1)^k y)`,
so `τ̄σ̄τ̄ = σ̄ι^k`.
(ii) For `σ: C_T → C_{σT}` with `T, σT` both τ-stable: `σ τ̄_T σ^{-1}(t, y) = σ τ̄_T(−t, y) = σ(−1/t, y/(−t)^k) = (1/t, (−1)^k y/t^k)`,
so `σ τ̄_T σ^{-1} = τ̄_{σT} ι^k`. Symmetrically `τ σ̄_T τ^{-1} = σ̄_{τT} ι^k` for σ-stable `T, τT`.

## 2. The decomposition into pieces and atoms

**Lemma 2.1 (decomposition by characters; proof).** Let `k` be a field of characteristic 0, `C` as in 1.2 over k.
Then `Φ = Σ_T π_T^*: ∏_{|T|≥2} J(C_T) → J(C)` is an isogeny over k.
*Proof.* Let `V = H⁰(C, Ω¹)`; `π_T^*` maps `H⁰(C_T, Ω¹)` injectively into the χ_T-isotypic part `V_T`. Identify
the invariant differentials of `J(X)` with `H⁰(X, Ω¹)` (Abel–Jacobi). The homomorphism `π_T^*: J(C_T) → J(C)` (pull-back
of divisor classes) induces pull-back of differentials, and `π_{T'*}: J(C) → J(C_{T'})` (norm of divisor classes)
induces the trace `Tr_{C/C_{T'}}: H⁰(C, Ω¹) → H⁰(C_{T'}, Ω¹)`; so `π_{T'*}π_T^*` induces `η ↦ Tr_{C/C_{T'}}(π_T^*η)`.
For `T ≠ T'` and `ω = π_T^*η ∈ V_T`, `π_{T'}^* Tr_{C/C_{T'}}(ω) = Σ_{g ∈ ker χ_{T'}} g^*ω = (Σ_{g ∈ ker χ_{T'}} χ_T(g)) ω = 0`
(χ_T is non-trivial on `ker χ_{T'}`, as `χ_T ∉ {1, χ_{T'}}`), and `π_{T'}^*` is injective on differentials, so
`Tr_{C/C_{T'}}(ω) = 0`: `π_{T'*}π_T^*` is zero on invariant differentials. A homomorphism of abelian varieties in
characteristic 0 that is zero on invariant differentials is zero, so `π_{T'*}π_T^* = 0` as a homomorphism
`J(C_T) → J(C_{T'})`. (This is the Kani–Rosen decomposition, E. Kani and M. Rosen, *Idempotent relations and factors
of Jacobians*, Math. Ann. 284 (1989), 307–327, in the case of the group A = (Z/2)⁵; the description of the cotangent
map as trace ∘ pull-back was asked for by review r1.) Also `π_{T*}π_T^* = [deg π_T] = [16]`.
So `(⊕ π_{T*}) ∘ Φ = [16]` on the product, `Φ` has finite kernel, and since
`Σ dim J(C_T) = 10·1 + 10·2 + 5·3 + 1·4 = 49 = dim J(C)`, `Φ` is an isogeny. ∎
(Characters with `|T| ≤ 1` give genus 0 and contribute nothing.)

**Lemma 2.2 (Klein quotients; proof).** Let `D: y² = P(t)` be a hyperelliptic curve over k of genus ≥ 1 and `s` an
involution of D commuting with ι, `s ≠ ι`. Then `J(D) ~_k J(D/s) × J(D/sι)`.
*Proof.* ι acts as −1 on `H⁰(D, Ω¹)`, so the (+1)-eigenspace of `s` is the pull-back of `H⁰(D/s, Ω¹)` and the
(−1)-eigenspace of `s` is the (+1)-eigenspace of `sι`, the pull-back of `H⁰(D/sι, Ω¹)`. The argument of 2.1 with the
group `{1, s, ι, sι}` in place of A (traces of distinct characters vanish) gives the isogeny
`J(D/s) × J(D/sι) → J(D)`. ∎

**2.3 The recipes (proof).** (σ) If `P(t) = g(t²)` and `s = σ̄: (t, y) ↦ (−t, y)`, the invariant field of
`k(t, y)` under `σ̄` is `k(x, y)`, `x = t²`, `y² = g(x)`; under `σ̄ι: (t, y) ↦ (−t, −y)` it is `k(x, w)`, `w = ty`,
`w² = x g(x)`. (τ) If `P` has formal degree `2k` with `t^{2k}P(1/t) = P(t)` and `s = τ̄: (t, y) ↦ (1/t, y/t^k)`, put
`t = (1+s)/(1−s)` and `Ỹ = (1−s)^k y`: then `Ỹ² = h̃(s) := (1−s)^{2k}P((1+s)/(1−s))`, `h̃(−s) = (1+s)^{2k}P(1/t) = (1−s)^{2k}P(t) = h̃(s)`,
so `h̃(s) = h(s²)`, and τ̄ becomes `(s, Ỹ) ↦ (−s, Ỹ)` (because `(1+s)^k y/t^k = (1−s)^k y`). So the τ-recipe is the
σ-recipe in the coordinate s: `C_T/τ̄ : Y² = h(X)`, `C_T/τ̄ι : W² = X h(X)`, `X = s²`.
(08LU) For `T = {0,8,L,U}` (k = 4) the σ̄ι-quotient `w² = x g(x)` has genus 2; by 1.4(i) τ̄ commutes with σ̄ and
σ̄ι, so it induces on `(x, w)` the involution `(x, w) ↦ (1/x, w/x³)` (`w = ty ↦ (1/t)(y/t⁴) = w/t⁶`), and
`x g(x)` is palindromic of formal degree 6; the τ-recipe with `k = 3` splits it into two genus-1 curves.

`lf_model.build_atoms` applies exactly these recipes: `|T| = 2` → the piece itself (genus 1); `084, LU4, 0LU, 8LU,
0LU4, 8LU4, 08LU4` → σ-recipe; `08L, 08U, 08L4, 08U4` → τ-recipe; `0L4, 0U4, 8L4, 8U4` (stabiliser trivial in H) →
the genus-2 piece itself; `08LU` → σ-recipe, then the τ-recipe on its σ̄ι-quotient. **S4** checks that the
atom genera of every piece add up to the genus of the piece, that the 26 piece genera add up to 49, that there
are 39 atoms (29 of genus 1, 10 of genus 2), and that each atom model is squarefree at `r0 = 12201/7360` (so
squarefree over K). **S4b** computes the discriminant of each atom's binary form as a polynomial in r
(interpolation through `(2D−2)·deg_r + 1` points, exact, plus 5 further points that must agree) and finds
each equal to a non-zero constant times powers of `r, r−1, r+1, r²+1, W`. Hence **every atom model is smooth of
the stated genus at every good `r0`**, over Q and over K.

Combining 2.1, 2.2, 2.3: `J(C) ~ ∏ J(atoms)` over K and over Q at every good `r0`. This is part 1 and the
first half of part 2 of Theorem LF.

## 3. The classes (transport by H), F1

By 1.3–1.4, an isomorphism `φ: C_T → C_{T'}` from H with `φ s φ^{-1} = s'` induces `C_T/s ≅ C_{T'}/s'`. This gives
the class table (all isomorphisms defined over Q(r), and over Q at every good `r0`):

| class | atoms | transport |
|---|---|---|
| E_0L | 0L, 0U, 8L, 8U | σ, τ, στ on genus-1 pieces |
| E_04 | 04, 84 | τ |
| E_L4 | L4, U4 | σ |
| E_08 | 08 | – |
| E_LU | LU | – |
| E′ | 084/s, 084/si | 1.4(i), k = 3: τ̄ conjugates σ̄ to σ̄ι |
| E″ | LU4/s, LU4/si | same |
| E_1 | 0LU/s, 8LU/si | 1.4(ii): τ: C_0LU → C_8LU sends σ̄ to σ̄ι (k = 3) |
| E_2 | 0LU/si, 8LU/s | same |
| E_τ1 | 08L/t, 08U/ti | 1.4(ii): σ sends τ̄ to τ̄ι (k = 3) |
| E_τ2 | 08L/ti, 08U/t | same |
| A₂ | 0L4, 0U4, 8L4, 8U4 | σ, τ, στ on genus-2 pieces |
| E(08LU) | 08LU/s | – |
| E_a | 08LU/si/t | – |
| E_b | 08LU/si/ti | – |
| E(LU04) | 0LU4/s, 8LU4/s | 1.4(ii), k = 4: τ sends σ̄ to σ̄ |
| B(LU04) | 0LU4/si, 8LU4/si | same |
| E(08L4) | 08L4/t, 08U4/t | 1.4(ii), k = 4: σ sends τ̄ to τ̄ |
| B(08L4) | 08L4/ti, 08U4/ti | same |
| B(all) | 08LU4/s, 08LU4/si | 1.4(i), k = 5: τ̄ conjugates σ̄ to σ̄ι |

Multiplicities `4,2,2,1,1,2,2,2,2,2,2,4,1,1,1,2,2,2,2,2` (sum 39; dimensions `29·1 + 10·2 = 49`).

**Independent check (S5).** The transport argument is re-checked on the explicit models: for genus-1 atoms
`y² = q(x)` (quartic or cubic as a binary form), the Jacobian is `Y² = X³ − 27IX − 27J` with the classical
invariants `I = 12ae − 3bd + c²`, `J = 72ace + 9bcd − 27ad² − 27eb² − 2c³` of `ax⁴ + bx³ + cx² + dx + e`; two Jacobians are
K-isomorphic iff (j ≠ 0, 1728 generically) they have equal j and the twist parameter is a square in K; S5 checks
this for all 11 pairs of genus-1 classes with ≥ 2 atoms. For genus 2 it checks that the stated substitution
(`x ↦ −x`, `1/x`, `−1/x`) maps one model to a constant multiple of the other with a square constant. All PASS.

**F1 (part 2 of Theorem LF; proof).** For good `r0 ∈ Q`, the composites `C → C_T → atom` of the atoms of one class
induce, by Lemma 2.1–2.2, an isogeny from the product of their Jacobians onto an abelian subvariety of `J(C)`; as
the atoms of a class are Q-isomorphic (transport), `C_{r0}` has `k` independent maps (independent: the pull-back
map `E^k → J(C)` has finite kernel) to the class. ∎ (This is `LEMMA_F_NOTE.md` Theorem F1; the Cassels-pairing
formulation there is equivalent.)

## 4. Exactness over K (F2) and at the 18 rational ratios of `atoms_18`

**Tier E inputs.**
- (E1) *Extension of homomorphisms.* If `R` is a DVR with fraction field `F` and residue field `κ`, and `𝒜, ℬ` are
  abelian schemes over R, then `Hom_F(𝒜_F, ℬ_F) = Hom_R(𝒜, ℬ)`: an abelian scheme is the Néron model of its generic
  fibre (Bosch–Lütkebohmert–Raynaud, *Néron Models*, §1.2, Prop. 8), and the Néron mapping property extends `u_F` to
  `𝒜 → ℬ`.
- (E1′) *Injectivity of specialisation* (spelled out at review r1's request; char F = 0 here, `F = K` or `Q`).
  `Hom_R(𝒜, ℬ) → Hom_κ(𝒜_κ, ℬ_κ)` is injective. Proof: let `u: 𝒜 → ℬ` with `u_κ = 0`, and ℓ a prime invertible in
  R. For each n, `𝒜[ℓⁿ]` and `ℬ[ℓⁿ]` are finite étale over R (multiplication by ℓⁿ is finite flat of invertible degree),
  and the locus where the two morphisms `u|_{𝒜[ℓⁿ]}` and `0` of finite étale R-schemes agree is open and closed in
  `𝒜[ℓⁿ]`; it contains the closed fibre, and every connected component of `𝒜[ℓⁿ]` (finite over the local scheme
  Spec R) meets the closed fibre, so `u` kills `𝒜[ℓⁿ]`. Thus `u_F` kills `𝒜_F[ℓ^∞]`, which is Zariski dense in `𝒜_F`
  (char F = 0), so `u_F = 0`, and `u = 0` because 𝒜 is flat over R (the generic fibre is dense) and ℬ is separated.
- (E2) The Jacobian of a smooth proper curve over R with geometrically connected fibres is an abelian scheme
  whose special fibre is the Jacobian of the special fibre (BLR §9.4, Prop. 4).
- (E3) For an abelian variety B of dimension g over `F_p` with Frobenius characteristic polynomial `f_B`:
  isogenous B have the same `f_B`, `f_{B1×B2} = f_{B1}f_{B2}`; for a curve, `f` is `T^{2g} L(1/T)` with
  `L` determined by `#C(F_p), …, #C(F_{p^g})` (Weil; for g = 2: `L = 1 + c1T + c2T² + pc1T³ + p²T⁴`,
  `c1 = N1 − p − 1`, `c2 = (N2 − p² − 1 + c1²)/2`).
- (E4) Poincaré complete reducibility and uniqueness of the isotypic decomposition up to isogeny.

**Lemma 4.1 (proof).** Let `R = Q[r]_{(r − r0)}` with r0 good (a DVR with fraction field K, residue field Q), and
`A, B` two atom Jacobians. (i) If `A ~_K B` then `A_{r0} ~_Q B_{r0}`. (ii) If `A` is not K-simple then `A_{r0}` is
not Q-simple. The same holds with `R = Z_{(p)}`, `F = Q`, `κ = F_p` for an odd prime p at which the atom models at `r0`
are squarefree mod p (a binary form of degree ≥ D − 1 mod p, as `good_model_modp` tests).
*Proof.* By S4b the atom models are smooth proper over R (the hyperelliptic model `y² = f` of a binary form of
even formal degree with unit discriminant), so by (E2) A, B extend to abelian schemes. (i) An isogeny
`u: A → B` and `v: B → A` with `vu = [n]` extend by (E1) and still satisfy `vu = [n]` after specialisation
(E1′, applied to `vu − [n]`), so `u_{r0}` is an isogeny. (ii) If A is not simple there is a non-trivial idempotent
`e ∈ End_K(A) ⊗ Q`; by (E1) its specialisation is an idempotent, non-zero and ≠ 1 (E1′ applied to `e` and
`1 − e`), so `A_{r0}` is not simple. ∎ (Simplicity here is always over the field of definition, K resp. Q: the
argument says nothing about simplicity over `K̄`.)

**Proof of F2 (part 3).** At `r0 = 12201/7360` `lf_frob.py` counts points of every atom model over `F_p`
(genus 1) and over `F_p` and `F_{p²}` (genus 2) for the odd primes `p ≤ 239`, `p ∤ 7360`, at which the model
is good, and checks:
- (a) for each of the 26 pieces and for `C` itself (point count from the five forms directly) at the 40
  primes of good reduction of C: `p + 1 − #(curve)(F_p)` equals the sum of the atoms' traces (a consistency
  check of 2.1–2.3, not needed for the logic);
- (b) atoms of one class have equal Frobenius data (consistency check of §3);
- (c) for every pair of classes of the same dimension there is a prime p at which their data differ (output
  section (c) lists the first such prime for all 120 elliptic pairs and 6 genus-2 pairs);
- (d) each genus-2 class has a prime at which `T⁴ + c1T³ + c2T² + pc1T + p²` is irreducible over Q:
  A₂ at p = 11 (`c1, c2 = 4, 14`), B(LU04) at p = 29 (`0, −10`), B(08L4) at p = 19 (`6, 30`), B(all) at p = 11
  (`4, 14`). The test (`quartic_irreducible`) rules out a rational root (all roots have absolute value √p) and
  every factorisation into monic integer quadratics `(T² + aT + b)(T² + cT + d)`, `bd = p²` (Gauss's lemma); a
  negative control (product of two elliptic factors) is correctly reported reducible.

By (c) and (E3) two classes are not Q-isogenous at r0 (via Lemma 4.1 over `Z_{(p)}`), hence by Lemma 4.1(i) not
K-isogenous; elliptic and genus-2 classes cannot be isogenous for dimension reasons, and a genus-2 Jacobian is not
isogenous to a product of two elliptic classes because it is K-simple. By (d), (E3) (an `F_p`-isogeny `B ~ E1 × E2`
would factor `f_B`) and Lemma 4.1(ii) twice, each genus-2 class is K-simple. (This proves simplicity over
`K = Q(m/n)` only — an irreducible `F_p`-charpoly rules out a splitting over `F_p`, hence over Q and K, but not over a
finite extension — so the genus-2 classes are "abelian surfaces simple over `Q(m/n)`"; geometric simplicity is not
claimed.) With part 1 and (E4), the
multiplicity of each class in `J(C_η)` equals its number of atoms. ∎

**Part 4.** The same argument with K replaced by Q at `r0`: F1 gives `J(C_{r0}) ~_Q ∏ atoms`, (c) and (d) at that `r0`
(with Lemma 4.1 over `Z_{(p)}`) give pairwise non-isogeny and simplicity over Q. `lf_frob18.sh` runs all four
checks at each of the 18 ratios (38–44 primes of good reduction of C each); all 18 runs end `ALL CHECKS PASSED`.
`12201/7360` is one of the 18 rows (the run `lf_frob.py` above is the same ratio), so the total is 18 ratios, not 19.
At `12201/7360` the number of primes of good reduction of C (40, largest 239) agrees with the repository's
`atoms_18.out`.

## 5. Hidden identities (part 5; S6)

S6 computes the 16 j-invariants over Q(r) (from the Jacobian models of §3) and checks:
- `j(E_08) = j(E_LU)`, and the twist parameter between the two Jacobian models is −1 modulo squares in K
  (S6: "twist of E_08 by −1"); −1 is not a square in Q(r), and `j ≠ 0, 1728` identically, so `E_LU ≇_K E_08`,
  while they become isomorphic over `Q(i)(r)`. (The repository writes −4 / −16; the same square class.)
- The Jacobian model of `E_04` has a K-rational 2-torsion point with abscissa `e = −12(r²+1)²` (found by testing
  `c·r^a·(r²+1)^b`); after moving it to `X = 0`, the 2-isogenous curve `Y² = X³ − 2a₂X² + (a₂² − 4a₄)X` of
  `Y² = X³ + a₂X² + a₄X` (Vélu's formula for a 2-isogeny, tier E: Silverman, AEC, III.4.5) has the j-invariant of
  `E_L4`, and the twist parameter is −2 modulo squares: `E_L4 ≅ (E_04/⟨T⟩)^{(−2)}`.
- `j(E′) = 256(r²−r+1)³(r²+r+1)³/(r⁴(r²+1)²)` (equal as rational functions; agrees with REV25-C).

(The repository's further claim that these pairs never become Q-isogenous at rational good `r` belongs to
`LEMMA_F_NOTE.md` §4 and is not covered.)

## 6. Step → how checked

| step | content | how checked |
|---|---|---|
| 1.1 | discriminants, resultants, leading coefficients factor into r, r±1, r²+1, W | `lf_symbolic.py` S1 (exact) |
| 1.2 | genus 49, geometric integrality, `C_T` genus `|T|−1` | prose (Riemann–Hurwitz) + S1 |
| 1.3 | σ, τ automorphisms; `C_T ≅ C_{hT}` | S2, S3 (polynomial identities) |
| 1.4 | conjugation signs `τ̄σ̄τ̄ = σ̄ι^k`, `στ̄σ⁻¹ = τ̄ι^k` | prose (substitution) + S3 |
| 2.1 | `J(C) ~ ∏ J(C_T)` | prose proof (traces on differentials) |
| 2.2–2.3 | Klein quotients, σ/τ recipes, 08LU second split | prose proof; recipes implemented in `lf_model.py` |
| 2 | 39 atoms, genera add up, smooth at all good r0 | S4, S4b (exact interpolation of discriminants) |
| 3 | class membership by transport | prose (1.4) + S5 (independent: Jacobian invariants / substitutions) |
| F1 | ≥ k independent maps at every good r0 | prose from 2.1–3 |
| 4.1 | specialisation of isogenies and simplicity (over the base field) | prose, given (E1), (E2) — tier E; (E1′) proved in the text |
| F2 (c) | classes pairwise non-isogenous | `lf_frob.py` (c) at r0 = 12201/7360, given (E3) |
| F2 (d) | genus-2 classes simple | `lf_frob.py` (d), exact irreducibility test with control, given (E3) |
| F2 | exact multiplicities over K | prose, given (E4) |
| 4 | exactness at the 18 ratios of `atoms_18` (12201:7360 among them) | `lf_frob.py`, `lf_frob18.sh` (18/18 pass) |
| 5 | hidden identities | S6 (exact), Vélu formula tier E |
| (a), (b) | trace identities, equal data within classes | `lf_frob.py` (consistency checks) |

Tier E inputs: (E1) Néron mapping property (BLR §1.2, Prop. 8); (E1′) injectivity of specialisation of homomorphisms
of abelian schemes (argument written out above, using finite étaleness of `𝒜[ℓⁿ]` and density of torsion);
(E2) Jacobians of smooth proper curves over a DVR are abelian schemes (BLR §9.4, Prop. 4); Kani–Rosen (1989) for
the form of Lemma 2.1; (E3) Frobenius characteristic polynomials
and the Weil L-polynomial of a curve over `F_p`; (E4) Poincaré reducibility; Vélu/Silverman III.4.5 for the
2-isogeny formula; the classical invariants I, J of a binary quartic and the Jacobian `Y² = X³ − 27IX − 27J`.

Rerun: `cd lemma_f && python3 lf_symbolic.py > lf_symbolic.out && python3 lf_frob.py > lf_frob.out && sh lf_frob18.sh > lf_frob18.out`
(about 9.7 s, 10.3 s, 190 s on the machine used).
