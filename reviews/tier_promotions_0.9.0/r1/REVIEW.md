# Review r1: tier-promotion batch w1 (Lemma F, Δ = 1/2, generic rank lower bounds)

Separate AI review (Claude), not a reading by a person

- Material reviewed (read-only): `tier-promotions/w1/` (ITEM_REPORT.md; lemma_f/, delta_half/, generic_rank_lower/).
- Repo: `magic-square-of-squares-lean`, branch `tierwork`, HEAD `2b489fc` (read-only).
- Date: 2026-12-04. Memory was not used.
- Tools: Python 3.13, PARI/GP 2.19.1 (cypari2), SymPy 1.14.0, python-flint 0.9.0. Nothing was installed.

## 0. Method

1. **Checksums.** `sha256sum -c SHA256SUMS` was run in each of the writer's three folders. All files were OK. ITEM_REPORT.md is not covered by any checksum file. That is a note, not a gap.
2. **Writer's programs.** Each was rerun from a copy in `/home/claude/scratch_r1/` with `python3 -I`. A small runner (`scripts/runner.py`) puts the script's own folder back on `sys.path`, because `-I` removes it. The outputs are in `rerun_writer/`. They are byte-identical to the writer's `.out` files. The one exception is `lf_frob18.out`, which differs only in timing lines; it still reports 18/18 ALL CHECKS PASSED.
3. **My own recomputation.** These scripts do not import the writer's code; they build the models from the definitions. They are `scripts/r1_lemmaf.py`, `r1_lemmaf18.py`, `r1_delta.py` and `r1_grl.py`, with outputs in `outputs/`. All four end with ALL CHECKS PASSED.
4. **Literature.** Loughran–Smeets (arXiv:1511.08027) was checked against the arXiv PDF: eq. (1.4), Thm 1.2, the definition of "almost smooth", Lemma 3.11, and its citation [10, Prop. 3.1.2]. Gusić–Tadić (arXiv:1409.7189v2) was checked for Thms 1.1 and 1.3. BLR, AEC, Katz–Mazur and Mazur were checked from standard knowledge of the statements. Where the cited number is imprecise, this is flagged.

Verdict vocabulary follows the repo's style: "holds", "holds, with gaps G1…Gk (wording / proof)", "does not hold".

---

## 1. Lemma F: decomposition of J(C_η) into 39 atoms / 20 isogeny classes

### 1.1 Step-by-step

