Written by an AI model, not read by a person.

# NOTES: out/ of sub-agent g1xcheck (hostile review of round17_tensor_scan, 30 November 2026)

Main file: `REVIEW_G1X.md` (verdict first). Everything here is tier D: written and run by an AI model in about 75
minutes on a machine with two cores shared by several agents (load 6 to 10). The reviewed files were not edited.

## Files

- `check_common.py`: the reviewer's engine (PARI through cypari2): exact change of chart by a projective map,
  pull-back to `(w, s)`, `w² = f`, at a branch line, pull-back to the chart `(z, h)` of the resolved node. No code of
  the reviewed folder. Works over `ℚ` and modulo a prime.
- `check_1_regularity.py` / `.txt`: `η₂₀`, `ω₄⁵` and four negative controls; exact over `ℚ`. 1142 s under load.
- `check_2_independence.py` / `.txt`: `η₂₀ ≠ c·ω₄⁵` (3 points); the constant on the centre line; the line `x = y`;
  Klein parity at one point; G1X-1 against the parity rule on `ω₃` (5 affine nodes). About 10 s.
- `check_3_deg24.py` / `.txt`: degree 24 modulo 67108763, 6 of the 14 saved vectors and 2 negative controls with the
  engine above. Uses `ts_core.Setup(24).arrays` of the reviewed folder for decoding only. About 30 minutes under
  load (PARI with coefficients modulo `p` is slow). Its first "rank at 6 points" line is uninformative (6 points
  cannot show rank 9); `check_3b_span.py` replaces it.
- `check_3b_span.py` / `.txt`: the two products `ω₄⁶`, `ω₄η₂₀` lie in the span of the 9 vectors of `(+,+)` at 16
  tangent points; each of the 9 is outside the span of the two products. Seconds.
- `check_4_dims.py` / `.txt`: `m = 4, 6, 8`: regular dimension from the reviewer's exact polar conditions in `(z, h)`
  on the basis of `H_m` given by the reviewed `solve_H` (so `dim H_m` is not independent there). 70 s.
- `check_5_dimH.py` / `.txt`: fully independent `dim H_m` and regular dimension, trivial character, `m = 4..12`,
  modulo 1048573 (numpy, python-flint for one rank). 226 s for `m = 12` under load.
- `check_6_symmetry.py` / `.txt`: `τ^*η₂₀ = η₂₀` for `α ↔ β` at 8 rational tangent points (pure Python fractions).

## How to run

Each script takes the reviewed folder (or the path of `new20_exact.json`) as its first argument; without an
argument it looks for `../tensor_scan_copy/` beside this folder. `python3 -I check_N_….py [argument]`. Last line
`# matches` or `# DIFFERS`. The scripts are deterministic (fixed seeds). `check_3_deg24.py`, `check_3b_span.py`
and `check_4_dims.py` import `ts_core.py` from the reviewed folder (decoding, and in `check_4` the `H_m` basis);
`check_4_dims.py` therefore also needs gcc.

## Proved / computed / tested

- Proved (written out in REVIEW_G1X.md, finding 1; depends on the local description of the node in M3 §10.1 (4)):
  the bound `⌊(K + n_p)/2⌋` of G1X-1 with plane equations of the lines; the ramification index 2 over the
  exceptional lines.
- Computed exactly over `ℚ` (PARI): regularity of `η₂₀` at the general point of the 9 branch lines, of the 256
  exceptional curves (8 nodes of the plane picture, `h` an indeterminate) and of `β = 0`; `row1 = ω₄⁵`;
  `η₂₀/ω₄⁵` not constant; the constant `−70108146911061867127` on the centre line.
- Computed modulo a prime: `dim H_m` and the regular dimension for `m = 4..12` (trivial character; 9 of 9 equal to
  the reviewed table); 6 of the 14 degree-24 vectors regular modulo `p`.
- Tested: `τ^*η₂₀ = η₂₀` at 8 points; G1X-1 against first principles on 1 twisted tensor at 5 nodes.

## What failed or was changed on the way

- First version of `Tensor.mul` matched lines by a wrong proportionality test (a rational function of degree 0
  counted as a constant) and looped; replaced by `prop`. No result was produced with the wrong version.
- The general projective chart for `η₂₀` and an identity-of-numerators symmetry test were stopped (too slow under
  load); replaced by the three charts centred at `P1, P2, P3` and by the test at 8 points.
- `check_5_dimH.py`, first version, ran out of memory at `m = 12` in the conversion to a flint matrix; replaced by
  an own row reduction in numpy, in chunks. Same dimensions for `m ≤ 10` in both versions.
- A test point of `check_2` lay on a branch line (division by zero); moved.

## Not done

See REVIEW_G1X.md, "Not verified". In particular the upper bound 2 in degree 20 was not recomputed.
