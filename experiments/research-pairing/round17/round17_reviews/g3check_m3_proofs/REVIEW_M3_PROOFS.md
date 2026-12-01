Written by an AI model, not read by a person.

# Hostile review of `M3_PROOFS.tex` (round 17, Goal 3) — referee g3check, 30 November 2026

**Verdict: NOT BROKEN, with 21 corrections** (0 errors that affect M3-12; 3 errors that do not; 10 gaps, each
closable in one to three lines; 8 points of wording). I found no false step in the chain
Theorem 2.12 → Prop. 3.2 → Theorem 4.10 → Tables 1–3 → Theorem 6.1, and every number I recomputed agrees.
"Not broken" means: I read all 1132 lines of the `.tex` once, line by line, and recomputed the items listed in
§A with my own code. It does not mean the document is proved correct; see §E for what I did not check.

Numbers of statements are those of the PDF (checked with `pdftotext`); line numbers are those of `M3_PROOFS.tex`.

## A. What I recomputed (own scripts, exact unless marked; all end `# matches`)

| script | what | result |
|---|---|---|
| `check_local.py` (sympy, 17 s CPU) | `ω₄` pulled back by `l = w²` along the corner line `a = 1`, the edge line `a + b = 1`, the centre line (charts `α = 1` and `β = 1`, and a second transversal coordinate); at the triple points `(1,0)`, `(0:1:0)`, `(0:1:1)`: `Φ*ω₄` in the `ξ`-plane and the tensor in **both** blow-up charts, with the reduced denominators tested on the whole exceptional line | orders `[2,1,0,1,0]`, `[2,1,0,1,0]`, `[4,1,2,∞,0]`; with `c = s + e` the centre line gives the packet's `[2,1,2,1,0]` (so "Difference 2" of the document is right); `ν = 4` exactly at the three points; orders in `z` exactly `0,1,2,3,4` in all six charts; **no reduced denominator vanishes anywhere on `z = 0`** (the delivered script tests this only at the generic point); restriction to the ramification curve: `db⁴/(b²(1−b²)(4−b²))` (corner), `dc⁴/(c²(c²−1)²)` (centre) |
| `check_web.py` (sympy + mpmath, 9 s) | first integral | the numerator of `dC/da` along a leaf is `−p′·Q(a,b;1,p)` exactly, so it vanishes on all four roots `p` at once; with `p′ = −(Q_a + pQ_b)/Q_p` it is `0 mod Q`; numerically (a test): `C` constant to `2·10⁻³⁸` along 12 integrated branches (3 base points × 4 slopes); the eight listed curves are leaves, `C = ±1` on `Γ_±`; `F_c(p,u,1) = p(p²−u²) − c(u²−1)` (tag (4.7), not in the delivered script); `disc_p Q = −432a²b²DT` |
| `check_genus.py` (PARI, < 1 s) | Riemann–Hurwitz data, points handled as Galois orbits over ℚ, `Γ_+` with another parametrisation (projection from `(½, −½)`) | `α = 0`, `β = 0`: (b, r, genus, components) = (3, 2, **0**, 64); corner (6, 5, 17, 4); edge (5, 4, 5, 8); centre (4, 3, 1, 16); `Γ_±` (6, 3, 5, 32); `a + b = √3` (7, 6, 49, 4): all eight rows equal the tables. Smooth leaf (dual of `K_c`, `c = 3` and `c = 2`): centre cell one point of order 3 and 3 simple points, each other cell one tangency and 4 simple points, 36 distinct odd points, `r = 8`, one component, genus `1 + 36·2⁶ =` **2305**, as the erratum quotes |
| `check_counter.py` (sympy, 18 s) | counterexample and Lemma 2.8 (iv), (v), by the inverse Jacobian (no square roots) | (2.12), (2.13), (2.14) confirmed; pole order `≤ max(0,(m−ν)/2)` in 40 random `ι`-invariant tensors (`m = 2..5`), with equality in all 40 (all had `R_τ ≠ 0`); new example for item 12 below |

`run_of_delivered_proofs_check.txt`: one run of the delivered `proofs_check.py` (61 `[ok]`, `# matches`, 23 s CPU; output
identical to the delivered `.txt`).

Side result, not about the document: with two projections, the multiplicity pattern on a smooth leaf degenerates only
for `c ∈ {0, ±1}`, so 36 odd points and genus 2305 hold for every smooth leaf (computed; the erratum says no second
agent had recomputed 2305). `c = 2` is a leaf through double points (the tangent of `K₂` at the base point of
cell `(1,0)` passes through that of `(0,1)`); the count is still 36.

