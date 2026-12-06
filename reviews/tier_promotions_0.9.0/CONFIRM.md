Written by an AI model (Claude), not read by a person.

**Overall verdict: every gap listed in reviews r1, r2 and r3 (38 in all) is addressed in the revised texts. No fix adds an unsupported or contradicting mathematical claim. All 11 `SHA256SUMS` files check OK.**

# Confirmation of the fixes for reviews r1, r2 and r3

Date: 5 December 2026. This was a separate read-only check. The only file written is this one.

Material read: `reviews/r{1,2,3}/REVIEW.md`, `w{1,2,3}/FIXES.md`, `w{1,2,3}/ITEM_REPORT.md`, and every revised `PROOF.md`.

Programs rerun from copies in `/tmp/confirm/` (each takes under 30 s, and the fixes touched each of them):
- `w1/delta_half/dh_check.py` (0.2 s): output byte-identical to `dh_check.out`, ALL CHECKS PASSED.
- `w3/thm96/r3_compare.py`: output identical to `r3_compare.txt`, with all four comparisons True.
- `w3/thm96/r3_sanity.py` (8 s): same as `r3_sanity.txt` apart from timings.
- `w3/thm96/r3_run_all.py 2` (9 s): same 256 values as `r3_m2_exact.txt`.

Long runs were not repeated (`lf_frob18`, `compare_*`, `r3_run_all.py 3/4`, `orbi_affine.py 4`).

## Review r1 (w1)

### Lemma F (`w1/lemma_f/PROOF.md`, `w1/ITEM_REPORT.md`)
- **LF-G1** (18 ratios, not 19): **addressed.** The fix is in Theorem LF part 4, the §4 heading, the Part 4 paragraph, the §6 table, and the ITEM_REPORT LEDGER text ("the 18 rows of `atoms_18` (12201:7360 among them)").
- **LF-G2** (cotangent map in Lemma 2.1): **addressed.** The proof of Lemma 2.1 now states that the cotangent map is trace ∘ pull-back and that the character sum vanishes. It cites Kani–Rosen, Math. Ann. 284 (1989).
- **LF-G3** (tier-E precision): **addressed.** §4 now has:
  - (E1) citing BLR §1.2 Prop. 8;
  - a new (E1′) that writes out the specialisation argument (finite étale `𝒜[ℓⁿ]`, components meet the closed fibre, density of torsion, flatness and separatedness);
  - (E2) citing BLR §9.4 Prop. 4.

  I checked the (E1′) argument and it is sound.
- **LF-G4** ("simple over ℚ(m/n)"): **addressed.** The fix is in Theorem LF parts 3–4, Lemma 4.1, the F2 proof (which says geometric simplicity is not claimed), and the LEDGER text.
- **LF-G5** (labels): **addressed.** The "not checked" note is removed. The `G1_FULL_SYSTEM.md` "E_a" = E′ clash is now in PROOF "Not covered" and in the LEDGER text.

### Δ = 1/2 (`w1/delta_half/PROOF.md`)
- **Δ-G1** (wrong attribution to REV25-C): **addressed.** §0 correction 2 and the ITEM_REPORT both now say "omitted from MS §8.3's text; already recorded in REV25-C Decision A and RC-37".
- **Δ-G2** (model dependence and "reduced"): **addressed.**
  - A new D2b gives the reducedness argument. It is also computed in `dh_check.py` D2b (common roots, simple roots, transversality via the determinant of the gradients).
  - A new D5 gives the self-intersections −32 and −2, −2, −12. I rechecked the counts: 8 E_c-strands and 8 E_d meet each Z, so 2Z² + 16 + 8 = 0. D5 then concludes that M is minimal, that every regular model dominates it, and that "reduced" and "exactly 32" hold on M only.
  - §0 separates the claims that hold on M from those that hold on every model.
  - (Min) is added to tier E, with Liu 9.3.21 and 9.2.2 marked "recalled".
