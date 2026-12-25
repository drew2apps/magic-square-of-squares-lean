> Integrator's note (the conductor, integration INT095, 24 December 2026 (UTC); written with Claude, an AI model): the report of REVOPEN, the separate hostile AI review (not peer review) of two texts then in draft: the page now at `docs/SURFACE_W_OPEN.md`, and the texts for `LEDGER.md` (the tier-E row "Strong Bombieri–Lang and an effective Vojta inequality, as claimed in December 2026" and the note on the row "C1, release 0.8.5 form"), `docs/NOVELTY.md` (row G1-20-5) and `CHANGES.md`; "proposed/SURFACE_W_OPEN.md" and "proposed/VOJTA_ROWS.md" in the report are those drafts. Copied from the conductor's reports folder (sha256 `88c1cc04596a0a34…`) unedited (it has no machine path). **Applied:** F1 to F4 and F6 to F18. F3 is merged into the existing row of the table of §4. F4 names the row "Theorem 1(d) and 1(d)^k (surface W)", after the integrator traced the name "Theorem S" in `history/wall_2026-12-24/wall_r2_REPORT.md` (its correction at the head) and `history/surface_w_2026-12-08/congruent/README.md`. F10 is applied without its last clause (the range in which `fc3` factors completely), which the integrator did not verify. F8 is applied with the facts as A. Sutherland's second page gives them (41 statements announced on 7 December 2026; proofs received on 12 December 2026; page last updated 16 December 2026). **Not applied as written:** F5. The integrator read A. Sutherland's first page again (through the same summarising tool; a stored copy of 22 December 2026): it lists `strong_bombieri_lang` among the seven checked theorems, in the challenge file TruncatedVojta. §5 of the page and the tier-E row now say that, and that nobody, as far as was found, has checked the Lean definitions behind that statement against the usual ones. The reviewer's remark that census 3 omits `k = 5737`, the next admissible `k` of sign +1, is not acted on: the page says "the first are" for the eleven that were run.

Written with Claude (an AI model) for this project.

# REVOPEN report (INT095)

Start: Thu Dec 24 21:40:59 UTC 2026 (date -u)


## Interim notes (appended as I go)

- 21:44 Read the brief, rules, both proposed texts, CLASS_CENSUS.md, SIGN_LAW.md §1–2, LEDGER rows 303, 358, 484–489, 530, 533, 534.
- Local check (python3 -I, /tmp script, not in the tree): admissible k ≤ 6000 of sign +1 are 617, 2857, 3089, 3257, 3761, 4001, 4097, 4201, 4657, 4937, 5233, 5737; of sign −1: 977, 1513, 2713, 2753, 3593, 4561, 5009, 5441. So "the first are 617 … 5233" (page §2) is right; CLASS_CENSUS's "the everywhere locally soluble classes up to 6,000" leaves out 5737 without saying why (not checked further).
- Found: CLASS_CENSUS.md lines 66 and 85 and LEDGER row "The class censuses of W" cite "Theorem S (LEDGER, tier-C section, row 'Theorem S')"; that row is the S-unit finiteness theorem (tier C). The Theorem S the censuses use is the wall's descent lemma ("at a point with e = 1, Z1 and Z2 are squares in Z[i]"), history/wall_2026-12-24/wall_r2_REPORT.md lines 5–11 and 103, which itself warns of this name clash. The page's §4 names it correctly (descent lemma, row Theorem 1(d)).
- Long clone (commit 1699c2ee, 2026-12-13 01:20:29 UTC = 12 Dec 20:20 −05:00): words seen for README "we prove that there are only finitely many primitive…", paper line 146–147 (qualitative conclusion from [C, Cor 1.3] and [OAI, Theorem C]), line 503–507 ("no stated running-time bound"; "We have neither run the proof search nor obtained its output"), tower-bound.md (T_10 and also T_6(10^17)), conditional-height.md (Ack(21,14), 9 December 2026, Alpöge "and a collaborator").

## Verdicts