By hand I re-expanded: the five coefficients of Step 2 (lines 534–536), the five of Step 4 (557–558), all nine forms
(5.7), the roots in (5.4), the cells listed in Tables 1 and 2, (2.5), (2.13), (4.8)–(4.10), the matrix in Lemma 4.9,
and `v(1,0)`, `D′(0,c)`. All correct.

## B. Findings

### Errors that affect M3-12
None found.

### Errors that do not affect M3-12
1. **Line 4, abstract (l. 46), §0 (l. 67–68), NOTES "every tagged identity".** "Every tagged identity is verified by
   `proofs_check.py`" is false. Tags (2.6), (2.7), (4.7) have no check; (1.1), (V-loc), (2.1), (2.2), (2.8), (3.1) are
   definitions or conditions; the script's label "(5.5)" matches no tag of the text. Fix: "The tagged identities
   (1.6)–(1.9), (2.5), (2.10)–(2.18), (4.2)–(4.6), (4.8)–(4.12), (5.1), (5.4), (5.6), (5.7) are re-verified by
   `proofs_check.py`; (2.10), (2.11) only in the case `m = ν = 3`; (2.6), (2.7), (4.7) are not"; add a check of
   (4.7); label the tables (5.5) or rename the script's label.
2. **§6, l. 1068–1069.** "Every polynomial identity used is displayed with its expansion" is not true of (5.6)
   (the identity `4(α²−αβ+β²) = 3E²` is asserted), (5.7) (nine forms stated, none expanded), (1.6) and the
   invariance of `D` in (1.9). They are correct (I expanded (5.7) by hand), but the sentence must read "…is displayed;
   (1.6), (5.6), (5.7) are stated without expansion".
3. **Bibliography, l. 1118.** Title of Bruin–Thomas–Várilly-Alvarado: "quasi-hyperbolicity" (hyphen), per the arXiv
   page of 1912.08908, which gives DOI 10.2140/ant.2022.16.1377 (so ANT 16 (2022), from p. 1377; pages not stated
   on the page I read).

### Gaps (the statement is true; a step is asserted, not proved)
4. **§4.3, l. 707–709, used in Prop. 4.5, l. 759.** "At a smooth point … `p` is the slope of the tangent line" and
   "(3.1) says `Q(a,b;1,p) = 0` in `K(Γ)`" are asserted. `p = δ(b)` is defined algebraically; nothing links it to
   `T_xΓ`. Add: "If `G(a,b) = 0` is the equation of `Γ`, then `G_b ≠ 0` in `K(Γ)` (else `G` would divide `G_b`, of
   lower degree in `b`, and `Γ` would be vertical), and applying `δ` gives `G_a + G_b p = 0`; so at every smooth
   point with `G_b ≠ 0` the vector `(1, p(x))` spans `T_xΓ`. By (3.1) the element `Q(a,b;1,p)` of `K(Γ)` vanishes
   at all but finitely many points of `Γ`, hence is 0."
5. **Lemma 4.9 and Theorem 4.10, case `c = ±1` (l. 809, 840).** "The curve whose dual is the conic" presupposes
   existence and uniqueness, and the tangency criterion `λM⁻¹λᵀ = 0` is used without proof or citation (it is also
   missing from the list of standard facts in §6). Add in the proof of 4.10: "By Lemma 4.3 (iv) a general point of
   `Γ` is dual to a tangent line of the conic `Γ^∨`, so `Γ` lies in the curve (4.12), which is an irreducible
   conic (its form has discriminant ≠ 0); hence `Γ = Γ_c`."
6. **Theorem 6.1 and Prop. 3.2 (l. 1057–1063).** The genus of `C` is replaced by that of `ρ(C)` without a word. Add:
   "`ρ` is an isomorphism off the `E_p`, so `C` and `ρ(C)` are birational and have the same geometric genus."
7. **Table 3 / (5.6), l. 1015–1021.** Prop. 5.2 needs the normalisation `ν`; the text shows only that the three
   quadrics have no common zero. Add: "so the map has degree `2/\deg Γ_+ = 1` and is the normalisation."
8. **Prop. 5.2, "Branch points", l. 913–915.** Only the single quadratic extension is cited. Used and not said: a
   compositum is unramified over `t` iff every `ℂ(t)(√g)`, `g ∈ H̄`, is (Abhyankar is not needed: inertia groups in
   `(ℤ/2)^r` are detected by quadratic subfields). One sentence.
9. **§6, list of standard theorems (l. 1072–1076) is incomplete.** Also used: Lüroth (Prop. 3.2, l. 638: "dominated by
   `ℙ¹`, is rational"); unique factorisation in `O_{ℂ²,0}` (the convention "no pole along a curve ⇒ holomorphic",
   l. 75, used in Lemmas 2.1, 2.5); that the blow-up of an `A₁` point is its minimal resolution and equals the
   quotient by `±1` of the blow-up of `ℂ²` (l. 339–342); the tangency criterion of item 5; the correspondence
   between components of a finite étale cover of a smooth curve and factors of its function algebra (l. 896–897).
