> Integrator's note (i17h, run 17; an AI model, not read by a person): the report of m3v, an AI agent that took no part in research round 16, copied unedited from the conductor's reports folder (`reports/m3v.md`, finished 14:35 UTC 30 November 2026). It is the independent verification of Theorem M3-12 of round 16 (`experiments/research-pairing/round16_moonshot/moonshot_m3_bombieri_lang/MOONSHOT_M3.md` §10.5); it wrote its verdicts before it read the round's own review `moonshot_m3_check/REVIEW_M3.md`. Its scripts and outputs, named in it under `/home/claude/conductor/m3v/` (outside the repository), are in `experiments/research-pairing/round16_moonshot/m3_verification/`, unchanged (not its draft fragments `report_*.md`, a failed `pip` log, or `v3_genera_tail.txt`, the traceback of an earlier run of `v3_genera.py`); the Magma request/response log it names (`~/rh-replay/mss/magma_open/m3v_raw.txt` on the owner's Mac, appended by `ask.py`, which sent each script to the public Magma calculator) is there as `m3v_raw.txt` (sha256 `efe26e2a…cda96`): its three inputs are byte-identical to `magma_1_regularity.m`, `magma_2_groebner.m`, `magma_3_genera.m`, and the calculator's lines equal `magma_*_output.txt` up to whitespace, the separators m3v added when it condensed them, and m3v's two reading notes (`magma_3_output.txt` exactly; checked by i17h). Its finding on §10.1 (4) (the "only if" is false) is recorded, without editing the research file, in `moonshot_m3_bombieri_lang/ERRATUM_M3.md`, with what it affects. The tier of M3-12 in `LEDGER.md` (section "Round 16") is C: a written proof whose computational steps were recomputed exactly by two AI agents (the round's reviewer and m3v) with PARI, sympy and Magma; read by no person. The prior-art report on M3-12 is `review_m3p.md`. Run 18 (i18): one credit added in item 4 (marked in brackets), after p18 found that MagicNumbers proved the conic statement of Auel–Singer's Remark A.2 earlier (12 September 2026, `review_m3p.md`, addendum); the report is otherwise unedited.

Written by an AI model (m3v), not read by a person.

# m3v: independent hostile verification of Theorem M3-12 (rational curves on the magic-squares-of-squares surface)

Started: Mon Nov 30 13:43 UTC 2026. Scratch: `/home/claude/conductor/m3v/`. Claim under test:
`/home/claude/untrusted/r16/x/round16/moonshot_m3_bombieri_lang/MOONSHOT_M3.md` §10-11 (Theorem M3-12).

Hard stop: 20:00 UTC 30 Nov (the conductor corrected the brief's "12:00 UTC" at 14:00). Finished at 14:35 UTC.

## Log
- 13:43 UTC start; read brief, common brief, MOONSHOT_M3.md §1-2, §10-11. REVIEW_M3.md not opened.
- 13:50 conductor: use the Magma calculator (via the owner's Mac) as second CAS instead of passagemath; pip install
  stopped. (`sage` in the container is a broken stub: `sage-eval: not found`.)
- 13:52 item 1 (PARI, `v1_regularity.py`, `v1b_controls.py`): omega_4 regular along all 9 lines, at 12 double points,
  on the blow-up of all 8 triple points (ord_t = 0,1,2,3,4 for dt^4..ds^4 at every node; so nu = 4 = m exactly and
  omega_4 is not identically 0 on any exceptional curve). Controls: omega_3 reproduces the paper's simple poles over
  [0:1:+-1] only; omega_4*E/(E+al) fails on its line. Independent valuation routine agrees.
- 13:57 item 2 (PARI, `v2_web.py`): F(a,ap-u,p) identity holds; tensor vanishing locus = 4 points (the triple points
  off E=0); discriminant = 10 lines (8 cell lines of chart, a=0, b=0) x quartic (a^2-b^2)^2+2(a^2+b^2)-3 (not an
  integral curve); line leaves solved homogeneously over all of P^2*: exactly the 9 cell lines, al=0, be=0,
  a+-b=+-sqrt3; first integral verified (X(C)=0, vector field components coprime); pencil singular members exactly
  C=0,+-1,oo (resultant [C-1]^4 C^8 [C+1]^4 + check at infinity; Euler 4+4+2+2=12); duals of C=+-1 conics are
  4(a^2-+ab+b^2)=3 and are leaves.
- 14:00 item 3 (PARI, `v3_genera.py`): genera by exact factorisation of the pulled-back forms: corner cell lines 17
  (4 comps), edge 5 (8), centre 1 (16); al=0, be=0: b=3, r=2, g=0, 64 comps each; a+-b=+-sqrt3: b=7, r=6, g=49;
  conics: b=6, r=3, g=5 (32 comps). Controls: general line g=321; line through a double point g=129.
- 14:00 conductor: hard stop corrected to 20:00 UTC 30 Nov. m3p (prior art) found no contradiction.
- 14:04 Magma check 1 (calculator V2.29-10, `magma_1_regularity.m`, output `magma_1_output.txt`): via the xi-cover
  of the cone (q1^2+q2^2=2q3^2), nu = 4 at all 8 triple points (every coefficient of order exactly 4); lines and
  double points agree with PARI; negative control fails as it should. (Log times before 14:04 corrected from
  estimates to actual.)
- 14:04 item 4 (`v4_search.py`, F_p exhaustive up to PGL2): e=1 (d=2) p=13,37,61,97: no non-constant hit; e=2 (d=4)
  p=13,37,61,73,97, e=3 (d=6) p=13,37, e=4 (d=8) p=13,17: every non-constant hit has image al=0 or be=0.
- 14:06 Magma check 2 (`magma_2_groebner.m`, output `magma_2_output.txt`), Groebner bases: tensor vanishing locus =
  the same 4 points; same discriminant (quartic factor absolutely irreducible, genus 1); line leaves = the same 15
  lines; singular pencil members C^3 - C (plus C = oo); first integral identity true.
- 14:06 item 3 second formula: Kani-Rosen sum of genera of the quadratic subcovers, counted in PARI
  (`v3b_kani_rosen.py`) and recomputed with Magma's function-field Genus (`magma_3_genera.m`, output
  `magma_3_output.txt`): 0, 0, 49, 49, 5, 5, 17, 5, 1 -- all equal to the Riemann-Hurwitz values.
- 14:19 item 4 over Q (`v4b_search_Q.py`, exact integers): e=1 |coeff|<=6, e=2 |coeff|<=3, e=3 |coeff|<=2,
  twists c in {+-1,+-2,+-3,+-5,+-6,+-7}: only al=0 / be=0 images. F_p: p=23 e=4 and p=11 e=5 (d=10) done, same.
- 14:19 side finding on 10.1(4): the 'only if' of 'regular along E_p iff nu >= m' is false (counterexample
  (xi1 dxi2 - xi2 dxi1) dxi1^2, nu=1 < m=3, regular on the blow-up). Not used by M3-12; it is used by the scans
  M3-D (10.3 last column) and M3-S (11.1). Started a direct test of the true regular subspace of H_4 (`v1c_m4_space.py`).
- 14:30 F_13 e=5 (d=10) done: only al=0/be=0 (843 s); F_29 e=4 not run. `v1c_m4_space.py` +
  `v1d_m4_identify.py`: inside the bundle's 6-dim H_4, the subspace regular on all 256 exceptional curves (true
  criterion, blow-up chart, conditions at 3 generic s; rank 5 of 240 conditions) is 1-dimensional, spanned by
  -37 T5 + 1845 T6 = -omega_4/2 exactly. So M3-D's '1' at m=4 survives the corrected criterion; m=5..8 not retested.
- 14:31 report assembled; REVIEW_M3.md read and compared (same verdict; same F1; difference noted).

## Verdicts (written before opening REVIEW_M3.md)

**Bottom line: Theorem M3-12 holds.** Every step was recomputed with my own formulation in exact arithmetic, in
PARI (cypari2, PARI 2.17.4) and, for the regularity, the web, the line leaves, the pencil and the genera, a
second time in Magma (public calculator, V2.29-10). The 4-differential `ω₄` is regular on all of `Ṽ`; the
integral curves of its web are exactly the list below; the only rational ones whose preimages contain rational
curves are `α = 0` and `β = 0` (64 conics each); and an independent search that does not use `ω₄` (all
parametrisations of plane degree `d ≤ 8`, and `d = 10` at two primes, over several `F_p`; small height over `Q`)
finds nothing else. One logical defect in §10.1 (4) was found ("iff" should be "if"); it does not touch M3-12 but
does weaken the "regular on Ṽ" counts of §10.3 and the scan M3-S of §11.1 (details under item 1).

Restated claim with every hypothesis. `V ⊂ P⁸` (coordinates `z_ij`, `i, j ∈ {−1,0,1}`) is the set where
`(z_ij²)` is a 3×3 magic square, i.e. `z_ij² = E + iα + jβ` for some `(E : α : β)`; `V → P²` is the
`(Z/2)⁸`-quotient, branched on the nine cell lines. `V` is a complete intersection with isolated singularities,
hence normal, so it is this Kummer cover; its singular points are exactly the 32 points over each of the 8
triple points of the arrangement, each locally `z₃² = (z₁² + z₂²)/2` (an `A₁` node; checked: the middle cell of
each triple is the average of the outer two). `Ṽ` = blow-up of the 256 nodes. Claim: the irreducible curves of
geometric genus 0 on `Ṽ` are the 256 exceptional curves and the 128 components of the preimages of `α = 0`, `β = 0`.

### Item 1. Regularity of `ω₄` on `Ṽ` — **holds**

My formulation (chart-free). With `w = x × dx` (`w₀ = α dβ − β dα`, `w₁ = β dE − E dβ`, `w₂ = E dα − α dE`),
`ω₄ = Ñ(x; w) / (E² ∏₈ ℓ)`, `Ñ = E²w₀⁴ − α²w₁⁴ − β²w₂⁴ − 3(α²+β²)w₁²w₂² − 4αβ w₁w₂(w₁²+w₂²) + 3E²w₁²w₂²`;
weight 10 over weight 10, and `w(λx) = λ² w` exactly (the `dλ` terms cancel), so it is a well-defined rational
section of `S⁴Ω_{P²}`; restricted to `E = 1` it equals the brief's formula identically (PARI and Magma). Its only
poles are on the nine cell lines (centre line `E = 0` with `E²`). It is pulled back along explicit local
parametrisations of `V`/`Ṽ` (a lift `x = M⁻¹(1, A, B)` with `A, B` two cell forms, so that the cover is exactly
`z₁² = A, z₂² = B`):

| locus | local chart | result (PARI `v1_regularity.py`; Magma `magma_1_regularity.m`) |
|---|---|---|
| general point of each of the 9 lines (incl. `E = 0`) | `f = w²`, `s` | ord_w of the coefficients of `dw^(4−k) ds^k`: `[2,1,0,1,0]` (8 lines), `[2,1,2,1,0]` (centre): all ≥ 0 |
| 12 double points (`V` smooth) | `A = w₁², B = w₂²` | every coefficient regular at 0 |
| 8 triple points, blow-up chart | `z₁ = t, z₂ = ts, z₃ = tr` (`A = t², B = t²s²`), both charts | ord_t of the coefficients of `dt^(4−k) ds^k` = `[0,1,2,3,4]` at all 8 points: regular along every exceptional curve, and **not** identically 0 there |
| 8 triple points, `ξ`-cover (Magma) | `z = (q₁, q₂, q₃)(ξ)`, `q₁² + q₂² = 2q₃²` | all coefficients regular at 0, order exactly 4 = m (`ν = 4`, as claimed) |

One chart per triple point suffices: the 32 nodes over it are permuted by the deck group `(Z/2)⁸`, under which `ω₄` (trivial character) is invariant, and all have the same local model. Points not on a cell line: `V → P²` étale, `ω₄` regular. Remaining points of the lines and of the exceptional
curves: finitely many, `Ṽ` smooth, Hartogs for the locally free `S⁴Ω`. Controls: an independent valuation routine
gives the same orders; `ω₃` (corner character) reproduces exactly the paper's behaviour (simple poles only over
`[0:1:±1]`, `ν = 1` there, `ν = 5` at `[0:0:1]`, `[0:1:0]`, `ν = 3` elsewhere); `ω₄·E/(E+α)` fails on its line
(`[0,−1,−2,−1,−2]`) in both systems. The vanishing locus of `ω₄` as a tensor (item 2) is finite, and along the
ramification and exceptional curves some coefficient has order 0, so no curve lies in it.

