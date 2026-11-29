# Review reports

Written by AI models (Claude, made by Anthropic); **none of these is a reading by a person.** An outside review of
commit `24d6ef6` asked whether the reviews that `CHANGES.md` and `LEDGER.md` mention ("reviewed by a separate AI
agent") actually took place, since no report was committed. These are the reports, committed on 26 November 2026
(UTC; runs 6 to 10's on 27 November, run 11's on 28 November) as they were written, unedited apart from a provenance note at the top of some.

How they were made: each piece of work was done by a build agent in its own git branch; a separate agent, which had not
seen the work being produced, was then given the diff (not the build agent's summary) and asked to act as a hostile
referee: restate the claims, recompute what it could with its own code, try to forge certificates, and list defects.
Before each publication, one more agent reviewed the whole integrated diff (`referee_*.md`; run 8's was not committed, and release 0.7.0 had a panel of three, `panel_p1.md` to `panel_p3.md`). The conductor applied the
fixes; `CHANGES.md` says which. Commit hashes inside the reports are of local branches, not of `main`; paths are those of
the machines the agents ran on.

| File | What it reviews |
|---|---|
| `review_s1.md` | `ClassHensel.lean` |
| `review_s3.md` | `indep_rank.py`, `indep_class.py`, `SECOND_DESCENT_CHAIN.md`, `SecondDescentIdentities.lean` |
| `review_s4.md` | `exact_last_pair.py`, `rank_indep*.py`, `rank_indep_heights.py` |
| `review_s5.md` | `SIGMA_TRANSFER.md`, `scripts/g1_full/sigma_*` |
| `review_s6.md` | `UNIFORM_RANK.md` |
| `referee_int1.md`, `referee_int2.md`, `referee_fix3.md`, `referee_run2.md` | integrated diffs before publication, 25 November 2026 |
| `review_t1.md` | `lball_exact.py` (exact `L(E,1)` for the curve of (440,279), (719,161)) |
| `review_t2.md` | `rank_second.py` |
| `review_t3.md` | `TwoDescentMap.lean`, `TwoDescentCertificates.lean` |
| `review_t4.md` | `SELMER_SQUARE.md`, `selmer_square*.py` |
| `review_t5.md` | `scripts/open_routes/routes.py` (the label claim of `SECOND_DESCENT.md` §6) |
| `review_t7.md` | `lean_rank/` (rank ≥ 2 on the 254 twice-square curves) |
| `review_t8.md` | `SQUARE_SECTION.md`, `square_section.py` |
| `review_v2.md` | rank 0 in Lean through Stoll's `x − T` map (`RankZero*.lean`) |
| `review_v3.md` | `LemmaB`, `Theorem2Family`, `Theorem1Family`, `LemmaDEquiv`, `Theorem1Order`, `FamilyForge` |
| `review_v4.md` | the `rank_second.py` fix and `rank_fisher.py` |
| `referee_run3.md` | the integrated diff later published, after its fixes, as `391e693` |
| `review_w1.md` | the rank 0 of `E1` over `ℚ(√2)` (`Zsqrt2`, `E1RankGlue`, `E1Descent`, `E1RankZero`) |
| `review_w2.md` | `TorsionE1.lean` |
| `review_w3.md` | `CensusClosure.lean` |
| `review_w4.md` | Fisher's `Θ₄` for `E⁺` of (72,65) |
| `review_w6.md` | `lball_exact53.py` |
| `review_w7.md` | the 19 census `L`-value closures |
| `review_bundle.md` | the `experiments/` bundle (census for `1000 < m ≤ 9000`, (627,364) over `ℚ(i)`) |
| `referee_run4.md` | the integrated diff published as `24d6ef6` |
| `review_x1.md` | run 5: `EminusModel.lean`, `UniformRankAll.lean`, `CensusClosureMSS.lean`, `TwoDescentCertForge.lean`, `UniformRankAllForge.lean` |
| `review_x2.md` | run 5: `torsion_exact.py` and the torsion step of the 19 `L`-value closures, the `lball` negative tests, `rank_fisher_theta4_order.py`, `kctp_isog_exact.py` |
| `review_x3.md` | run 5: the Fable bundle (`experiments/census-wide/g4k/`, `rank1/`, `open-ratio/ctp/`); its scripts are in `experiments/referee_x3/` |
| `referee_run5.md` | the integrated diff of run 5, before publication as release 0.6.0 (its fixes are in `CHANGES.md`) |
| `review_x4.md` | run 6: the Fable bundle, part 2 (`experiments/census-wide/table/`, `lvalue/`, `CENSUS11000.md` and the `9000 < m ≤ 11000` records); its scripts are in `experiments/referee_x4/` |
| `review_y5.md` | run 6: `Θ₄` by the general module `rank_fisher_theta4_gen.py` on `E⁺` of (920,129), (760,39) and the `D1` curve of (631,71) |
| `review_x6.md` | run 6: the Roadmap G bundle (`experiments/roadmap-g/`: `exact_local.py` and the stress test to `m = 10⁹`, the kill sets and test 6 of `COMPLETE.md` §7, the degenerate types for `11000 < m ≤ 13000`, the point search on the square-type fibres); its scripts are in `experiments/referee_x6/` |
| `referee_run6.md` | the integrated diff of run 6 (after release 0.6.0), before publication (its fixes are in `CHANGES.md`) |
| `review_z7.md` | run 7: Fable's roadmap H, H7 (rank 1 for `g4·K` by a full-2-torsion isogenous curve; the `E04` bounds of tier B), and `scripts/second_descent/rank0_ct.py`; its scripts are in `experiments/referee_z7/` |
| `review_z8.md` | run 7: roadmap H, H1 (phantoms) and H3 (local images at good primes); its scripts are in `experiments/referee_z8/` |
| `review_z9.md` | run 7: roadmap H, H2 (survivor hunt), H4, H6 ((627,364), (991,263)) and G3's block `13000 < m ≤ 14000`; its scripts are in `experiments/referee_z9/` |
| `referee_run7.md` | the integrated diff of run 7 (after release 0.6.0), before publication (its fixes are in `CHANGES.md`) |
| `review_z10.md` | run 8: `Θ₄` on `E⁺` of (945,248) (`rank_fisher_theta4_gen.py --side=E'`, the conic finder `rank_fisher_theta4_norm.py`) |
| `review_z11.md` | run 9: `experiments/conductor-t10/` (the Cassels–Tate pairing on the pair curves against the good-prime removals); its scripts are in `experiments/referee_z11/` |
| `review_z12.md` | run 10: `experiments/research-pairing/` (a separate AI session's closed formula for the Cassels–Tate pairing on `E_08`, `E_LU`, tested against `rank_second` on full `Sel²`); its scripts are in `experiments/referee_z12/` (paths in the review are the reviewer's scratch folder) |
| `review_z13.md` | run 11: the second pairing note (`experiments/research-pairing/note2/`), revision 2 and revision 3; its scripts are in `experiments/referee_z13/` |
| `review_z14.md` | run 11: explorations 3 and 5 §1 (the mixed curves, the Rédei form, Theorem B) and exploration 4 §5; `experiments/referee_z14/` |
| `review_z15.md` | run 11: exploration 4 §1–§4 (the pairing on the 937 ratios, the ghost shape, cosets, root numbers); `experiments/referee_z15/` |
| `review_z16.md` | run 11: exploration 5 §2–§3 (the centre in the bad-prime test, the ghost laws); `experiments/referee_z16/` |
| `review_z17.md` | run 11: roadmap I, parts 1–2 (`experiments/roadmap-i/`); `experiments/referee_z17/` |
| `panel_p1.md`, `panel_p2.md`, `panel_p3.md` | the release panel of 0.7.0: the maths referee (the new written proofs), the claims editor, the reproducibility and Lean-statement auditor |
| `referee_run12.md` | run 12 (the changes after the release candidate `c8b677a`: every parameter in Lean, the `covers.py` tolerance, the text after outside reviews), before publication; it could not build the Lean (its fixes are in `CHANGES.md`, *Twelfth run*; its scratch folder is not committed) |
| `review_z18.md` | run 13: Fisher's `Θ₄` on the curve of (440,279), (719,161), two computations (`experiments/research-pairing/theta4_440_279/`, `experiments/r12e/`); its scripts are in `experiments/referee_z18/` (paths in the review are the reviewer's scratch folder) |
| `review_z19.md` | run 13: the pairing on the five-form problem and the family theorem (`five_form_pairing/`, `family_theorem/`); `experiments/referee_z19/` (three of its scripts) |
| `review_z20.md` | run 13: revision 4 of the pairing note, the corrected explorations, the Fisher 2017 check (`note4/`, `explore_rev/`, `fisher2017_check/`); `experiments/referee_z20/` |
| `review_z21.md` | run 13: the long-running session's checkpoints 1–2: the local step by exhaustion (`r12a/`), (18313,120) (`r12c/`), I8's tier-A ratios, `i1_negative.py`; `experiments/referee_z21/` |
| `review_z22.md` | run 13: Theorem S (`sunit_theorem/`), and the reviewer's Lemma R1 (`r ≤ 1` empty); `experiments/referee_z22/` |
| `review_z23.md` | run 13: the pairing conjecture (`pairing_conjecture/`: Theorems E and G, the coverage, the reduction of round 7 §0); `experiments/referee_z23/` |
| `review_z24.md` | run 13: the X_exc geometry and its prior art (`xexc_geometry/`, `xexc_prior_art/`); `experiments/referee_z24/` |
| `review_z25.md` | run 13: the Lean files `Brunori.lean` and `GaussValuation.lean` (build agent L1), a statement audit; `experiments/referee_z25/` |
| `review_z26.md` | run 13: build agent B2's Demjanenko–Manin on `E_a` (`experiments/ea_dm/`); `experiments/referee_z26/` |
| `review_z27.md` | run 14: Theorems S1 and S2 of research round 8 (`research-pairing/sunit_r1/`, `sunit_r2/`), line by line; the second sign case of `e = p²q` reduced; its scripts are in `experiments/referee_z27/` (paths in the review are the reviewer's scratch folder) |
| `review_z28.md` | run 14: an independent re-implementation of round 8's two-prime classification (`sunit_r2/`: supports, Step U, rules, searches); `experiments/referee_z28/` |
| `review_z29.md` | run 14: Proposition N, the good-prime model and Theorem E over ℤ (`research-pairing/good_prime_mechanism/`); `experiments/referee_z29/` (eleven of its scripts, paths made relative) |
| `review_z30.md` | run 14: the curves of genus ≤ 1 on X5 and X_exc and the generic rank of `E_mix` (`research-pairing/xexc_curves/`); its scripts are not committed (they print without a check of their own; see `CHANGES.md`, *Fourteenth run*) |
| `review_z31.md` | run 14: the long-running session's checkpoints 1–4 (`experiments/l2-exceptional/`, `l3-killing-prime/`, `l4-few-primes/`), reproducibility and an independent re-implementation; `experiments/referee_z31/` (two of its programs) |
| `review_z32.md` | run 14: a statement audit of `FewSplitPrimes.lean` (build agent L2): the five headline theorems against Lemma R1, `BrunoriStatement` and `OpenStatement`; no Lean was built by the reviewer; its scripts are not committed |
| `review_z33.md` | run 14: agent N9's "nine squares, two primes" (Theorem 124; `research-pairing/nine_two_primes/`), the proof line by line, an independent re-implementation of its two computational steps (the factor table, the BB step with no FS2 filter) and of the elimination for `k, l ≤ 4`, mutations of n9's scripts, prior art (Auel–Singer, Weisenberg, kmath417); `experiments/referee_z33/` (three of its programs; paths in the review are the reviewer's scratch folder) |
| `review_z34.md` | run 15: Theorem T2 of research round 9 (`research-pairing/nine_two_primes_all/`, `nine_two_primes_check/`; nine squares, centre root `p^k q^l`, all exponents), line by line; its own formal enumeration for `k, l ≤ 13`, identity tests, Lemma H on constructed local data, the end game by factorisation; prior art (the uwe-schwarz archive has the statement and Lemma X): holds, tier C, replacement texts R1–R10; `experiments/referee_z34/` (six programs) |
| `review_z35.md` | run 15: a prior-art audit of the results on the primes of the centre (Voronsbekher, the uwe-schwarz archive, MagicNumbers), with replacement texts for every "no source" sentence (applied by I15a and, for round 9, I15b) |
| `review_z36.md` | run 15: (A) research round 9's three primes (`research-pairing/nine_three_primes/`: the shapes, Theorems N3-P and N3-Q, the squarefree reduction): holds, tier C; rank 0 of five curves by a 2-descent and by `L(E,1) ≠ 0`; (B) the long-running session's rounds 15 and 16 (`experiments/l4-few-primes/` three primes, `l6-els-sieve/`, `l1-strong-form/`, `l7-two-prime-supports/`): hold as computations (tier D; L7 conditional on S2(a), (b); the 2/5 class rule sampled, not proved), CI fixes; `experiments/referee_z36/` (three programs, edited by the integrator) |
| `review_z37.md` | run 15: research round 11's fixed cofactor (`research-pairing/hourglass_fixed_cofactor/`, `hourglass_fixed_prime_power/`, `hourglass_fixed_cofactor_check/`): Theorem HC (formerly FC; seven squares with centre root `M·q^l`, a finite exact procedure for a fixed cofactor `M`) re-derived line by line: holds, tier C; (HC1) (`M ≤ 10⁷`) and (HC2) (`p^k ≤ 10⁹`) hold, tier D (all ten `hgm_sweep` ranges rerun byte-identical; the `10⁸–10⁹` sweep of (HC2) not rerun); an independent implementation, a brute force over all `u² + v² = e²` to `3·10⁴`, 66 weighted controls; prior art: Step B (i)–(ii) is in `block-balance.md` §9 of the uwe-schwarz archive; replacement texts R1–R7, CI lines; `experiments/referee_z37/` (nine programs) |
| `review_z38.md` | run 15: research rounds 10 and 11 on seven squares with two primes (`research-pairing/seven_two_primes/`, `hourglass_long_shots/`): every written proof holds (tier C), the residual table reproduced in exact arithmetic (155 → 153 → 131 for `k, l ≤ 6`; the strip `l ≤ 2`, `k ≤ 10`: 48, not 49), new names Hg21, Hg41, HgSide, HgCyc, …; the seven-square two-prime case stays open; `experiments/referee_z38/` (five programs) |
| `review_z39.md` | run 15: research round 10's sheets for the nine open ratios (`research-pairing/nine_ratios_sheets/`: holds with fixes, a documentation item, no tier change; the Lean statements it asks for) and round 11's four forms (`hourglass_four_forms/`: the identities and the splitting hold; the sieve's height bounds are conditional, not theorems); `experiments/referee_z39/` (seven programs) |
| `review_z40.md` | run 15: a hostile formal-statement audit of build agent L3's Lean files (`NineTwoPrimes*.lean`, six files, 122 theorems: Theorem T2 of research round 9 with Lemma R1, `centre_three_split : ThreeSplitStatement`): the hypotheses are `OpenStatement`'s, token for token; the conclusion is three distinct primes `≡ 1 (mod 4)` dividing the centre root; no definition vacuous or restrictive; no `sorry`, `native_decide`, axiom or option; holds, no blocker; docstring fixes (prior art, the pattern count) applied; no Lean was built by the reviewer (the conductor's container build); its scripts are not committed |
| `findings_w1_run13.md` | run 13: not a review; the findings of W1, the AI agent that wrote the checking sheets in `audit/` (applied in run 13) |
| `referee_run13.md` | run 13 (the diff `90161ee..5f81f3d` and the counts of `1674781`: research rounds 6–7, checkpoints 1–2, the Lean files of L1, the sheets of W1, B2's `ea_dm`, reviews z18–z26, CI), before publication: ready after fixes; it did not build the Lean or run the whole `research` job (its fixes, applied by the integrator I13b, are in `CHANGES.md`, *Thirteenth run*; its scratch folder is not committed) |
| `referee_run14.md` | run 14 up to `e4f04be` (the diff `261806c..e4f04be`: research round 8, checkpoints 1–4 of the long-running session, L2's `FewSplitPrimes.lean`, reviews z27–z32, CI; not N9's nine-square part, added after it), before publication: ready after fixes, no blocker; it did not build the Lean; its line numbers are those of `e4f04be` (its fixes, applied by the integrator I14c, are in `CHANGES.md`, *Fourteenth run*; its scratch folder is not committed) |
| `referee_run14b.md` | run 14: the follow-up commit `4e9b6d8` (agent N9's nine-square part, Theorem 124, `research-pairing/nine_two_primes/`; review z33 and `experiments/referee_z33/`; their CI lines; I14c's fixes of `referee_run14.md`), before publication: ready after fixes, no blocker; it did not run the whole `research` job; its line numbers are those of `4e9b6d8` (its fixes, applied by the integrator I14d, are in `CHANGES.md`, *Fourteenth run*; its scratch folder is not committed) |
| `referee_run15.md` | run 15 up to `dadebc1` (the diff against `main` at `2bbb935`: research rounds 9–11, the long-running session's rounds 15 and 16, L3's `NineTwoPrimes*.lean`, reviews z34–z40, CI), before publication: ready after fixes, no blocker; it did not build the Lean (the conductor rebuilt it: build exit 0, audit files unchanged) or run the whole `research` job (the conductor's dry run: exit 0, 2586 s, tree clean); its line numbers are those of `dadebc1` (its fixes F1–F9 and nits, applied by the integrator I15d, are in `CHANGES.md`, *Fifteenth run*, *After the pre-publication review*; N8 not applied; its scratch folder is not committed) |
| `referee_run9.md` | the integrated diff of run 9 (after release 0.6.0), before publication (its fixes are in `CHANGES.md`) |
| `referee_run10.md` | the integrated diff of run 10 (after release 0.6.0), before publication (its fixes are in `CHANGES.md`; its scratch folder is not committed) |

**Prior art the reviews missed** (added in run 15, 28 November 2026, by the integrator I15a, an AI model; not read by a person): review z35 (run 15, a prior-art audit of the results on the primes of the centre; `review_z35.md`) found earlier sources that the searches of reviews z22, z27 and z33 missed: V. Voronsbekher's Zenodo preprint doi:10.5281/zenodo.21910218 (13 August 2026, unrefereed: no prime-power and no `pq` centre root, seven squares), the AI-generated, unrefereed archive github.com/uwe-schwarz/magic-squares-of-squares (20 August 2026 by its git log: no two-prime centre root, all exponents, nine squares) and MagicNumbers (labs.ofertiber.com, 9 September 2026, AI-generated: a restatement of the latter). The sentences of `review_z22.md`, `review_z27.md` and `review_z33.md` (and the replacement text of `review_z32.md`) that say no source was found for Lemma R1, Theorems S1 and S2 or the two-prime case are therefore wrong; the reports stay unchanged as records, and the corrections are in `LEDGER.md`, `README.md`, `REFERENCES.md` (its run-15 section) and the notes of `experiments/research-pairing/` (`CHANGES.md`, run 15).

Work that `CHANGES.md` marks "not reviewed" (for example the (627,364) scripts `kctp_*` of run 4) has no report here. A few earlier reviews, among them those of `ClassPadic.lean` and of `0b34613`, were not saved.
The outside reviews that Drew obtained from other tools are not included.
