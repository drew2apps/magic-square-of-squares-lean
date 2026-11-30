Written by an AI model, not read by a person.

# Notes for `experiments/research-pairing/moonshot_m3_bombieri_lang/`

Sub-agent `m3`, round 16 ("moon shot" M3: Bombieri–Lang, conditionally), 29–30 November 2026. Tier D,
unreviewed. No count of the census changes; no existing file was edited; nothing was sent or published. No
novelty or priority claim.

**Kill-test verdict.** Failed on its first clause: the curves of genus ≤ 1 on `V = X5` and on `X_exc` form a
finite set (Bruin–Thomas–Várilly-Alvarado), but I could not enumerate it (complete only for base curves of
bidegree ≤ (1,1); in bidegree (1,2), (2,1) only for curves avoiding eight rational points). The second clause (a curve with infinitely many non-degenerate points) did not trigger. The
deliverable "Bombieri–Lang for X_exc ⇒ no magic square of squares" is not attainable in that form (M3-3).

## Files

| file | what |
|---|---|
| `MOONSHOT_M3.md` | the report: statements M3-1 … M3-10 with status words, prior art, not done |
| `t2_systems.py`, `.txt` | step T2 of M3-8: no irreducible (1,1)-curve on which both forms of one type (`{F0, F8}` or `{L, U}`) have even order everywhere (Gröbner bases over `Q`, gcds in one variable; sympy) |
| `classify_11.py`, `.txt` | the finite lists T1, T3, T4, T6 of M3-8: 2420 distinct irreducible (1,1)-curves, `b` on `X5` and `X_exc` computed exactly over `Q(ζ24)` (PARI; uses `analyse()` of `../xexc_curves/xc_common.py`, read only) |
| `classify_12.py`, `.txt` | M3-11: graphs of maps of degree 2 avoiding the eight crossing points: 960 sets of four special points covering the eight graphs once, 562 pencils, gcd of eight discriminants (PARI, exact over `Q(ζ24)`; imports `xc_common.py` for the field only) |
| `invariants.py`, `.txt` | M3-4, M3-5, M3-6: the 60 special points (44 + 16) recomputed exactly; orbifold Chern numbers 18 and 12 of the base pair; consistency with the invariants of `X5`, `X_exc`, `X_max`; the numbers of the criteria of Bruin–Thomas–Várilly-Alvarado and of Miyaoka |
| `ranks.py`, `.txt` | M3-10: the 16 curves of genus 1 on `X5` (`y² = s⁴ − 1` over `Q(i)`): PARI `ellrank` 0 over `Q` for the Jacobian and its twist by −1, torsion of order 8 over `Q(i)`, the eight points |

Run from the repository root (each ends with `# matches`):

    python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/t2_systems.py   | diff - experiments/research-pairing/moonshot_m3_bombieri_lang/t2_systems.txt
    python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/classify_11.py  | diff - experiments/research-pairing/moonshot_m3_bombieri_lang/classify_11.txt
    python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/classify_12.py  | diff - experiments/research-pairing/moonshot_m3_bombieri_lang/classify_12.txt
    python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/invariants.py   | diff - experiments/research-pairing/moonshot_m3_bombieri_lang/invariants.txt
    python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/ranks.py        | diff - experiments/research-pairing/moonshot_m3_bombieri_lang/ranks.txt

Run times here (two shared cores, PARI 2.17 through cypari2, sympy 1.14): 3 s, 59 s, 6 s, 2 s, 2 s. All five were
run twice with identical output. No random choices except inside PARI's `ellrank` (`setrand(1)`); no generators
or points chosen by PARI are printed. None needs Sage. `classify_11.py`, `classify_12.py` and `invariants.py` import
`xc_common.py` from `../xexc_curves` and set `sys.dont_write_bytecode` so that nothing is written there.

## Proved (arguments written out in `MOONSHOT_M3.md`; read by no person)

- M3-1: `V(Q)` not Zariski dense ⇔ finitely many curves of genus ≤ 1 over `Q` with infinitely many points, and
  finitely many rational points off them. Rests on Faltings.
