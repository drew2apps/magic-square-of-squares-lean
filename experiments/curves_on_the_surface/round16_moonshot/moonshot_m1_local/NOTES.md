# NOTES: moonshot_m1_local (sub-agent `m1`, round 16, 29 November 2026)

Written by an AI model, not read by a person. Tier D (experiment) with written proofs (tier C, read by nobody).
Nothing was sent or published; no existing file was edited; no census count changes. Statement names carry the prefix
"M1-". Lane M1 ("Theorem LG-all"); kill test: a non-exceptional ratio with a non-empty descent set.

**Verdict.** Killed in the form given. (a) single class: false outright (997 ratios `m ≤ 5000`, ten re-verified four
ways here). (b) four-class tuples and (c) five-class tuples: false if Schinzel's Hypothesis H holds (Theorem M1-H, every
degenerate base ratio, five forms); no explicit ratio. The lane is restated in `MOONSHOT_M1.md` §8.

## Files

| file | what it is | run time (two shared cores) |
|---|---|---|
| `MOONSHOT_M1.md` | the note: statements M1-1, X, N, B, H, C5, U, Z, A, D, S1, 7, E′, P, R, Q with status words | |
| `m1_lib.py` | shared functions: the five forms, exact square test in `ℚ_p ⊗ ℚ(i)`, classes of degenerate points | no output |
| `m1_five_check.py`, `.txt` | M1-N on 7 bases (6,300 values; 180 `exact_local` cases); M1-B witnesses at 129 primes `≡ 1 (8)` below 4000; M1-C5 against `exact_local` with five forms (4,120 cases); M1-B at five large primes (490 cases) | 4 s |
| `m1_family.py`, `.txt` | bounds of M1-X; resultants and discriminant; irreducibility of `Q1, Q2`; the identities of M1-H (i) for 7 bases, `P = 47` | 4 s |
| `m1_density.py`, `.txt` | residue tables for `τ⁺` and `τ5⁺` at 187 primes; the primes 2, 3, 5, 7, 13; large bad primes (3,000 ratios); good primes above 1153 (sample); expected counts | 95 s |
| `m1_single_class.py`, `.txt` | M1-A: ten off-locus ratios with `S(m, n) ≠ ∅`, four ways, explicit local points | about 15 minutes (run with nohup; one block of lines per ratio as it goes; most of the time is `class_selmer.direct` and the point search) |
| `m1_laws.py`, `.txt` | M1-7 (the prime 7); M1-R (first obstruction of every coprime ratio `m ≤ 5000`); label classes at good primes below 200; M1-E′ test | 20 s |
| `m1_sieve_exact.py`, `.txt` | exact stage for the survivors of the sieve block `3·10⁸ < m ≤ 4·10⁸` | 15 s |
| `sieve_out/` | logs, status and survivors of that block (program `weak_form_tau/lg_sieve.c`, unchanged; configurations `weak_form_tau/lg_sieve_cfg/prodA.cfg`, `prodB.cfg`) | 35 minutes of wall time |

Run each script from the repository root: `python3 -I experiments/curves_on_the_surface/round16_moonshot/moonshot_m1_local/<script>.py`. All
are deterministic (seed 16 where random) and end with `# matches`. Needs: numpy, sympy, cypari2 (no Sage).
The sieve block was run as (binary built outside the repository):

    gcc -O2 -Wall -o lg_sieve experiments/local_laws_and_pairings/weak_form_tau/lg_sieve.c -lm
    ./lg_sieve experiments/local_laws_and_pairings/weak_form_tau/lg_sieve_cfg/prodB.cfg 300000000 400000000 <out>/surv_B_400000000.txt <out>/log_B_400000000.txt
    ./lg_sieve experiments/local_laws_and_pairings/weak_form_tau/lg_sieve_cfg/prodA.cfg 300000000 400000000 <out>/surv_A_400000000.txt <out>/log_A_400000000.txt

with `<out> = experiments/curves_on_the_surface/round16_moonshot/moonshot_m1_local/sieve_out`.

## Proved (written out in MOONSHOT_M1.md; read by no person and no reviewer)

- M1-1: `T5 → T4 → S(m, n)`.
- M1-X: unit points for 4, 6, 8, 10 linear forms (genus 1, 17, 129, 769; bounds 29, 1340, 67,583, 2,370,560), given
  Weil's bound; smoothness and irreducibility are proved there.
- M1-N: a ratio `p`-adically close to any degenerate ratio inherits the local point of its degenerate point, for all
  five forms, at every prime (2 included).
- M1-B: at a bad prime `q ≡ 1 (mod 8)`, `q ≥ 1361`, every five-class tuple of squares modulo `q` is locally soluble
  (given M1-X; at octic primes given the PARI computation quoted from LG-6).
- **Theorem M1-H**, parts (i), (ii); part (iii) **given Schinzel's Hypothesis H**: infinitely many off-locus ratios
  with `T5 ≠ ∅` (hence `T4 ≠ ∅`, `S ≠ ∅`), for each degenerate base ratio.
