Written by an AI model, not read by a person.

# NOTES — round17_contracted_locus (sub-agent g1z, 30 November 2026)

Main text: `CONTRACTED_LOCUS.md` (statements G1Z-1 … G1Z-7 with status words). Tier D: unreviewed.

Task: with the sibling's 14 regular symmetric 24-differentials (modulo `p = 67108763` only; 9 of them also modulo
`67108859`; **unreviewed, not lifted to `ℚ`**), find the locus `Z` in the projectivised tangent bundle `ℙ(T)` of the
plane where the `3 × 14` matrix `(N; a = N_x + uN_y; b = N_u)` has rank ≤ 2; the tangent lift of the image of every
curve of genus ≤ 1 lies in it.

Kill test: not triggered. Result: on 8 lines (14 tensors) and 3 + 3 lines (9 tensors, two primes) `Z` consists of
the nine fibres over the cell lines (degenerate), the tangent lift of `α = 0` (base locus), and the fixed curves of
the reflections `α ↔ ±β` in the direction of their centres (not tangent lifts; with 9 tensors also the tangent
lifts of `α = ±β`, forced by the symmetry). No candidate curve.

## Files

Library
- `cl_lib.py` — decoding (through `ts_core.Setup(24).arrays`), restriction to a line, evaluation at points, the
  elimination (`line_gcd`: three combinations of minors, two resultants in `u` by evaluation/interpolation, gcd)
  and the examination of a fibre over a root (`fibre`, PARI finite fields). numpy, python-flint, cypari2.
- `ts_core.py` — **verbatim copy of the sibling's file** (`round17_tensor_scan/ts_core.py`), used only for decoding
  the vectors into the numerators `A_k(x, y)`; nothing else of it is run (its C routine is not needed and
  `ts_rref.c` is not copied).

Data (copied from the sibling folder `round17_tensor_scan`, unreviewed; binary numpy arrays, they cannot carry the
authorship line: they are AI-generated)
- `new24_p67108763.npy`, `new24_p67108859.npy` (9 vectors each: Klein eigenspace `(+,+)`),
  `new24_s1-1_p67108763.npy`, `new24_s-11_p67108763.npy`, `new24_s-1-1_p67108763.npy` (1 + 1 + 3 vectors),
  `new20_p67108763.npy`, `new20_p67108859.npy` (2 vectors each, degree 20; used only in check 7). About 5.8 MB.

Scripts with a saved output (last line `# matches`)
- `cl_checks.py` / `cl_checks.txt` — decoding and symmetry checks (7 items; see `CONTRACTED_LOCUS.md` §3).
- `cl_toy.py` / `cl_toy.txt` — the elimination on a planted example (parabola) and on random polynomials.
- `cl_line.py` — the main driver; outputs `cl_line_p67108763_14.txt` (4 lines),
  `cl_line_p67108763_14_seed2026113018.txt` (4 lines), `cl_line_p67108763_9.txt` (3 lines),
  `cl_line_p67108859_9.txt` (3 lines).

## How to run (repository root)

    python3 -I experiments/research-pairing/round17_contracted_locus/cl_checks.py                    (15 s)
    python3 -I experiments/research-pairing/round17_contracted_locus/cl_toy.py                       (15 s; needs sympy)
    python3 -I experiments/research-pairing/round17_contracted_locus/cl_line.py 67108763 14 4        (3 to 8 min)
    python3 -I experiments/research-pairing/round17_contracted_locus/cl_line.py 67108763 14 4 2026113018
    python3 -I experiments/research-pairing/round17_contracted_locus/cl_line.py 67108763 9 3
    python3 -I experiments/research-pairing/round17_contracted_locus/cl_line.py 67108859 9 3

`cl_line.py` prints progress on stderr and the report on stdout; it compares with the saved `.txt` (which it
writes if absent). Run times: 35 to 50 s per line on a free core, 90 to 125 s with two jobs on a loaded machine
(33673 evaluation points per line, two interpolations of degree about 30000, one gcd, PARI for the fibres);
memory below 1 GB (PARI stack 800 MB).

## Proved / computed / tested / sampled

- Proved (written out in `CONTRACTED_LOCUS.md` §1): G1Z-1 (tangent lifts of curves of genus ≤ 1 lie in `Z`, any
  characteristic ≠ 2, direction `dx = 0` included), G1Z-2 (the surfaces over the cell lines lie in `Z`), G1Z-3
  (rank bounds on the fixed curves of a reflection preserving the span). Not read by a person.
