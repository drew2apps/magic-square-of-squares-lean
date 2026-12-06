Written by an AI model (Claude), the writer of w1; not read by a person. 5 Dec 2026.

# w1: fixes for the separate AI review r1

Review: `../reviews/r1/REVIEW.md` (not edited). Repository read (read only): `magic-square-of-squares-lean`, branch
`tierwork`, HEAD `2b489fc`. Every gap the review lists was addressed; none was declined. Arguments that are the
reviewer's are credited "review r1" in the text.

## Lemma F (`lemma_f/`)

| gap | file / section | what changed |
|---|---|---|
| G1 (18, not 19 ratios) | `lemma_f/PROOF.md` Thm LF part 4, §4 heading, Part 4 paragraph, §6 table; `ITEM_REPORT.md` item 1 + LEDGER | "19 ratios" changed to "the 18 rows of `atoms_18` (12201:7360 among them)"; LEDGER wording changed as the review asked |
| G2 (cotangent map in Lemma 2.1) | `lemma_f/PROOF.md` Lemma 2.1 proof | Says that `π_{T'*}π_T^*` acts on differentials as trace ∘ pull-back, and that the character sum kills it; cites Kani–Rosen, Math. Ann. 284 (1989) |
| G3 (tier-E precision) | `lemma_f/PROOF.md` §4 (E1), new (E1′), (E2), Lemma 4.1 proof, closing tier-E list; `ITEM_REPORT.md` tier E | (E1) cites BLR §1.2 Prop. 8. (E1′) writes out injective specialisation (finite étale `𝒜[ℓⁿ]` over a connected base, density of torsion, flatness). (E2) cites BLR §9.4 Prop. 4 |
| G4 ("simple over ℚ(m/n)") | `lemma_f/PROOF.md` Thm LF parts 3–4, Lemma 4.1, F2 proof; `ITEM_REPORT.md` item 1 + LEDGER | Says "simple over K = ℚ(m/n)" (Q-simple at r0) and states that geometric simplicity is not claimed; LEDGER now says "abelian surfaces simple over ℚ(m/n)" |
| G5 (labels) | `lemma_f/PROOF.md` "Not covered"; `ITEM_REPORT.md` item 1 + LEDGER | Removed the "not checked" note. `E_a`, `E_b` match `item16/atoms.py`, re-read here. Added a warning that `G1_FULL_SYSTEM.md` Result 4's "`E_a`" (f0·g4·f8) is Lemma F's E′; the LEDGER mentions this |

## Δ = 1/2 (`delta_half/`)

| gap | file / section | what changed |
|---|---|---|
| G1 (wrong attribution) | `delta_half/PROOF.md` §0 correction 2; `ITEM_REPORT.md` item 2 + LEDGER | "missed by REV25-C" changed to "omitted from MS §8.3's text; already recorded in REV25-C Decision A and RC-37" (both re-read at `2b489fc`) |
| G2, reducedness (D3(a)–(c) note) | `delta_half/PROOF.md` new D2b; `dh_check.py` new section D2b; `dh_check.out` regenerated | Reviewer's argument written out and computed exactly in κ(D): one common root per pair (F0/F8, FL/FU), crossing transversally and not tangent to the fibre. So N is regular and the fibre reduced, with 32 nodes where the two components cross. C₊·C₋ = 32 |
| G2 (model dependence) | `delta_half/PROOF.md` §0 preamble, corrections 1–2, new D5, tier-E (Min); `ITEM_REPORT.md` item 2 + LEDGER | Added D5. Self-intersections are −32 (Q1/Q2); −2, −2 and −12 (x²+1), re-derived by hand, not in a script. So M is minimal, and every regular model dominates it. Claims on all models are separated from those on M only ("reduced", exact component counts). LEDGER says "on the minimal regular model" |
| G3 (irreducibility of V) | `delta_half/PROOF.md` new I1′; §4 table | Shows that `V ∩ {v(h+f) = 0}` is 1-dimensional while each component of V has dimension ≥ 2. The open part is irreducible (S dominates the x-line, and C_η is integral) |
| G4 ("(π, t∓i)") | `delta_half/PROOF.md` D3(d); `dh_check.py` D3 | Now (π, t²+1), with the identity t²+1 = (t−x)(t+x)+π and a note on the completed ring over ℚ(i). The former `check(True, …)` now computes the linear parts |
| G5 (citation) | `delta_half/PROOF.md` §1 (BLR); `ITEM_REPORT.md` tier E | Notes that LS cite the same result as [10, Prop. 3.1.2] (= BLR 3.1/2). Added Lichtenbaum–Shafarevich / Liu 9.3.21 and Liu 9.2.2 (needed for G2) |

## Generic rank lower bounds (`generic_rank_lower/`)

| gap | file / section | what changed |
|---|---|---|
| G1 (y-coordinates) | `generic_rank_lower/PROOF.md` §2 | Table now gives full (x, y) for P0, P1 (from `grl.out` K1). It explains that for E_0L, E_04 and E_L4 the opposite relative sign gives 2-torsion |
| G2 (AEC VII.3.1(b)) | `generic_rank_lower/PROOF.md` (T), (S), (M), Lemma 1, K2 text, §3 table; `ITEM_REPORT.md` tier E | Option taken: cite both parts. VII.3.1(b) covers prime-to-p; the formal group (AEC IV §6 / VII §3) covers the p-part. Route (ii), Katz–Mazur 2.1.2 + Mazur, is the proof; route (i) only confirms. Mazur papers cited |
| G3 (dependency) | `generic_rank_lower/PROOF.md` §0 "Dependency", §3 table; `ITEM_REPORT.md` item 3 + LEDGER | Names Lemma F §3 as a dependency; tier capped at Lemma F's |
| G4 (Gusić–Tadić note) | `generic_rank_lower/PROOF.md` §4; `ITEM_REPORT.md` item 3 | Records r1's confirmation of 1409.7189 Thms 1.1/1.3; arXiv:1211.3851 "Thm 2.2" read by neither, still unchecked |

## Notes (nothing declined)

- AEC numbering for the p-part: the review writes "AEC IV.6.1 / VII.3.4". Neither the reviewer nor I re-read the
  book, so the proof cites it by section (IV §6, VII §3) and quotes the reviewer's numbers as theirs.
- The Liu numbers (9.3.21, 9.2.2) are recalled, not re-read, and marked so. The D5 intersection numbers are a hand
  computation, as they are in the review; no program checks them.
- Programs: only `delta_half/dh_check.py` changed. It was rerun (`dh_check.out`, ALL CHECKS PASSED, 0.2 s). No other
  program changed, so none was rerun. `SHA256SUMS` was regenerated in all three folders, and `sha256sum -c` passes.
- `ITEM_REPORT.md`: added a revision line. The LEDGER texts now say "reviewed by a separate AI agent (r1): holds with
  gaps; gaps addressed in FIXES.md, not yet re-reviewed".
