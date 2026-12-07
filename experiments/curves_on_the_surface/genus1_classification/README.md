Written with Claude (an AI model) for this project (agent I25, the integrator of release 0.8.5). 4 December 2026 (UTC).

# The curves of geometric genus ≤ 1 on the resolved surface `Ṽ`: the classification G1E (tier C)

**Tier C (since the review REV25-A, 4 December 2026), not counted.** Nothing here changes a census count (425 listed, 425 closed, 0 open; 233 Lean, 192
computation only), nothing here is in Lean, and nothing here has been read by a person. The proof is by an AI agent
(g1e, 1–3 December 2026); it was reviewed by a separate AI agent (REFG1E, [reviews/review_refg1e.md](../../../reviews/review_refg1e.md):
**holds with gaps**, given P1; the gaps were fixed in `G1E.md` §14), hardened by another (H1, [h1/](h1/H1.md)), reviewed
again by a third (REV25-A, [reviews/review_rev25a.md](../../../reviews/review_rev25a.md): every step of route (a) holds, P1
reviewed and recomputed; the text points fixed in `G1E.md` §16), and
cross-checked by the long-running session of 3–4 December ([run_1977/](run_1977/README.md)). "Holds" in a review is
an AI agent's verdict, not a proof. The tier is C (`LEDGER.md`, "Tiers"): a written proof in this repository (`G1E.md` with `h1/H1.md` §1.1, §2, §3)
whose computational steps are exact scripts in this repository (one of them a gcd modulo a prime, used only as an
upper bound), resting on standard theorems quoted with references (Matsumura, the Stacks Project, Lang; H1.md §3), and
a separate review found it holds (REV25-A, which also reviewed P1 and recomputed P1, both sides of Lemma GL and P5 with
its own programs). The per-line certificates of 1977 lines (`run_1977/`) stay tier D (computed), and their passage to
curves stays tier D (given Miyaoka's Remark G).

`Ṽ` is the minimal resolution of the surface `V ⊂ ℙ⁸` of 3×3 magic squares of squares (six quadrics, 256 nodes), the
`(ℤ/2)⁸`-cover of the plane `(E : α : β)` branched on the nine cell lines `ℓ_(i,j) = E + iα + jβ`. The **13 special
lines** are the nine cell lines and `α = 0`, `β = 0`, `α = β`, `α = −β`.

## What is proved, and given what

**Theorem G1E (tier C).** Let `k` be an algebraically closed field of characteristic 0 and `C` an irreducible curve
of geometric genus `g ≤ 1` on `Ṽ` over `k`. Then the image of `C` in the plane is a point or one of the 13 special
lines. Consequently, if `g = 1`, `C` is one of the 16 curves over the centre line `E = 0`; if `g = 0`, `C` is one of
the 256 exceptional curves or one of the 128 conics over `α = 0`, `β = 0`.

No degree bound is used (neither G1-B nor Miyaoka's Remark G of `experiments/curves_on_the_surface/genus1_bound/`). The chain
(`G1E.md` §0.1, §8; H1.md §5 for the updated table):

| step | statement | how | independent checks |
|---|---|---|---|
| P1 | the nine tensors `pp_1..pp_9` of research round 17 (`new24_exact.json`) are regular symmetric 24-differentials on `Ṽ` | exact chart checks over ℚ against a regularity criterion | three implementations: round 17's `ts_new24_exact.py` (PARI), G1C's `check_more.py` (sympy), H1's `p1_run.py` (flint, test vectors in random charts), with H1's written derivation of the criterion (H1.md §1.1); a fourth by REV25-A (`independent/rv_p1.py`) |
| P2 (G1Z-1) | the tangent lift of the image of a curve of genus ≤ 1 lies in the rank locus `Z = {rank (N; N_x + uN_y; N_u) ≤ 2}` | written (`G1E.md` §6) | REF17 (round 17), REFG1E |
| Lemmas R, E, S | resultant = sum of local lengths; length ≥ `2 covol` of a Newton polygon; specialisation bounds the gcd | written (`G1E.md` §3; H1.md §3 (E'), (R'), (S')) | Singular and H1's Hilbert–Samuel counts of `e(J)` on the ideals that occur |
| Lemma GL | over `ℚ(c)`, the rank locus over the generic line `y = c(x − 2) + 5` lies over its 13 special points (both sides 27184) | Lemma D (the local data are polynomials in `c` of degree ≤ 234 / 305 / 467 / 538) + exact local data at 544 integer slopes + one homogeneous gcd modulo `p = 67108763` at `c* = −2` (an upper bound by Lemma S) | REFG1E (own code, own combinations of minors, all 544 slopes); H1's plain-Python checker (66 slopes from the tensor file, all 544 stored files re-checked); `p6_sage.py` (Sage/Singular/PARI, one slope); `symbolic_check.py` (`c` a variable, modulo `q = 2^62 − 57`, 39 of 39 points: evidence, `G1E_EVIDENCE.md`) |
| G1E-V | a plane curve whose tangent lift lies in `Z` is a special line | written (`G1E.md` §5.4, with REFG1E's S1 for any algebraically closed `k`) | — |
| P5 | over the 13 special lines only the centre line carries genus 1 (16 curves) and only `α = 0`, `β = 0` carry genus 0 (128 conics) | `special_lines.py`; since H1 written from first principles (H1.md §2), so G1E no longer uses the M3-12 paper | REFG1E's `p5.py` (not in this repository); H1's `p5_genera.py` and Singular's `genus` (9 of 13 lines); REV25-A's own count (`independent/rv_p5.py`) |

By-product **G1E-12** (tier C): every rational curve on `Ṽ` is exceptional or one of the 128 conics, a second proof of
M3-12's classification (tier C, `LEDGER.md` "Round 16") by a different route (symmetric 24-differentials and a
certificate over the generic line instead of `ω₄`'s web); with H1's §2 it does not use the M3-12 paper.

The per-line certificate (`line_cert.py`, Lemma LC) is the same argument for one rational line; 14 lines were
certified by g1e and 1977 by the long-running session ([run_1977/](run_1977/README.md)); with G1-B (given Miyaoka's
Remark G) the 1977 lines give a second passage from lines to curves that does not use Lemma D (`RUN_1977.md` §1). It
is a cross-check, not a step of the proof.

## Consequences (tier C after the review REV25-A, given Faltings' theorem; written by the integrator I25 from the statements above)

1. **No curve on `Ṽ` carries infinitely many magic squares of nine distinct rational squares** (up to scaling).
   Let `C` be an irreducible curve on `Ṽ` over `ℚ̄`. If `C` is not defined over ℚ, its rational points lie in the
   finite set `C ∩ C^σ` for a Galois conjugate `C^σ ≠ C`. If `C` is defined over ℚ and has infinitely many rational
   points, its geometric genus is at most 1 (Faltings, tier E). If it is 1, `C` is one of the 16 curves over
   `E = 0` (G1E), which have no real point, hence no rational point: over `E = 0` the cell forms give `z_(1,0)² = α`,
   `z_(−1,0)² = −α`, `z_(0,1)² = β`, `z_(0,−1)² = −β`, so a real point would have `α = β = E = 0` (they are also not
   defined over ℚ: `LEDGER.md`, "Genus 1 (run 20)", row "The 16 centre curves"; `experiments/curves_on_the_surface/genus1_bound/g1p/G1P.md` §3). If it is 0, `C` is an exceptional curve (it lies over
   a node, a square with three zero entries) or one of the 128 conics (squares with three distinct entries): G1E-12
   (tier C) or M3-12 (tier C). In every case `C` carries only finitely many squares of nine distinct entries. This
   rests on G1E (tier C), on G1E-12 or M3-12 (tier C), and on Faltings' theorem (quoted).
2. **C1, now with one hypothesis.** Bombieri–Lang (non-density of rational points) for `Ṽ` over ℚ implies that there
   are only finitely many 3×3 magic squares of nine distinct rational squares up to scaling: the rational points lie
   on finitely many curves and points, and item 1 applies to each curve. Release 0.8.3's C1 (`LEDGER.md`, row "C1";
   `G1P.md` §2) also assumed that the 16 are the only curves of genus 1; G1E removes that hypothesis (G1E is tier C).
   Bombieri–Lang is a conjecture: this is a conditional statement, not a theorem about the problem, and nothing here
   decides whether a magic square of nine distinct squares exists.

## Prior art (searched; nothing here is claimed as new beyond "not found in the sources searched")

- **Auel–Singer, arXiv:2609.09351** (v1, 8 September 2026, unrefereed; read in full from its source by the prior-art
  agent PRIOR, `history/docs/PRIOR_ART_2026-12.md` Part A1): they exhibit the 16 curves of genus 1 over the centre line, each
  `≅ y² = x³ − x` over ℚ(i) (Prop. 3.3), and the 128 conics (Prop. 3.1), and prove that `V` contains no lines
  (Prop. A.1); they leave open whether the 128 are all the conics (Remark A.2), **do not classify** the curves of
  genus 0 or 1, and state **no conditional theorem** (they note that Bombieri–Lang would give an open set without
  rational points and call that not enough). The list of curves (16 + 128, and the 256 exceptional curves) is theirs
  and Bruin–Thomas–Várilly-Alvarado's finiteness (Algebra Number Theory 16 (2022)) is earlier; what G1E adds is the
  completeness of the list.
- The method family (symmetric differentials → an algebraic differential condition on curves of genus ≤ 1 → a list)
  is prior art: Bogomolov (1977), Vojta (2000, Büchi's surfaces), García-Fritz (thesis 2015; arXiv:1610.05340),
  García-Fritz–Urzúa (arXiv:1804.07671; their hypotheses exclude `V`: `m = 2` and triple points), Bruin–Thomas–
  Várilly-Alvarado (finiteness); `G1E.md` §11. The shape of C1 is a known template (Vojta 2000; García-Fritz;
  Stoll–Testa §7 for cuboids; Kepler71's note of 14 September 2026, §6, for this surface). For the cuboid surface the
  analogue of G1E is open (Stoll–Testa, arXiv:1009.0388v3, Question 7.5).
- **Bruin–Thomas–Várilly-Alvarado §7, read from the arXiv source** (v3; the conductor, 5 December 2026,
  [BTVA_S7.md](BTVA_S7.md)): for this surface it proves finiteness only (symmetric differentials of degree `m ≥ 47`)
  and says the explicit computation is out of reach of current techniques; no list of curves. **Bruin–Ilten–Xu**
  (arXiv:2312.01722, Épijournal de Géométrie Algébrique 9 (2025)) do not mention magic squares.
- **Not found in the sources searched** (g1e, REFG1E, PRIOR, the conductor; MathSciNet and zbMATH not searched, so a
  person should check before G1E is called new): a classification of the
  curves of genus ≤ 1 on `Ṽ`; the certificate by Newton-polygon lower bounds and one modular gcd for a rank locus over
  the generic line of a pencil.
- Found in 0.9.1, through the papers in `papers/` (known here through their citations): C. Dzoba (24 October 2026; unrefereed, not public) stated the genus-0 part first and bounded the plane degree of a curve of genus 1 by 153 by Miyaoka's inequality on a double cover of `V` (compare G1-B's 152); V. Jandhyala (Zenodo 10.5281/zenodo.24441957, 22 November 2026; unrefereed) shows that the 16 curves are the only curves of geometric genus 1 of degree at most 6 in ℙ⁸. G1E covers all degrees with no degree bound.

## What a person must read (about 8 pages; H1.md §5, `docs/reading/G1E_READER.md` §5)

H1.md §1.1 and §2.1 (the surface, its resolution, the regularity criterion); `G1E.md` §6 (G1Z-1); `G1E.md` §3 with
H1's (E'), (R'), (S'); `G1E.md` §5.1–5.2 (Lemma GL, Lemma D) and §5.4; H1.md §2.2–2.4 (P5, the conics); and one
implementation of the exact local supports (H1's plain-Python one is the shortest: `h1/p4/simple_check.py`,
`shifted_affine`, `support_centre`, `support_curve`, `lower_chain`, `two_covol`). External theorems: Matsumura
Thm 11.5, 14.10, 17.3, 17.6, 23.8; Stacks Project 53.8.4 and 53.12 (Riemann–Hurwitz); Lang IV Prop. 8.3; elementary
divisors over a DVR; Gauss's lemma; Zariski's main theorem.

## Files

| file | what |
|---|---|
| [G1E.md](G1E.md) | the proof: result (§0, with a reviewer's guide §0.1), set-up, Lemmas R, E, S, the per-line certificate, route (a) over the generic line (§5), G1Z-1 (§6), P5 (§7), the dependency table (§8), the second implementation (§9), kill tests (§10), prior art (§11), REFG1E's changes (§14), this release's two edits (§15), the changes after REV25-A (§16) |
| [G1E_EVIDENCE.md](G1E_EVIDENCE.md) | results after `G1E.md` was frozen for review: the symbolic cross-check of Lemma D, complete (39 of 39 points; modulo `q`, evidence) |
| [BTVA_S7.md](BTVA_S7.md) | prior art (5 December 2026, the conductor, an AI model): Bruin–Thomas–Várilly-Alvarado's §7 and Bruin–Ilten–Xu, read from their arXiv LaTeX sources: finiteness only for this surface, no list of curves, no explicit differential |
| [RUN_1977.md](RUN_1977.md) | the plan of the 1977-line run (the counting argument with G1-B, how to run and collect); the run itself: `run_1977/` |
| `g1e_lib.py`, `line_cert.py` | the library and the per-line certificate (frozen: the certificates record their sha256) |
| `generic_cert.py` | route (a): `spec` (exact local data at the slopes), `check`, `modp` |
| `run_pencil.py`, `collect_pencil.py`, `lines_1977.txt` | the pencil's line list, the sharded run, the collector |
| `controls_planted.py`, `controls/` | the planted-conic and null controls; the drop / perturb / forced-line controls of `G1E.md` §4.4 (file names `<c1>_<c0>_<flag>.json`; since 0.9.0 a negative slope is written `m1`, not `-1`, so that no name starts with `-`) |
| `special_lines.py`, `special_lines.txt` | P5 (genera over the 13 special lines) |
| `p6_sage.py`, `p6_7_3_exact.log`, `p6_7_3_modp.log`, `p6_277.log` | the second implementation (Sage/Singular/PARI) on `y = 7x + 3` and at the slope `c = 277` |
| `symbolic_check.py`, `sym_driver.sh`, `symbolic_check_0_part1.log`, `symbolic_check_0_part2.log`, `sym/` | the symbolic cross-check (`c` a variable, modulo `q`): evidence |
| `gen_spec/` (544 JSON), `gen_spec.log`, `gen_check.txt`, `gen_modp/`, `gen_modp.txt` | route (a)'s data: exact local data at the 544 slopes, the check, the upper bound |
| `certs/`, `certs_pencil_test/`, `certs_pencil_test.log` | certificates of single lines (`y = 7x + 3`; `c = 994`; two with other primes and combinations) and of the first 10 lines of the pencil |
| `MANIFEST.txt` | g1e's sha256 list of the scripts and of the concatenated `gen_spec/` (the tensor file at g1e's path, written `<workspace>/ref082/...` since 0.9.0; no hash changed) |
| `g1e_run.py` | (I25) runs any of G1E's scripts from this repository, unchanged (see below) |
| `i25_rerun.txt` | (I25) the reruns made for this release, with their results |
| [h1/](h1/H1.md) | H1's hardening: P1 re-derived and re-implemented, P5 and the conics from first principles, the citations, a plain-Python checker |
| [independent/](independent/README.md) | REV25-A's own programs and outputs (P1, P5, both sides of Lemma GL at `c* = −2`, the lower side at all 544 slopes, a tally of the 1977 certificates), copied at integration; how to rerun one |
| [run_1977/](run_1977/README.md) | the long-running session's 1977 certificates, its cross-checks and its independent re-implementation L3 |

Every file of this folder and its subfolders that cannot carry the line itself (JSON, logs, outputs) was written by an
AI model or by a program it ran; none was read by a person. Left out of g1e's folder: its `.git`, Python caches,
`.gitignore`, the two empty logs of `sym_driver.sh`, and `p6_7_3.log` and `symbolic_check_0.log` (byte-identical
copies of `p6_7_3_exact.log` and `symbolic_check_0_part1.log`, which the text cites). The tensor file is not copied:
it is `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json` (sha256
`5f7b4a7c29d571491b01251af45932cadddef6e846efffbf7fbd4de9ff0639f5`, the value `G1E.md`, `MANIFEST.txt` and every
certificate state). Two stored files predate g1e's final code: `certs/test_7_3.json` and `controls/7_3_*.json` were
written by the first version of `line_cert.py` / `g1e_lib.py` (sha256 `bcefcd46…`, `e2a37a4f…`), the forced-line
controls by intermediate versions; `i25_rerun.txt` reruns `y = 7x + 3` and the three drop / perturb controls with the
final code (the same numbers).

## How to rerun

Run G1E's scripts only through `g1e_run.py`: run directly, they read the author's machine path (and on a machine
where that path exists they would read that file, not the repository's copy, without the sha256 check). Why the path is
not fixed in the files (the papers and the 1977 certificates pin them), and how to run `p6_sage.py` or the paper's
supplement: [RERUN_NOTE.md](RERUN_NOTE.md) (0.9.1).

G1E's scripts read the tensor file from the absolute path of the machine they were written on; they are kept byte for
byte (the certificates record the sha256 of `line_cert.py` and `g1e_lib.py`), and `g1e_run.py` runs them with that
path replaced, in memory, by the repository's copy (it first checks the copy's sha256). How the path is set: `g1e_run.py`
builds it from its own location (`../round17/round17_tensor_scan/new24_exact.json`, so a clone in any
folder works) and stops before rewriting unless the old literal occurs exactly once in `g1e_lib.py` and `p6_sage.py` and
nowhere in the other scripts. From this folder, with
`PY` a Python 3 with python-flint (0.9) and numpy, `ulimit -v 3000000`:

    python3 -I -B g1e_run.py --check                                  # the tensor file's sha256
    python3 -I -B g1e_run.py special_lines.py | diff - special_lines.txt          # P5, 1 s
    $PY -I -B g1e_run.py generic_cert.py check 600 gen_spec | diff - gen_check.txt  # 544 stored slopes, 2 s
    $PY -I -B g1e_run.py generic_cert.py modp -2 /tmp/g1e_modp | diff - gen_modp.txt  # upper bound, 25 s
    $PY -I -B g1e_run.py collect_pencil.py 10 certs_pencil_test --expect-sha    # ALL 10 LINES CERTIFIED
    $PY -I -B g1e_run.py line_cert.py 7 3                              # VERDICT: CERTIFIED, 20-35 s
    $PY -I -B g1e_run.py line_cert.py 7 3 --perturb                    # a kill test: VERDICT: FAIL
    grep -v '^Written\|^#\|gen_spec\|new24' MANIFEST.txt | sha256sum -c --quiet   # g1e's list (silent if OK)
    (cd gen_spec && ls | xargs cat | sha256sum)                        # b1edc400…cb53a5b43, as MANIFEST.txt

Longer: `generic_cert.py spec 600 OUTDIR` (the 544 specialisations, about 75 CPU-minutes, restartable),
`run_pencil.py run 1977 0 1 OUTDIR` (the 1977 lines, about 18 CPU-hours), `controls_planted.py 7 3` (2 min),
`p6_sage.py 7 3` (Sage/passagemath, 9 min), `symbolic_check.py` (hours per minor). Results of the reruns made for
this release: `i25_rerun.txt`.

## What a rerun does not show

- A rerun repeats the same program. The independence lies elsewhere: REFG1E's own code and own combinations of
  minors (route (a) end to end), `p6_sage.py`, H1's plain-Python checker, the long runner's L3. None of these is
  a proof that the exact-support code is right; they agree with it.
- The written steps (P1's criterion, G1Z-1, Lemmas R, E, S, D, G1E-V, P5) are not checked by any program: a person
  has to read them (above). Lemma D's degree bounds are what make 544 specialisations enough; the symbolic check
  (modulo `q`) and H1's part D check them, but modulo a prime and as arithmetic only.
- The computation modulo `p` gives an upper bound only (Lemma S); nothing computed modulo a prime is lifted.
- The kill tests show that the failure modes they plant are detected, not that no other bug exists.
- P1 (regularity) is not rerun by the commands above (H1's `h1/p1/p1_run.py`, about 2 minutes per tensor and chart
  set).
