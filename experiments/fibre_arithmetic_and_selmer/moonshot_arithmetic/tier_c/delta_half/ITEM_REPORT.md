Written by an AI model (Claude), not read by a person; proposed tier C pending separate review.
Revised on 5 Dec 2026 after the separate AI review r1 (`../reviews/r1/REVIEW.md`); the changes are listed gap by gap in `FIXES.md`.

# w1: three tier-D items written up for tier C — item report

Base: repository clone at 081e699 (+ 3 docs patches, branch `tierwork`), read only. Each item folder holds
`PROOF.md` (statement, prose proof, "step → how checked" table), programs written from the prose (Python 3.13 standard
library, exact arithmetic only; no repository script imported, copied or adapted), their outputs, and `SHA256SUMS`
(`cd <folder> && sha256sum -c SHA256SUMS`). Nothing needed SymPy or PARI; no program is marked "not run".

## Item 1 — Lemma F (R-085-LEMMAF): `lemma_f/`

**Outcome: proved** (Theorem LF parts 1–5 of `lemma_f/PROOF.md`), given standard tier E facts.
- Structure over Q(r): genus 49, `J(C) ~ ∏_{|T|≥2} J(C_T) ~ ∏ 39 atoms` (29 genus 1, 10 genus 2), 20 classes with
  multiplicities 4,2,2,1,1,2,2,2,2,2,2,4,1,1,1,2,2,2,2,2 (16 elliptic, 4 genus-2), class membership by explicit
  transport under σ, τ (conjugation signs proved), re-checked independently on the explicit models.
- F1 (≥ k independent maps to each class) at **every** good rational ratio: atom discriminants interpolated exactly as
  polynomials in r, all products of `r, r±1, r²+1, W`.
- F2 (exact multiplicities, classes simple over Q(r) — not geometrically — and pairwise non-isogenous over Q(r)) via
  specialisation at `r0 = 12201/7360` and Frobenius data at 40 primes; the same exactness over Q at all 18 `atoms_18`
  ratios, `12201/7360` among them (18/18 pass; 18 ratios in all, not 19).
- Hidden identities (`E_LU = E_08^{(−1)}`, `E_L4 = (E_04/C₂)^{(−2)}`, `j(E′)`) over Q(r).
- **Errors found in the repository:** none in Lemma F itself. The "4/2/2/1/1" description (seen outside the
  repository; also the original form of `MS.md` §12.3) is only the |T| = 2 part.
- **Not done:** `LEMMA_F_NOTE.md` §4 (exceptional parameters, `Φ_N` and CM exclusions) and the "Pythagorean family
  Q(s)" clause of `MS.md` §12.3 stay tier D.
- **Labels.** `E_a`/`E_b` (= `08LU/si/t`, `08LU/si/ti`) match the repository's `item16/atoms.py` (`Ea(08LU)`,
  `Eb(08LU)`; checked by review r1). **Label clash:** `docs/G1_FULL_SYSTEM.md` Result 4 uses "`E_a`" for `f0·g4·f8`,
  which is Lemma F's **E′**, not Lemma F's `E_a`.
- **Tier E inputs:** Néron mapping property (BLR §1.2, Prop. 8); injectivity of specialisation of homomorphisms of
  abelian schemes (argument written out in `PROOF.md` (E1′): finite étale torsion, density of torsion); Jacobians of
  smooth proper curves over a DVR are abelian schemes (BLR §9.4, Prop. 4); Kani–Rosen (Math. Ann. 284, 1989) for the
  decomposition by characters; Weil's L-polynomial / Frobenius
  characteristic polynomials over `F_p`; Poincaré reducibility; Vélu's 2-isogeny formula (AEC III.4.5); the classical
  invariants I, J of a binary quartic.
- **Proposed target path:** `experiments/research-pairing/moonshot_ms/tier_c/LEMMA_F_PROOF.md`, programs in
  `experiments/research-pairing/moonshot_ms/tier_c/lemma_f/`.