- §0 (read this first): HOLDS WITH GAPS (F7, F14).
- §1 notation: HOLDS WITH GAPS (F1, F13).
- §2 the three statements: HOLDS. A5, A8 are exactly the complements of census 1 and census 2 (thresholds 10^7 and 118,000, swap, 8,934 / 2,266,260 / 34,247,993 / 2,787,361,285 match CLASS_CENSUS.md and LEDGER row 533; the gap 118,001–125,000 is not needed since census 2 is contiguous 1..118,000). A9's eleven k and ranges match; I recomputed that they are the eleven smallest admissible k of sign +1 (next: 5737).
- §3 the implication: HOLDS WITH GAPS (F2, F3). No counterexample found; every hole I tried closes, but two of the closures are not written on the page.
- §4 the table: HOLDS WITH GAPS (F3, F10, F11, F12).
- §5 the December claims: HOLDS WITH GAPS (F5, F6, F8, F9, F15, F16).
- §6: HOLDS (F17).
- VOJTA_ROWS.md: HOLDS WITH GAPS (F5, F8, F9, F18).
- In the tree, outside the proposed texts: F4 (MUST).

## Findings

**F1 MUST (§1, last bullet).** Old: "The corner law holds for every magic square of squares if and only if `W_k` has no rational point for every admissible `k`". `k = 1` is admissible by the page's own definition, and `W_1 = W` has rational points (the degenerate points `(τ, 1)`), so the sentence is false as written; LEDGER row "The corner law, the twisted surfaces…" says `k > 1`. New: "The corner law holds for every magic square of squares if and only if `W_k` has no rational point for every admissible `k > 1`".

**F2 MUST (§3, step 4).** The censuses enumerate only fibres with `0 < s < r` (and `σ` normalised likewise). Points with a degenerate coordinate exist on W in the classes the step names: `(1, σ)` has `e = 1` for every `σ`, `(τ, 1)` has `f = 1`; neither census 1 nor A5 covers them. The step is right only because nine distinct entries exclude them; the page does not say so. Old: "4. `c = 1`: the point `(τ, σ)` of W has a fine class." New: "4. `c = 1`: the point `(τ, σ)` of W is non-degenerate: `s1s2t1t2 ≠ 0`, since `s2 = 0` or `s1 = 0` gives `N(Z1) = N(Z2)` and `t2 = 0` or `t1 = 0` gives `N(Z3) = N(Z4)`, two equal corners; and no corner is 0, since an entry 0 would make the opposite entry `2e²`. After the normalisation of `τ` and `σ` (which keeps `e` and `f`; `CLASS_CENSUS.md`, notation) it lies over the fibres the censuses enumerate and has a fine class."

**F3 MUST (§4, table; also §0 "tiers A and D").** The censuses' candidate sets are not in the table: census 1 rests on J1 (in the table) and on the descent lemma; census 2's candidates ("every prime ≡ ±1 (mod 8) of `s1·s2` goes to `d3`, `d4` or neither") rest, by `CLASS_CENSUS.md` §2, on "Theorem S and the laws of the earlier census `mix`", which are in the research record only. Add the row: "| the candidate sets of censuses 1 and 2: the descent lemma (at a point with `e = 1`, `Z1` and `Z2` are squares in `ℤ[i]`; called Theorem S in the research record) and the laws of the earlier census `mix` | "Theorem 1(d) and 1(d)^k (surface W)"; `CLASS_CENSUS.md` §§1–2 | D | rev010_B; rev_fc (J1); rev_mix2 (the logic of `fc3`) | the laws of `mix` are in the research record only, not in a row |". The conductor must confirm that the wall's "Theorem S" is the descent lemma of that row (the wall report says it is the descent lemma of `push2_aprime`; I did not trace that file).

