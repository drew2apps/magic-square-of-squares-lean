# census-extended: the extended census with a second program (run 18, x9k)

Written with Claude (an AI model) for this project (agent x9k, run 18, 30 November – 1 December 2026). Every file of this folder
was written by an AI model (the JSON files and the logs cannot carry the line; `magma_x9k_raw.txt` is the calculator's
answers, copied verbatim by `ask.py`; `routes/` holds runs of X9's programs). **Experiment, tier D; not
counted.** Nothing here changes the census (m ≤ 1000) or its counts. Every rank statement below is computed
(PARI, then Magma on the public calculator, one program each); nothing is in Lean. Reviewed by a separate AI agent,
REFX9K (run 18, [reviews/review_refx9k.md](../../../reviews/review_refx9k.md)): its own parse of the transcript gives the same verdict on all
3,477 curve ids, the three G3 pairs hold with gaps (tier D); its fixes F-A (wording) and F-B (checker) are applied here.

## What this is

One table, `CENSUS_EXTENDED.tsv`, of every ratio m : n with `1000 < m ≤ 11000` that passes the congruences (the rows
of `../census_3000_11000/table/CENSUS_TABLE_1000_11000.tsv`, 20,682) and every ratio of the two degenerate types with
`11000 < m ≤ 14000` (the rows of `../stress_test_and_degenerate_types/g3/CENSUS_TABLE_G3.tsv`, 916): 21,598 rows. The run's scope was
`m ≤ 9000` and the degenerate types to 14000; the block `9000 < m ≤ 11000` (run 6/7 data, `CENSUS11000.md`) was
treated the same way and is reported separately. Each row keeps its committed closing step, detail and label, and adds

- the closing curve(s) (`curves.tsv`, ids), rebuilt from (m, n) by `inventory.py` with the programs that made the
  records (`sd_pari.family/weierstrass/rational_class`, `global.py`'s twelve quotients, `dm_pari.all_curves`,
  `route_pari`'s E1 and G; PARI only rebuilds the class d and the generator, never a rank);
- the **second program**: Magma on the public calculator (V2.29-10; 60 s and 50,000 characters per request), every
  request and answer verbatim in `magma_x9k_raw.txt` (`ask.py`'s format; 156 answers to 154 requests (x9k_49 and
  x9k_172 sent twice, after an HTTP 504 and a syntax error); `requests.json` lists the 216 requests generated, 62 of
  them never sent);
- the conditions that remain, and for the open rows another closure where one exists.

`curves.tsv` has one line per curve: model, point, PARI's claim and Magma's verdict.

## Result (from `census_extended.txt`)

**Rank-0 inputs.** 3,234 rank-0 curves carry the second-descent, rank-0-quotient and L-value closures. Magma's descents give
rank 0 (upper bound 0; one program, tier D) for **3,212** of them: 1,083 by `#TwoSelmerGroup = #E[2]` on the curve itself (1,068 of them with full
2-torsion), 2,038 by `TwoPowerIsogenyDescentRankBound = 0`, and 91 by `MordellWeilShaInformation` (2-descent and the
Cassels–Tate pairing) on a member of the 2-power isogeny class (`IsIsogenous` true; the member where PARI's bound is
attained, `isoclass.py`); no answer used an analytic rank (the checker marks any "Analytic rank" line). **22 are not confirmed**: 7 curves the table closed by a numerical `L(E,1)` with PARI bound 2 on every
member of the class (`ids 14 59 171 174 175 286 1470`; only id 14 was sent to `MordellWeilShaInformation` (x9k_162): there the
Cassels–Tate pairing on Sel² is zero and the 4-descent exceeds the calculator), and 15 second-descent curves whose
bound-0 member has one rational 2-torsion point (`ids 98 194 260 272 1052 1093 1394 1409 1848` (m ≤ 9000), `2351 2415
2598` (G3), `3086 3091 3415` (9000–11000)); for the first twelve, `MordellWeilShaInformation` on that member spent the
60 s in an unconditional class-group proof (x9k_172, x9k_200–x9k_232); ids 3086, 3091, 3415 were not sent; on a
full-2-torsion member of ids 98 and 1394 (x9k_250, x9k_251) the Cassels–Tate pairing leaves the bound at 2. Curve
1470 is not needed for its two rows: see (6557,324) below.

**Rank-1 inputs** (Demjanenko–Manin and the rank-1 route): 182 active curves. For **176** Magma gives rank 1 (rank ≤ 1
by `TwoPowerIsogenyDescentRankBound`, or by `MordellWeilShaInformation` on an isogenous curve; a point of infinite
order is given) and confirms that the census generator is **saturated at every prime ≤ 2000** (`Saturation(.., 2000)`,
same height; ≤ 20000 for seven of them (an eighth curve sent at 20000, id 51, is retired)). **Full saturation is not proved**: Magma's unbounded `Saturation` did not finish
within 60 s on the one curve it was tried on, the smallest of them (id 30, Siksek bound 21.7; x9k_61, x9k_62), and the
calculator exports no height lower bound (`HeightPairingLowerBound` and similar names are not declared). So every Demjanenko–Manin and route closure keeps the condition "the index of the
generator has no prime factor above 2000" (the route closures also keep (b), the reading of the
Checcoli–Veneziano–Viada constants; the 13 rows of the repository's own route have Sage's full saturation, tier C/D).
The 6 rank-1 curves not confirmed are the five behind the ten rank-1-conditional ratios and E1 of (10512,145):
Magma's `TwoPowerIsogenyDescentRankBound` is 3, and `MordellWeilShaInformation` on E1 of (4440,2231) gives
`1 ≤ rank ≤ 3` after the Cassels–Tate pairing on Sel² (`(Z/2)² ≤ Sha[4]`) and then stops on the memory limit
(x9k_1, x9k_2): **the rank-1 conditions are not removed** (same bound 3 as the repository's own descent and Fisher's
pairing). Theorem M2-U does not help there: `E_a` has PARI rank bounds [1,3], [2,2], [3,3] or [0,2] at those ten ratios.

