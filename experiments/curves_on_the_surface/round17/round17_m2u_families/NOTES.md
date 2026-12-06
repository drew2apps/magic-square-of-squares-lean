Written by an AI model, not read by a person.

# NOTES: round17_m2u_families (sub-agent "g2", goal 2 "Route A", 30 November 2026)

Revised after the hostile review (`REVIEW_G2_by_g2check.md`, copied unchanged; see "Review and corrections"
below). Tier D (experiment) with written arguments. Nothing here changes the census; no existing file was edited; nothing
was sent or published. Main text: `M2U_FAMILIES.md` (statements G2-0 ... G2-11, G2-4′, G2-9′, G2-K, G2-K1, G2-F; the kill-test
verdict is its first paragraph). Read `round16_moonshot/moonshot_m2_surfaces/MOONSHOT_M2.md` §11 and
`round16_moonshot/moonshot_m2_check/REVIEW_M2U.md` first: this folder is about the hypotheses (H1), (H2) of
Theorem M2-U there.

## Files, how to run (from the repository root, `python3 -I path`), run times

| file | what | time |
|---|---|---|
| `M2U_FAMILIES.md` | the note | |
| `G2_lib.py` | shared routines (the curve, the sections, minimal model, local data, the lower bound `λ`, saturation by auxiliary primes, the exact 2-descent classes); imported, not run | |
| `G2_index.py`, `G2_index.jsonl`, `G2_index.txt`, `G2_index_check.txt` | the kill test: certified index of the section at all 5,860 curves with `r ≤ 120`. Default: recompute everything and compare with the table (`# matches`); `--write`: compute with a checkpoint; `--summary`: read the table only (this is `G2_index.txt`) | 25 min (two cores shared); `--summary` 1 s |
| `G2_index_sample500.jsonl`, `.txt` | the same on every 40th pair with `120 < r ≤ 500` (`--rmin=121 --rmax=500 --step=40 --out=G2_index_sample500.jsonl --write`) | 10 min |
| `G2_heights.py`, `.txt` | parts A to G: identities for `2σ`, `4σ` (sympy); the structure of the height (G2-4) on 1,474 curves; `α`, `α′` on a grid (G2-5); the bounds of G2-6 and G2-K and `K` at all pairs `r ≤ 150`; 2-saturation of `R` (G2-2); irreducibility of `D_3`, `D_5` and the mod-`p` image; torsion (G2-3); the bad fibres and the genus of `D_p` (G2-10) | 20 s to 2 min |
| `G2_criterion.py`, `.txt` | the reduction-free criterion G2-8 and the Szpiro ratio at all 101,530 curves with `r ≤ 500` | 3 to 5 min |
| `G2_lowerbound_test.py`, `.txt` | an attempt to falsify G2-7 on 831 curves with `r ≤ 45`; planted multiples | 3 min |
| `REVIEW_G2_by_g2check.md` | the hostile review by sub-agent g2check, copied unchanged (its scripts are not in this folder) | |

All scripts need cypari2; `G2_heights.py` also sympy. None needs Sage. All are deterministic and end with
`# matches` or `# DIFFERS`. Python writes a `__pycache__` folder when `G2_lib` is imported; it is not part of the
delivery. `G2_index.py`'s comparison ignores the field `rank_lo` (it depends on which points PARI finds).
`G2_index_check.txt` is the output of the default mode of `G2_index.py`, run after the table was written: the
full recomputation reproduces the table (0 of 5,860 records differ). The two `.jsonl` tables are data and do
not carry the first-line notice; they were written by `G2_index.py`, that is by an AI model, and read by no person.

## What is proved (argument written out in `M2U_FAMILIES.md`; dependencies named there)