Logic of §10.1:
- (2) pole criterion: correct (`df = 2w dw`; change of transversal coordinate only moves terms to higher `k`,
  where the allowance `⌊k/2⌋` is not smaller).
- (4) node criterion: the **"if"** is correct (a degree-`ν` term becomes `z^((ν+2r−m)/2) dz^(m−r) dη^r`, so
  `ν ≥ m` suffices; the `C²_ξ → cone` quotient is étale off 0, so the pull-back is polynomial by Hartogs). The
  **"only if" is false**: the term with `r = 0` is the radial contraction of the leading form, which can vanish
  identically. Counterexample: `(ξ₁dξ₂ − ξ₂dξ₁)·dξ₁²` (`m = 3`, `ν = 1`, ±1-invariant) equals `¼ dη·dz²` in one
  chart and `−¼η'²dz'²dη' − η'z'dz'dη'² − z'²dη'³` in the other: regular along `E_p`. (The formula `ν = 4δ + 3m`
  itself is exact: pull-back by the finite map `ξ ↦ (q₁², q₂²)` is injective and respects the grading.)
  M3-12 uses only the "if" (and for `ω₄` the true order is exactly 4), so **M3-12 is unaffected**. Affected: the
  column "regular on Ṽ" of §10.3 and the scan M3-S of §11.1 compute the subspace with `ν ≥ m`, which may be
  smaller than the regular subspace; "no second regular tensor for `m ≤ 8`" is proved only for tensors with
  `ν ≥ m` at every node. Replacement text for §10.1 (4), last sentence: "So the tensor has a pole of order at most
  `(m − ν)/2` along `E_p`; in particular it is regular along `E_p` if `ν ≥ m`. (The converse fails: a leading
  form whose contraction with the radial vector field vanishes can be regular with `ν < m`, e.g.
  `(ξ₁dξ₂ − ξ₂dξ₁)dξ₁²`.)" and in §10.3/§11.1 "regular on Ṽ" → "with `ν ≥ m` at every node (a sufficient
  condition for regularity on Ṽ)". (Direct test for `m = 4` in `v1c_m4_space.py`; result under item 1b below.)