- **Proposed LEDGER wording (tier C):** "Lemma F (R-085-LEMMAF): over ℚ(m/n) the Jacobian of the genus-49 edge-ratio
  curve is isogenous to a product of 39 atoms in 20 isotypic classes (16 elliptic, 4 abelian surfaces simple over
  ℚ(m/n)) with multiplicities 4,2,2,1,1,2,2,2,2,2,2,4,1,1,1,2,2,2,2,2, exact over ℚ(m/n) and over ℚ at the 18 rows of
  `atoms_18` (12201:7360 among them); the lower bounds (F1) hold at every ratio with `mn(m⁴−n⁴)W ≠ 0`. Geometric
  simplicity of the four surfaces is not claimed. Lemma F's `E_a`, `E_b` are `08LU/si/t`, `08LU/si/ti` (as in
  `item16/atoms.py`); the "`E_a`" = f0·g4·f8 of `G1_FULL_SYSTEM.md` Result 4 is Lemma F's E′. Written proof
  `moonshot_ms/tier_c/LEMMA_F_PROOF.md`; second program (standard library, exact) `tier_c/lemma_f/`. Rests on tier E:
  Néron mapping property (BLR 1.2/8), abelian-scheme Jacobians (BLR 9.4/4), Weil L-polynomials, Poincaré
  reducibility. §4 of `LEMMA_F_NOTE.md` (exceptional parameters) stays tier D. Reviewed by a separate AI agent (r1):
  holds with gaps; gaps addressed in `w1/FIXES.md`, not yet re-reviewed. Proposed tier C."

## Item 2 — Δ = 1/2 for the ratio fibration: `delta_half/`

**Outcome: proved** (Theorem Δ): for every smooth proper model `f: X → P¹` of the edge-ratio fibration,
`δ_D(f) = 1` for `D ≠ (x²+1)`, `δ_{(x²+1)}(f) = 1/2`, `Δ(f) = 1/2`; the input "generic fibre birational to `C_η`"
(I1) is proved from the magic-square parametrisation and checked exactly. The density bound `≪ B²/(log B)^{1/2}` stays
"special case of Loughran–Smeets 2016, Thm 1.2 (tier E)".
- **Errors found in the repository (`MS.md` §8.3), neither changes Δ** (stated on the regular model M of the proof,
  which over these points is the minimal regular model; what holds on every regular proper model is in `PROOF.md` D5):
  1. Over the roots of `Q1`, `Q2` the fibre is reduced but **not irreducible** ("reduced and irreducible" is wrong):
     `F0F8FLFU(x0, t)` is `(2mnS)²` times a square, so two geometric components, each defined over `κ(D)`, crossing
     transversally at 32 points (reducedness proved in D2b, argument from review r1); `δ_D = 1` still. On every regular
     proper model these two components occur (strict transforms, multiplicity one); "reduced" is about M only.
  2. Over `x² + 1 = 0` the fibre also has 16 exceptional curves over the four triple points `t ∈ {±1, 0, ∞}`, of
     multiplicity 2 (omitted from MS §8.3's text; already recorded in REV25-C Decision A and RECONCILE RC-37 — the
     earlier "missed by REV25-C" was wrong); they occur on every regular proper model. On M the multiplicity-one
     components are exactly the 32 exceptional curves over `(i, ±i)`, as §8.3 says; `C′` has four geometric components.