- Computed modulo `p`, exact for each line given the scripts: G1Z-5 (the complete rank locus over 8 lines with 14
  tensors, 3 + 3 lines with 9 tensors at two primes); the multiplicity table. The interpolated resultants were
  compared with direct resultants at 5 further points on each of the 14 lines; the four outputs were reproduced
  once (`# matches`) before that comparison was added to the driver, and regenerated after.
- Tested: invariance of the span under five reflections (10 points beyond the 14, resp. 9, used to solve); ranks
  at 20 + 5 random points; ranks at 10 points of each mirror; membership of `ω₄⁶`, `ω₄η₂₀` in the span (40 points);
  planted control (2 lines) and null control (2 lines).
- Sampled: the lines (pseudo-random, fixed seeds); the passage "nothing on these lines ⇒ no curve" is hypothesis
  (L) of G1Z-6 with a probability estimate, not a proof.
- Conditional conclusions: G1Z-6 (classification of curves of genus ≤ 1 in characteristic `p`, given (D), (K),
  (L)), G1Z-7 (in characteristic 0 the image of a further curve of genus ≤ 1 is a monomial in `E, α, β` modulo `p`;
  height at least `p` over `ℚ`; given also (G)).

## What happened on the way

- The positive control asked for (centre line in `Z'` with `u₀ = −1`) is vacuous: the centre line is a cell line,
  the minors vanish identically in `u` over every cell line and the plane numerators vanish on the lifts of the
  cell lines (G1Z-2). Replaced by: the restrictions to the centre line are proportional (rank 1; other cell lines
  13 and 5), plus the planted control, plus the loci predicted by G1Z-3.
- Sampling `x₀ ∈ 𝔽_p` and looking for a non-constant gcd in `u` (one of the suggestions of the brief) cannot work:
  a curve of degree `d` gives `d` roots on a line, of which about one is rational, among `p ≈ 6.7·10⁷` values. The
  resultants were computed exactly instead, by evaluation at 33673 points and interpolation.
- The first run showed two "unexplained" rational points on each line; they lie on `α = β` and `α = −β` with the
  direction through `(1, −1)` and `(−1, 1)`: fixed points of the reflections, explained by G1Z-3 (the
  `(−1)`-eigenspace of `α ↔ β` on the 14 tensors has dimension 1). With the 9 tensors (all even) the tangent lifts
  of `α = ±β` appear as well, as G1Z-3 predicts; with 14 they do not.
- The first version of the null control of `cl_toy.py` still contained a planted curve (`g = h = 0`, not a lift) and
  found it; the null control now uses random polynomials.

## Not done

Lift to `ℚ`; an independent review of the sibling's data; a general line (indeterminate `c₀`); an explanation of
the multiplicities; a second prime for the 14 tensors (data exist for one prime only); a literature search (none
made; no novelty claim); the chart at the line `β = 0` (covered only through the symmetry `α ↔ β`). See
`CONTRACTED_LOCUS.md` §7, §8.

## Coordinator's note (30 November 2026; written by an AI model, not read by a person)

- **This folder was NOT reviewed by a second sub-agent.** Its conclusion is evidence modulo a prime, as its own
  text says.
- The data used here are the sibling's degree-24 vectors modulo `p` as they stood at 16:20 PST. Since then the
  sibling lifted 12 of the 14 tensors to `ℚ` (`../round17_tensor_scan/new24_exact.json`: the 9 of the eigenspace
  `(+,+)` and the 3 of `(−,−)`, each verified exactly in 26 charts); the two of `(+,−)` and `(−,+)` are still
  modulo `p` only. The runs "with 9 tensors" at two primes use only tensors that are now exact over `ℚ`; the
  runs "with 14 tensors" use two that are not. The reviewer of the sibling folder tested 6 of the 14 vectors
  modulo `p` with its own code: pass.
- Re-runs by the coordinator (repository root, `python3 -I`): `cl_checks.py` (equal), `cl_toy.py` (equal from the
  second line on: the saved output begins with the authorship line, a re-run begins with PARI's stack-size line).
  The line runs of `cl_line.py` (about an hour in total) were not re-run.