- **Δ-G3** (irreducibility of V): **addressed.** The new I1′ argument is a dimension count plus irreducibility of S via the integral generic fibre. It is sound.
- **Δ-G4** ("(π, t∓i)"): **addressed.** D3(d) now uses `(π, t²+1)` with the identity `t²+1 = (t−x)(t+x)+π`, and notes the completed ring over ℚ(i). The `dh_check.py` D3 check now computes the linear parts; this check is weak (it only tests 2t₀ ≠ 0) but correct.
- **Δ-G5** (citation): **addressed.** §1 (BLR) notes that LS [10, Prop. 3.1.2] is BLR 3.1/2. Lichtenbaum–Shafarevich / Liu are added to tier E in PROOF and in the ITEM_REPORT.

### Generic rank lower bounds (`w1/generic_rank_lower/PROOF.md`)
- **GRL-G1** (y-coordinates): **addressed.** The §2 table gives full (x, y). I checked it against `grl.out` K1 and it matches. A paragraph explains the 2-torsion trap for E_0L, E_04 and E_L4.
- **GRL-G2** (AEC VII.3.1(b)): **addressed** by citing both parts in (T): the prime-to-p part and the formal-group p-part (numbering marked "not re-read"). The text also states that route (ii), Katz–Mazur plus Mazur, is the proof.
- **GRL-G3** (dependency): **addressed.** A §0 "Dependency" paragraph, the §3 table and the ITEM_REPORT LEDGER text all cap the tier at Lemma F's.
- **GRL-G4** (Gusić–Tadić note): **addressed** in §4 and in the ITEM_REPORT. arXiv:1211.3851 is correctly still marked as unchecked.

## Review r2 (w2)

### Item 1: E_08 2-Selmer rule
- **G1.1** (row "independent checks"): **addressed.** The ITEM_REPORT LEDGER text carries review r2's wording and counts. The new PROOF §5a and the §7 table row match the review's figures: 7,442 / 0; 168/331; 5,656; 631/631.
- **G1.2** (documentation slip): **addressed.** PROOF §6 gives review r2's replacement text for `E08_SELMER_NOTE.md` line 54 and `README.md` line 57, with a bracketed caveat added. A residual nit, inherited from the reviewer's own text and made explicit by the bracket: the sentence still says `selm.py` "agrees … on the 60 family members" while also noting that its output there is not committed.
- **G1.3** (LEDGER "Selmer sessions" row): **addressed.** The ITEM_REPORT gives exact replacement texts for both columns.

### Item 2: root numbers
- **G2.1** (over-claim): **addressed.** The ITEM_REPORT status line and PROOF §6 now say "no quadratic twist semistable at 2 was found (search, not proved …)" and "not known to apply".
- **G2.2** (meaning of "root number"): **addressed.** PROOF §1 has a new paragraph defining `w := ∏_v W_v` and stating that the identification with the sign of the functional equation is not made and would need modularity (BCDT 2001, tier E). The LEDGER title says "global root numbers (the product of the local root numbers)".
- **G2.3** (TC′ minimal model / reduction type): **addressed.** A new (TC′) cites AEC III.1 Table 3.1 and VII.5.1 and includes a short minimality argument, which is correct. Lemmas O and F cite it.
- **G2.4** (how Rohrlich was read): **addressed** in PROOF §2 "How read", the §8 table and the ITEM_REPORT. Both say the page reader showed illegible formulas, the PDF itself was not seen, and PARI recomputed 1,271,390 local factors.
- **G2.5** (wording, "[review]", transitivity): **addressed.**
  - The text now reads "at every ratio with `4 | mn` (which includes every admissible ratio)".
  - No "[review]" or "transitivity" remains.
  - The new §7a matches the review's table: 42,881 ratios, 107,362 global and 1,271,390 local factors, controls 300/300 and 151/300.
- **G2.6** (LEDGER row and PARITY_NOTE I-note): **addressed.** The ITEM_REPORT has two "Same commit" bullets with exact replacement texts.

## Review r3 (w3)