10. **§1.2, l. 127–138.** `V` is defined as a set and then treated as an analytic space through (V-loc). Say that
    `V` carries the reduced structure (enough for a statement about curves), or prove that the six quadrics define a
    reduced scheme. The packet's "complete intersection of six quadrics" is not established here and not needed.
11. **Lemma 1.1, proof of (1.3), l. 118–120.** Four of the 20 points are computed ("e.g."); the rest are left to
    "the symmetry group below", a forward reference to §1.3 (no circularity: Lemma 1.3 uses only (1.4), which is
    proved without symmetry). Tables 1–2 use all 20. Either list the 20 solutions or move the definition of `G₈`
    before Lemma 1.1.
12. **§2.4, item (4), l. 484–485.** "may or may not be regular" when `R_τ = 0`, `ν < m`: only the regular case is
    exhibited. Add the other: `(ξ₁dξ₂ − ξ₂dξ₁)dξ₁⁴` (`m = 5`, `ν = 1`, `R_τ = 0`) equals `dz⁴dh/(16z)` in the first
    chart: a pole of order 1, neither 0 nor `(m−ν)/2 = 2` (`check_counter.py`).
13. **Remark 4.8, l. 800–802.** "the pencil is the pencil of cubics through these nine points" is stronger than what
    is shown (the members pass through them). True (the nine points are the complete intersection `F₀ = F_∞ = 0`),
    unused; either add that reason or write "every member passes through".

### Wording
14. **Notation used twice.** `σ`, `τ`: generators of `G₈` (l. 177) and tensors (l. 346, 363); `ν`: order (Def. 2.7)
    and normalisation (Prop. 5.2); `b`: coordinate `β/E` and number of branch points (Table 1 has both in one row);
    `c`: cell, coordinate `β/α`, constant of the pencil, coefficients `c_k`; `C`: curve on `Ṽ` and first integral;
    `E`: coordinate and exceptional curve; `u₀`: the form `a db − b da` (l. 202) and a constant (l. 691);
    `m`: degree, the conic parameter `(m:n)`, the index "mean"; `p`: node and slope; `κ`: order (l. 427) and a
    constant (l. 729); `w`: `w² = l` and the dual coordinate; `T`: set of cells, `T_l`, the quartic in (4.14);
    `S`: surface and set of cells; `v`: tangent vector, unit, parity vector. A referee will stumble at Table 1 and at
    Lemma 2.8. Rename at least `σ, τ` (tensors), `ν` (normalisation) and `b` (branch points).
15. **Lemma 2.8 (iii), l. 375.** "The same holds in the chart `(z′,h′)`" — write the second formula:
    `c′_l = 2^{l−m} z′^{l+(ν−m)/2} G̃′_l`, `G̃′_0(0,h′) = R_τ(h′,1)`.
16. **Lemma 1.3, statement.** It is a new written proof (source: REVIEW CK3-1, "group of order 8", computed). The
    proof is complete and correct (unique line with 4 triple points ⇒ affine; centroid ⇒ linear; 8 maps). The
    script's "(1.5) exactly 8 linear maps" tests only the last sentence (16 matrices with columns in the set), not
    the reduction; say so.
17. **Cor. 5.3.** New written proof, correct (supports partition `S`). State `b ≥ 2` (true for every line) so that
    `2^{b−3}(b−4)` is seen to be an integer.
18. **Lemma 2.8 (v).** New written proof, correct as stated (`c₀` has exactly the pole order, the other `c_l` at
    most that by (iv)); confirmed on 40 random tensors.
19. **"clear / immediate / read off / visibly".** l. 190 ("orbits are read off"), l. 224 ("visibly symmetric"),
    l. 723 ("the converse is clear"), l. 745 ("`C_p` is immediate"), l. 794 ("etc."). Each hides at most one line;
    none hides a computation that fails.
20. **NOTES.md vs TeX.** NOTES lists five differences from the sources, §6 of the TeX four (the packet's
    "(0, ±1)" against `(0, ∓1)` is only at l. 772). Align. The file name in §0 is `ERRATUM_M3.md`; the file
    given with the round is `ERRATUM_M3_with_s5.md`.
21. **Field.** The theorem is proved over ℂ; the packet states it for every algebraically closed field of
    characteristic 0. The document says so (l. 1083); the title of Theorem 6.1 "as stated in the packet" should
    read "as stated in the packet, over ℂ".

## C. The assembly (task 3)