| Step | Status | Note |
|---|---|---|
| §1 Set-up: the (Z/2)⁵ cover and the characters χ_T; C_T: y² = ∏_{j∈T} F_j | holds | My `r1_lemmaf.py` rebuilds all 39 atoms independently, and they are identical to `lf_model.py`'s. |
| Lemma 2.1: J(C_η) ~ ∏_T J(C_T) (Kani–Rosen type) | holds, gap G2 | The orthogonality is right. But the text says π_{T'*}π_T^* "acts on differentials by the character sum" without saying how. Its cotangent map is trace∘pullback, and the same character sum vanishes. Either say this or cite Kani–Rosen (Math. Ann. 284, 1989) directly. |
| §2 Extra symmetries σ: t→−t, τ: t→1/t; Klein quotients; signs τ̄σ̄τ̄ = σ̄ι^k | holds | The conjugation signs were rechecked symbolically. |
| §3 39 atoms (29 of genus 1, 10 of genus 2) in 20 classes, multiplicities 4,2,2,1,1,2,2,2,2,2,2,4,1,1,1,2,2,2,2,2 | holds | Confirmed independently. Discriminants of all binary forms are supported on r, r±1, r²+1, Q1, Q2. The symbolic j-invariants and twist classes and every class isomorphism were rechecked. Only E_08 and E_LU share a j-invariant, and their twist class is −16 ≡ −1, so they are not isomorphic. The formula for j(E′) is confirmed. E_L4 is the −2-twist of a 2-isogenous image of E_04, as stated. |
| §4 Exactness: charpoly(piece) = ∏ charpoly(atoms) | holds, wording gap G1 | Confirmed at r0 = 12201/7360 in 1,272 comparisons (p < 60, `hyperellcharpoly`). Also confirmed at all 18 `atoms_18` ratios. But 12201:7360 *is* one of the 18 rows, so "19 ratios" is wrong; it is 18. |
| §5 Distinctness: 16 elliptic classes pairwise non-isogenous; 4 genus-2 classes simple and distinct | holds, wording gap G4 | Confirmed by conductors or a_p. The genus-2 charpolys are irreducible: A₂ and B(all) at p = 11, B(LU04) at p = 29, B(08L4) at p = 19, and the four are pairwise different. This proves simplicity **over ℚ(m/n)** at the specialisation, and so over the generic point via (E2). It does not prove geometric simplicity, so the text must say "simple over ℚ(m/n)". |
| §6 Passage from specialisation to the generic fibre | holds, gap G3 | The argument is correct. The tier-E citations need to be made precise; see below. |

### 1.2 Tier-E dependencies (all are named by the writer; precision fixes in G3)
- (E1) Néron mapping property → BLR §1.2, Prop. 8. The writer cites "BLR 1.2", which is too loose.
- (E2) Injective specialisation of Hom(A, B) for abelian schemes over a connected base. Spell out the argument: torsion of an abelian scheme is finite étale over a connected base, and torsion is dense. The Jacobian is an abelian scheme by BLR §9.4, Prop. 4.
- Weil conjectures for curves and Frobenius charpolys; Poincaré reducibility; Vélu's 2-isogeny formula. These are standard and correctly used.

### 1.3 Labels (G5)
The writer says the E_a/E_b labels were "not checked" against the repo. I checked: `item16/atoms.py` uses the same recipe, so the labels match. That note can be removed. A separate warning is needed, though. `G1_FULL_SYSTEM.md` Result 4 uses "E_a" for f0·g4·f8, which is Lemma F's **E′**. That is a label clash, and the LEDGER entry should mention it.

### 1.4 Proposed LEDGER wording
The wording is acceptable after two changes:
- "at 12201:7360 and the 18 rows" → "at the 18 rows of atoms_18 (12201:7360 among them)";
- "simple abelian surfaces" → "abelian surfaces simple over ℚ(m/n)".

### 1.5 Verdict
**Lemma F: holds, with gaps G1–G5 (G1, G4, G5 wording; G2, G3 proof, minor).**
May be raised to tier C **after fixes**. All gaps are local edits, and no mathematical claim changes.

---

## 2. Δ = 1/2 (Loughran–Smeets δ over the model M; two corrections to MS §8.3)

### 2.1 Step-by-step

| Step | Status | Note |
|---|---|---|
| D1: discriminant locus and factor supports | holds | Confirmed (`r1_delta.py`). |
| D2: x = 0, ±1, ∞, where \|R_D\| = 16 and all c_T are squares, so δ = 1 | holds | Confirmed. |
| D3(a)–(c): roots of Q1 and Q2, where R_D = {∅, 08LU} and c = (2mnS)² is a square, so δ = 1 | holds, proof gap (part of G2) | Confirmed. The writer never proves that the fibre is **reduced** there. My check supplies it: at those roots the common roots are exactly F0&FL, F0&FU, F8&FL and F8&FU. The curves meet transversally, and neither curve is tangent to the fibre. So N is regular there, and the fibre is reduced with ordinary nodes: two geometric components, each defined over κ(D), meeting in 32 points. |
| D3(d): x = i, where \|R_D\| = 4, with triple points at t = ±1, 0, ∞ and the points (i, ±i) | holds, gap G4 (cosmetic) | Confirmed. The uniformiser π equals ½l_a + ½l_b at t = ±1, and has coefficients ¼, ¼ at t = 0 and ∞; the other forms are units. So these are A₁ points, and their exceptional curves have multiplicity 2. At (i, ±i), t²+1 has linear part 2i·s, so the points are A₁ points w² = uv. The values (−2, 2, ±8, ∓8) are each 2·(square) in ℚ(i), and 2 is not a square in ℚ(i). So the Galois element γ: √2 → −√2 flips all four y_j and fixes none of the 32 points, which gives δ = 1/2. The text writes "(π, t∓i)". It should be (π, t²+1), or the reader should be told the ring is completed with coefficient field ℚ(i). |
| I1: irreducibility of V | holds, gap G3 | The argument needs one more sentence: V has no 2-dimensional component inside {v(h+f) = 0}. That holds because those loci are 1-dimensional. |
| Use of LS Thm 1.2 and Lemma 3.11 | holds, citation note G5 | Thm 1.2 needs X proper and smooth over ℚ with a geometrically integral generic fibre; these are satisfied. Lemma 3.11 gives birational invariance of δ for proper, almost smooth, integral models over a DVR. "Regular ⇒ almost smooth" is LS's own citation [10, Prop. 3.1.2] (= BLR 3.1/2); the writer's BLR 3.1/2 reference is the same result. |
| Conclusion Δ = 1/2 | holds | It follows from D2, D3 and LS. |

### 2.2 G1: error in attribution
PROOF.md and ITEM_REPORT.md say the triple-point exceptional curves were "missed by REV25-C". That is **false**.
- `reviews/review_rev25c.md`, line 25 and Decision A (lines 200–210), already records "2·(exceptional curves over the triple points (i,±1),(i,0),(i,∞))".
- `docs/RECONCILE_0.8.5.md`, item RC-37, says the same.

Only MS §8.3's own text leaves them out. The sentence must be changed to "omitted from MS §8.3's text (already recorded in REV25-C Decision A and RC-37)".

### 2.3 G2: the wording depends on the model
δ itself does not depend on the model (LS Lemma 3.11). But the two corrections, and the LEDGER phrase "the multiplicity-one components there are 32 …", are proved only for the writer's model M. They are worded as statements about "the fibre", as if they held on every smooth proper model, and component counts and multiplicities do depend on the model. The fix I propose:

- Over x²+1, the components of M's fibre have self-intersections −2, −2 and −12. (This is my hand computation from the A₁ data above; it is not in a script.)
- Over the Q1/Q2 roots, C1·C2 = 32 from the 32 transversal nodes, so C_i² = −32.
- So M contains no (−1)-curves in these fibres; M is minimal there.
- The generic genus is ≥ 1, so the minimal regular model is unique, and every regular proper model (including Ṽ′) dominates it.
- Therefore every regular proper model contains the two components over the Q1/Q2 roots and the 16 multiplicity-2 curves over x²+1.
- "Reduced" holds on M, but **not** on every model, since blowing up adds non-reduced components. The wording should say "on M (and its minimal regular model)".

With that sentence, the two corrections hold as stated for every regular proper model.

### 2.4 The two MS §8.3 corrections: decision
1. **Over the roots of Q1 and Q2:** the fibre has two geometric components, each defined over κ(D), and δ = 1. This is **confirmed**.
2. **Over x²+1:** the fibre contains 16 multiplicity-2 exceptional curves over the triple points. This is **confirmed**. It was already in REV25-C and RC-37, so it is new only to MS §8.3's text.

Neither correction changes Δ = 1/2.

### 2.5 Tier-E dependencies
LS Thm 1.2, LS Lemma 3.11, BLR 3.1/2 (via LS [10]), and uniqueness of the minimal regular model (Lichtenbaum–Shafarevich; Liu 9.3.21). The writer names the first three. The last is needed only for the fix in G2 and must be added if that fix is adopted.

### 2.6 Verdict
**Δ = 1/2: holds, with gaps G1–G5 (G1 an attribution error in wording; G2 proof / wording, model dependence and "reduced"; G3 proof, minor; G4 cosmetic; G5 citation note).**
May be raised to tier C **after fixes**. G1 and G2 must be fixed first. Δ = 1/2 itself is not in doubt.

---

## 3. Generic rank lower bounds (12 classes of rank ≥ 1 over ℚ(r))

### 3.1 Step-by-step

| Step | Status | Note |
|---|---|---|
| §1 Models for the 12 classes (via Lemma F §3 isomorphisms) | holds, gap G3 | Rebuilt independently. |
| §2 Two rational points P0, P1 on each quartic model; P = P1 − P0 on the Weierstrass model | holds, **proof gap G1** | The table gives only x-coordinates. For E_0L, E_04 and E_L4, choosing the opposite relative sign of (y0, y1) makes P1 − P0 a **2-torsion** point (found by my script on its first try). So the y-coordinates are part of the proof and must be printed in PROOF.md. They are in grl.out: E_0L: y0 = 2r³−2r, y1 = (2r⁴−4r³+4r²+4r+2)/(r−1)²; E_04: y0 = 2r²+2, y1 = 2r³+2r; E_L4: y0 = 2r²+2, y1 = (2r⁴−2)/r². |
| §3 Quartic-to-cubic transformation | holds | My own transformation was checked: for P0 = (x0, y0), z = 1/(x−x0), Y = yz², U = Y + cz² + βz, W = 2(2cU + d − β²)z + 2βU + e. The cubic identity and the inverse were verified exactly over ℚ(r)(z). |
| §4 Non-torsion: specialise and use Mazur | holds, citation gap G2 | Confirmed exactly. At r0 = 7/3, 11/5 and 5/3, with the writer's y-signs, for all 12 classes: nP ≠ O for n ≤ 12, `ellorder` = 0, and canonical height > 0. The E_08 control is torsion of order 4 at all three r0, so the test does detect torsion. The argument: the specialisation map is an injective homomorphism on torsion (Katz–Mazur 2.1.2), so a non-torsion specialisation implies a non-torsion generic point. Mazur's bound gives order ≤ 12. |
| Gusić–Tadić citation (upper bounds) | holds (note G4) | Thms 1.1 and 1.3 of arXiv:1409.7189v2 say what the writer says (the second polynomial is (e−ē)²). The writer notes that 1409.7189 has no "Theorem 2.2", and that the "Thm 2.2" cited in LEDGER rows 209/356 belongs to the earlier preprint arXiv:1211.3851. I confirm the first point. I did not check 1211.3851. The upper bounds rightly stay tier D. |

### 3.2 G2: citation
AEC VII.3.1(b) (injectivity of reduction on torsion) covers only torsion of order prime to p. The p-part needs the formal-group result (AEC IV.6.1 / VII.3.4). The main route (exact specialisation to ℚ plus Mazur, with Katz–Mazur 2.1.2) does not need it. Either drop the AEC VII.3.1(b) sentence or cite both parts.

### 3.3 G3: dependency
The LEDGER wording must name Lemma F §3 (the class isomorphisms) as a dependency. It must not be raised above Lemma F's tier.

### 3.4 Verdict
**Generic rank lower bounds: holds, with gaps G1–G4 (G1 proof wording, must fix; G2 citation; G3 dependency; G4 note).**
May be raised to tier C **after fixes**: after G1 (print the y-coordinates) and G3, and once Lemma F is at tier C.

---

## 4. Summary

| Item | Verdict | Tier C? |
|---|---|---|
| Lemma F | holds, with gaps G1–G5 (wording / proof, minor) | after fixes |
| Δ = 1/2 | holds, with gaps G1–G5 (wording / proof) | after fixes (G1, G2 required) |
| Generic rank lower bounds | holds, with gaps G1–G4 (proof wording / citation) | after fixes (G1, G3 required; after Lemma F) |

Both MS §8.3 corrections are confirmed. The triple-point one was already recorded in REV25-C Decision A and RC-37.

No instruction-like text was found in the reviewed files or web pages.

## 5. Files
- `scripts/`: runner.py, r1_lemmaf.py, r1_lemmaf18.py, r1_delta.py, r1_grl.py. Run with `python3 -I scripts/runner.py scripts/<name>.py`; the writer's folders must be reachable for runs that compare against them.
- `outputs/`: the four `r1_*.out` files.
- `rerun_writer/`: reruns of the writer's programs.
- `SHA256SUMS`: covers everything above and this file.
