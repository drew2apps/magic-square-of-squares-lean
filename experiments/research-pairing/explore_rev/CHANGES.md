Written by an AI model, not read by a person.

# Changes in the corrected exploration notes (27 November 2026, UTC)

Originals (not edited): `../explore3/EXPLORATION_3.md`, `../explore4/EXPLORATION_4_2026-11-27.md`,
`../explore5/EXPLORATION_5_2026-11-27.md`. Corrected copies: `EXPLORATION_3_corrected.md`,
`EXPLORATION_4_corrected.md`, `EXPLORATION_5_corrected.md`. The corrected copies were made by exact replacement of
the passages listed here; everything else is the original text. Each change is marked "[z14]", "[z15]" or "[z16]"
in the files. "z14 log, Stevenhagen" etc. name the paragraph of the review (the reviews have no numbered findings;
z15 has a "claims editor" list by section, z16 a table).

## EXPLORATION_3 (review z14)

| # | Change | Answers |
|---|---|---|
| 3.1 | Header: reviewed by z14 (sections 1, 2, 4), section 3 not reviewed; counts are lines unless said. | z14 claims editor |
| 3.2 | "804 curves of the pilot" → 804 printed models, 201 ratios, 160 distinct curves; the four mixed curves are one curve; section title changed. | z14 log, "structural observations"; claims editor |
| 3.3 | Kill lines in distinct cases: 6,776 lines = 1,183 (ratio, a, b) = 1,009 (curve, a, b); 2,154 lines = 244. z14's check of `cassels.py` (16,401 of 16,401) added, as a check of the implementation. | z14 Task 5; Task 1 final |
| 3.4 | "their covering is `w² = …`": that quartic is the covering of class `d` of the 2-isogenous curve, not the 2-covering of `(1, d, d)` on the mixed curve; the agreement is compatibility with the isogeny, tested (558 of 558), not proved. | z14, "explore3's conic_pairing" note |
| 3.5 | "has a point exactly when `d` is a norm" is kept for the conic only; `(1, d, d) ∈ Sel²` needs more (`V ⊂ N` on 134 of 134, `V = N` on 0). | z14 Task 1 (c) |
| 3.6 | "2,995 + 2,784 pairs": seeds 11 and 12 are 57 and 160 curves, nested, 370 + 529 diagonal pairs, compared with `cassels.py` only. "dimension 2 to 8 on the 201 ratios" → 160 curves (1 to 8 on z14's 134). | z14 claims editor |
| 3.7 | "14,160 … 16,638": 747 + 13,413 and 902 + 15,736, not independent, 84 and 105 trivial; independence of sign and solution is forced, not evidence; the `J(−1)`, `J(2)` controls test nothing; z14's 863 of 863 added. | z14 log (symbolic), Stevenhagen paragraph, claims editor |
| 3.8 | **"For 2,248 of the first 2,995 pairs … only the second reading is defined" replaced**: where the conic has no point neither `[d, β, W]` nor `[W, d, β]` is defined (Stevenhagen's condition (1) is symmetric); the pairing there is not a Rédei symbol in his sense. | z14 Stevenhagen paragraph [fix]; brief |
| 3.9 | Conclusion of section 1 restricted to soluble pairs with first component 1; "covers none of the pilot's kills" (first component 2 on 6,776 of 6,776 lines); 2,760 / 488 / 3,528 lines = 400 / 79 / 530 cases. | z14 "Coverage"; Task 5 |
| 3.10 | Section 2: the octahedral group permutes the six cusps (the line's automorphism group is `PGL2`; a dihedral group of order 8 over `ℚ`); the zeros of `W` are where `j(E_08) = 0`, on `E_mix` they are `I2` fibres; "`γ ↦ γ⁻¹`" marked as not checked. | z14 Task 3, corrections (i), (ii) |
| 3.11 | **Section 4: "should have rank 0 or a large Ш" replaced**: bound 0 proves rank 0; an even bound `≥ 2` (finite `Ш[2^∞]`) leaves rank 0 with `Ш ⊇ (ℤ/4)²`, or rank `≥ 2`. z14's confirmations (150 of 150 with `rank_second`; the independent draw) added. | z14 Task 4 wording [fix]; brief |
| 3.12 | **`rank0.py` corrected and rerun** (this folder): an undecided pairing entry makes the ratio "undecided" instead of counting as −1. Result: 0 undecided, 0 errors; **no earlier number changes** (37 / 34 / 62; 36 / 47 / 41 / 26). | z14 Task 4 wording, second [fix]; brief |
| 3.13 | "38" (square type) marked as not reproducible; 40 at `H = 3000` (24 / 26; parities 19 / 23 / 18 / 20), reproduced by the corrected script, which now fixes its parameters in the file. | z14 claims editor [fix: record the command line] |
| 3.14 | Section 5, item 2: status of the Rédei form after explorations 4 and 5 (not derived). | z14 Theorem B verdict |
| 3.15 | Section 3 (not reviewed by z14): "two such ratios" annotated as partners, one example. | review z13, finding 8 (not a z14 finding) |
| 3.16 | A "What was not done" list added. | agent rules |

## EXPLORATION_4 (review z15; section 5: z14; context: z16)

| # | Change | Answers |
|---|---|---|
| 4.1 | Header; a context paragraph: the 937 are four-form ratios, 866 excluded at tier A including all five survivor ratios, every tuple at the other 71 is pairing-killed. | z15 "Coordinator's question"; z16 main finding |
| 4.2 | "after the first stage" clarified: class-keeping ratios of the four-form system, not the census's stage 1. | z16 Task 4 [fix] |
| 4.3 | "Killed on E_08 or E_LU alone" → "on E_08 or on E_LU (at least)". z15's recomputations added (937 of 937 residual sets; 7,980 decisions at 174 ratios, 0 disagreements). | z15 claims editor, section 1 NOTE; Task 2 final |
| 4.4 | Table: "good primes 17, 29" → 29 (17 kills neither survivor). | z15 Task 1 [note] |
| 4.5 | **The note under the table replaced**: "a pair curve of rank 0" describes 3 of the 5 ratios for certain ((3320,2303), (5623,1017), (14903,9696): `E_LU` rank 0, torsion of order 8) and is undecided at (9113,3200), (12313,5913); "neither has rank 0" is not established. | z15 "The note's 'Note' … is wrong" [fix]; brief |
| 4.6 | **Section 2 heading "answer to the question in the task" → "an observation on this data"; the bold "No tuple of any other shape survives" unbolded and followed by the weight of the evidence** (forced at every survivor ratio; ratio-level chance 0.07 to 0.21; 3 independent instances): "a real but weak regularity". | z15 Task 3 "tautology?" [fix]; claims editor section 2; brief |
| 4.7 | Degenerate classes: z15's derivation and the 910 ratios added; "ghost" is a name; link to the pilot's degenerate controls. | z15 Task 3 derivation; claims editor NOTE |
| 4.8 | "Why this matters for (R)" rewritten: not "the classes of the degenerate solutions themselves"; at (3320,2303), (5623,1017) the classes are classes of rational points on both curves; "one explicit class per ratio" withdrawn (two shapes, 2 to 32 tuples, no decision). | z15 claims editor section 2, two FIX; "New, unconditional" |
| 4.9 | Section 3: exact coset test on all 937 (682 / 255; 189 by size); more sizes; the reason confirmed at odd primes only; evenness unexplained (876 translation-invariant); the kill test is not a linear condition on tuples. | z15 Tasks 3-4; claims editor section 3 |
| 4.10 | Section 4: heading and last sentence. "Parity gives no handle on (R)" withdrawn; root number = `(−1)^(dim Sel² − 2)`; the small departure on the complete lists (`χ²` 8.50, 10.93). | z15 Task 5; claims editor section 4 FIX |
| 4.11 | Section 5: 6,776 lines = four names of one curve, 784 blocks of 196 ratios, z14's 80 of 80; "This is the shape of the Redei symbol … would then follow from Redei reciprocity" replaced by what is missing (local elements; all local factors). | z14 "EXPLORATION_4 §5 constants"; "What remains for the identity" |
| 4.12 | Section 6: z15's additions to "not done"; the 4-descent is pointless at the two point-class ratios. | z15 claims editor section 6 |

## EXPLORATION_5 (section 1: z14; sections 2, 3: z16)

| # | Change | Answers |
|---|---|---|
| 5.1 | Title: "(Redei form derived)" → "(an intermediate identity; the Redei form is not derived)". Header. | z14 Theorem B verdict; brief |
| 5.2 | **"So the Redei form is now derived, not only observed" withdrawn**; the paragraph renamed "Towards a Redei symbol (not a derivation)" and the missing factors listed: above 2, ∞, `d`, `β`, the primes of `z0` (where `π` is not a unit; Jacobi reciprocity needed) and the bad primes of `AB`; the split of `v_p(γ)` depends on the local point. | z14, "'Reading as a Redei symbol' overstates" [fix]; brief |
| 5.3 | Test paragraph: `redei_k.py` compares with the session's engine and does not run as committed; z14's 454 of 454 on 148 curves added. "14,160 and 16,638 cases" marked as not independent. | z14 scope extension; `mix_analyse.txt` |
| 5.4 | "Not done": Theorem B covers none of the pilot's kills; `z0` and `AB` added to the list of factors. | z14 "Coverage" |
| 5.5 | **Section 2 title and opening**: "the centre form is not in the stage-2 local test" is no longer presented as a discovery: leaving `F4` out of stage 2 is by design and documented (LAST_PAIR §11, `CoverDescent.lean`, LEDGER); the census does impose `F4` (stage 1, `G1Primes.lean`, the Gaussian descent). | z16 Task 1; claims editor row 1; brief |
| 5.6 | Support of `d4`: 2 and the odd-exponent primes. | z16 Task 2 hand derivation |
| 5.7 | **Reframing table added**: of the 937, 866 excluded at tier A (844 by the 484 classes, 318 by a prime `≡ 5 mod 8`), including every ratio with a ghost tuple; 619 → 211; on the other 71 the centre leaves 29 (688 → 186) and none has a pairing survivor. | z16 main finding; Task 3; claims editor "missing context"; brief |
| 5.8 | Self-test and open ratios: z16's reruns and caveats (small primes only; good primes already did it). | z16 Task 2 tests; Task 3 continued |
| 5.9 | "whether the census already imposes F4 elsewhere. If it does not, this is a free strengthening" replaced. | z16 claims editor [fix] |
| 5.10 | **"Next on this line: pair curves `y² = F_j·F4` for (14903,9696) and its partner" dropped**, with the reason (both in the 484 classes mod 89, 103, 151; `F4` not part of the four-form problem). | z16 main finding; claims editor [fix]; brief |
| 5.11 | Section 3: partner's 8 tuples confirmed, survivors not recomputed; all 9 ghost ratios in the 484 classes; **"stage-1 ratios" (in `ghost/GHOST_NOTE.md`, `law_a.py`) are the class-keeping four-form ratios**; law (a) extra counts; law (b): totals not checkable, fresh 3,000 of 3,000, proved for `4 | mn` and both odd, tested for `mn ≡ 2 mod 4`; law (c) and ranks not checked. | z16 Task 4; claims editor; brief |
| 5.12 | Section 4 marked as not reviewed by z14 to z16. Section 5: the follow-up review of revision 3 and the pointer to revision 4. | review z13, follow-up |
| 5.13 | A "What was not done" list added. | agent rules |

## From the reviews, not applied, and why

- **z14: the 38 of section 4 of EXPLORATION_3** cannot be corrected to "the right number for the session's run":
  the height was not recorded. The corrected note gives z14's 40 at `H = 3000` and says so.
- **z14: "a symbolic proof" of the class constants** (EXPLORATION_4 §5) and the missing local factors of Theorem B:
  these are open work, not corrections; listed as not done.
- **z15: the timing table, the list of translation vectors, the 2-Selmer parity check on 194 × 6 curves, the
  findpoint data**: quoted only where a sentence of the note needed them; the full data stay in
  `experiments/referee_z15/`.
- **z16: the proposed LEDGER wording** was not written anywhere (existing files are not edited; the LEDGER is the
  coordinator's).
- **z16: the session's law (b) totals 1,994 / 1,006** could not be corrected or confirmed (`law_b.json` was not
  shipped); they are left with z16's remark.
- **`ghost/GHOST_NOTE.md` and `kcurve/KCURVE_NOTE.md`** (sub-notes of exploration 5) were not rewritten; the
  "stage-1 ratios" wording there is corrected by a sentence in `EXPLORATION_5_corrected.md` §3 only.
- **z14's counts, z15's counts and z16's counts were not recomputed** for these copies, except `rank0.py`. I read
  `experiments/referee_z16/z16_summary.txt`, `z16_ghost.txt`, `experiments/referee_z14/mix_analyse.txt` and
  `experiments/referee_z13/claims_z13.txt` to take the numbers; I did not rerun the reviewers' scripts.