- M3-2: `V = X5` is the surface whose rational points are the magic squares of squares; `X_exc` and its twists
  `X_exc^(δ)`; what "Bombieri–Lang for X_exc" covers. Rests on `G1_FULL_SYSTEM.md` and `XEXC_GEOMETRY.md`.
- M3-3 (negative): emptiness does not follow from Bombieri–Lang, Lang's exceptional-set conjecture or Vojta's
  conjecture; what each gives (statements of the conjectures from memory).
- M3-7 (negative): Mason–Stothers on a three-term relation gives `δ ≥ 4 − b` only; the many-term versions
  truncate at level ≥ 2 and are vacuous for double zeros.
- M3-9: the parity lemma for odd `d_x + d_t`.
- M3-8: no irreducible (1,1)-curve of the base carries a curve of genus ≤ 1 on `X5` or `X_exc`. Proved given the
  two computations and `analyse()` of `xc_common.py` (reviewed by z30).
- M3-11: the same for graphs of maps of degree 2 that avoid the eight crossing points
  `(0,0), (∞,∞), (0,∞), (∞,0), (±1,±1)`. Proved given `classify_12.py` and M3-9. For `X_exc` the curves not
  covered are reduced (by a counting argument, written out) to finitely many linear families of dimension ≤ 2;
  those families were not computed.

## Proved given a quoted theorem (quoted through a summarising page reader; to be checked against print)

- M3-5: finiteness on `X5` (Bruin–Thomas–Várilly-Alvarado, Theorem 1.5), on `X_exc` (through the finite map
  to `X5`; the direct count with 384 nodes is positive, but their Theorem 1.4 is stated for complete
  intersections and was not shown to apply), on `X_max` (Bogomolov, from memory).
- M3-6: `d_x + d_t ≤ 55296` for base curves whose preimage in `X_max` has genus ≤ 1 (Miyaoka 2008, Theorem
  1.3 (ii); read in the EMS PDF and, identically, as quoted in arXiv:1109.1881, Theorem 2.4).

## Computed (counts per distinct case)

- 60 special points: 44 on two curves, 16 on three, 0 on four; 0 tangent pairs among the 28 pairs of graphs.
- Orbifold Chern numbers of the base pair: 18 and 12; three covers checked against the repository's invariants.
- T2: 2 Gröbner bases equal to `[1]`; 4 pencils with gcd supported on reducible members.
- T1: 256 point sets (64 reducible, 32 branch graphs, 160 curves, `b = 12`); T3: 3120 point sets (432
  reducible, 2688 curves); T4: 64 curves; T6: 2 pencils, 8 gcds of degree 0, 4 curves. 2420 distinct irreducible
  curves in all; smallest `b`: 8 on `X5`, 10 on `X_exc`; 0 with `b ≤ 4`. Self-test on 2 known curves.
- M3-11: 960 covers; 388 with two points of equal `x`; 10 on one fibre `t = c`; 562 pencils, gcd constant in
  562 of 562; 0 candidates.
- Ranks: 2 curves and their twists, rank bounds `[0, 0]`; torsion order 8 over `Q(i)`; 8 points.

## What failed or was abandoned

- The Mason–Stothers route of the brief (M3-7): no upper bound can come from it.
- A degree bound for all curves of genus ≤ 1 on `X_exc`: Miyaoka's inequality on `X_max` covers only base
  curves with few odd passages through the eight crossing points `(0,0), (∞,∞), (0,∞), (∞,0), (±1,±1)`.
- First version of `t2_systems.py` reported a non-trivial gcd in the pencils; the common roots are the reducible
  members (`det = 0`); the script now checks that. First version of `ranks.py` called `elltwist` wrongly.
- A first run of `classify_11.py` left a `__pycache__` folder in `../xexc_curves`; it was removed and the
  scripts no longer write bytecode.

## Not done

