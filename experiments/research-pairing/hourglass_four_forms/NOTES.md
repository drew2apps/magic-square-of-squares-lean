Written by an AI model, not read by a person.

# NOTES (sub-agent `dp`, 28 Nov 2026)

Folder: `experiments/research-pairing/hourglass_four_forms/`. Task: check the brief "the hourglass as four forms are
squares" (fix `P`, genus-5 curve `D_P`, five elliptic curves, prescribed 2-descent classes); after a message from the
research session the main experiment became a Mordell–Weil sieve (task B'). Write-up: `FOUR_FORMS.md`.
Nothing here was read by a person. Reviewed in run 15 by a separate hostile AI agent (z39): its four corrections
of the height-bound wording and the Kani–Rosen citation are applied in `FOUR_FORMS.md` and below. No priority is claimed.

## Findings in one place

1. Claims 1–2 of the brief: all identities correct (proved, sympy). Every pair of full lines is `(PQ, P conj Q)`
   (proved; 2919 random pairs tested exactly). Companion `D'_P = D_{(1+i)P}`; duality (fixing `Q` gives the companion
   type) holds (proved identities).
2. **Error in the brief:** `D_P(ℚ)` is never empty. 32 trivial rational points (`a = 0` or `b = 0`), 48 when `2N(P)` is
   a square (`c = 0`). So the prescribed classes are classes of rational points; no "empty" verdict exists.
   Verdicts for `p ≤ 200`, `k ≤ 3`, both variants: empty 0, undecided 126.
3. **Correction:** the five elliptic curves are three (`E2 = E1`, `E5 = E4`); `Jac(D_P) ~ E1² × E3 × E4²`
   (point counts agree in 327 `(P, ℓ)` cases).
4. Ranks (computed (PARI)): trivial points generate rank 2, 1, 2 on `E1, E3, E4` (3 on `E4` when `d ≤ 2`) in all 246
   curves `D_P` examined; rank of `Jac(D_P)(ℚ) ≥ 9` (≥ 11 for the prime-power cases). No Chabauty, no
   Demjanenko–Manin. Conjecture: this holds for every primitive `P` with `P₁P₂(P₁²−P₂²) ≠ 0` (246 of 246).
5. Exact search: no non-trivial point with `e = N(w) ≤ 9·10⁶` in any of the 246 fibres.
6. Mordell–Weil sieve (Proposition S of `FOUR_FORMS.md` §5, proved reduction; inputs computed (PARI)): 114 cases
   (`p ≤ 200`, `k ≤ 2`, both variants: 84; random `P`: 30). **Clean in 95** (31 of 42 D, 34 of 42 D', 30 of 30
   random): every rational point of `D_P` maps to `M_triv + L·E(ℚ)`, `L` between 8.3 and 34.9 digits (median 29.7).
   Not clean 11 (all on `E1` with rank 3, stuck at the base modulus 120), skipped 8 (no quotient with certified
   rank and enough generators). With `ĥ_min = λ₁` (assumptions, so not theorems: the PARI points generate, saturated at primes ≤ 100
   only; Silverman's `μ(E)` as quoted from memory): non-trivial points have `log N(Q) >` between `1.6·10¹⁷` and `7.4·10⁷⁰` (median `1.8·10⁶⁰`; above `10⁴⁰` in
   72 of 95). For `P = (2+i)²`: quotient `E3` (rank 1), `L` has 32.4 digits, `log N(Q) > 2.5·10⁶⁵` under the same assumptions.
7. Controls with real squares: 390 partial configurations (Bremner's included) on 70 distinct curves, 0 failures.

## Files

| file | what | run time |
|---|---|---|
| `FOUR_FORMS.md` | the write-up: statements, proofs, summaries of the tables, prior art, not done | |
| `dplib.py` | library: `A, B, d`, the curves and classes, trivial points, the class `Curve` (copied from `explore4/pipeline.py`; imports `explore3/cassels.py`, `sel.py` unchanged), PARI helpers | |
| `a_identities.py` → `.txt` | task A: symbolic identities, pairs of lines, trivial points and classes (892 cases), point counts (327 cases) | 2 s |
| `a_controls.py` → `.txt` | task A: real-square controls on the genus-1 partial covers (390 configurations, `e ≤ 12000`) | 5 s |
| `b_table.py` → `b_table.txt` | old task B: 126 curves `D_P`; Selmer, Cassels–Tate, ranks, torsion, root numbers | 2 min 44 s |
| `b_search.py` → `b_search.txt` | exact point search, 246 fibres, `0 ≤ m ≤ 3000`, `1 ≤ n ≤ 3000` | about 17 min on a shared machine |
| `b_mwsieve.py` → `b_mwsieve.txt` | task B': the sieve, 114 cases, two worker processes | about 11 min on a shared machine |
| `b_mwsieve_control.py` → `.txt` | soundness control: with the three implied conditions only, no class is removed (8 curves) | about 3 min |
| `c_generic.py` → `c_generic.txt` | task C: 120 random `P`; explicit points of the research session checked on 246 `P` | 40 s |

All scripts: `python3 -I experiments/research-pairing/hourglass_four_forms/<name>.py` from the repository root; last
line `# matches` / `# DIFFERS`. They import `explore3/cassels.py`, which contains two `sys.path.insert` lines with
`/tmp` paths (existing repository file, not edited; the paths are not needed). numpy is used by `b_search.py` and
`b_mwsieve.py`. `b_mwsieve.py` resets PARI's random state for every case (`setrand(1)`): a run without this gave a
different choice of quotient in 2 of 114 cases (PARI's `ellrank` returned fewer or more points), which is why the
saved file is the run with the fixed state. `b_mwsieve_control.txt` was produced before three later edits of
`b_mwsieve.py` (error guard, cap on lifting candidates, progressive printing, fixed PARI state) that do not touch
the base stage it exercises; it was not re-run.

## What is proved / computed / tested

- Proved (written out in `FOUR_FORMS.md`; computational steps = `a_identities.py`): §1 identities and the
  parametrisation; §2 genus and the table of quotients and classes; §3 Proposition T (trivial points) and its
  consequences; §5.2 Proposition S (the sieve reduction), which depends on the computed inputs (i)–(iii).
- Computed (PARI): all ranks, torsion, heights, saturation, root numbers; the sieve outputs (rank certification
  and generators come from PARI).
- Engine (exact, `explore3`): Selmer dimensions, class in `Sel²`, Cassels–Tate ranks. Here they are controls (the
  classes are classes of rational points), and they agree in all 3 × 246 curve cases.
- Tested: point counts (327), random pairs (2919), searches as stated.

## What failed or changed on the way

- The brief's main experiment ("decide `D_P(ℚ) = ∅`") is void (finding 2). `b_table.py` therefore reports ranks.
- A first version of the sieve accepted primes `ℓ` for which the order of `2G_i` did not divide the smooth part of
  `#E(𝔽_ℓ)` (wrong filter); it removed trivial classes, which is how it was caught. Fixed; the control script was
  added afterwards.
- A first full run (`k ≤ 3`, 60 random `P`) was stopped after 31 minutes: lifting steps for rank 3 created
  hundreds of thousands of candidates. The saved run uses `k ≤ 2`, 30 random `P`, and a cap of 20000 candidates per
  lifting step; this is why 11 rank-3 cases on `E1` stay at `L = 120`.
- A larger table (`p ≤ 500`, `k ≤ 4`) was started and stopped (low value once finding 2 was clear).
- Silverman's theorem: the page reader confirmed its shape and the constants 0.973, 1.07, not the coefficients
  inside `μ(E)` (quoted from memory; `FOUR_FORMS.md` §5.3).

## Not done

See `FOUR_FORMS.md` §8. In particular: no determination of `D_P(ℚ)` for any `P`; generators not certified beyond
saturation at primes ≤ 100; no certified `ĥ_min`; elliptic-curve Chabauty only assessed (§6); prior-art search
incomplete (arXiv:2609.09351 read only as an abstract; the Zenodo record and the other repository's `research/`
tree could not be opened in this session).
