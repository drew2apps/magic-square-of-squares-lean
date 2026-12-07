Written with Claude (an AI model) for this project (agent i21, run 21, release 0.8.4).

# `ref20a_singular/`: 7 of g1c's 39 quintic classes settled without Magma (REF20A's programs)

**Tier D (computed / experimental)** (`LEDGER.md`, "Tiers"). Not counted; nothing here is in Lean; no person has read
any of it. Every program here was written by REF20A, the separate AI review of run 20 ([review_ref20a.md](../../../../reviews/review_ref20a.md)),
during its review, except `i21_singular_control.py` and this README (i21). No other agent has reviewed REF20A's own
programs.

## What this folder settles

G1-Q5 (`../G1C.md` §3.4, `LEDGER.md` section "Genus 1 (run 20)"): no curve of geometric genus 1 on `Ṽ` lies over a
plane quintic. Its 48 odd-point configuration classes are `../lowdeg/configs_d5all_v3.json` ("v3"); 39 of them are
g1c's (`../lowdeg/configs_d5all_v2.json`, "v2"), the other 9 REFG1B's. Until this folder, g1c's 39 rested on Magma alone
(one generator, `../lowdeg/magma/`). REF20A found, late in its run, that **7 of the 39** can be settled without Magma:

| v3 | g1c's v2 | how | REF20A (cap 60 s) | i21 rerun (cap 120 s, 3 Dec 2026) |
|---|---|---|---|---|
| #4 | 4 | Singular, REF20A's own encoding (`b_myenc.py`); also g1f's encoding (`b_singular48.py`) | UNIT 9.6 s; UNIT 0.4 s | UNIT 16.0 s; UNIT 0.4 s |
| #5 | 5 | Singular, own encoding | UNIT 3.7 s (g1f's encoding: TIMEOUT) | UNIT 3.0 s |
| #8 | 8 | Singular, both encodings | UNIT 0.4 s; UNIT 0.1 s | UNIT 0.3 s; UNIT 0.1 s |
| #16 | 13 | Singular, both encodings | UNIT 0.3 s; UNIT 0.5 s | UNIT 0.2 s; UNIT 0.4 s |
| #30 | 21 | Singular, own encoding | UNIT 12.2 s (g1f's encoding: TIMEOUT) | UNIT 11.6 s |
| #44 | 35 | the order count (below) | impossible | impossible |
| #47 | 38 | the order count (below) | impossible | impossible |

