# L12: another implementation of the five-class step 3 for the three twice-square pairs (round 20)

> Integrator's note (run 17, z52): reviewed by a separate hostile AI agent, z52 (`reviews/review_z52.md`, programs in `reviews/checks/z52/`): holds as a computation (tier D). The CI lines below rerun byte-identical (11 s and 72 s there). The survivors equal those of `indep_class.txt` at all three ratios, tuple for tuple, and the counts after each prime agree; at (719,161) and (991,263) they are, after the class map `PL = (1+i)·conj(γL)`, `PU = (1+i)·γU` (sympy), the boxes `(719,161,2,1,2)`, `(322,1438,1,1,2)` and `(991,263,2,2,1)`, `(526,1982,1,2,1)` left by the five-class Lean certificates of the run-17 builders K5 and K6 (residue lines modulo 8, 5, 13, 17, 41 and 8, 5, 41; not in this tree when this note was written). Wording fixed: this is not the second implementation of the step; `SECOND_DESCENT_CHAIN.md` step 3 lists five (`gauss_descent.py`, `tuple_descent.py`, `indep_class.py`, `local_step_exhaustion/local_bf.py`, `z21/my_local.py`); L12 uses the method of `indep_class.py`. Written by an AI model, not read by a person.

Written by an AI model, not read by a person. This is an experiment (tier D) and is not counted. It changes no count of
the census and no status in `LEDGER.md`.

## What was asked

For the three pairs where `m² + n²` is twice a square, list the five-class tuples that survive the local step:

| pair | mirror quartics | d |
|---|---|---|
| (719,161) | `q₊L3L5`, `q₊L2L5` | ∓322 |
| (991,263) | `L1L2L3L5`, `L1L3L4L6` | −263 |
| (809,409) | `L1L3L4L5`, `L1L2L3L6` | ∓809 |

The expected answer was the two degenerate tuples each time.

## Sources

`l12_step3.py` was written from the prose of four documents only, before any program of the repository was read:

- `census/nine_ratios_routes/NR_LEMMA.md` (F1);
- `SECOND_DESCENT.md` §2;
- `SECOND_DESCENT_CHAIN.md`, steps 2 to 4′;
- `GAUSS_DESCENT.md` §§1–2.

Its Gaussian arithmetic, its labels at each place, its 2-adic classes and its disc refinement are its own. It uses no
PARI, and sympy 1.14.0 only for `primerange` and `factorint`. The comparison with
`scripts/census/second_descent/indep_class.txt` was made only after the results below were written.

## Method

The five forms are:

- `α0 = mv + inu` and `α8 = nv + imu`;
- `γ4 = u + iv`;
- `γL = (m + in)u − i(m − in)v` and `γU = (m + in)u + i(m − in)v`.

Each form's class lies in a finite set:

- `D0 = D8 = {iᵃd : d | odd(mn) squarefree}`;
- `D4 = {1, i}`, because `S` is twice a square;
- `DL = DU = {iᵃ(1 + i)d : d | odd(m² − n²)}`.

A tuple survives at a place if some primitive local point `(u : v)` gives every form that class times a local square.
The test at each place:

- **Split p:** two embeddings `i ↦ ±r`. The label is the parity of the valuation and the Legendre symbol of the unit
  part, read with precision `e < k`.
- **Inert p:** the parity of the valuation and the Legendre symbol of the norm of the unit part.
- **p = 2:** the valuation at `π = 1 + i` and the unit class modulo squares, read modulo `π⁵` (precision `e + 5 ≤ 2k`).
- **Refinement:** the points are reached by refining discs of `P¹(ℤ_p)`, to depth 22 at 2, depth 8 below 50 and depth 5
  otherwise, then scaled by every unit `λ`.
- **Primes tested:** every `p ≤ 200`, plus the bad primes of `2mn(m² − n²)k`.

The class of each mirror quartic is read off through the factor identities:

- `L1 = α0`, `L2 = ᾱ0`, `L3 = ᾱ8`, `L4 = α8`;
- `L5 = iγ̄4`, `L6 = −iγ4`;
- `q₊ = −γLγ̄U`, `q₋ = −γ̄LγU`.

## Result: only the two degenerate tuples survive, at each of the three pairs *(computed, exact)*

| pair | tuples at the start | count after each prime where it changed | survivors |
|---|---|---|---|
| (719,161) | 524,288 | 2: 8192, 3: 2048, 5: 128, 7: 96, 13: 16, 17: 4, 41: 2 | τ0, τ∞ |
| (991,263) | 524,288 | 2: 8192, 3: 2048, 5: 256, 7: 192, 11: 48, 13: 8, 17: 4, 37: 2 | τ0, τ∞ |
| (809,409) | 131,072 | 2: 2048, 3: 512, 5: 64, 7: 32, 13: 8, 17: 4, 29: 2 | τ0, τ∞ |

τ0 is the tuple of the point `t = 0` and τ∞ the tuple of `t = ∞`. The classes of the mirror quartics at them are:

- **(719,161):**
  - `q₊L3L5` is −322 at τ0 (the class of `Q(0)`) and −1438 at τ∞ (the class of the leading coefficient);
  - `q₊L2L5` is the reverse: −1438 at τ0 and −322 at τ∞.
  - So the class is ±322 in the case that applies to each quartic.
- **(991,263):**
  - `L1L2L3L5` is 263 at τ0 and 991 at τ∞;
  - `L1L3L4L6` is 991 at τ0 and 263 at τ∞.
  - So the class is ±263.
- **(809,409):**
  - `L1L3L4L5` is 809 at τ0 and −409 at τ∞;
  - `L1L2L3L6` is 409 at τ0 and −809 at τ∞.
  - So the class is ±809.

The full output is in `l12_step3.txt`.

## Comparison with the repository

The counts after each prime are identical, line for line, to those of `scripts/census/second_descent/indep_class.txt` at all
three pairs. The primes of last change (41, 37, 29) are the ones that `SECOND_DESCENT_CHAIN.md` names. **No
difference was found.**

## Controls (`selftest`, `l12_selftest.txt`)

- **(a)** At 3 ratios, 8 primes and 300 primitive integer points per prime, the tuple of every point is among the
  local patterns: 7,200 points, 0 missing.
- **(b)** 4 planted points are kept.
- **(c)** 18 mutated degenerate tuples (one class changed): all 18 are removed.

## Proposed CI lines

```
T=$(mktemp -d)
python3 -I -B experiments/census/five_class_local_step/l12_step3.py > "$T/l12" && cmp "$T/l12" experiments/census/five_class_local_step/l12_step3.txt && test "$(grep -c 'only the two degenerate tuples survive' "$T/l12")" = 3   # about 17 s; exits 1 on a mismatch
python3 -I -B experiments/census/five_class_local_step/l12_step3.py selftest > "$T/l12s" && cmp "$T/l12s" experiments/census/five_class_local_step/l12_selftest.txt   # about 2 min; exits 1 on a missed point or a kept mutation
```

`l12_step3.py` sha256 79497251fff76cef359fe35b97222832cc5d6bef1fa1dbe565eb5cdfa3b0186b. Its output is deterministic:
two runs compared equal with cmp.

## Status

- The surviving tuples of the five-class step 3 at (719,161), (991,263) and (809,409) are **computed (exact)** by one
  more program written from the prose (the chain lists five others).
- They agree with the existing program prime by prime.
- This is the local step only. The steps of the chain after it are not touched here.