- (5) restriction to curves: correct (`ν*ω ∈ H⁰(P¹, O(−2m)) = 0`; for genus 1 `K` is trivial). The pull-back to
  `C̃` of `ω₄` equals the pull-back of `Q(γ')/D (ds)⁴` through `C̃ → Γ ⊂ P²` because `C̃ → Γ̃` is generically
  étale and `V → P²` is étale off the cell lines; so `ω₄|_C = 0` iff `Γ` is an integral curve of `Q = 0`.

### Item 2. The web and its integral curves; completeness — **holds**

PARI `v2_web.py`, Magma `magma_2_groebner.m` (Gröbner bases, a different method from the PARI resultants).
- `F(a, b, p) := N(da = 1, db = p)` satisfies `F(a, ap − u, p) = 2apu(p² − 1) + (u² − 1)(u² − 3p²)` identically.
- Vanishing locus of `ω₄` as a tensor: the five coefficients have gcd 1; common zeros (both systems) are the 4
  points `(a, b) = (±1, 0), (0, ±1)` (the triple points off `E = 0`). No curve; nothing is a leaf "for free".
- Discriminant of the quartic form in `(da : db)`: the 8 cell lines of the chart, `a = 0` (double), `b = 0`
  (double), and the quartic `(a² − b²)² + 2(a² + b²) − 3` (absolutely irreducible, geometric genus 1, Magma). The
  lines are integral curves; the quartic is not (`N(tangent)` not ≡ 0 on it). So the discriminant contributes no
  singular solution outside the line list.
