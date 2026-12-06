# NOTES: weak_form_tau (sub-agent `llg`, 28 November 2026)

> Integrator's note (run 16): reviewed by separate hostile AI agents: z48 (`reviews/review_z48.md`: LG-1–LG-6 hold, LG-H conditionally; the sieve to `3·10⁸` holds conditional on LL-2, LL-5, LL-7; LP's ranks hold); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Written by an AI model, not read by a person.

Written by an AI model, not read by a person. Tier D with written proofs (tier C, unreviewed). Nothing was sent or
published; no existing file was edited; no census count changes. Theorem names carry the prefix "LG-".

## Files

| file | what it is | run time (shared two-core machine) |
|---|---|---|
| `LG.md` | the note: closed forms LG-1..LG-6 (Theorem LG-C), the reciprocity check, Theorem LG-H (conditional), (c), (d) | |
| `lg_closed.py`, `lg_closed.txt` | the closed forms against `local_law_2_5/ll_lib.exact_allowed`; explicit witnesses; Jacobi products | 41 s |
| `lg_octic.py`, `lg_octic.txt` | the four proportional pairs at each root of the octic and the square classes of the constants, exactly in `ℚ(ζ12)` (cypari2) | under 1 s |
| `lg_13.py`, `lg_13.txt` | the cases at the prime 13 that are only tested | under 1 s |
| `lg_family.py`, `lg_family.txt` | the arithmetic identities of the family of Theorem LG-H (`M_P` with `P = 67,583`) | 2 s |

Run each from the repository root: `python3 -I experiments/local_laws_and_pairings/weak_form_tau/<script>.py`. All are
deterministic (fixed seeds) and end with `# matches`. `lg_octic.py` needs cypari2; the others only the standard library.

## Proved (written out in LG.md; read by no person and no reviewer)

- LG-1, LG-2, LG-3, LG-4: the rule at every odd prime of `mn(m² − n²)` (depends on LL-A5, LL-7 for `q = 7`, Hasse's
  bound for genus 1 through Lemma LG-X, one explicit point at `q = 17`).
- LG-5 for `q ≠ 13` (depends on LL-5 for `q = 5`).
- LG-6: sufficiency for `q ≥ 37` and every valuation; necessity for odd valuation (depends on the PARI computation of
  `lg_octic.py`).
- §5: the Jacobi products forced by the rules are `+1` under `4 | m`, `7 | m² − n²`.
- Theorem LG-H, **conditional on Schinzel's Hypothesis H** and on quoted results (Proposition N (a); the Hasse–Weil
  window of `GOOD_PRIME.md` §1): infinitely many non-degenerate ratios `(4 + Nk : 3)` where `τ^±` pass at every prime.

## Tested (counts per distinct case)

- Rules against the exact test: 3,812 distinct (prime, ratio) cases (753, 767, 766, 761, 356 for the five cases, primes
  below 200, valuations 1 to 3; 141 + 127 octic cases of valuation 1 and 63 + 78 of valuation `≥ 2`, primes below 800):
  0 exceptions.
- Explicit witnesses `t = 1, −1, ∞, ι`: 400 distinct checks, 0 failures. Unit points at `q = 17, 41, 73, 89, 97`
  (`q | m − n`): 16, 120, 288, 528, 672; at `q | m² + n²`: none for `q = 5, 13`, 240 and 600 for `q = 61, 101`.
- Prime 13: `13 | m² + n²`, 101 ratios; `13 | Q1`, 27 (fail); `13 | Q2`, 30 (pass): 0 exceptions.
- Jacobi products: 804 ratios, 0 failures. Family identities: 78 checks.

## Failed / negative results

- **The reciprocity proof of LG-G asked for in task (b) does not exist in the proposed form**: every product of
  symbols that the closed forms force equals `+1` by reciprocity (§5), and a prime value satisfies its condition
  automatically; under Hypothesis H the conjecture is false (LG-H).
- My first hand analysis of the octic primes found two proportional pairs per root; the exact computation shows four.
  The note uses the computed pattern.
- A first version of `lg_family.py` tested a wrong modulus (not an error of the mathematics); corrected.

## Not done