**Rows, `1000 < m ≤ 9000`** (14,146 rows; 11,712 other-type rows close at the class step, which uses no rank):
2,246 degenerate-type rows now rest on no PARI rank bound and no numerical L-value (2,059 second descent, 173 rank-0
quotients, 12 L-value rows whose curve has rank 0 by Magma's descent, and (6557,324), (6881,6233)); 188 keep a
condition: 138 Demjanenko–Manin (generator saturation above 2000), 22 route rows (saturation above 2000 or Sage's,
and (b)), 11 L-value rows (numerical `L(E,1)`), 9 second-descent rows on PARI's rank alone, 7 rank-1-conditional rows
(rank 1 assumed), and (7735,4968) (open in the table; closed in phantoms_and_survivor_hunt/h7, tier D).
**(6557,324) and (6881,6233) without the numerical L-value** (found by REFX9K, confirmed here): the table closed the
pair by either of two rank-0 quotients with `L(E,1) ≠ 0`; the second, `w·K` of (6881,6233) (curve 1548), has rank 0 by
Magma's `TwoPowerIsogenyDescentRankBound = 0` (x9k_30; PARI only gave [0,2]), and its torsion (ℤ/4, `w ∈ {∞, 0, 1, 1}`)
gives only `t ∈ {∞, 0, ±1}`, degenerate (`torsion_check.py`, global.py's own `torsion_w` and `classify_t`,
`torsion_check.txt`). So global.py's rank-0 step closes (6881,6233), and (6557,324) through it, with rank 0 by one
program (tier D), as for the 12 L-value rows; H7's closure of the pair is a second, independent one.

**Degenerate types, `11000 < m ≤ 14000`** (916 rows): 862 without a PARI rank condition; 54 keep one (39
Demjanenko–Manin, 6 route/rank-1-conditional, 3 second descent on PARI alone, and the 6 rows open in the table).
**Each of the six rows open in the table has a computed closure elsewhere (tier D, not counted):** (12201,7360), (13348,3795) and (12703,2767) by H7 (run 7, not rechecked),
and the three left open by everything so far by **X9's case-split second descent** (run 16, `research-pairing/
plain_descent_routes/`, programs unchanged) at the twice-square partner, rank 0 by Magma:

| open ratio | partner (route) | quartics (case t = 0 / t = ∞), d, twist | rank 0 of the route curves |
|---|---|---|---|
| (13899,1180) | (15079,12719) | 1235, 1345, +36, +46 / 1236, 1346, +16, +26 | `#Sel2 = #E[2]` and TPID 0 (x9k_73, x9k_74); full 2-torsion curves |
| (12204,9853) | (22057,2351) | +45, +26 / +15, +36; d = 4702, 44114; −1 | TPID 0 (x9k_74) |
| (11165,7548) | (18713,3617) | 1235 / 1346; d = 3617; −1 | Cassels–Tate: `MordellWeilShaInformation` "0 ≤ Rank(E) ≤ 0" (x9k_76, x9k_77) |

Step 8 (only degenerate t) by X9's `verify_eq.py`; the five-class step 3 at each twice-square member by
`scripts/census/second_descent/indep_class.py` (unchanged): only the two degenerate tuples (`routes/indep_class_open*.txt`).
For (18713,3617) X9's own criterion (2-Selmer bound `R + s = 0`) finds nothing; PARI's `R = 0` with its Cassels
pairing (`routes/close_ct.py`, a variant of `close_all.py`) does, and Magma confirms it. These closures rest on the
chain's tier-C/D steps exactly as X9's 18 ratios do (step 3 by one program here, step 8 by one program), are
computed; REFX9K re-derived the route steps 4′–9 with its own code and re-ran step 3 (identical): holds with gaps
(step 3 by one program per ratio; rank 0 at (18713,3617) needs the Cassels–Tate pairing, Magma's and PARI's).

**`9000 < m ≤ 11000`** (6,536 rows): 569 degenerate-type rows without a PARI rank condition, 43 with one (37 Demjanenko–
Manin saturation, 3 second descent on PARI alone, and (10512,145), (10657,10367) conditional on rank 1,
(10871,4751) by the route).

## For Lean (the run-17 route), a candidate list only

`lean_candidates.tsv` (written by `build_table.py`): 1,305 rows (805 with `m ≤ 9000`; 1,235 second-descent rows, for
the run-17 route, and 70 rank-0-quotient rows, for global.py's route) whose every rank input is a plain 2-descent on a curve with full
rational 2-torsion (`#TwoSelmerGroup = #E[2] = 4`, the shape of `RankZeroGen`). Of the three new routes, (15079,12719)
has full-2-torsion bound-0 curves in both cases and (22057,2351) a 2-isogeny descent bound 0 (the (719,161) shape);
(18713,3617) needs the Cassels–Tate pairing and is not a plain-descent candidate. Each would still need the class step
(`CensusLocalStep5`), the curve construction and step 8 as certificates.

## Errors found

- **None in the census tables.** One error of this run's own inventory, found and fixed before any conclusion: for the
  68 Demjanenko–Manin rows whose detail reads "E-partner of (a,b)", `inventory.py` first built the curve of the partner
  of (a,b) (the record's pair is already the curve's own); PARI then gave those curves ranks 2 to 4. Fixed; the 61 wrong
  entries stay in `curves.jsonl` marked `retired` (used by no row), and every active Demjanenko–Manin curve's rebuilt
  generator now has its record's height (162 of 162; the 163rd is the rank-1-assumed D1 of (12007,1799)).

## Rerunning and CI

    python3 -I -B experiments/census_extended/extended_table/build_table.py              # check (pure Python, ~5 s)
    python3 -I -B experiments/census_extended/extended_table/build_table.py --negative   # 19 forged inputs, all caught (~15 s)

The check re-parses the verbatim transcript and refuses (exit 1): a request whose curve model or point differs from
`curves.jsonl`, or whose isogenous model (`RI`) is not the stated member of `isoclass*.json`; a request whose program
text is not one of the eleven reviewed programs (hashes), or a record letter that program does not print, or an
incomplete record; a printed saturation bound other than the one in the program; an `M` line outside its own
`MS`/`MI` block, one that disagrees with the block's last verbose `Rank(E) <=` line, or (on an isogenous curve)
without that block's `I i k true` line; a result for a curve the request did not send; a row whose curves do not
belong to it or its partner, or (second descent, Demjanenko–Manin) are not the class or curve its detail names. It
then regenerates and compares every file it rests on or writes: `CENSUS_EXTENDED.tsv`, `curves.tsv`,
`census_extended.txt`, `lean_candidates.tsv`, `other_closures.json` (its text is in `build_table.py`),
`routes/route_curves.json`, `routes/ct_curves_18713.json` (from the committed runs `routes/close_open.jsonl`,
`close_ct.jsonl`). The nineteen forged inputs of `--negative` are run 18's four and REFX9K's fourteen (its F1–F13 and
F1b; F10 also with `--write`); all are caught. Not covered: a forger who edits `build_table.py` itself (the program
hashes and the closure texts live there), the authenticity of the transcript, and Magma's internals.
CI: `ci.yml` job `quick` runs both commands (release 0.8.2).
`inventory.py` (needs cypari2; about 10 s) rebuilds `curves.jsonl` byte for byte (checked) from the census records,
with the ids and retired entries of `curves_v1.jsonl` (the first inventory) and the generators of `gens_pinned.json`
(PARI's `ellrank` is randomised); `torsion_check.py` (cypari2) writes `torsion_check.txt`; `magma_batch.py` writes the
`sel`, `tpid`, `sat`, `mwsi` requests (the `RI`, route and probe requests were written by one-off commands, recorded in
`requests.json`); `isoclass.py`, `isoclass2.py`, `isoclass_b.py` find the isogeny-class member for
`MordellWeilShaInformation`; `ea_check.py`, `open_explore.py` are the PARI explorations of Theorem M2-U and of the open
ratios; `routes/` holds the route runs (`close_ct.py` names its own paths).

## Not done

- Full saturation of the 176 rank-1 generators (needs a height lower bound, such as Cremona–Siksek's, which no program here
  computes). Rank exactly 1 for the six curves above (needs a 4-descent with the pairing, or `L'(E,1)` with Kolyvagin).
- Rank 0 by descent for the 22 curves above. (b), the reading of the CVV constants, is untouched.
- One separate AI review (REFX9K); no person has read any of it.