- Lines, solved homogeneously over all of `P²*` (on a line `x × dx` is a constant multiple of the line's
  coordinate vector `c`, so the line is a leaf iff the conic `Ñ(x; c)` contains it): exactly 15 lines over `Q̄` —
  the 9 cell lines, `α = 0`, `β = 0`, and `a ± b = ±√3` (PARI resultants + case `c₀ = 0`; Magma elimination
  ideal: 13 Q-components = these 15 lines). This includes vertical lines and lines through the origin.
- Non-linear `Γ`: the dual curve is not a point, `p` is non-constant on it, and `du = a dp` along it, so `Γ^∨` is
  invariant under `X = 2pu(p²−1)∂_p − (u²−1)(u²−3p²)∂_u` (components coprime: no curve of zeros). First integral
  re-derived, not only checked: with `U = u²` the equation is the Riccati equation
  `dU/dp = −(U − 1)(U − 3p²)/(p(p² − 1))`, which has the particular solution `U = 1`; its general solution is
  `U = (p³ + C)/(p + C)`, i.e. `C = p(p² − u²)/(u² − 1)` (`X(C) = 0` also checked in both systems). Hence `Γ^∨`
  lies in a member of the pencil `C(u²w − w³) = p³ − pu²`, whose base points are the 9 points dual to the cell
  lines (distinct). Singular members: `C ∈ {0, ±1, ∞}` only (PARI: resultant `C⁸(C−1)⁴(C+1)⁴`, smooth at `w = 0`;
  Magma: elimination ideal `(C³ − C)`; and `4 + 4 + 2 + 2 = 12 = e(rational elliptic surface)`): `C = 0, ∞` are
  three concurrent lines (duals of points), `C = ±1` are the line `p = ∓1` plus the conic `u² = p² ∓ p + 1`,
  meeting in two distinct points (`I₂`). Duals: the conics `Γ_∓ : 4(a² ∓ ab + b²) = 3` (envelope computed; `N ≡ 0`
  on them, checked on a rational parametrisation). Every other member is a smooth cubic, whose dual has geometric
  genus 1 (Gauss map birational in characteristic 0).