- **Tier E inputs:** Loughran–Smeets arXiv:1511.08027, definition (1.4), Thm 1.2, the definition of "almost smooth" and
  Lemma 3.11 (birational invariance of δ_D over a DVR) — read from the arXiv PDF via a text extraction; BLR §3.1
  Prop. 2 (regular ⇒ R^{sh}-points in the smooth locus; LS's own reference [10, Prop. 3.1.2]); existence of a
  resolution (Lipman) and the resolution of an A₁ point by one blow-up; for the model-independence of the
  corrections only: uniqueness of the minimal regular model (Lichtenbaum–Shafarevich; Liu 9.3.21) and factorisation
  of birational morphisms into blow-ups (Liu 9.2.2).
- **Not done:** no tier change for the counting bound (it is Loughran–Smeets' theorem); the exact numbering in BLR
  was not re-read.
- **Proposed target path:** `experiments/research-pairing/moonshot_ms/tier_c/DELTA_HALF_PROOF.md`, programs in
  `experiments/research-pairing/moonshot_ms/tier_c/delta_half/`.
- **Proposed LEDGER wording (tier C):** "Δ = 1/2 for the edge-ratio fibration (MS §8.3): for every smooth proper model
  `f: X → P¹_x` of the edge-ratio map on the surface of magic squares of squares, δ_D = 1 for every closed point
  D ≠ (x²+1) and δ = 1/2 at x²+1 (on the minimal regular model over O_{P¹,(x²+1)} the multiplicity-one components
  there are 32 exceptional curves over (i, ±i), defined over ℚ(ζ₈), permuted without fixed points by
  Gal(ℚ(ζ₈)/ℚ(i))), so Δ(f) = 1/2. Written proof `moonshot_ms/tier_c/DELTA_HALF_PROOF.md`, exact programs
  `tier_c/delta_half/`. Rests on tier E: Loughran–Smeets 2016 Lemma 3.11 and the definition of δ_D; BLR 3.1/2;
  resolution of A₁ points; uniqueness of the minimal regular model (Lichtenbaum–Shafarevich; Liu 9.3.21). Corrects
  MS §8.3: on every regular proper model the fibres over the roots of Q1, Q2 are reducible (two components over κ(D);
  reduced on the minimal model; δ = 1 unchanged), and the fibre over x²+1 contains 16 further exceptional curves of
  multiplicity 2 over the triple points (already recorded in REV25-C Decision A and RC-37; omitted only from §8.3's
  text). The bound O(X²/(log X)^{1/2}) remains a special case of Loughran–Smeets Thm 1.2 (tier E). Reviewed by a
  separate AI agent (r1): holds with gaps; gaps addressed in `w1/FIXES.md`, not yet re-reviewed. Proposed tier C."

## Item 3 — generic ranks over Q(m/n) of the 16 elliptic classes: `generic_rank_lower/`

**Outcome: lower bounds proved; upper bounds not done (stay tier D).**
- `rank ≥ 1` over Q(r) for the 12 classes `E_0L, E_04, E_L4, E_1, E_2, E_τ1, E_τ2, E(08LU), E_a, E_b, E(LU04), E(08L4)`:
  explicit K-points (table in `PROOF.md` §2, now with both coordinates: the relative sign of `y0, y1` matters for
  `E_0L, E_04, E_L4`, where the other sign gives a 2-torsion point), non-torsion certified at `r0 = 7/3` and `11/5` by
  Mazur's bound (the proof) and, independently, by reduction at two good primes, with a negative control on `E_08`.
  Trivial `rank ≥ 0` for `E_08, E_LU, E′, E″`. **Dependency:** the class isomorphisms of Lemma F §3; this item's tier
  cannot exceed Lemma F's.
- **Upper bounds:** Gusić–Tadić arXiv:1409.7189, Thms 1.1 and 1.3, were read (garbled text extraction) and stated as read
  in `PROOF.md` §4, but their hypotheses were **not** checked for any class: this needs certified factorisations over
  Z[r] and, decisively, the exact rank of each specialised curve (a 2-descent; in the repository PARI `ellrank`, tier D),
  neither possible here with the standard library in this session. So `rank = 1` / `rank = 0` stay tier D.
- **Errors found:** none. Note: LEDGER rows 209/356 cite "Gusić–Tadić, Thm 2.2" of arXiv:1211.3851, an earlier preprint
  with the same title as 1409.7189; `NOTE_4DEC_PART3.md` cites 1409.7189 Thms 1.1/1.3 — different preprints, both
  citations internally consistent; worth a clarifying word in the references. Review r1 confirmed 1409.7189 Thms
  1.1/1.3 against the PDF; 1211.3851 has been read by neither, so its "Thm 2.2" is unchecked.
- **Tier E inputs:** elliptic curves over a DVR are group schemes and reduction is a homomorphism (Katz–Mazur 2.1.2);
  Mazur's torsion theorem (Mazur 1977/1978); for the confirming route only, torsion injects into `E(F_p)` for good
  `p ≥ 3` (prime-to-p part AEC VII.3.1(b); p-part from the formal group, AEC Ch. IV §6 / VII §3); isomorphisms of genus-1
  curves fixing the origin are group isomorphisms (AEC III.4.8). Washington Thm 2.17 is used only as a recipe; the map
  and its inverse are verified in the function field.
- **Proposed target path:** `experiments/selmer_e08/e08_selmer/generic_rank/tier_c/LOWER_BOUNDS_PROOF.md`, programs in
  `experiments/selmer_e08/e08_selmer/generic_rank/tier_c/` (the two library files are identical copies of
  `lemma_f/qpoly.py`, `lemma_f/lf_model.py`).
- **Proposed LEDGER wording:** "Generic ranks over ℚ(m/n) of the 16 Lemma-F elliptic classes: the lower bounds
  rank ≥ 1 for E_0L, E_04, E_L4, E_1, E_2, E_τ1, E_τ2, E(08LU), E_a, E_b, E(LU04), E(08L4) are tier C (explicit sections,
  both coordinates printed, non-torsion certified exactly at r = 7/3 and 11/5; `generic_rank/tier_c/LOWER_BOUNDS_PROOF.md`;
  depends on Lemma F §3 (class isomorphisms) and is not above Lemma F's tier; rests on tier E: specialisation
  homomorphism (Katz–Mazur 2.1.2), Mazur's torsion bound). The upper bounds, hence rank = 1 for these 12
  and rank = 0 for E_08, E_LU, E′, E″, stay tier D (Gusić–Tadić arXiv:1409.7189 Thms 1.1/1.3, hypotheses not checked in
  writing; ranks of the specialised curves from PARI `ellrank`). Reviewed by a separate AI agent (r1): holds with gaps;
  gaps addressed in `w1/FIXES.md`, not yet re-reviewed. Proposed tier C, once Lemma F is at tier C."

## Rerun commands and timings (this machine, Python 3.13)

    cd w1/lemma_f            && python3 lf_symbolic.py > lf_symbolic.out     # 9.7 s
    cd w1/lemma_f            && python3 lf_frob.py > lf_frob.out             # 10.3 s  (args: [PMAX [m,n]])
    cd w1/lemma_f            && sh lf_frob18.sh > lf_frob18.out              # 190 s (18 x ~10.5 s)
    cd w1/delta_half         && python3 dh_param.py > dh_param.out           # 0.2 s
    cd w1/delta_half         && python3 dh_check.py > dh_check.out           # 0.2 s
    cd w1/generic_rank_lower && python3 grl.py > grl.out                     # 0.6 s
    cd w1/<folder>           && sha256sum -c SHA256SUMS

Every program prints `ALL CHECKS PASSED` as its last verdict line and exits 0 (`lf_frob18.out` keeps the last three lines
of each of the 18 runs). Outputs were produced with `python3 -E -s` and `PYTHONDONTWRITEBYTECODE=1`; plain `python3` gives
the same results.

## Memory / facts for the caller

Nothing taken from user memory. Facts learned here that the caller may want to keep: the two Gusić–Tadić preprints
1211.3851 and 1409.7189 share a title; MS §8.3's Q1/Q2-fibre claim "irreducible" is wrong (δ unaffected).