**F4 MUST (tree, not the proposed texts).** `CLASS_CENSUS.md` line 66 ("The candidate set rests on Theorem S (LEDGER, tier-C section, row "Theorem S")"), line 85, and LEDGER row "The class censuses of W" ("rest on Theorem S (row "Theorem S")") point to the tier-C S-unit theorem, which has nothing to do with the classes; `history/wall_2026-12-24/wall_r2_REPORT.md` lines 5–11 warns of exactly this clash. Old (line 66): "The candidate set rests on Theorem S (LEDGER, tier-C section, row "Theorem S")". New: "The candidate set rests on the descent lemma called Theorem S in the research record (`history/wall_2026-12-24/wall_r2_REPORT.md` §3; tier D; not the S-unit Theorem S of LEDGER's tier-C section)"; the same in the LEDGER cell ("rest on Theorem S (row "Theorem S")" → "rest on the descent lemma called Theorem S in the research record (not the tier-C row "Theorem S")"). DOCS is editing these files: the conductor decides.

**F5 MUST (§5 "Status", and VOJTA_ROWS §1 "Read how").** Sutherland's page (summary seen) lists the checked challenges as TruncatedVojta, EffectiveVojta and UnboundedVojta: forms of Theorem A. The consequence for this problem uses Theorem C, which I did not see among the checked statements. As written a reader takes the kernel checks to cover what the page uses. Old: "reports that the Lean proofs are accepted by several kernels against OpenAI's own Lean statements, and says that whether those statements say what the manuscript claims is not settled by those checks." New: "reports that the Lean proofs of OpenAI's challenge statements (TruncatedVojta, EffectiveVojta, UnboundedVojta, forms of Theorem A) are accepted by several kernels, and says that whether those statements say what the manuscript claims is not settled by those checks. Theorem C, which the consequence above uses, was not seen among the checked statements (read through a summary; not checked further)." Make the same change in the VOJTA_ROWS "Read how" cell ("the Lean proofs are accepted by several kernels against OpenAI's own statements" → "the Lean proofs of the three challenge statements, forms of Theorem A, are accepted by several kernels; Theorem C was not seen among them").

