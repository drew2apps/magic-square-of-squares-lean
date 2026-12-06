Written by an AI model (Claude, session w3), not read by a person. Proposals for tier C. Revised on 5 December 2026
after the separate AI review r3 (`reviews/r3/REVIEW.md`: both items hold, gaps G1–G8); see `FIXES.md`.

# w3: two tier-D items of `experiments/genus2/G2.md` written up for tier C

Repository `magic-square-of-squares-lean`, read only, branch `tierwork` (`081e699` plus three docs patches, HEAD
`2b489fc`). Nothing in the repository was changed. Each item folder holds `PROOF.md`, its programs, their outputs and
`SHA256SUMS` (`sha256sum -c SHA256SUMS` passes in each). Python 3.13 standard library only; every decision in exact
arithmetic (rationals, integers, `𝔽₂`, or ranks modulo a prime used only as upper bounds). Exception after review r3:
`thm96/` now also holds review r3's exact count (`r3_*.py`, copied with credit), which needs python-flint. A
`SHA256SUMS` in `w3/` itself covers `ITEM_REPORT.md` and `FIXES.md` (review r3, G8).

## Item 1: low degree (`low_degree/`)

**Status: proved** (the whole statement of the item, with the scope the LEDGER row already gives).

- **Proposed target path:** `experiments/genus2/tierC/low_degree/` (files `PROOF.md`, `conics_d2.py`,
  `conics_d2_out.txt`, `cubic_d3.py`, `cubic_d3_out.txt`, `enum_configs.py`, `enum_configs_out.txt`, `SHA256SUMS`).
