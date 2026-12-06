> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Read
> the review first: `reviews/review_z23.md` (its checks in `../../../reviews/checks/z23/`). This folder is committed unchanged
> apart from this note and three lines of `family_verify.py`.**
>
> **Verdict (z23).** **Theorem E holds**: a written proof with no computational step, read line by line by one AI
> reviewer who found no gap (tier C; "proved" in this folder means that). The four local laws were re-derived by the
> reviewer before reading the proof and tested on 3,332,034 exact local points; Theorem E never excludes an
> exceptional ratio (60,972 trivial points at 30,486 ratios, two mutations caught); a brute force of all four-form
> solutions (`m ≤ 1000`, `u, v ≤ 300`) finds only trivial points of exceptional ratios. Corollaries E1–E3 hold, but
> **E3's primes are the four classes 11, 19, 21, 29 mod 40** (not eight; "a quarter of all primes" is right).
> **Theorem G: the logic holds, conditional on formula (3) of `../note4/`** (tier C on tier C/E inputs; never "proved"
> alone). A new test of formula (3) on rational points: the classes of the 34,488 points `t = ±1` at the 17,244
> square-type ratios with legs `≤ 10⁵` all lie in the radical of `Θ`, where a mutated `Θ` fails on 22,776.
>
> **Coverage, per distinct case.** A ratio and its partner are one four-form problem: the 3,566 tier-A passers `m ≤
> 5000` are 2,388 problems; E covers 1,851 ratios (1,247 classes), E or G 3,082 (2,068), 484 are not covered (320).
> The 8 five-form keepers of `leftover.txt` are among its 25 (not in addition), and the sentence that they are decided
> "neither … nor by the local computation" is false: the repository's four-class descent with good primes `≤ 150`
> empties all 25 (`scripts/census/cover_descent/tuple_scan_5000.txt`, tier D); the ten pairings were never run on the 8. For
> comparison, the Lean laws of `CLASS.md` on the product class exclude 1,825 of the 3,566 by themselves (E adds 794),
> and `COMPLETE.md` §7's criterion leaves 74. So E and G exclude no ratio that the tier-D descent had not; their
> interest is that they are laws on the pair class `δ08`, elementary and suitable for Lean (draft statements in the
> review, §1). Every tier-A passer has H2 (one line, review §1). `famlib.py`'s "tier A" omits the census's classes
> with `p | n` and the prime 2, so its passers are a superset (conservative).
>
> **Lean and a second test (z23).** On the 119 ratios of `CoverDescentTable.lean` E covers 62; of the 52 that Lean's
> class laws alone do not exclude (they need point-search certificates) it covers 26, so E in Lean would replace those
> certificates by one theorem and factorisations (G would need note4's formula in Lean). Formula (3) also passed a
> second family of tests on classes of rational points found by PARI on `E_08` (`../../../reviews/checks/z23/z23_ptsG.py`: 6,878
> classes, all in `S′` and in the radical; a mutated `Θ` fails).
>
> **The reduction of `../../archive/research_session_rounds/ROUND7_NOTES_2026-11-27.md` §0 holds** (it needs only the weak form (W)). What is known for
> (W): in Lean for every ratio with `m ≤ 1000` (`IsMSS.ratio_norm_sq_or_two_sq_of_le_1000`; the second ratio by
> `fullSquares_param_mem_exceptions`); computed for every non-exceptional ratio with `m ≤ 30,000`, already for the
> four forms (tier D: `COMPLETE.md` §7, roadmap H). So every magic square of squares has both ratios exceptional, of
> complementary types, or a ratio without a trivial point with `m > 1000` (tier A) and with `m > 30,000` (tier D).
> Round 7 raises neither bound.
>
> **Other corrections (exact text in the review §5).** C2 (ii): `p | n` is the case `p | m` with `m, n` exchanged; C2
> (iii): "`16 | A` and `2 | u`, so `32 | Auv`"; the sentence after G1 on `q² | m² + n²` is vacuous as written
> (replacement in the review §2); the evidence listed for (W) omits the main evidence (above). **Fix (conductor).**
> `family_verify.py` refuses to run if `/tmp/t10`, `/tmp/mix` or `/tmp/rn` exists; output unchanged.

# NOTES: pairing_conjecture (sub-agent `conj`, 27 November 2026)

Written by an AI model, not read by a person. Tier D until reviewed. No census count changes; no existing file
edited; nothing sent anywhere.

## Files

| file | what | run time |
|---|---|---|
| `PAIRING_CONJECTURE.md` | Part A (statement, strong and weak form, what is tested only), Part B (the genus-49 curve, the torsor, pairing kills as exponent-4 abelian coverings, Stoll's theorems, heuristic for the strong form), Part C (Lemma C1, Theorem E, corollaries E1–E3, Theorem G, corollary G1, counts, verification) | – |
| `famlib.py` | library: `candidates(m, n)` (the set `Cand` of Theorem E), `crit_side`, `crit` (E / G on `E_08` of the ratio and of the partner), `explicit` (E1, E2, G1), tier-A tests. Uses `../note2/isogeny_part.py` (`Sprime`, `Theta`) and `../note2/closed_formula.py` unchanged | – |
| `laws_check.py`, `.txt` | A: the local laws of Theorem E on the 6,904 residual tuples of `../explore4/out_*.jsonl`; B: Theorem G against the kill flags stored there; C: the identities of Lemmas S1 and C1 (sympy); D: the sign of `Θ(2, sqf(mn))` and three membership rules for `S′` | 4 s |
| `family_counts.py`, `.txt` | coverage counts: explicit corollaries for all ratios `m ≤ 5000`; E and G for tier-A passers `m ≤ 5000` and for all ratios with H2, `m ≤ 1000`; exceptional ratios (must be 0); the ratios `p : 4`, `p < 10⁵` | 86 s |
| `family_verify.py`, `.txt` | live run of the repository's residual-tuple code (`reviews/checks/z16/z16_five.residual`) and pairing engine (`../explore4/pipeline.py`, executed with its three folder names replaced, as `family_theorem/shapes_family.py` does) on five populations | 4 min 11 s |
| `leftover.py`, `.txt` | what E and G leave among the tier-A passers `m ≤ 5000`: 484 uncovered, of which 459 with empty residual set, 25 with four-form tuples (136), 8 with five-form tuples (56) | 35 s |
| `keepers57.txt` | data: the 57 tier-A passers that keep a five-form tuple, extracted from the outputs of the sub-agent `five` (`five_form_pairing/out_*.jsonl`, not yet in the repository) | – |

Run from the repository root: `python3 -I experiments/local_laws_and_pairings/pairing_conjecture/laws_check.py` (same for the
other two). Each prints `# matches` on its last line. The lines "PARI stack size set to ..." at the top of the
outputs come from the imported repository modules.

## Proved (written out in PAIRING_CONJECTURE.md; checked by nobody else)

- Lemma S1, Lemma C1 (class map on `E_08`): elementary identities, also checked symbolically.
- Theorem E and corollaries E1, E2, E3 (the family `p : 4`, `p ≡ ±3 (8)`, `p ≡ ±1 (5)`, infinite by Dirichlet):
  depend on nothing outside the file. No elliptic curve, no pairing.
- Theorem G and corollary G1: given formula (3) and `S′ ⊂ Sel²` of `note4/PAIRING_FORMULA_4.md` (tier C: Cassels'
  formula, Fisher–Schaefer–Stoll, H2), plus Lemma C1 and Theorem E.
- B2 (tuples = Selmer set of the `μ_2⁴`-torsor `z_j² = h_j/h_0`, modulo the sign group): derived, not tested.

## Tested (counts per distinct case within each line)

- Laws (ii), (iii) of Theorem E and "`δ08 ∈ Cand(m, n)`, `δLU ∈ Cand(partner)`": 6,904 of 6,904 residual tuples at 937
  ratios ((ii): 9,770 and 13,562 (tuple, prime) cases).
- Theorem G against stored flags: 3,520 of 3,520 tuples (G on `E_08`), 1,358 of 1,358 (G on `E_LU`); "`δ` not in the
  radical ⇒ flagged killed": 4,250 of 4,250 and 2,594 of 2,594. E holds on no side at any of the 937 ratios (it must
  not: they have residual tuples).
- `Θ(2, sqf(mn)) = −1 ⇔ mn ≡ 4 (mod 8)`: 4,661 of 4,661 ratios (`m ≤ 700`); membership rules for `S′`: 2,278 of 2,278.
- Live: see the table in C6 (five populations; they overlap, counts are per population).
- Exceptional ratios: 910 with `m ≤ 3000` and the 1,523 with `m ≤ 5000`: none covered by any criterion.

## Counts

`m ≤ 5000`: 7,598,934 coprime non-degenerate ratios, 3,799,489 with H2, 3,566 pass both tier-A tests. E1 522,451;
E2 392,344; G1 131,491; union 892,274 (295 of them pass tier A). Among the 3,566: E 1,851; E or G 3,082.
`m ≤ 1000`, H2 (151,846): E 103,113; E or G 130,356. The 937: G at 608 (54 of the 71 tier-A passers). The 57
five-form keepers: G at 40, E at 0.

## Failed / limits

- No closed formula on the mixed or centre curves: the conics of Cassels' formula have no rational point
  independent of the class there (C7). Task item (ii) is therefore only an explanation of the obstacle.
- No infinite family proved to pass tier A (E3 is infinite, but only one ratio `p : 4` with `p < 10⁵` passes tier A).
- No structural reason found for "alive on `E_c1` ⇒ dead elsewhere"; B5 argues that the strong form probably fails
  at height `10⁴` to `10⁵`. The per-ratio tabulation in B5 was a one-off computation on the other sub-agent's
  output files, not a script of this folder.

## Not done

Theorems E/G not counted for all ratios `m ≤ 5000` (only explicit corollaries); the 484 uncovered tier-A passers
`m ≤ 5000` not examined; no new ratios tested for the strong form; Stoll's paper read through a summarising fetch
tool (arXiv:math/0606465v3; abstract page and PDF; the author's own PDF link could not be opened), theorem numbers
as reported by the tool; no independent reimplementation of `S′`, `Θ`; no Lean; no review.