(The map v3 → v2 / REFG1B's 9 is `v3map.json`, by REF20A's own D4-canonical key, `b_v2map.py`.) The other **32 of
g1c's 39 classes still rest on Magma alone**: Singular did not finish within 60 s on them in either encoding (REF20A;
600 s on v3 #1 and #2, `b_myenc_long.txt`), and a TIMEOUT says nothing. REFG1B's 9 classes were already settled by
Magma and SymPy (`../lowdeg/refg1b_m9/`, `../lowdeg/magma_g1f/`); six of them (v3 #9, #15, #20, #22, #24, #28) are also
UNIT in Singular in both encodings (REF20A; rerun by i21, same verdicts).

**What UNIT means.** Each class gives a system of polynomial equations over ℚ whose solutions over `ℚ̄` would include
every genus-1 curve of that class (the conditions are necessary: derived vanishing orders at the four odd points,
the quotient by them a constant times a square, the image of each odd point the special point, a normalisation, and a
Rabinowitsch variable for the non-degeneracy conditions; `b_myenc.py`'s header). Singular (passagemath's binary)
computes a standard basis over ℚ (`ring r = 0, …, dp; std(I)`) and prints whether `1` reduces to 0; UNIT means the
ideal is the unit ideal, so the system has no solution and the class has no curve. What must be trusted: Singular's
`std` over ℚ, that the conditions are necessary (REF20A's proof of the derived orders,
[review_ref20a.md](../../../../reviews/review_ref20a.md), log 02:33 UTC and claim B2; `b_myenc.py` is REF20A's own
encoding, independent of g1c's and g1f's generators, and checked only by its own controls), and the configuration list
(`b_enum.py`: REF20A's own enumeration gives the same 48 classes; `b_enum.txt`).

**The order count (v3 #44, #47 = g1c's v2 35, 38).** In both configurations all four odd points map to special points
on the centre line `E = 0` (the line of the centre cell `(0, 0)`, whose form is `f₍₀,₀₎ = E`): (0:1:−1), (0:0:1),
(0:1:1), (0:1:0). At one of them (type T, all three lines through it odd) the centre line is odd, so `E` vanishes there
to order ≥ 1; at the other three (type T2, two lines odd) the centre line is even and passes through the image, so `E`
vanishes there to even positive order, ≥ 2. So the binary quintic `E` on `Γ̃ = ℙ¹` has at least `1 + 2 + 2 + 2 = 7 > 5`
zeros, hence `E ≡ 0` and the image lies on the line `E = 0`, not on an irreducible plane quintic. No computation is
needed beyond reading the configuration (`b_myenc.py` and `b_singular48.py` print "derived orders > 5: impossible";
`v3 #44: over 5: {(0, 0): [1, 2, 2, 2]}`, `#47: [2, 1, 2, 2]`, checked by i21). This is REF20A's argument (its log,
04:22 UTC), a written argument by an AI model.

## Files

| file | what | by |
|---|---|---|
| `b_enum.py`, `b_enum.txt` | REF20A's own enumeration of the quintic (48) and quartic (21) classes, compared with g1f's v3, g1c's v2 and REFG1B's 9 | REF20A |
| `b_v2map.py`, `v3map.json` | v3 index → g1c's v2 index or REFG1B's m9 index | REF20A |
| `b_myenc.py`, `b_myenc.txt`, `b_myenc_long.txt` | REF20A's own encoding of the 48 systems, exact linear pre-solve (SymPy), Singular with a time cap; its output on all 48 (cap 60 s) and on v3 #1, #2 (cap 600 s) | REF20A |
| `b_myenc_test.py` | its equation-level controls at g1f's control point: positive 0 of 47 equations nonzero, negatives 26 and 10 | REF20A |
| `b_singular48.py`, `b_singular48.txt` | Singular on g1f's encoding (`../lowdeg/prop/gen_prop.py`) for the 48 classes, cap 60 s; its control (a configuration with a solution) timed out | REF20A |
| `i21_singular_control.py`, `i21_singular_control.txt` | controls of the whole pipeline of `b_myenc.py` that REF20A's runs lack: g1f's control configuration with its known solution substituted for all but two unknowns must be PROPER (twice), with one coefficient changed or `lam = 2` UNIT (twice); all four as expected | i21 |
| `i21_rerun_b_myenc.txt`, `i21_rerun_b_singular48.txt` | i21's reruns (cap 120 s) on the classes above | i21 (REF20A's scripts) |
| `sing_inputs.sha256` | sha256 of the 20 Singular inputs of the UNIT classes (11 + 9); i21's regenerated inputs are byte-identical to REF20A's | i21 |

The scripts are REF20A's (from its scratch folder, git head `01f34d8`, 2 December 2026), changed by i21 only where
they named folders outside the repository (each such line marked `# i21`): they read `../lowdeg/` (g1f's
`configs_d5all_v3.json`, `magma_g1f/`, `prop/gen_prop.py`, REFG1B's `refg1b_m9/`, and g1c's `configs_d5all_v2.json`,
each byte-identical to the file REF20A read), find Singular as `../lowdeg/prop/run_sing.py` does (`$SINGULAR`, `PATH`,
then passagemath's path), and write their Singular inputs to `$SING_OUT` or a temporary folder, not into the tree.
Not copied: REF20A's other scripts (`a_check.py`, `z_numeric.py`, `c_check.py`, `m2_monodromy.py`, transcript checks),
which bear on other claims of its review, and the Singular inputs themselves (regenerated, sha256 above; 12 MB + 7 MB).

## How to run (from the repository root; Python 3.13 with SymPy; passagemath for Singular)

(`-B`: no `__pycache__/` in the tree. `b_v2map.py` rewrites `v3map.json` in the tree; `git diff` then shows whether it changed.)

    python3 -I -B experiments/curves_on_the_surface/genus1_bound/ref20a_singular/b_enum.py | diff - experiments/curves_on_the_surface/genus1_bound/ref20a_singular/b_enum.txt   # 10 s
    python3 -I -B experiments/curves_on_the_surface/genus1_bound/ref20a_singular/b_v2map.py > /dev/null && git diff --exit-code experiments/curves_on_the_surface/genus1_bound/ref20a_singular/v3map.json   # 13 s
    python3 -I -B experiments/curves_on_the_surface/genus1_bound/ref20a_singular/b_myenc_test.py          # 22 s; controls 0 / 26 / 10
    SING_OUT=$(mktemp -d) python3 -I -B experiments/curves_on_the_surface/genus1_bound/ref20a_singular/b_myenc.py 120 4,5,8,16,30,44,47,9,15,20,22,24,28   # about 2 min
    SING_OUT=$(mktemp -d) python3 -I -B experiments/curves_on_the_surface/genus1_bound/ref20a_singular/b_singular48.py 120 4,8,16,44,47,9,15,20,22,24,28   # about 1.5 min
    SING_OUT=$(mktemp -d) python3 -I -B experiments/curves_on_the_surface/genus1_bound/ref20a_singular/i21_singular_control.py 120   # 31 s; "controls: all as expected"

The verdict lines of the two Singular runs equal those of `b_myenc.txt` and `b_singular48.txt` for these classes (the
times differ); with `SING_OUT=D`, `cd D && sha256sum v3_*.sing` gives the lines of `sing_inputs.sha256` (prefix `myenc/`
for `b_myenc.py`, `sing48/` for `b_singular48.py`). i21 ran every line above on 3 December 2026 (container: Python
3.13, SymPy, passagemath's Singular) with these results. `b_myenc.py CAP all` reruns all 48 classes (REF20A's run at 60 s took about
50 minutes, mostly TIMEOUTs; not rerun by i21).

## Not done

- 32 of g1c's 39 quintic classes have no check by a program other than Magma.
- No person has read `b_myenc.py`'s encoding or REF20A's proof that its conditions are necessary; no separate review has
  read REF20A's programs (REF20A wrote them as a reviewer). The controls show that the pipeline answers PROPER for a
  system with a solution and UNIT for perturbed ones at one configuration; they do not show that the encoding is right
  for every class.
- Singular is trusted as a program (as Magma is for the other 32).