**F6 SHOULD (§5 "What it does not give").** Old: "the computation of Theorem A is a search through formal proofs with no bound on its running time". New: "the computation of Theorem A is a search through formal proofs with no stated bound on its running time". (Long's paper: "no stated running-time bound", words seen; the manuscript only through a summary.)

**F7 SHOULD (§5 "What is claimed").** The quotation marks in `"can be computed"` present words that nobody here saw (the summary gives "one can compute"). Old: `closed subset and the constant "can be computed", and` New: "closed subset and the constant can be computed, and".

**F8 SHOULD (§5, and VOJTA_ROWS §1 "Source").** (a) Alpöge announced with an unnamed collaborator (Long's paper; news summaries). (b) "proofs were released on 12 December 2026" is not supported by what I saw: a second Sutherland page (math.mit.edu/~drew/alpoge-anon-claude/, last updated 16 December 2026, summary seen) reports all 41 statements proved, with the same caveat; a news summary says he received the tarballs on 12 December. (c) Long's other finiteness route rests on Alpöge's `BombieriLangHeights`, which that page reports proved; the page should say so, since it is a second claimed input. Old: "Separately, L. Alpöge announced Lean statements of related results on 7 December 2026, some with explicit bounds of Ackermann type, and proofs were released on 12 December 2026." New: "Separately, L. Alpöge and an unnamed collaborator announced Lean statements of related results on 7 December 2026, some with explicit bounds of Ackermann type; a second page of A. Sutherland (math.mit.edu/~drew/alpoge-anon-claude/, last updated 16 December 2026) reports Lean proofs of all of them, with the same caveat on what the statements say. One of them, `BombieriLangHeights`, is the input of Long's earlier conditional bound (below)." In VOJTA_ROWS: "and the proofs released on 12 December 2026" → "and A. Sutherland's page of checks of their proofs, math.mit.edu/~drew/alpoge-anon-claude/ (last updated 16 December 2026)".

**F9 SHOULD (§5, and VOJTA_ROWS §§1, 3).** Long's notes have a third bound, and the lower bounds are on the centre root. Old: "The explicit bounds on record are his proposed `M < T_10(10^17)` (ten iterated exponentials) for the largest root `M`, and `log M ≤ Ack(21, 14)` from one of Alpöge's statements, against proposed lower bounds of `10^22` to `10^36` for particular patterns". New: "The explicit bounds in his notes, all conditional and proposed, are `M < T_10(10^17)` (`T_{i+1}(x) = 2^{T_i(x)}`) for the largest root `M`, `M < T_6(10^17)` with a further announced statement whose Lean file had a proof placeholder in the archive he checked, and `log M ≤ Ack(21, 14)` from one of Alpöge's statements, against his proposed lower bounds `e > 10^22` to `e > 10^36` on the centre root for particular gcd patterns".

**F10 SHOULD (§4, last row, weak point).** Old: "| 99.87 per cent of the fibres rest on one program |". New: "| 99.87 per cent of the fibres rest on one program; `1 ≤ r ≤ 13,000` was run once, by one program, during the integration; `fc3` factors completely only while `r < 280,000` |".

**F11 SHOULD (§4, sign −1 row, weak point).** Old: "| one proof of Theorem R, shared by both proofs of the rest; a quoted formula of Cassels (1998) that nobody here has opened |". New: "| one proof of Theorem R, shared by both proofs of the rest; proof A quotes a formula of Cassels (1998) that nobody here has opened; proof B cites the constancy of `β_d` from an unreviewed sketch and its hand case analyses were read by one review only |" (LEDGER row 534, words seen).

**F12 SHOULD (§4, Lean row).** The identifiers are `docs/RESULTS_INDEX.md` ids, not LEDGER rows, and step 1 needs the conditions at 7, 31, 47 at the level of a square (`IsMSS.isSquare_ratio_norm`, `MagicSquareOfSquares/G1Norm.lean` line 164), which SIGN_LAW §2 cites. Old: "| the Lean statements the reduction uses: `IsMSS.primitive_factorization`, `IsMSS.edge_norm`, `G1.isSquare_norm_mod` | Tier A rows (R-G1-1b-g, R-G1-1b-a, R-G1-1b-b) |". New: "| the Lean statements the reduction uses: `IsMSS.primitive_factorization`, `IsMSS.edge_norm`, `IsMSS.isSquare_ratio_norm` (with `G1.isSquare_norm_mod`) | tier A (`docs/RESULTS_INDEX.md` R-G1-1b-g, R-G1-1b-a, R-G1-1b-b) |".

**F13 NIT (§1, fine class).** Old: "`Zj` is `dj` times a square of `ℚ(i)`;" New: "`Zj` is `dj` times a square of `ℚ(i)` (up to the unit conventions of `history/surface_w_2026-12-08/`);" (as CLASS_CENSUS.md).

**F14 MUST (§0, item 1).** Old: "Each says that a surface of general type, or a family of them, has no rational point of a certain kind;" I found no row or note stating that W or `W_k` is of general type (grep of LEDGER, SURFACE_W.md and the surface_w notes; the W row says even the cover structure is "stated, not proved"). New: "Each says that the surface W, or each of the twisted surfaces `W_k`, has no rational point of a certain kind;".

**F15 SHOULD (§5, "What would follow").** Add after "up to scaling.**": "(Faltings' theorem is not needed here: curves of genus ≥ 2 are of general type, so their points outside the exceptional set are among the finitely many; the manuscript's exceptional set is defined over the algebraic closure, as G1E is.)" The implication itself holds: Theorem C (as summarised: geometrically integral projective `X`, `D` empty, `X(K) \ E(X)` finite, `E` the union over `K̄` of the positive-dimensional subvarieties not of general type) + G1E + "no distinct-entry square with non-zero centre on those curves" gives finiteness up to scaling; rational versus integer squares is only the scaling.

**F16 SHOULD (§5, Long's credit; VOJTA_ROWS §3).** Long credits D. Carlson's paper, aiXiv:2612.02329v2, Theorem 1.1, not "this repository's classification G1E"; and his README is less careful than his paper ("we prove…" against the paper's "conditional on the two cited recent preprints"). VOJTA_ROWS §3 old: "and this repository's classification G1E, which he credits;" new: "and the classification G1E as published by D. Carlson (aiXiv:2612.02329v2, Theorem 1.1), which he cites; his README says "we prove", his paper calls the result conditional on the two cited preprints;".

**F17 NIT (§6).** `reviews/review_revopen.md` does not exist yet; the conductor must create it from this report or drop the path.

**F18 NIT (VOJTA_ROWS §1; §5).** "One AI agent of this project followed his deduction step by step" — the agent's report (WILD) is not in the repository; add "(its report is not in this repository)".

## External facts and how verified

| Fact | How |
|---|---|
| Long commit 1699c2ee, 2026-12-13 01:20:29 UTC (12 Dec 20:20 −05:00) | words seen (git log in the clone) |
| Long README: finiteness "we prove", via OpenAI's effective Vojta and Carlson's classification; open whether empty; AI-assisted, not peer reviewed | words seen (clone); live page stored copy of 14 Dec, summary seen |
| Hexagon 2612.01455v1 | words seen (README) |
| Paper: qualitative conclusion from [C, Cor. 1.3] + [OAI, Thm C]; conditional on the two preprints; "neither run the proof search"; "no stated running-time bound" | words seen (paper/main.tex 146–147, 503–507, 548) |
| `M < T_10(10^17)`, `M < T_6(10^17)` (proposed) | words seen (notes/tower-bound.md) |
| `log M ≤ Ack(21, 14)` from Alpöge's `BombieriLangHeights`, 9 Dec 2026 | words seen (notes/conditional-height.md) |
| `e > 10^22 … 10^36` | words seen in NOVELTY SW-07 (which cites Long); Long's notes not opened |
| Manuscript title, author OpenAI, dated 11 December 2026, commit 0a7d702 | summary seen (raw build/main.tex at 0a7d702b, stored copy 15 Dec; blob page shows the commit) |
| Added to openai/math on 12 Dec 2026 (history.md); no withdrawal as of stored copy 20 Dec | summary with quoted titles seen |
| "written by an AI model, by that repository's account" | summary seen (README stored copy of 29 Oct 2026: an unnamed internal OpenAI model) |
| Theorem A, Theorem C content; E(X,D) geometric; no algorithm for E(X,D); running time not bounded | summary seen, one quoted fragment |
| Sutherland Vojta page: last updated 2026-12-15 15:13 UTC; challenges TruncatedVojta, EffectiveVojta, UnboundedVojta; caveat on statements | summary seen with quoted fragments (stored copy 22 Dec) |
| Alpöge: 7 Dec 2026 announcement with an unnamed collaborator, 41 statement files with `sorry` | summary seen (news pages) |
| Alpöge proofs "released 12 December" | NOT verified (only: Sutherland's second page, updated 16 Dec, reports proofs; a news summary says tarballs were received 12 Dec) |
| Anything newer than 15 Dec changing the status (withdrawal, error, refereed check, later Long statement) | searched (two searches, three fetches); nothing found; Long's live commit list not reachable (robots) |

## What I could not check; what a person must check

- I did not read the manuscript's proofs or its Lean files; whether Theorem C is formalised anywhere in openai/math was not settled (only Sutherland's list of three challenges).
- Whether the wall's "Theorem S" is exactly the descent lemma of the row "Theorem 1(d) and 1(d)^k" (F3, F4).
- Why 5737 (admissible, sign +1, < 6000) is not among the "everywhere locally soluble classes up to 6,000" of census 3 (does not affect the page).
- That W, `W_k` are of general type (F14), and the SIGN_LAW remark that a point of `W_k` may have an edge entry 0 (an entry 0 forces the opposite entry `2e²`, impossible with `e ≠ 0`): a person should look.
- A person must read §3 and §5 against the sources; every check here is by an AI model, and every web fact is from summaries.

Stop: Thu Dec 24 21:49:16 UTC 2026 (date -u). No file in tree/ or proposed/ was edited; nothing sent or posted. Scratch: none kept (one throwaway script in /tmp).