- *Regular + vanishing ⇒ leaf.* Sound. The document does not use a "degeneracy locus": Prop. 3.2 splits curves into
  exceptional / over a cell line / other, and in the third case `πρ` is a local isomorphism at all but finitely many
  points of `C`, so `ω̃₄|_C = Q(γ;γ′)/D·dt⁴` there. Curves with image a point are the `E_p` only (`π` finite).
  Curves in the branch locus are treated by genus (Table 2), not by the web. Curves inside the discriminant
  `abDT = 0` of the web need no separate case: Prop. 4.5 works in `K(Γ)` and uses only `Q = 0` on tangent vectors.
- *Singular members.* `c = 0`, `∞`: three lines each, excluded because `Γ^∨` is not a line (Lemma 4.3 (iii)) and
  because `u² = 1` forces a line; `c = ±1`: line + smooth conic. No non-reduced member. Jacobian computation
  (4.8) rechecked by hand.
- *Reducible preimages.* Prop. 5.2 gives the genus of each component (all components have function field `𝓛`),
  not of the whole preimage; geometric genus throughout (normalisations), so singular leaves and tangencies are
  handled. For cell lines `S` has 8 elements and the count `2^{7−r}` is right.
- *Points at infinity.* Centre line: chart `α = 1`, with `(0:0:1)` a triple point in the orbit of `(0:1:0)`.
  Non-central lines: their only point outside `E = 1` is a triple point. Vertical tangents: finitely many on a
  non-vertical curve; vertical lines by (4.5).

## D. The script against its tags (task 4; all 42 labels of the script read against the text)

Exact and testing what the label says: (1.2), (1.3), (1.4), (1.6), (1.7), (1.8) (with scaling invariance), (1.9),
(2.5), (2.12), (2.13), (2.14), (2.15), (2.16), (2.17), (2.18), (2.21), (2.22), (2.23), (4.2), (4.3), (4.4), (4.5),
(4.6), (4.8), (4.9) (Gröbner elimination in three charts), (4.10), (4.11), (4.12), (5.1), (5.4), (5.7).
Nothing is numerical. Weaker than the label:
- (1.5): orbits tested; "every projective symmetry lies in `G₈`" not tested (item 16).
- (2.10), (2.11): one case `m = ν = 3`; `G̃₀(0,h) = R_τ(1,h)` not tested (NOTES says so; the TeX does not).
- (2.19): sets `de = 0`, `e = 0` instead of pulling back by `e = w²` (equivalent, given (2.22)).
- (2.20): the label is used for two different statements, one of them the content of (2.25).
- (2.24): regularity tested only at the generic point of the exceptional curve (denominator not identically 0 on
  `z = 0`); `check_local.py` tests every point of both charts.
- (5.5): no such tag in the text; point identification goes through `nsimplify` of exact roots.
- (5.6): only "lies on the conic"; not "no common zero", not degree 1.
- Intermediate coefficient lists of Steps 2 and 4: not in the script (rechecked by hand here).

## E. References given "from memory" — for a person to check (I opened none of the books)

Fischer, *Plane algebraic curves*, Ch. 5; Griffiths–Harris, Ch. 2 §4; Lang, *Algebra*, VI §8 and VIII §5;
Stichtenoth, 2nd ed., Prop. 3.7.3; Bruin–Thomas–Várilly-Alvarado Theorem 1.5 and §8; Auel–Singer Remark A.2,
Prop. A.1; MagicNumbers; Vojta; García-Fritz–Urzúa. I opened only the arXiv abstract page of 1912.08908 (item 3).

## F. Not checked

The invariants of `Ṽ`, minimality, the identification with the surfaces of the literature; uniqueness of `ω₄`;
the characteristic-0 reduction; the packet's corollaries; the standard theorems themselves; (5.6) by hand (only by
the delivered script and through my own parametrisation giving the same table); the rows `a ± b = ±√3` other than
`a + b = √3` (symmetry); `(0:0:1)`, `(0:1:−1)` and the other affine triple points (symmetry (1.9), which I checked
only by reading); whether the PDF and the `.tex` agree beyond the theorem numbers; the TeX was not recompiled.
The 2305 side result rests on two projections and on my argument that two cells cannot share an odd point; it is
computed, not proved. Time used: about 85 minutes.

## G. Files (all in `/tmp/w17_g3check/out/`)

`REVIEW_M3_PROOFS.md`; `check_local.py/.txt`; `check_web.py/.txt`; `check_genus.py/.txt`; `check_counter.py/.txt`;
`run_of_delivered_proofs_check.txt`. Run each as `python3 -I check_X.py` (no arguments, no paths, fixed seed in
`check_counter.py`); last line `# matches`.