- **Complete list of integral curves of the web:** the 9 cell lines; `α = 0`, `β = 0`; `a ± b = ±√3`; `Γ₊`, `Γ₋`;
  the duals of the smooth members of the pencil (genus 1). No other curve can occur: lines are classified
  directly, and every non-line integral curve has its dual in a member of the pencil.

### Item 3. Genera of the preimages — **holds**

PARI `v3_genera.py`: exact parametrisation over `K` (`Q` or `Q(√3)`), the nine forms pulled back and factored
over `K`; parity vectors at every point (tangencies and passages through double/triple points are just
valuations); `b`, `r`, `g = 1 + 2^(r−2)(b − 4)`. Second formula: `g = Σ_χ g(y² = f_χ)` over the `2^r − 1`
quadratic subcovers (Kani–Rosen), genera counted in PARI (`v3b_kani_rosen.py`) and recomputed with Magma's
function-field `Genus` (`magma_3_genera.m`).

| curve | intersection data | b | r | genus | components | Magma Σ g_χ |
|---|---|---|---|---|---|---|
| corner cell line (`E ± α`, `E ± β`) | 6 points | 6 | 5 | 17 | 4 | 17 |
| edge cell line (`E ± α ± β`) | 5 points | 5 | 4 | 5 | 8 | 5 |
| centre line `E = 0` | 4 points (each on 2 others) | 4 | 3 | 1 | 16 | 1 |
| `α = 0`, `β = 0` | 3 triple points, 3 lines each | 3 | 2 | **0** | 64 each | 0 |
| `a ± b = ±√3` | through one triple point at infinity, transversal to the other 6 lines | 7 | 6 | 49 | 4 | 49 |
| `4(a² ∓ ab + b²) = 3` | tangent to 6 lines, 2 points on each of 3 | 6 | 3 | 5 | 32 | 5 |
| dual of a smooth cubic of the pencil | — | — | — | ≥ 1 (dominates a genus-1 curve) | — | — |