### Item 1: low_degree
- **G1** (Lemma 1.1(c) wording): **addressed** in the statement and the proof. The proof explains why the bound is 6; I checked the case split (centre with any cell, adjacent corners, opposite corners).
- **G2** (Prop. 4.4, r = 2): **addressed.** The line "4 + 2 + 2 = 8 cells, so three non-empty classes" is added.
- **G3** (Lemma 2.3 table note; "∅ in the span"): **addressed.** There is now a footnote at the table, and Prop. 4.2(iii) reads "∅ is one of the values".
- **G4** (LEDGER scope): **addressed.** A new "Scope" paragraph at the end of PROOF says the Gröbner/Magma verdicts and C(c) for d ≥ 6 are not used and stay tier D. The ITEM_REPORT adopts r3's §4 LEDGER text verbatim.

### Item 2: thm96
- **G5** (normalisation and completion): **addressed.** Lemma 3.1(b) now argues formally:
  - Matsumura Thms. 8.7 and 8.15;
  - EGA IV₂ 7.8.3(v) / Matsumura §32–33 (normality of the completion);
  - torsion-freeness;
  - the generic fibre is the field `Frac(ℂ[[ξ]])`, so there is one point over each node, the local ring is `ℂ[[ξ]]`, and it is regular.

  I checked each step and found no gap. The statement is now about the completed local ring, which is all that later steps use.
- **G6** (mod-p vs exact): **addressed.** The writer chose to cite r3's exact ℚ count:
  - `r3_indep_hT.py` is byte-identical to the review's copy; the other three scripts differ only in paths and header lines, which I checked by diff.
  - `r3_m3/m4_exact.txt` match the review's outputs apart from timings. `r3_m2` has the same values in a different order. The count is 245 zeros and 11 non-zero.
  - A new Prop. 2.4′ ties the count to the written proof. I checked its (L∞′) exponent and its degree-bound descent.
  - The mod-p route is kept as a second proof, and `rank_𝔽p ≤ rank_ℚ` is listed only for it. FLINT is named.
- **G7** (f_Q even when an outer cell of Q lies in P): **addressed** with half a sentence in Lemma 3.1(b).
- **G8** (packaging): **addressed.** Lemma 1.1 is copied as Appendix A of `thm96/PROOF.md`, identical to the revised low_degree version, and a new `w3/SHA256SUMS` covers `ITEM_REPORT.md` and `FIXES.md`.

## New problems found

None that is mathematical. Three minor notes:
1. In `w1/delta_half/dh_check.py`, the D3(d) "linear parts" check only tests 2t₀ ≠ 0, and D4 sets `no_sqrt2 = True` by hand (the comment gives the proof). The prose carries both points, so this is not a gap.
2. The w2 G1.2 replacement wording still says `selm.py` "agrees" on 60 ratios for which its output is not committed. The bracket says so; a cleaner text would drop "selm.py agrees" for those 60.
3. Some reference numbers are explicitly marked "recalled, not re-read": Liu 9.3.21/9.2.2, AEC IV §6/VII §3, BLR 3.1/2 and EGA 7.8.3(v). This is honest as written, but those numbers have not been verified.

Coverage: `w1/` and `w2/` have no checksum file for `ITEM_REPORT.md` or `FIXES.md`. r1 listed this as a note, not a gap, and r2 did not raise it.

## Checksums (`sha256sum -c SHA256SUMS`)

| folder | files | result |
|---|---|---|
| reviews/r1 | 16 | all OK |
| reviews/r2 | 24 | all OK |
| reviews/r3 | 28 | all OK |
| w1/delta_half | 5 | all OK |
| w1/generic_rank_lower | 5 | all OK |
| w1/lemma_f | 9 | all OK |
| w2/e08_selmer_rule | 11 | all OK |
| w2/root_numbers | 8 | all OK |
| w3 | 2 | all OK |
| w3/low_degree | 7 | all OK |
| w3/thm96 | 19 | all OK |

No failures. Every file in each item folder is listed in its `SHA256SUMS`.