- No explicit everywhere locally soluble ratio (LG.md §6.3: sizes and why); no search was run.
- No Cassels–Tate / Brauer–Manin computation (no explicit ratio).
- Good-prime tables for `τ^±` not recomputed, no density computed for `τ^±`.
- Only tested, not proved: `q = 13 | m² + n²`; `q = 13 | Q1Q2`; necessity at octic primes of even valuation.
- LL-U for tuples other than `τ^±`; the five-form test; Lean.
- Prior art: repository `grep` and one web search (hits listed in LG.md §8, none opened); Zenodo, GitHub
  (uwe-schwarz), multimagie.com not searched.

## Follow-up (added later the same day; LG.md §10)

- `lg_search.py`, `lg_search.txt`: the direct experiment. Run as the others; needs numpy and cypari2; 4 minutes
  (about 1 GB of memory in Part 3). Ends `# matches` (internal cross-checks only: 968 good residues at `p ≡ 3 (8)`,
  467 table entries against `ll_lib.exact_allowed`, 7,621 bad-prime cases against `ll_lib.exact_allowed`).
- Computed: 337,125 ratios with `m ≤ 20,000` in the class `4 | m`, `25 | m² + n²`, `7 | m² − n²`; 1,419 pass all
  five bad-prime classes; 0 pass every prime (all 1,419 die at a good prime between 17 and 97). All 2-adic classes,
  `m ≤ 60,000`: 18,234,762 ratios, 0 pass the table primes `11..1153`.
- Computed: exact local densities; product over `11 ≤ p ≤ 1153` is `1.55·10⁻¹⁴`; observed counts match the product
  at 17, 29, 41, 61 (32,779/32,107; 7,250/7,135; 290/313; 40/36.5).
- Negative result: no hidden correlation was found, and none is needed to explain the empty searches; the rough
  count `10⁻⁵` to `10⁻⁷` omitted the good-prime window.
- Not done: the factor for primes above 1153; a search beyond `m = 60,000`; any Cassels–Tate run; the other
  session's sieve could not be inspected.

## Second follow-up (LG.md §11): compiled sieve to m ≤ 3·10⁸

- Files: `lg_lib.py` (shared functions), `lg_tables.py` → `lg_sieve_cfg/*.cfg` and `lg_tables.txt` (5 s);
  `lg_sieve.c` (SHA-256 `9379410f…e047db`; `gcc -O2 -Wall -o lg_sieve lg_sieve.c -lm`); `lg_run.sh` (compiles into
  `lg_sieve_out/` and runs the blocks; one process; block `m ≤ 3·10⁸`: about 30 minutes on the shared machine);
  `lg_exact.py` → `lg_exact.txt` (under 1 minute); `lg_report.py` → `lg_report.txt`; `lg_tail.py` → `lg_tail.txt`
  (6 minutes). `lg_sieve_out/`: `status.txt` (completed blocks), `log_*` (checkpoints every 100,000 lattices, final
  counters), `surv_*` (survivors), `ctl_*`, `plant.*` (controls). The binary is not kept.
- Computed: controls reproduce 32,779 / 7,250 / 290 / 40; planted ratio found; `m ≤ 3·10⁸`: 1 non-degenerate coprime
  survivor of the 187 table primes, `(224032728, 55281971)` (expected 1.18), which fails at the bad prime 3443893 of
  `m − n` and at five other primes. No non-degenerate ratio with `m ≤ 3·10⁸` passes every prime, subject to the
  caveats of LG.md §11.5.
- Sampling estimates: `β ≈ 0.0062` (20,000 ratios), `γ ≈ 0.5` (30 ratios); first passing ratio expected near
  `m ≈ 5·10⁹`, about 80 CPU hours with this program after a change to 64-bit residues.
- Not done: blocks above `3·10⁸`; an exact treatment of octic classes of even valuation at table primes; Cassels–Tate;
  `ll_lib.exact_allowed` at the large bad prime 3443893 (the failure there is by the proved necessity of LG-4).
- A first version of the sieve wrote the non-coprime passing points (millions of multiples of `(4, 3)`); it now only
  counts them. The controls were rerun with the final source.
