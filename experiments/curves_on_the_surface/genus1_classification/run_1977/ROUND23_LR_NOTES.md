Written with Claude (an AI model) for this project (the round-23 long-running session).

> Integrator's note (I25, release 0.8.5; an AI model, not read by a person): the notes of the round-23 long-running session (an AI session, 3–4 December 2026), from its bundle `lr23_out/ROUND23_LR_NOTES.md` (sha256 37fdfaef382a2763), rearranged and otherwise unedited: the summary and sections L1 and L3, which concern the genus-1 classification (`../G1E.md`, `../RUN_1977.md`), come first; L2 (the 32 quintic classes of `experiments/curves_on_the_surface/genus1_bound/`) and L4 (rows of the extended census) follow as an appendix note, **for the record only: their programs and data are not in this release, nothing in them was rerun or reviewed, and they change no statement, tier or count of this repository** (G1-Q5 stays as `LEDGER.md` states it: Magma externally trusted). L4's "not closed" is that session's own attempt on each row itself; the extended census (tier D) records a computed closure of each of the three rows through its twice-square partner (X9's case-split second descent, Magma), `experiments/census_extended/extended_table/README.md`, "Degenerate types". L4 row 3's curve `y² = 2(t² + 1)·F_0·F_L` is the quadratic twist by 2 of the right genus-2 quotient (the outside push-through review, strand 4; `experiments/fibre_arithmetic_and_selmer/selmer_e08/row3_qi/ROW3_DESCENT_NOTE.md` uses the corrected model): that part is **withdrawn** (`history/docs/RECONCILE_0.8.5.md`, RC-19). Paths are relative to the session's bundle; in this folder `l1/certs_1977/` is the archive `l1/certs_1977.tar.xz`.…


# Round 23, long-running session: notes

The session's task statement and its addenda (L4 rows) are not in the repository.
the repository worktree was not modified; `g1e_lib.py` and `line_cert.py` were not edited. Status words are the
prompt's and no stronger. Paths below are relative to this bundle.

Environment: Python 3.13, python-flint 0.9.0 (L1, L3), passagemath-singular 10.8.15 (Singular version code 44105) and msolve
0.10.1 (L2), PARI/GP 2.15.4 with cypari2 and sympy 1.14.0 (L2 checker, L4); 4 cores. Two container restarts
(3 Dec about 17:20 UTC, 4 Dec about 00:10 UTC) killed running processes; all files survived and every lost run is
named below.

## Summary

| item | status |
|---|---|
| L1, 1977 lines | **certified (exact, char. 0, per RUN_1977.md §2)**, all 1977; one multiplicity pattern; no non-special root |
| L1 cross-checks | 20 slopes at p = 67108859, seed 7: same lower bounds, D_p = 27184; REF17's program on 10: same 12 roots, no non-special factor |
| L3 | independent code, 20 lines, all 13 lower bounds, D_p and verdict equal to G1E's; differences of method in `l3/L3_DIFFERENCES.md` |

## L1: the 1977 lines (`l1/`)

- Pre-flight `controls_planted.py 7 3`: planted FAIL, null CERTIFIED (`l1/ctrl.log`).
- Four shards of `run_pencil.py run 1977 k 4 certs_1977` (`l1/run_1977_shard*.log`), resumed once after the first
  restart as RUN_1977 §3 allows. Certificates: `l1/certs_1977/` (1977 JSON files).
- Collector (`l1/collect_1977.txt`): 1977 of 1977 certified, 0 failures; one sha256 triple (tensors, line_cert,
  g1e_lib), equal to the files on disk; every line has the special-point multiplicities
  (5, 5, 295, 2539 ×4, 2565, 2809 ×4, 2922), sum 27184 = D_p. Time per line 18–48 s, mean 33 s, total 18.3 h.
- **Status: all 1977 lines certified (exact, char. 0, per RUN_1977.md §2).**