Bidegrees (1,2), (2,1) through one of the eight crossing points; (2,2) and higher; base curves of genus 1 (`b = 0`); the genera of Auel–Singer's 1204
curves; an effective orbifold inequality on the nodal surfaces; reading Miyaoka's paper, Bruin–Thomas–Várilly-
Alvarado beyond §2, Hindry–Silverman, Abramovich, Caporaso–Harris–Mazur, Lu–Miyaoka, McQuillan in the original
(the last five are quoted from memory); MathPages and multimagie.com were not re-opened; the centre-zero curves
on `x = −i`, `t = ±i` were not recomputed (symmetry); no second system certified the ranks; no person read
anything here.

## Web pages opened (29–30 November 2026)

arXiv abstract and ar5iv HTML of arXiv:1912.08908 (first 200,000 characters of the ar5iv page); EMS Press
article page and PDF of Miyaoka, Publ. RIMS 44 (2008) 403–417 (through the summarising reader); ar5iv HTML of
arXiv:1611.06420 (first part; about threefolds, not used); PDF of arXiv:1109.1881 (for Theorem 2.4 only). Three web searches for the conditional statement
(arXiv, Zenodo, GitHub keywords): no source beyond those of `../xexc_prior_art/PRIOR_ART.md`.

---

## Follow-up of 30 November 2026: orbifold symmetric differentials (section 10 of `MOONSHOT_M3.md`)

**Kill test of the follow-up: not triggered.** Result: a symmetric 4-differential `ω_4` regular on the whole
resolution `Ṽ`, with an integrable web; Theorem M3-12: the rational curves on `Ṽ` are the 256 exceptional
curves and the 128 conics. Tier D, unreviewed, exact computations.