Controls: a general line gives `b = 9, r = 8, g = 321`; a line through a double point `g = 129`. So the rational
curves of `Ṽ` that are not exceptional are exactly the 128 components over `α = 0`, `β = 0`. **Confirmed.**

**Item 1b (test of the flawed criterion at `m = 4`).** `v1c_m4_space.py`: the bundle's 6-element basis of `H_4`
(trivial character; file parsed only after a character whitelist; its dimension 6 is the bundle's and was not
recomputed) pulled back to the blow-up chart at all 8 triple points; the polar parts in `t` give 240 linear
conditions (3 generic values of `s`) of rank 5. The regular subspace is 1-dimensional, spanned by
`−37·T₅ + 1845·T₆`, which equals `−½ ω₄` exactly (`v1d_m4_identify.py`). So at `m = 4` the answer "1" of §10.3
is right even with the true criterion; for `m = 5, …, 8` (M3-S) it was not retested.

### Item 4. A test that does not use `ω₄` — **holds (no counterexample; a test, not a proof)**

Reduction used (proved here). Let `φ = (E, α, β): P¹ → P²` (binary forms of degree `d`, no common zero) lift to
`V`. Then every `ℓ_ij(φ) = g·y_ij²` with one squarefree `g`; a zero of `g` would be a common zero of all nine forms,
hence of `E, α, β`; so `g` is constant, **`d = 2e` is even and every cell form pulls back to a constant times a
square** (`e` = degree of the curve's map to `P⁸`). Search (`v4_search.py`, exact over `F_p`): put `E = Y₀²` with
`Y₀` running over representatives of the `PGL₂(F_p)`-orbits of binary forms of degree `e` (computed by
union-find on generators), list all `G = cY²` (`Y` any form of degree `e`, `c ∈ F_p*`) with `2E − G` a constant
times a square (then `E + α = G`, `E − α = 2E − G`), and test the four forms `E ± α ± β` on all pairs
`(G₁, G₂)`. Exhaustive for each `(p, e)`; it finds every curve of `P⁸`-degree dividing `e` that has a model over
`F_p`. Non-constant hits are classified by the image of `φ` (point / which line / curve of degree ≥ 2).

| field | e (plane degree d = 2e) | non-constant hits |
|---|---|---|
| `F_13, F_37, F_61, F_97` | 1 (d = 2) | none |
| `F_13, F_37, F_61, F_73, F_97` | 2 (d = 4) | only images `α = 0`, `β = 0` (the conics) |
| `F_13, F_37` | 3 (d = 6) | only `α = 0`, `β = 0` (conics with a common factor) |
| `F_13, F_17, F_23` | 4 (d = 8) | only `α = 0`, `β = 0` (conics, double covers of conics) |
| `F_11`, `F_13` | 5 (d = 10) | only `α = 0`, `β = 0` |
| `Q`, coefficients ≤ 6 / 3 / 2, twists `c ∈ {±1, ±2, ±3, ±5, ±6, ±7}` (`v4b_search_Q.py`) | 1 / 2 / 3 | none / only `α = 0`, `β = 0` / only `α = 0`, `β = 0` |

No hit lies on any other line (in particular not on `α = ±β`, `α = ±2β`, `β = ±2α`, nor on `a ± b = ±√3` at
primes where `√3` exists) and none has an image of degree ≥ 2. This covers in particular all conics of `V ⊂ P⁸`
(`e = 2`) with a model over these fields: consistent with "the 128 conics are all the conics on V" (the question
Auel–Singer leave open in their Remark A.2, as reported by m3p; answered earlier by MagicNumbers, 12 September 2026,
`review_m3p.md` addendum); for a proof of that statement one uses M3-12 or MagicNumbers' elementary argument [credit
added in run 18 by the integrator i18, after the prior-art search of p18].