- G2-0: `E^(D)` is minimal and additive at 2, both types (the reviewer's argument, review item 4(i)).
- G2-2: `R` is 2-saturated at every twice-square ratio (given rank 0 of three curves, two of conductor 32 and
  one of conductor 128: PARI's 2-descent bound).
- G2-3: `E_a(ℚ)_tors = E_a[2]` at every exceptional ratio; the section is never torsion; rank ≥ 1 always
  (given Mazur, round 16's CK2-2, rank 0 of a curve of conductor 48, PARI).
- G2-4′: `2σ′`, `4σ′ ∈ E⁰(ℚ_p)` for every `p` (the reviewer's statement and proof, review item 8; no formula
  from memory).
- G2-4: `ĥ(G) = log k + α(μ*)`, `ĥ(G_d) = 2 log k + α′(μ)`: all finite places by the duplication formula
  (given Silverman's two local formulas, quoted from memory).
- G2-6: `ĥ(G) ≥ (31/32) log k − 0.295`, `ĥ(G_d) ≥ (31/16) log k − 0.295` (given (CS1), (CS2), G2-4′).
- G2-K: (H2) and (H2′) hold at every exceptional ratio: `B + U + 2 log c ≤ 37 log k + 7.896` (resp. `+ 20.72`)
  by hand; then `K < 48` for `k ≥ 11`, `K < 24` for `k ≥ 19`; four small curves computed (64-bit).
- G2-7, G2-8: the lower bound `λ = (log e₃ − B_∞)/e²` and the criterion for an odd prime (given (CS1), (CS2),
  G2-4′).
- G2-9′: the uniform corollaries **without G2-5**: `r ≥ 31` (square type), `r ≥ 172` (twice-square type,
  `p ≥ 5`; `p = 3` under an inequality and a hypothesis at 2), given (CS1), (CS2), G2-4′, G2-0 and Silverman's
  bound `U` as the repository quotes it. Written after the review; read by no reviewer.
- G2-9: the same with the sharper thresholds `r ≥ 24`, `r ≥ 142`: proved **given the computed range G2-5**
  (and so also given the two formulas from memory of G2-4).
- G2-F: the family theorems, conditional on "rank exactly 1" (stated in the theorem); restated with the
  thresholds of G2-9′, so that they do not use G2-5; the sharper version is labelled "given G2-5".

## What is computed or tested (counts per distinct curve)

- Kill test: the section certified indivisible modulo torsion (index 1 where the rank is 1; at the 4,025 curves
  with rank bound `≥ 2` "index" has no meaning) at 5,860 of 5,860 curves with `r ≤ 120` (849 + 986 with PARI's
  rank bound 1; 1,559 of 2,930 pairs); no divisibility; `N ≤ 15`; largest prime needed 13; largest auxiliary prime 233.
  Sample `120 < r ≤ 500`: 2,392 of 2,392 (352 + 406 with rank bound 1; 632 of 1,196 pairs).
- G2-4: 1,474 curves, largest difference `7·10⁻¹⁵`; pointwise against the real curve `C_μ`: 262 curves.
- G2-5: `α ∈ [0, 0.23105]`, `α′ ∈ [0, log 2]`: 1,999 grid points and 10 end points each; **not proved**.
- G2-6, G2-9′(a) and the numerator bound: 9,164 curves (`r ≤ 150`), no violation; `K ∈ [35.68, 37.08]` and
  `[17.09, 20.02]`.
- G2-2: 4,582 twice-square ratios (`r ≤ 150`). G2-3: `elltors` at 9,164 curves.
- G2-8: every odd prime excluded at 101,528 of 101,530 curves with `r ≤ 500`; the Szpiro ratio is in
  `[2.71, 4.23]`; the bound tested on the section itself at 101,529 curves (smallest quotient 1.14).
- G2-7: 831 curves, 40,860 combinations of points, smallest (height found)/`λ` = 2.6; 2,493 planted multiples.
- `D_3`, `D_5` irreducible over `ℚ(T)`: 2 specialisations per type; mod-`p` image `⊇ SL₂(F_p)` at `(3, 2)` for
  `p = 3, 5, 7, 11, 13`, both types (two Frobenius elements each); bad fibres `6·I_4 + 4·I_0^*`, Euler number 48.

## What failed or is weaker than asked

- Task 2 asked for a proved `ĥ(G_T) ≥ 2 log M − C₀`. Proved: `(31/32)·log k − 0.295` (slope 31/32, not 1);
  it is enough for (H2) at every ratio. The sharp statement `ĥ(G) ≥ log k > 2 log M` rests on G2-5 (computed).
- Task 3a asked whether `D_3`, `D_5` have rational points off the bad fibres. Not decided in general: none
  for `r ≤ 500`, none unless `mnk` has a very large part with exponents divisible by `p`; genus 12 and 48, so
  finitely many. No local obstruction was looked for.
- For the twice-square type the uniform corollary at `p = 3` needs `|d|·|n|·k^{1/9} > 1025` (or `r ≤ 500`).
- The closed-form `λ` gives nothing at one curve (`(2, 1)`, twice-square); a small point search is used there.

## Not done

See `M2U_FAMILIES.md` §10: no interval arithmetic for G2-5; the quoted height lemmas were not opened in the
original (Cremona–Siksek 2006 through the fetch tool only); rank bounds are PARI's, not the repository's exact
descent; floating point for `ĥ`, `λ`, `N`, `K` (64-bit PARI values, about 19 digits, then doubles; 50 digits
only inside the GP closures of `G2_heights.py` part B), no enclosures; the Kodaira type at 2 is
computed, not derived; rank bounds beyond `r ≤ 120` on a sample only; the class step of the rank-0 routes; the
section of `LAST_PAIR.md` Theorem C; nothing in Lean; no second implementation; Zenodo, GitHub, MathPages and
multimagie.com were not searched again for this statement. The prompt's erratum (`ERRATUM_M3`) concerns goal 3
and was only skimmed.

## Review and corrections (30 November 2026, after `REVIEW_G2_by_g2check.md`: "NOT BROKEN, 11 corrections")

| review item | kind | applied? |
|---|---|---|
| 1. "`K → 37`, resp. `18.5`" is not a limit | error, harmless | applied: `limsup`, with the sub-limits 35 (`s = 1`) and 16.5 (`n = ±1`) (§5) |
| 2. "38 digits" | wording | applied: 64-bit (about 19 digits) stated in the header of the note, G2-K1, G2-K step (3), §10, `G2_lib.py`, `G2_index.py`, `G2_heights.py`, `G2_criterion.py`, here. No precision was raised: no claim needs it (smallest margin `1.2·10⁻³`, and every prime `≤ 47` is tested anyway) |
| 3. G2-9, G2-F rest on the computed G2-5 | gap | applied, both ways: every summary says "given the computed range G2-5" for the thresholds 24 / 142; and **G2-9′ is written out** (proved without G2-5): thresholds `r ≥ 31` (square type), `r ≥ 172` (twice-square type), G2-F restated with them. The idea is the reviewer's sketch; the constants (`18 log k + log|d| + 9.89`, `34 log k + log|d| + 17.31`) are proved in the note and tested at 9,164 curves; they are not his measured constants, and his thresholds "near 40 / 205" were not used |
| 4. the caveat at 2 | gap | applied: (i) the reviewer's hand proof of "minimal and additive at 2" is G2-0 (credited), so `p ≥ 5` needs no caveat; (ii) `p = 3`, square type, `rs ≡ 2 mod 4`: **not applied as a proof**: the reviewer's argument (Ogg's formula, `f₂ ≤ 8`) is recorded as his sketch; the statements carry the hypothesis; (iii) twice-square type: hypothesis, as before. The second alternative of G2-F (sq) now carries "Tamagawa number at 2 prime to 3" |
| 5. "(H1) reduces to rank exactly 1" | wording | applied (head of the note) |
| 6. "index 1" at curves of rank bound `≥ 2` | wording | applied: note, table header, `G2_index.py` messages, `G2_index.txt`. The field name `index_one_certified` of the two `.jsonl` tables is unchanged (data) |
| 7. (CS2): the omitted term; sources | wording | applied (§6, §9) |
| 8. `2σ′ ∈ E⁰` without G2-4 | wording, removes a dependency | applied: G2-4′ (the reviewer's statement and proof); G2-6, G2-K, G2-8, G2-9′ cite it |
| 9. three curves in G2-2 | wording | applied |
| 10. labels (`G2-3`/`G2-7`, `G2-6`/`G2-8`, "max N/e") | wording | applied in `G2_lib.py`, `G2_criterion.py`, `G2_index.py` and its outputs |
| 11. "`8 log k + 2.77`" | wording | applied: the note now prints `2.78` (the phrase with 2.77 was not found in the delivered text; the number is `4 log 2 = 2.7726`) |

Scripts re-run after the corrections: `G2_heights.py` (text and output changed: the checks of G2-9′),
`G2_criterion.py`, `G2_lowerbound_test.py` (docstring or library docstring changed only), `G2_index.py`
(`--summary` for both tables, and the full recomputation, `G2_index_check.txt`); see each `.txt`, last line
`# matches`. The full recomputation after the corrections (13 minutes) reproduces the table again: 0 of 5,860
records differ (`G2_index_check.txt`). The computing code was not changed by the review, only docstrings and
messages; the two `.jsonl` tables are the ones of the first run.

**What the reviewer did not check** (his section D): G2-10, G2-11 in detail (only the Riemann–Hurwitz arithmetic
and the commutator argument were read; parts E, E2, G not recomputed); the sympy identities of part A
symbolically; the full `r ≤ 500` runs (G2-8 on a 990-curve sample; rank bounds at 60 curves; the three long
scripts read, not rerun); Theorem M2-U itself and round 16's `B`, `U`. Sources not opened by the reviewer:
Silverman 1990, Silverman's *Advanced Topics* VI, Siksek 1995, Tate 1983, Ono; Cremona–Prickett–Siksek and
Cremona–Siksek only through the fetch tool's answers. His sketches (items 3, 4(ii)) are unproved by him.
**Not reviewed at all:** G2-9′ and G2-0 as written here (after the review), and the restated G2-F.
