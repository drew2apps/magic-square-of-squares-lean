Written by an AI model (Claude, session w3), not read by a person. Fixes applied on 5 December 2026 after the
separate AI review r3 (`../reviews/r3/REVIEW.md`, read only; nothing under `reviews/` was edited).

# w3: fixes for review r3 (gaps G1–G8)

The review found no mathematical error in either item and listed eight gaps (wording, citation, packaging). All eight
are fixed; none is declined. The review's LEDGER wording (its §4) is adopted verbatim for both items in
`ITEM_REPORT.md`.

| Gap | File / section | What changed |
|---|---|---|
| G1 | `low_degree/PROOF.md`, Lemma 1.1 (c) and its proof | Statement reworded as the review proposes: "at most 7 (in fact 6) of the 8 progressions pass through one of two given cells, so one progression avoids both"; the proof now says why 6 (two cells on 4 + 3 or 3 + 3 progressions share one). |
| G2 | `low_degree/PROOF.md`, Prop. 4.4, case `r = 2` | Added the missing line: with the class `∅` and at most two other classes there are at most `4 + 2 + 2 = 8` cells, so there are three non-empty classes. |
| G3 | `low_degree/PROOF.md`, Lemma 2.3 (table) and Prop. 4.2 (iii) | Footnote at the table marking `(1, 2)`, `(1, 3)` (`b = 1`) as kept as a superset (G2.md shows `b = 1` impossible); "with `∅` in the span" replaced by "`∅` is one of the values (the class of the tangent cells)". |
| G4 | `low_degree/PROOF.md`, end of §7 ("Scope"); `ITEM_REPORT.md`, item 1 | States that G2.md §4.1's Gröbner/Magma verdicts (`verify.py`, `verify3.py`, Magma) and Lemma C (c) for `d ≥ 6` are not used, not part of the item, and stay tier D; §5's counts remain a cross-check. Also records the review's independent recomputations. LEDGER text: review r3's wording. |
| G5 | `thm96/PROOF.md`, Lemma 3.1 (b) (statement and proof); §6 | The loose step "normalisation commutes with passing to the analytic local ring" is replaced by a formal argument with references: `Ô ⊗_O O′ = ∏ Ô′_y` (Matsumura, *Commutative Ring Theory*, Thms. 8.7, 8.15), normality of the completion of an excellent normal local ring (EGA IV₂ 7.8.3 (v); Matsumura §32–33), torsion-freeness and the generic fibre `Frac(Ô)(√F) = Frac(ℂ[[ξ]])` give one point over each node, `Ô_{Z,y} = ℂ[[ξ₁, ξ₂]]`, `ι = (ξ ↦ −ξ)`, regularity. The statement of (b) is now about the completed local ring (all that is used later). |
| G6 | `thm96/PROOF.md`, introduction, §0, new Prop. 2.4′, Thm. 2.5 (proof), controls, §4, §5, §6; new files in `thm96/` | **Choice: cite review r3's exact count.** Copied from `reviews/r3/scripts/` with credit: `r3_indep_hT.py` (byte-identical to `indep_hT.py`), `r3_run_all.py`, `r3_sanity.py`, `r3_compare.py` (only import/file paths changed, noted in their headers). Rerun here: `r3_m2_exact.txt`, `r3_m3_exact.txt`, `r3_m4_exact.txt`, `r3_sanity.txt`, `r3_compare.txt`. For `m = 4`, `h_T(4) = 0` for exactly 245 characters, exact over `ℚ`; the `m = 3, 4` outputs and the sanity output are identical to the review's apart from timing lines (`m = 2`: same values, different line order because the driver was used); all comparisons with the w3 tables are True. Added Proposition 2.4′, the linear system in the review's chart (non-cell line at infinity, all nine cell lines affine), with proof, so the exact count is tied to the written proof. The writer's mod-p argument (`count_m4_modp*.txt`, `rank_{𝔽_p} ≤ rank_ℚ`) is **kept as an independent second proof** of the 245 zeros, and `rank_{𝔽_p} ≤ rank_ℚ` is listed under "rests on" only for that second proof. New dependency stated: python-flint (FLINT's exact integer rank). |
| G7 | `thm96/PROOF.md`, Lemma 3.1 (b), case `m_Q ∉ P` | Added: `f_Q` is even also when an outer cell of `Q` lies in `P`, since `z_i = ξ₁² + ξ₂²`, `z_k = (ξ₁² − ξ₂²)/I`, `z_m = √2ξ₁ξ₂` are even. |
| G8 | `thm96/PROOF.md`, §1 and new Appendix A; `ITEM_REPORT.md`; new `w3/SHA256SUMS` | Lemma 1.1 of `low_degree/PROOF.md` (with its proof, G1 wording) copied as Lemma A.1, so `thm96/` stands alone; §1 cites the appendix. `ITEM_REPORT.md` and this file are covered by a new `SHA256SUMS` in `w3/`. |

Other edits: header lines of both `PROOF.md` files and of `ITEM_REPORT.md` note the revision; `ITEM_REPORT.md` lists
the new files, commands and timings, and the changes per item. No program of the writer was changed, so
`conics_d2.py`, `cubic_d3.py`, `enum_configs.py`, `orbi_affine.py`, `commutator.py` and their outputs are unchanged
(the review reran all of them and found them byte-identical).

Checksums: `SHA256SUMS` regenerated in `low_degree/` and `thm96/`, and a new one in `w3/` for `ITEM_REPORT.md` and
`FIXES.md`; `sha256sum -c SHA256SUMS` passes in all three folders.