### Item 5. The corollary — **holds**

A non-constant rational family of 3×3 magic squares of squares over `C` is a non-constant rational map
`P¹ ⇢ V` (entries `z_ij(s)²`, up to a common factor); its image is a rational curve, whose strict transform in
`Ṽ` is rational and not exceptional, hence one of the 128 conics; their points have `α = 0` or `β = 0`, i.e. the
entries take the values `E, E ± β` (or `E, E ± α`), each three times. Families with some entry identically 0
lie over a cell line (genus 17, 5, 1): no rational family. Points of the exceptional curves map to nodes, where
three cells in arithmetic progression vanish: degenerate too, but they are not families. "Any field of
characteristic 0": a family over `K` gives one over `Q̄ ⊂ C` (finitely generated subfield). Correct as stated.

### Item 6. Magma — **done (run, not just written)**

Per the conductor's instruction the Magma checks were run on the public calculator through the owner's Mac
(`~/rh-replay/mss/magma_open/ask.py`; raw XML appended to `m3v_raw.txt` there): `magma_1_regularity.m`
(regularity at lines, double points, and at the 8 triple points through the `ξ`-cover; 0.09 s),
`magma_2_groebner.m` (vanishing locus, discriminant, line leaves by elimination, pencil, first integral; 0.08 s),
`magma_3_genera.m` (genera by Kani–Rosen with Magma's `Genus`; 0.39 s). All three outputs agree with PARI
(`magma_*_output.txt`). `magma_1_regularity.m` is the item-6 script (it fits the 60 s limit by a wide margin).

## Comparison with `moonshot_m3_check/REVIEW_M3.md` (read only after the verdicts above were written)

- **Same verdict**: M3-12 holds. Same numbers everywhere they overlap (orders 0 along ramification and
  exceptional curves; `ω₃` poles over `[0:1:±1]`; 15 line leaves; singular members `C ∈ {0, ±1, ∞}` with the
  same `4+4+2+2 = 12` count; discriminant factor `T = (a²−b²)² + 2(a²+b²) − 3`, not a leaf; genera 0/5/49/5 and
  17/5/1; 64+64 conics).
- **Same defect found independently**: their F1 = my item-1 finding ("iff" → "if" in §10.1 (4)). **Difference**:
  REVIEW says "Only the 'if' is used". That is true for M3-12, but not for §10.3's column "regular on Ṽ" and
  §11.1 (M3-S), which use `ν ≥ m` to *exclude* tensors; there the converse is what is needed. I checked `m = 4`
  directly (true regular subspace of the bundle's `H_4` = `⟨ω₄⟩`, so "1" stands); `m = 5…8` remain unproved as
  stated ("no second regular tensor") — they hold for the `ν ≥ m` subspaces only. (REVIEW_M3 reviews §10 only.)
- **Different methods, so the two checks are complementary**: REVIEW used sympy/PARI with a local-coordinate
  computation upstairs plus a numerical tangent-vector test; I used PARI with explicit double-cover/blow-up
  charts and a Magma re-run through the `ξ`-cover (a different parametrisation of the node), Gröbner bases for
  the web, and Kani–Rosen genera in Magma. REVIEW's searches are of invariant conics and power-series leaves of
  the web (they use the web); my item-4 search does not use `ω₄` at all (it enumerates rational curves on `V`
  directly, `P⁸`-degree ≤ 4, and 5 at two primes) — the test the brief asked for.
- Their F2 (state the dual argument without parametrising by `p`) is a presentational improvement; my version
  (`p` is non-constant on the dual of a non-line, then a Riccati equation whose general solution is the pencil)
  is also complete. Their F3 (add `C = ∞`, Euler count) and F4 (one sentence for "any field of characteristic
  0") I agree with; both are in my items 2 and 5.
- Not in REVIEW, found here: the explicit counterexample to the converse in §10.1 (4); the `m = 4` test of the
  scans' criterion; the direct `ω₄`-free search for rational curves on `V` up to plane degree 8 (10 at
  `p = 11, 13`); the derivation of the first integral; the Magma confirmations.
- Not done here that REVIEW did: the enumeration of the 69 lines through two special points; the numerical
  tangent-vector test; the literature check (m3p covered prior art).

## Replacement texts (exact)

- §10.1 (4), last two sentences → "So the tensor has a pole of order at most `(m − ν)/2` along `E_p`; in
  particular it is regular along `E_p` if `ν ≥ m`. The converse fails in general (the contraction of the leading
  form with the radial vector field can vanish; e.g. `(ξ₁dξ₂ − ξ₂dξ₁)dξ₁²` has `ν = 1 < m = 3` and is regular). ∎"
- §10.3, header of the last column → "with `ν ≥ m` at every node (sufficient for regularity on `Ṽ`), trivial
  character"; add under the table: "For `m = 4` the subspace of `H_4` regular on `Ṽ` (exact criterion) is also
  `⟨ω₄⟩` (m3v, `v1c_m4_space.py`)."
- §11.1, row "of which regular on `Ṽ`" → "of which with `ν ≥ m` at every node"; first consequence → "no second
  tensor with `ν ≥ m` at every node for `m ≤ 8` other than `ω_4²`, in any character (regular tensors with
  `ν < m` at some node were not excluded for `m ≥ 5`)."
- §10.5 M3-12 status line: unchanged statement; add "independently re-verified (m3v, PARI + Magma, exact)".

## Scripts and outputs (all in `/home/claude/conductor/m3v/`)

`v1_regularity.py`/`.txt`, `v1b_controls.py`/`.txt`, `v1c_m4_space.py`, `v1d_m4_identify.py` (item 1);
`v2_web.py`/`.txt` (item 2); `v3_genera.py`/`.txt`, `v3b_kani_rosen.py`/`.txt` (item 3); `v4_search.py`,
`v4_search_small.txt`, `v4_search_a.txt`, `v4_search_b.txt`, `v4_search_c.txt`, `v4b_search_Q.py`/`.txt` (item 4);
`magma_1_regularity.m`, `magma_2_groebner.m`, `magma_3_genera.m` and `magma_*_output.txt` (Magma);
`bundle_data/sd_basis_m4.txt` (copied bundle data, used only by `v1c`/`v1d`). Nothing from the bundle was run.
Run with `python3 -I -B <script>` from that folder (cypari2, numpy; `v4b` also sympy).

## Not done

`F_29`, `e = 4` (stopped to free the core); plane degree ≥ 12 in the search; the true-criterion retest of
M3-S for `m = 5…8`; the dimension `dim H_4 = 6` itself (taken from the bundle for item 1b only); the genus-1
statements (M3-14 to M3-17) beyond what M3-12 needs; the 69-line enumeration and literature (done by
REVIEW_M3 and m3p).

## Final

**M3-12 holds** (tier: every computational step recomputed by m3v in exact arithmetic in PARI and, for
regularity, web, line leaves, pencil and genera, again in Magma; arguments re-derived; read by no person). The
one defect found, the false converse in §10.1 (4), does not touch M3-12; it leaves the "no second regular tensor"
counts of §10.3 (last column) and §11.1 (M3-S) proved only for the `ν ≥ m` subspaces (the `m = 4` count is
confirmed with the exact criterion). The `ω₄`-free search found no rational curve on `V` other than the 128
conics up to plane degree 8 (10 at two primes). No message to `main` was needed (nothing fails).
