Written by an AI model, not read by a person.

# Notes for `experiments/exceptional_locus/xexc_curves/`

Sub-agent `curv`, 27 November 2026. Reviewed by z30 (run 14, `reviews/review_z30.md`). Tier D; no count of the census changes; no existing file was edited; nothing
was sent or published.

## Files

| file | what |
|---|---|
| `XEXC_CURVES.md` | Task A: the curves of genus 0 and 1 found on X5 and X_exc, the searches, and the conditional statement with its prior-art status |
| `EMIX_RANK.md` | Task B: generic rank of `E_mix`, `E_c1`, `E_c2` over ℚ(x) and over the base ℚ(y) of X_exc; ranks at 331 exceptional ratios; what Demjanenko–Manin on `E_mix⁴` can give |
| `xc_common.py` | forms, cells, genus of the preimage of a parametrised rational base curve (exact, over ℚ or ℚ(ζ24)), numerical screen for Möbius graphs |
| `curves_scan.py`, `.txt` | Task A computations |
| `emix_rank.py`, `.txt` | fibres and Shioda–Tate bounds; descent to `w = x − 1/x`; Frobenius polynomials; sections and height pairings; comparison of discriminants |
| `specialise.py`, `.txt` | injective specialisations (Gusić–Tadić criterion) with PARI rank bounds |
| `xc_emix.py` | helpers copied from `emix_rank.py` for the next script |
| `emix_exc_ranks.py`, `.txt` | PARI `ellrank` at the 331 exceptional ratios with `p ≤ 40` |

Run from the repository root (PARI through cypari2; `curves_scan.py` uses only the standard library besides):

    python3 -I experiments/exceptional_locus/xexc_curves/curves_scan.py    | diff - experiments/exceptional_locus/xexc_curves/curves_scan.txt
    python3 -I experiments/exceptional_locus/xexc_curves/emix_rank.py      | diff - experiments/exceptional_locus/xexc_curves/emix_rank.txt
    python3 -I experiments/exceptional_locus/xexc_curves/specialise.py     | diff - experiments/exceptional_locus/xexc_curves/specialise.txt
    python3 -I experiments/exceptional_locus/xexc_curves/emix_exc_ranks.py | diff - experiments/exceptional_locus/xexc_curves/emix_exc_ranks.txt

Run times here (PARI 2.17.4, one core): 94 s, 180 s, 2 s, 117 s. Each ends with `# matches`. No random choices
except inside PARI's `ellrank` (seed fixed with `setrand(1)`); the scripts print rank bounds, ranks of spans and
characteristic polynomials, not generators or points. Each script was run once to produce its `.txt`
(`specialise.py` twice, identical); the `diff` commands above were not run a second time for the three long
scripts.

## Written arguments (tiers C and D, read by no person; in the two reports)

- The genus formula `g = 1 + 2^(r−2)(b − 4)` for the preimage of a rational base curve, and the criterion
  "genus ≤ 1 iff `b ≤ 4`" (`XEXC_CURVES.md` §1). Rests on Riemann–Hurwitz.
- The conditional proposition of `XEXC_CURVES.md` §5 (non-density of rational points plus hypothesis (H) gives
  finiteness). Rests on Faltings' theorem.
- `E_mix` is the pull-back of a rational elliptic surface `R` over the `w`-line; the three decompositions of
  `EMIX_RANK.md` §2; the rank of `E″(ℚ(x))` is even; the twists of `E_c1`, `E_c2` by `x² + 1` have rank 0. Rest on
  identities checked in `emix_rank.py` and on Shioda–Tate for rational surfaces.
- Transversality of the image of the fibre in `E_mix⁴` (`EMIX_RANK.md` §7), for ratios without complex
  multiplication.
- From the computed point counts (so: proved given the counts, the Lefschetz trace formula, injectivity of
  specialisation of Néron–Severi groups, the Artin–Tate formula for elliptic K3 surfaces): `rank R(ℚ(w)) = 0`;
  `rank E_mix(ℚ(x)) ≤ 2`; `rank E_mix(ℚ(y)) ≤ 4`; `rank E_c(ℚ(x)) ≤ 1` (the orbit structure of fibre components
  used there is by hand).

## Computed

- Degenerate base locus: 14 curves from 36 pairs of cells.
- Fibres: 26 special (exact) and 180 rational; 24 octahedral graphs; Möbius graphs: 1,432,544 + 175,728 +
  20,528 (numerical screen, tolerance `1e-5`; the 96 + 8 graphs with `b ≤ 8` recomputed exactly, same `b`);
  6,464 graphs of degree 2 over ℚ (exact). In the searched families, components of genus ≤ 1 only over `x, t ∈ {0, ∞, ±1}` (conics) and,
  on X5 only, over `x, t = ±i` (16 curves of genus 1).
- Frobenius polynomials: `R` at 12 primes, `R′` at 9, `E″` at 2, `E_c1` and `E_c2` at 9 each.
- Lower bounds by height pairings: 10 non-exceptional and 10 exceptional ratios for `E_mix`; 10 each for the
  centre curves; rank 3 of the generic points at 331 of 331 exceptional ratios.
- Injective specialisations: five per curve (four curves).
- `ellrank` at 331 ratios, three curves each.

## Quoted from memory or read through a summarising reader

- The Gusić–Tadić criterion (Theorem 2.2 of arXiv:1211.3851; read by review z30 through a summarising reader,
  hypotheses checked). The exact ranks 1 and 3 depend on it.
- Theorems of Checcoli–Veneziano–Viada, Viada, Veneziano–Viada: introductions through a reader (first part of
  each ar5iv page). Auel–Singer: abstract and first part of the ar5iv page. Stoll–Testa: abstract only here; the
  question is numbered 7.5 in the arXiv PDF as read by review z30, 19 as read in `xexc_prior_art/PRIOR_ART.md`.
- That rank 0 of `y² = x³ − x` over ℚ(i) is classical (used only for a remark).

## What failed, and corrections on the way

- First version of the numerical rank accepted pivots of size `10⁻¹⁹` (noise of the height computation) and
  printed rank 10 for the span of `S` and `T`; the threshold is now `10⁻¹⁰` and the gap is printed.
- The comparison of discriminants for `R′` at primes `≡ 23 (mod 24)` gives equal classes (23, 71): no proof of
  `rank R′(ℚ(w)) ≤ 1` by that route. At `p = 47` all six eigenvalues are roots of unity.
- A first guess that the four roots of unity on `R′` are all algebraic over ℚ̄ (geometric rank 4) is refuted by
  the comparison at 5 and 7 (by hand).
- `emix_rank.py` contains a few unused lines (a helper `minimal`, an empty loop in §5); they do not affect the
  output.
- A `__pycache__` folder may be present; it is not part of the deliverable.

## Not done

See `XEXC_CURVES.md` §3 ("Not done") and `EMIX_RANK.md` §8. In particular: no classification of the curves of
genus ≤ 1 (only searches in stated boxes); no base curve of genus 1 or of bidegree (2,2) and higher; the exact
rank statements rest on Gusić–Tadić's Theorem 2.2 (read by review z30 through a summarising reader, hypotheses
checked) and on PARI's upper bounds; nothing was certified by a second computer algebra system. Reviewed by z30
(run 14).