- M1-C5: sufficiency (`q ≥ 1361`) and the necessity of the two conditions that the fifth form adds.
- M1-U1, U2 (no finite set of primes; no reciprocity obstruction), U3 (an implication).
- M1-Z: density 0 for a fixed tuple (given the row `p = 2` of Theorem C).
- M1-7: no 7-adic point unless `7 | mn(m² − n²)` (finite check). M1-E′ (for `q | m`; other positions by quoted
  symmetries). M1-P: the partial case "all odd primes of `mn(m² − n²)` are `≡ ±3 (mod 8)`" is empty, by the prime 7.

## Computed / tested (counts per distinct case)

- M1-N: 7 bases, 14 degenerate points, 84 ratios, 15 primes, 5 forms: 6,300 of 6,300 local squares; `exact_local`
  (five forms) 180 of 180.
- M1-B: witnesses modulo `q` for 129 primes (kinds `m, n, m ± n, S`) and 61 primes (kinds `Q1, Q2`): none missing;
  at 5 large primes, 7 kinds, 14 tuples: 490 of 490 allowed by `exact_local`.
- M1-C5: 4,120 (prime, ratio, tuple) cases, primes 11 to 199: 0 disagreements.
- Tables: 187 primes; product of the local densities `1.5515·10⁻¹⁴` (four classes; LG.md has `1.552·10⁻¹⁴`) and
  `1.138·10⁻²⁷` (five classes); the five-class table is inside the four-class table at every prime; the residue of
  `4 : 3` passes at all 187. Result 1b's counts of obstructed classes reproduced at 9 primes.
- Large bad primes: 3,000 admissible ratios: 22 pass (four classes), 4 (five classes).
- Good primes above 1153: 249 primes, 3,984 residues: 1 failure (four classes), 21 (five classes).
- M1-A: 10 ratios, 11 classes; ways 1 and 2 agree, way 3 contains them, way 4 finds a point at every prime of each
  ratio (2, the 114 primes below 620 and the bad primes: 117 to 120 primes). Line 800 of the list, (4475,4307), was
  replaced by line 799 because the disc program (way 3) did not finish on it within 100 s.
- M1-R: 7,600,457 coprime ratios; the totals 70,139 and 1,523 of `COMPLETE.md` §7 are reproduced.
- M1-E′: 240 (ratio, prime) cases. Labels at good primes: 19 primes below 200.
- **M1-S1**: sieve block `3·10⁸ < m ≤ 4·10⁸` complete (A: 102,012,884,526 points; B: 3,922,427,037): one coprime
  survivor of the 187 table primes, `(376037264, 192464677)`, which fails at the bad prime 125221 and the good prime
  1949 and nowhere else. No non-degenerate ratio with `m ≤ 4·10⁸` has `τ^±` passing every prime (conditional on LL-2,
  LL-5, LL-7, as LG.md 11.3).

## Failed / negative results

- **The lane's statement is false or unprovable**: (a) false; (b), (c) contradict Hypothesis H.
- The partial case proposed in the task (bad primes of `mn(m² − n²)` all `≡ ±3 mod 8`) is empty for a trivial reason
  (the prime 7), so it carries no information on tuples.
- No explicit off-locus ratio with a non-empty tuple set: the sieve would need `m ≈ 4·10⁹` (50 to 100 core-hours)
  for four classes; for five classes the model gives `m ≈ 10¹⁹`.
- My first version of the witness search of `m1_single_class.py` missed the points over the zeros of the norms at
  good primes and reported "no point" at 61 and 101; corrected (lifts to valuation 2 added). My first version of part 1
  of `m1_density.py` did not allow a vanishing norm and got 12, 16, 36 for 41, 73, 89; corrected (8, 8, 28).

## Not done

- No person or reviewer read anything. Nothing in Lean.
- M1-Q: the Cassels–Tate pairing on the family of M1-H was not evaluated; no pairing computation at all.
- No sieve beyond `4·10⁸`, no 64-bit version, no sieve for another base ratio or for general tuples.
- M1-C5 at 5 and 13, at even valuations of `m² + n²`, and below 1361 on the octic: tested or not treated; the
  five-class law at 5 has no closed form here.
- The tail factors of the model are coarse samples; the exponent `c ≈ 3` and the count for all tuples are models.
- M1-E′ written out for `q | m` only; the several-variable variant of M1-H inside "7 and primes `≡ ±3 (mod 8)`" is a sketch.
- Prior art: repository files and five web searches (abstract pages of six papers); Zenodo, GitHub, MathPages and
  multimagie.com were not searched in this run.

## Coordinator's note (round 16 hand-off)

Written by an AI model, not read by a person. The line "Written by an AI model, not read by a person." was added by the
coordinator as the first line of the `.txt` script outputs of this folder that did not carry it. A re-run
reproduces such an output from its second line on: `python3 -I <script> | diff - <(tail -n +2 <output>)`.
Files read by scripts as data (`.json`, `.jsonl`, `.gz`, basis files, `sieve_out/`) are unchanged.