- **Proposed LEDGER wording** (review r3's §4 wording, adopted verbatim): "**Genus 2–4 not over plane curves of degree
  ≤ 3; genus 2 and 4 not over rational plane curves of degree 4 or 5** (w3, 4 December 2026; separate AI review r3):
  an irreducible, non-exceptional curve on `Ṽ` of geometric genus 2, 3 or 4 does not lie over a plane curve of degree
  `≤ 3`; one of genus 2 or 4 does not lie over a rational plane curve of degree 4 or 5. Written proof (Kummer genus
  formula for any genus of the plane curve; Lemmas P and C, C (c) for degree 4 only; a case analysis by degree) and two
  exact programs (the 18 conics tangent to five cell lines; three discriminant identities for rational cubics), both
  recomputed by the review with SymPy. Two independent enumerations (w3, r3) reproduce G2.md's counts 139/14/261/26 and
  10/3/176/20 (cross-check, not used). Not covered: genus 3 over rational quartics and quintics; non-rational quartics
  and quintics; Lemma C (c) for `d ≥ 6`; G2.md §4.1's Gröbner/Magma verdicts are not used and stay tier D | C |
  `experiments/genus2/tierC/low_degree/` | standard facts only (no Remark G, no M3-12)".
- **Rests on (tier E / standard):** Kummer theory and ramification in Kummer extensions; Riemann–Hurwitz; plane-curve
  basics (normalisation, multiplicity via a general line, delta invariant for N7 only); Bezout for two conics; duality
  of smooth conics; the unique double point of an irreducible rational cubic. Nothing from Miyaoka, M3-12 or another
  paper.
- **Could not do / not done:** genus 3 at `d = 4, 5`; `h ≥ 1` at `d = 4, 5`; Lemma C (c) for `d ≥ 6` (G2.md's
  `2^{d/2}` bound rests on a refined Bezout theorem, not checked; it is not needed for `d ≤ 5`); G2.md's
  `verify.py`/`verify3.py`/Magma runs were not repeated (no Singular or Magma here; the proof does not use them, and
  they are not part of the item: review r3, G4).
- **Changes after review r3:** G1 (Lemma 1.1 (c) reworded), G2 (one line in Prop. 4.4), G3 (note at Lemma 2.3's table;
  "`∅` is one of the values" in Prop. 4.2 (iii)), G4 (scope paragraph at the end of `PROOF.md`; LEDGER text above).
  No program changed; the outputs are unchanged.
- **Commands** (from `w3/low_degree/`; times on this machine):
  - `python3 -B conics_d2.py > conics_d2_out.txt` — 0.05 s, CHECK PASS;
  - `python3 -B cubic_d3.py > cubic_d3_out.txt` — 0.1 s, CHECK PASS;
  - `python3 -B enum_configs.py 2 3 4 5 > enum_configs_out.txt` — 5 s.

## Item 2: Theorem 9.6 (`thm96/`)

**Status: proved** (both statements: `H⁰(Ṽ, S²Ω) = 0` and `H⁰(Z, S²Ω_Z) = 0`).

- **Proposed target path:** `experiments/genus2/tierC/thm96/` (files `PROOF.md`, `orbi_affine.py`, `controls.txt`,
  `count_m2_exact.txt`, `count_m2_modp.txt`, `count_m3_modp.txt`, `count_m4_modp.txt`, `count_m4_modp_p2.txt`,
  `commutator.py`, `commutator_out.txt`, from review r3: `r3_indep_hT.py`, `r3_run_all.py`, `r3_sanity.py`,
  `r3_compare.py`, `r3_m2_exact.txt`, `r3_m3_exact.txt`, `r3_m4_exact.txt`, `r3_sanity.txt`, `r3_compare.txt`;
  `SHA256SUMS`). The arrangement lemma is copied into `PROOF.md` (Appendix A), so the folder stands alone.
- **Proposed LEDGER wording** (review r3's §4 wording, adopted verbatim): "**`H⁰(Ṽ, S²Ω) = 0`, and `H⁰(Z, S²Ω_Z) = 0`
  for the double cover `Z` branched at the 256 nodes** (G2.md Theorem 9.6; w3, 4 December 2026; separate AI review
  r3): written proof of the character decomposition of symmetric differentials on the smooth locus `V^sm` with
  explicit local conditions along the nine cell lines (replacing the input G2.md took from M3-12's `lem:ram`), of `Z`
  (G1-Z re-derived) and of its group (extraspecial `2^{1+8}`); counts: `h_T(2) = 0` for all 256 characters and
  `h_T(4) = 0` for 245 characters, exact over `ℚ` (w3: `m = 2` over `ℚ`, `m = 4` modulo two primes as upper bounds;
  r3: all exact over `ℚ` by a second construction in another chart, equal character by character). The statement for
  `Ṽ` uses only the `m = 2` count. Twists by characters of `π₁(Z)` are not covered | C |
  `experiments/genus2/tierC/thm96/` | standard facts only (no Remark G; M3-12 and G1-Z not used as inputs)".
- **Rests on (tier E / standard):** Kummer theory; algebraic Hartogs; étale descent for a free `ℤ/2`-action;
  completion of finite modules and semi-local rings and normality of the completion of an excellent normal local ring
  (Matsumura Thms. 8.7, 8.15; EGA IV₂ 7.8.3 (v); Lemma 3.1 (b)); character theory of finite groups; the projective
  dimension theorem; FLINT's exact integer rank (review r3's `m = 4` count). Only for the kept second proof of the
  `m = 4` vanishing: `rank_{𝔽_p} ≤ rank_ℚ` for integer matrices.
- **Could not do / not done:** (superseded after review r3: the `m = 4` counts are now exact over `ℚ` by review r3's
  program, copied into `thm96/` and rerun; the 11 remaining values are 6 and 1 × 10, not used); twists of
  `π₁(Z)` (as in G2.md); the repository's `orbi_count.py` was not run (its committed outputs `q5/count_m2.txt`,
  `count_m3.txt`, `count_m4.txt` were compared and agree).
- **Commands** (from `w3/thm96/`; 4 worker processes):
  - `python3 -B orbi_affine.py controls > controls.txt` — 0.3 s, CONTROLS PASS;
  - `python3 -B orbi_affine.py 2 --exact > count_m2_exact.txt` — 4 s;
  - `python3 -B orbi_affine.py 2 > count_m2_modp.txt` — 0.7 s;
  - `python3 -B orbi_affine.py 3 > count_m3_modp.txt` — 9 s (not used by the proof; comparison only);
  - `python3 -B orbi_affine.py 4 > count_m4_modp.txt` — 1 min 34 s;
  - `python3 -B orbi_affine.py 4 2305843009213693951 > count_m4_modp_p2.txt` — 1 min 58 s;
  - `python3 -B commutator.py > commutator_out.txt` — 0.1 s, ALL CHECKS PASS.
  - review r3's programs, rerun here on 5 December 2026 (3 worker processes): `(time python3 -I r3_run_all.py M) >
    r3_mM_exact.txt 2>&1` for `M = 2, 3, 4` (9 s, 1 min 8 s, 4 min 21 s); `(time python3 -I r3_sanity.py) >
    r3_sanity.txt 2>&1`; `python3 -I r3_compare.py > r3_compare.txt` (all four comparisons True). The `m = 3, 4`
    outputs and `r3_sanity.txt` equal the review's `outputs/` apart from timing lines; `r3_m2_exact.txt` was made with
    the driver `r3_run_all.py` (the review used `indep_hT.py 2 exact`), so its line order differs, with the same values.
  (The committed outputs were made with `(time …) > file 2>&1`, so they end with the timing lines.)
- **Changes after review r3:** G5 (Lemma 3.1 (b): precise passage from the completion, with references), G6 (exact
  `m = 4` count of review r3 cited as the proof's input, program copied and rerun; mod-p argument kept as an
  independent second proof), G7 (half sentence in Lemma 3.1 (b)), G8 (Lemma 1.1 copied as Appendix A of
  `thm96/PROOF.md`; `w3/SHA256SUMS` covers this report). Proposition 2.4′ added (the linear system in review r3's
  chart, so that the exact count is tied to the written proof).

## Errors and remarks on the repository

No mathematical error found in either item. Remarks:

1. Cell-line names differ between notes: G1B_NOTE §1 calls `(±1, ±1)` "corner", H1 Prop. 2.2 and G2.md §3 call them
   "edge" (genus 5) and `(±1, 0), (0, ±1)` "corner" (genus 17). Consistent inside each note; only names.
2. G2.md §4.1, table row `d = 2`: "all (5, 3, 3) except one (6, 2, 3)" describes the 139 configurations without
   N5–N7, not the 10; the counts themselves are right.
3. G2.md Lemma C (c) for general even `d` uses a refined Bezout bound and a finiteness argument not checked here; for
   `d ≤ 5` only `d = 4` is needed, proved here by plain Bezout for two conics. G2.md's results at `d = 6` that use C (c)
   are outside this item.
4. G2.md §9.6 gets the statement for `Ṽ` through `Z'` and birational invariance (correct; the one-line injectivity
   argument noted missing by the review `strand2-G1E-G2-D-d477b59.md` is written out in `thm96/PROOF.md`, Remark 3.6).
   The direct route (Corollary 2.6) needs only the `m = 2` counts.
5. G2.md §9.2 says the counts use the conditions "along the nine cell lines"; in the chart used here the centre line is
   the line at infinity and its condition (L∞) has a different shape; both describe the same space.