Model: the plane `(E : α : β)` with the nine cell lines `E + iα + jβ = 0` (coordinator's tip), not
`P^1 × P^1`. Naming trap: in the scripts the cells are indexed by `(i, j)`; the tag `edges` of `sd_exact.py`
and the variable `edges` of `sd_nine.py` mean the grid points `(±1, 0), (0, ±1)`, i.e. the cells `E ± α`,
`E ± β`, which are the **corner** cells of the magic square; the grid corners `(±1, ±1)` are its edge cells.

### Files added

| file | what | time |
|---|---|---|
| `sd_common.py`, `sd_rref.c` | the solver: spaces `H_m^T` by linear algebra modulo a prime `< 2^26` (C row reduction, compiled with gcc into `_sd_rref.so` at first use; that file is a build product and is not delivered) | — |
| `sd_toy.py`, `.txt` | test on the complete quadrilateral (answer known from the reflection group `G(4,2,2)`, quoted from memory): 18 of 18 dimensions as expected, trivial and twisted character | 20 s |
| `sd_nine.py`, `.txt` | dimensions mod `p` for the nine lines, four characters, `m ≤ 7` | 15 s |
| `sd_chars.py`, `.txt` | all 256 characters, `m = 2, 3, 4`: totals 0, 1, 16 | 45 s |
| `sd_nodes.py`, `.txt` | trivial character with vanishing order `ν ≥ ν0` at the nodes, `m ≤ 8` | 70 s |
| `sd_exact.py`; `sd_exact_m4.txt`, `sd_exact_m4_nu4.txt`, `sd_exact_m3_edges.txt`, `sd_exact_m6.txt` | lift to `Q` (40 primes) and exact verification with PARI; writes `sd_basis_m4.txt` (6 tensors), `sd_basis_m4_nu4.txt` (`ω_4`), `sd_basis_m3_edges.txt` (`ω_3`), `sd_basis_m6.txt` (10 tensors, 0.7 MB) | 3 s, 2 s, 1 s, 100 s |
| `sd_locus.py`; `sd_locus_m4.txt`, `sd_locus_m6.txt` | minors of the coefficient matrix of `H_4`, `H_6`, line factors removed, gcd constant | 5 s, 300 s |
| `sd_sextics.py`, `.txt`, `sd_sextics_m4.txt` | the six sextics of `H_4`, linearly independent | 9 s |
| `sd_web.py`, `.txt` | closed form of `ω_3`, its linear leaves, first integral, `ν` at the nodes, resultant with `ω_4` | 10 s |
| `sd_theorem.py`, `.txt` | **the verification behind M3-12**: closed form of `ω_4`, pole conditions on the nine lines, `ν = 4` at the eight triple points, restriction to the centre line, the identity for the web, first integral, singular members of the cubic pencil, leaves, genera of the preimages | 10 s |

Run from the repository root, in this order (each ends with `# matches`):

    F=experiments/research-pairing/moonshot_m3_bombieri_lang
    python3 -I $F/sd_toy.py | diff - $F/sd_toy.txt
    python3 -I $F/sd_chars.py | diff - $F/sd_chars.txt
    python3 -I $F/sd_nine.py 7 | diff - $F/sd_nine.txt
    python3 -I $F/sd_nodes.py '4,0 4,4 5,0 6,0 6,6 7,0 8,0 8,4 8,8' | diff - $F/sd_nodes.txt
    python3 -I $F/sd_exact.py 4 | diff - $F/sd_exact_m4.txt          # writes sd_basis_m4.txt
    python3 -I $F/sd_exact.py 4 nu4 | diff - $F/sd_exact_m4_nu4.txt  # writes sd_basis_m4_nu4.txt
    python3 -I $F/sd_exact.py 3 edges | diff - $F/sd_exact_m3_edges.txt
    python3 -I $F/sd_exact.py 6 | diff - $F/sd_exact_m6.txt
    python3 -I $F/sd_locus.py 4 | diff - $F/sd_locus_m4.txt
    python3 -I $F/sd_locus.py 6 | diff - $F/sd_locus_m6.txt
    python3 -I $F/sd_sextics.py | diff - $F/sd_sextics.txt
    python3 -I $F/sd_web.py | diff - $F/sd_web.txt
    python3 -I $F/sd_theorem.py | diff - $F/sd_theorem.txt

`sd_nine.py`, `sd_nodes.py`, `sd_locus.py` also print progress with timings on stderr. `sd_theorem.py` and
`sd_web.py` need only sympy and the two small basis files. No random choices; primes and sample points are
fixed. `sd_locus.py 6` was run once (in the background); the others at least twice.

### Proved (arguments in section 10; exact computations; read by no person)

- M3-L (local conditions along lines, at nodes, restriction to curves).
- M3-W: `ω_3`, `ω_4` in closed form; `ω_4` regular on `Ṽ`; `ω_3` regular off 64 exceptional curves.
- **M3-12**: the rational curves on `Ṽ` are the 256 exceptional curves and the 128 conics; consequences for
  parametric families, for the conics, for M3-1 and for `X_exc`.
- M3-14: on every curve of genus 1 of `Ṽ`, `ω_4` has no zero; degree ≤ 6 of the image for those avoiding the
  nodes.
- Zeros of the table of 10.3 (dimension 0 mod `p`), and `dim H_4 = 6`, `dim H_6 = 10`, `dim H_3^T = 1`,
  one regular quartic (verified bases plus upper bounds mod `p`).

### Computed only modulo one prime (upper bounds)

`dim H_7 = 10`, `dim H_8 = 33`, 13 with `ν ≥ 4`, 1 with `ν ≥ 8`; the ten two-line characters of `m = 4`.

### Quoted from memory

The reflection group of the complete quadrilateral (toy test); Kawasaki's Riemann–Roch formula for the
comparison in 10.3; Hartogs; duality of plane curves preserves the geometric genus.

### What failed or was changed on the way

- The Sage pieces could not be imported under load (timeout); nothing uses them.
- A single dense elimination was too slow and too large in memory for `m = 8`; the solver now eliminates block by
  block (`matmul_mod` splits integers in two 13-bit halves so that the float products are exact).
- First plan was the bound "at least 4, then at least 6 intersections with the exceptional curves" from `H_4`,
  `H_6`; it is kept as a cross-check (10.6) and is superseded by `ω_4`.
- `sd_theorem.py` first printed `nan` for the restriction to the centre line (substitution before
  cancellation); fixed.

### Not done

The computation on `P^1 × P^1` and the comparison of the two models on a common piece; characters other than
the trivial one for `m ≥ 5`; a second regular differential; the classification of the curves of genus 1; exact
lifts for `m = 7, 8`; any review; searches on MathPages, multimagie.com, Zenodo, GitHub for this follow-up.

---

## Second follow-up of 30 November 2026: curves of genus 1 (section 11 of `MOONSHOT_M3.md`)

**Kill test: triggered on clauses 1 and 2** (no tensor regular on `Ṽ` other than `ω_4`, `ω_4²` for `m ≤ 8` in
any of the 256 characters; hence no section vanishing on a divisor), **not on clause 3** (M3-15, M3-16 below). The curves of
genus 1 are not classified.

### Files added

| file | what | time |
|---|---|---|
| `sd_scan.py`; `sd_scan_m345.txt`, `sd_scan_m6.txt`, `sd_scan_m7.txt`, `sd_scan_m8.txt` | all 256 characters by `D4`-orbits (51): `dim H_m^T`, the part regular on `Ṽ`, and the parts vanishing on `H`, on the exceptional curves, on the conics; `python3 -I …/sd_scan.py "3 4 5"`, `"6"`, `"7"`, `"8"` | 25 s, 2.5 min, 5 min, 20 min (shared machine; each run once, `"3 4 5"` twice) |
| `sd_genus1.py`, `.txt` | special points; `a₂` at the twelve double points; lines through special points only; the general leaf of the web of `ω_4` (36 branch points, genus 2305); zero set of `ω_4` as a tensor; pole orders along the lines | 5 s |
| `sd_conics.py`, `.txt` | the smooth conics allowed by M3-15 (families A, B, C; 2691 distinct conics), genus of their preimages | 20 s |
| `sd_cubics.py`, `.txt` | the plane cubics allowed by M3-15: 60 sets of four special points, Gröbner bases over `Q` (sympy): 26 without solution, 34 with reducible solutions only | 75 s |

(`sd_common.py` got one more method, `rows_point`, already in the first follow-up; nothing else was changed in
earlier files. `sd_scan.py` prints progress with timings on stderr.)

### Proved (arguments in section 11; exact computations; read by no person)

- M3-S: totals 0, 1, 16, 12, 226, 1076, 3626 for `m = 2..8` (mod `p`: upper bounds; the zeros of the regular
  row are proved): the only tensors regular on `Ṽ` for `m ≤ 8` are `ω_4` and `ω_4²`.
- 11.2: the preimage of every smooth leaf of the web of `ω_4` is a curve of genus 2305; no curve of genus 1
  is a leaf.
- M3-15: local structure of a curve of genus 1 (even contact at simple points of cell lines; `(1,1)` or `(2,2)`
  at double points; transversal to the exceptional curves; nowhere tangent to the web off the cell lines).
- M3-16: no line and no smooth conic of the plane, other than the centre line, carries a curve of genus 1
  (lines: 2 candidates, both of genus 0; conics: 2691 examined, smallest genus 5).
- M3-17: no irreducible plane cubic carries a curve of genus 1 (60 sets of four special points: 26 + 34).
  So any curve of genus 1 other than the 16 centre curves has plane degree ≥ 4.

### Not done

Plane quartics and higher with the structure of M3-15; base curves of genus 1 of degree ≥ 4; a bound on the
plane degree;
tensors with poles on some exceptional curves and zeros on others; `m ≥ 9`; the `P^1 × P^1` model; any review.

## Coordinator's note (round 16 hand-off)

Written by an AI model, not read by a person. The line "Written by an AI model, not read by a person." was added by the
coordinator as the first line of the `.txt` script outputs of this folder that did not carry it. A re-run
reproduces such an output from its second line on: `python3 -I <script> | diff - <(tail -n +2 <output>)`.
Files read by scripts as data (`.json`, `.jsonl`, `.gz`, basis files, `sieve_out/`) are unchanged.
