Written by an AI model, not read by a person.

# Notes for `experiments/research-pairing/moonshot_m3_check/`

Sub-agent `m3check`, round 16, 30 November 2026: hostile review of section 10 (Theorem M3-12 and the related
statements M3-L, M3-D, M3-W, M3-14) of `../moonshot_m3_bombieri_lang/MOONSHOT_M3.md`. Tier D, unreviewed.
Nothing was sent or published; no existing file was edited; the census is not touched; no novelty or priority
claim. Findings are named CK3-1 … CK3-8 in `REVIEW_M3.md`.

**Outcome.** The theorem was not broken. M3-12 holds, with five small fixes to the write-up (F1–F5 in the
review; none changes a statement). Not checked: M3-D, section 10.6, the sextic statement of M3-14.

## Files

| file | what | run time here |
|---|---|---|
| `REVIEW_M3.md` | the review: verdict per statement, findings CK3-1 … CK3-8, fixes, not done | — |
| `ck_common.py` | cells and grid lines, used by `ck1_plane_model.py` only | — |
| `ck1_plane_model.py`, `.txt` | CK3-1: Lucas form, six quadrics, incidences (12 double, 8 triple points), Jacobian ranks, nodes, 8 symmetries, orbits of `α = 0` and `α = ±β` (sympy, exact) | 21–57 s |
| `ck2_regularity_symbolic.py`, `.txt` | CK3-2: `ω_4`, `ω_3` and two controls in local coordinates upstairs: 36 pairs of cells (ramification curves, double points), 8 triple points with both charts of the blow-up (PARI polynomial arithmetic, exact; sympy for 3×3 solves) | 1 s |
| `ck3_regularity_numeric.py`, `.txt` | CK3-3: boundedness on unit tangent vectors of `V ⊂ P^8` and of the blow-up at the nodes, 37 families of approach (mpmath, 60 digits, seed 20261130) | 5 s |
| `ck4_web.py`, `.txt` | CK3-4: the identity for `Q`, `C_p + aC_u = −Q/(u²−1)²`, linear leaves, all singular members of the pencil (three charts, two normalisations), duals of the conics, symmetry, discriminant (sympy, exact) | 1 s |
| `ck5_genera.py`, `.txt` | CK3-5: `b`, `r`, genus, number of components over the rational leaves, the cell lines, `α = ±β`, `α = 2β`, `α = 3β`, and over all 69 lines through two special points (sympy, exact over `Q(√3)`) | 2 s |
| `ck6_bruteforce.py`, `.txt` | CK3-6: all smooth conics over `F_7, F_11, F_13`; power-series leaves over `F_211, F_1009` tested for an equation of degree ≤ 5 (numpy, sympy) | 16 s |
| `ck7_misc.py`, `.txt` | CK3-7: restriction to the centre line; the 3-web of `ω_3`; the tangents from base points (M3-14) (sympy, exact) | 1 s |

Run from the repository root; each prints `# matches` on the last line and was run twice with identical output:

    for f in ck1_plane_model ck2_regularity_symbolic ck3_regularity_numeric ck4_web ck5_genera ck6_bruteforce ck7_misc; do
      python3 -I experiments/research-pairing/moonshot_m3_check/$f.py | diff - experiments/research-pairing/moonshot_m3_check/$f.txt
    done

None needs Sage. `ck2` needs cypari2, `ck3` mpmath, `ck6` numpy. No script imports anything from the reviewed
folder; the formulas of `ω_3`, `ω_4` were re-typed from section 10.4 of the report. Nothing printed depends on a
choice made by PARI; `ck3` prints slopes rounded to integers (fixed seed).

## Proved (argument written out in `REVIEW_M3.md`, depending on the exact computations named; read by no person)

- `ω_4` has no polar divisor on `Ṽ`, hence is regular on `Ṽ` (CK3-2: 9 of 9 ramification curves, 12 of 12 double
  points, 8 of 8 triple points with the whole exceptional curve).
- Every irreducible plane curve `Γ`, not a line, with `ω_4|_Γ = 0` has its dual curve inside one member of the
  pencil `p³ + c = u²(p + c)` (CK3-4 item 2; no Legendre-transform caveat).
- The singular members of the pencil are `C = 0, ∞, ±1`; the rational leaves are 6 lines (besides the cell lines)
  and 2 conics; their preimages have genus 0 (only `α = 0`, `β = 0`), 49, 5 (CK3-4, CK3-5). Hence M3-12.
- Without `ω_4`: among all lines of the plane, only `α = 0`, `β = 0` carry curves of genus 0 and only `E = 0`
  curves of genus 1 (CK3-5, enumeration of 69 lines plus a count for the others).
- M3-14, first statement (CK3-7, CK3-5).

## Tested

- CK3-3: 37 families of approach × 5 values of `ε` × 6 points × 12 vectors; `ω_4` bounded in 37 of 37; the
  exact orders of `ω_3` and of the controls are reproduced.
- CK3-6: 548 812 smooth conics over three prime fields: exactly the 2 expected invariant conics each time;
  2412 power-series leaves over two prime fields: a relation of degree ≤ 5 only on the two conics (8 initial
  conditions); control 404 of 404.

## What failed or was changed on the way

- Two first versions of `ck2` (sympy rational functions; PARI rational functions with multivariate gcds) did
  not finish in 10 minutes. Replaced by the homogeneous form with polynomial lifts (valuations only, 1 s).
  A PARI variable named `zeta` clashed with the built-in function.
- The first version of `ck3` took the tangent vectors from random directions in the plane; upstairs these are
  all nearly the same direction, so the test was blind (it reported no pole for the controls). Replaced by
  Gram–Schmidt on the images of two directions and random unit combinations; the controls then show their poles.
- One guessed sign in `ck7` (the factor of the first integral of the 3-web) was wrong and corrected.

## Not done

See the last section of `REVIEW_M3.md`: M3-D, 10.6, the sextic statement of M3-14, the `P^1 × P^1` comparison;
no `ω_4`-independent enumeration for base curves of degree ≥ 2; finite-field searches only for conics and for
degree ≤ 5 through series; papers read through a summarising reader; MathPages, multimagie.com, Zenodo, GitHub
not searched; no person and no second computer algebra system beyond sympy/PARI/numpy/mpmath.

## Coordinator's note (round 16 hand-off)

Written by an AI model, not read by a person. The line "Written by an AI model, not read by a person." was added by the
coordinator as the first line of the `.txt` script outputs of this folder that did not carry it. A re-run
reproduces such an output from its second line on: `python3 -I <script> | diff - <(tail -n +2 <output>)`.
Files read by scripts as data (`.json`, `.jsonl`, `.gz`, basis files, `sieve_out/`) are unchanged.