Cross-checks (`l1/crosschecks/`, summary `XCHK_SUMMARY.txt`, driver `run_xchk.sh`):
- 20 seeded slopes (`slopes20.txt`), `line_cert.py c (5−2c) --p 67108859 --seed 7`: 20 of 20 CERTIFIED, lower bounds
  identical to `certs_1977`, D_p = 27184, `nonspecial_degree_modp` = 0.
- `ref17_line.py` (REF17's own program, p = 67108763) on the first 10 of those slopes (`ref17_c*.txt`): on each, the
  gcd of the resultants has degree 24262, fully accounted for by the 12 special points with multiplicities
  2809 ×4, 2565, 2539 ×4, 295, 5, 5; "non-special factors: none".
- No non-special root was seen anywhere, so the stop-and-report condition never fired.

## L3: independent re-implementation (`l3/`)

`l3_minors.py`, `l3_cert.py` were written from RUN_1977.md §2, CONTRACTED_LOCUS.md and the JSON notes, before
reading `line_cert.py` and `g1e_lib.py`. Run on the 20 lines of `out/SELECTION.txt` (slope −2, 18 seeded random
slopes, slope 994), own combination seed 2312031, p = 67108763 (`out/l3_c*.json`, `out/l3_run.log`). Comparison
(`L3_COMPARISON.txt`, from `l3_compare.py`): **20 of 20 equal** to G1E's certificates: the 13 lower bounds, their
sum 27184, D_p = 27184, the mod-p orders at the 12 points and at infinity, verdict CERTIFIED. Differences of method
after reading G1E's code: `L3_DIFFERENCES.md` (local bounds by mixed area of Newton polygons at computed common roots
with degenerate-edge recursion, against G1E's e(J) of the union of supports at fixed centres; resultants; seeds;
G1E's controls that L3 lacks).

## Appendix (note): L2 and L4, not part of the genus-1 classification

Summary rows as the session wrote them:

| item | status |
|---|---|
| L2, 32 Magma-only classes | **unit by msolve** for all 32 (41 and 42 through G1C's e₁ case split); exact cofactors only where noted |
| L4 row 1 (11165,7548) | rank E_08(Q) ≤ 2 (exact complete 2-descent with Cassels–Tate pairing); 0 vs 2 **not decided** |
| L4 row 2 (12204,9853) | 4-descent bound exactly 3 (the repository's Fisher code); Θ₄ **not obtained**; Selmer data reported |
| L4 row 3 (13899,1180) | started only: no extra involution, points of small height listed; **not closed** |

### L2: the 32 Magma-only classes (`l2/`)

Encoding: `gen_prop.py`'s systems for `configs_d5all_v3.json` (unchanged; `l2_gen.py` writes them for Singular and
msolve), then `l2_reduce.py` solves the degree-≤1 generators exactly (substitution `sigma`) and writes the reduced
system (`red/`). Exact checkers in plain Python fractions: `l2_check.py` (whole class) and `l2_check_case.py` (one case
of a case split); each also checks that the reduced system is exactly the sigma-image of the original generators.

**msolve** (`ms_out/v3_K.out`, logs `logs/v3_K_msolve.log`, char. 0 input): output `[-1]` (no solution) for 30 of the
32 classes: v3 0, 1, 2, 3, 6, 7, 10, 11, 13, 14, 17, 21, 23, 25, 26, 27, 29, 31, 32, 33, 34, 35, 36, 37, 38, 39,
40, 43, 45, 46. Classes 41 and 42 (v2 32 and 33) give `[1, n, −1, []]`: positive dimension. That is expected: they
have all four odd points over the triple points of the centre line, and G1C.md §3.4 (g) says Magma also needed a case
split there (the component E ≡ 0 is positive-dimensional; a solution with E ≢ 0 needs e₁ ≠ 0 or e₄ ≠ 0, where
E = t(e₁t³ + e₂t² + e₃t + e₄)). `l2_cases.py` writes the two cases on the reduced system:
case A adds `σ(e₁)·zz − 1`; case B adds `σ(e₁)` and `σ(e₄)·zz − 1`.

| case | msolve (`cases/*.out`) | Singular over Q | exact checker |
|---|---|---|---|
| 41 A | [-1], 0.8 s | see below | — |
| 41 B | [-1] | unit, cofactors (0.05 s) | `cases/cert/check_v3_41_B.txt`: UNIT (certificate checks) |
| 42 A | [-1] | see below | — |
| 42 B | [-1] | unit, cofactors (0.07 s) | `cases/cert/check_v3_42_B.txt`: UNIT (certificate checks) |

Cases A over Q: Singular `std` + `liftstd` timed out (42 A at 3000 s, `cases/cert/v3_42_A.log`; 41 A lost in the
second restart). Singular `modStd(I, 1)` (multimodular, `cases/cert/v3_K_A_modstd.*`): standard basis {1} for both,
41 A in 716 s and 42 A in 96 s. modStd's final tests check that its answer is a standard basis containing I; for the
answer {1} they do not by themselves show 1 ∈ I over Q, so this is a second program's verdict, not an exact
certificate. **Cases A: unit by msolve and by Singular (modStd); no exact cofactors.**

So: **unit by msolve** for all 32 classes (41 and 42 as the union of cases A and B). For 41 B and 42 B also **unit by
Singular**, with cofactors that `l2_check_case.py` checks exactly.

A mistake of mine, kept for the record (`cases/bad_parens/`): the first case files had the added generator written
with parentheses, which msolve's input format does not take; msolve then silently computed with a different system
and reported positive dimension for 41 A, while Singular (which parses parentheses) found the unit ideal modulo 32003
and modulo 1073741789 (`caseA41/`). The case files were rewritten expanded and rerun; the table above is from those.

Exact cofactors for the classes themselves (not cheap here):
- Singular `std` over Q on the reduced systems, cap 3600 s: #0, #1, #2, #3 ran out of time (`logs/v3_K_singular.log`);
  #6 was lost in a restart. A modular test (`modp/`): Singular `std` + `lift` of #0 modulo 536870909 did not finish
  in 1500 s. I stopped there: exact cofactors for the 30 classes need more than this machine gave in a few hours each.
- The 7 classes settled without Magma: class v3 #8 has cofactors (33 generators, `class8/v3_8_cofactors.txt.gz`) that
  `l2_check.py` checks exactly (`class8/chk8.log`): **unit by Singular**. The other 6 and the 9 SymPy classes were not
  redone (time spent on the Magma-only classes instead).

### L4: the open on-locus rows (`l4/`)

Rows (12703,2767), (12201,7360), (13348,3795) were closed by the conductor's agent and not redone.

#### Row 1, (11165,7548): E_08 = Jac(y² = F_0·F_8)

- Model `y² = x(x − 4581248530776241)(x − 32989285804761841)`, torsion Z/4 × Z/2 (`row1_es.gp`).
- `row1_cassels.py` (the repository's `rank_second` full Sel² and Cassels–Tate pairing): dim Sel² = 6, bad primes
  [2, 3, 5, 7, 11, 17, 29, 37, 3617, 13477, 18713]; torsion images span 2; pairing rank 2 ⇒ **rank E_08(Q) ≤ 2**,
  exact, without PARI's ellrank; PARI's `ellrank` gives [0, 2, 2], consistent.
- The Θ₄ route asked for does not apply with the repository's tools: in the isogeny class (8 curves,
  `row1_class.txt`) curves 1, 2, 6 have full 2-torsion, which `rank_indep` refuses ("a^2 - 4b is a square"); curves
  3, 4, 5, 7, 8 have one 2-torsion point, but their 2-isogenous partner has full 2-torsion and `rank_indep` fails
  on each ("conic point with N = 0", `row1_isog_c*.txt`).
- Point search on the six 2-covers (`row1_search.txt`, height ≤ 10⁶): points only on the two covers of torsion
  classes; none on covers 3–6.
- **Not decided: rank 0 or 2.** Next step would be a 4-descent on covers 3–6 or Θ₄ code for full 2-torsion.

#### Row 2, (12204,9853): E_τ1

- Shifted model `y² = x(x² + a x + b)`, a = 52990557155399077923391196,
  b = 849246382863159465224166907044776854046988224402500 (`row2_shift.gp`).
- `rank_indep` (`row2_isog_E.txt`): bound 3.
- Fisher's descent with the repository's `rank_fisher.analyse` (private copy `fisher_work/`, new entry index 5 in
  its `rank_fisher_curves.json`; `row2_fisher.txt`):
  - E side (classes d | b): dim S′₁ ≤ 3, S′₂ = S′₃ = S′₄ = 3; open class y1 = 2.
  - E′ side (classes d′ | b′): dim S₁ ≤ 4, S₂ = S₃ = S₄ = 2; open class y0 = −959.
  - Θ₂ pairing ⟨−959, lift of C₂⟩ = +1 (does not lower the bound).
  - **4-descent bound exactly 3**; Magma's rank ≤ 1 needs Θ₄(y0, y1) ≠ 0.
- Θ₄ attempts with `rank_fisher_theta4_gen.py` (wrapper `row2_theta4.py`, hints from the repository's finder):
  - E′ side, the JSON's level-3 curve (λ = −1, ξ = 152534293): "level-4 twists Xi … : 0", no level-4 twist found
    (`row2_theta4.txt`), as for (945,248). Twisting ξ by S₁ classes with the old hints fails ("P1 is not on the cone",
    `row2_xi/loop.log`); with new hints for ξ·59462521 the same "no level-4 twist" (`row2_xi/`). The search already
    closes up to cosets, so I stopped the other twists.
  - E side (λ = −32914): the finder found the V pair (`row2_findE_V.txt`) but not the U pair in 27 trials (PARI
    stack overflow on some trials, `row2_findE_U*.txt`); the run was then lost in the second restart.
- **Not closed. Exact Selmer data as asked:** E side dim S′₁ ≤ 3 and S′₂ = S′₃ = S′₄ = 3; E′ side dim S₁ ≤ 4 and
  S₂ = S₃ = S₄ = 2; Θ₂ trivial on the open pair; 4-descent bound 3; no second program's rank bound below 3.

#### Row 3, (13899,1180): y² = 2(t²+1)·F_0·F_L

- f = 2(t² + 1)(1392400t² + 193182201)(194574601t² − 65603280t + 194574601) (here m² + n² = 13949²);
  bad primes [3, 5, 7, 17, 23, 41, 59, 79, 113, 373, 887, 38713, 2186174989, 44150295362382841] (`row3_basic.gp`).
- Rational points with height ≤ 2000: t = −1, 0, 1 (both signs of y) and the two points at infinity (leading
  coefficient a square).
- No Möbius involution of ℙ¹ other than the identity permutes the six roots (`row3_invol.gp`, numerically at 80
  digits), so the reduced automorphism group is trivial and there is no elliptic quotient through an involution.
  f is a product of three quadratics over Q, so a Richelot isogeny over Q exists; not computed.
- **Not closed.** I found no genus-2 2-descent in this PARI (2.15.4); Chabauty or a Mordell–Weil sieve needs a rank
  bound first, which this run did not compute.

## Files

`l1/` certificates, shard logs, collector, control, `crosschecks/`; `l2/` generator, reducer, checkers, msolve and
Singular inputs and logs per class, the case split and its certificates; `l3/` code, outputs, comparison,
differences; `l4/` scripts and outputs per row (my wrappers only; the private copy of the repository's Fisher
scripts is not included, only the two JSON files I added entries to).
