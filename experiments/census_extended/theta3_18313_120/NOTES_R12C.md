> **Reading order (run 13): read `NOTES.md` of this folder (its conductor's note) and the review
> (`reviews/review_z21.md`) first; this file is committed unchanged apart from this line.**

# Round 12, priority C: (18313,120) and its partner (18433,18193)

Written by an AI model (Claude, long-running session); not read by a person. **Experiment, not counted; tier D.**
Nothing here changes the census, and no census closure is claimed.

This folder is `../fisher_pairings_rank_one_rows/` with the changes listed under "Changes to t11", plus one new script. The
conductor's own files are not edited; the conductor can take the changes as a patch (`t11_r12.patch`).

## Result

On E+ of (18313,120) (dm_pari's Sig+, the I5/t11 model):

1. **rank ≤ 1, by Fisher's Θ'₃**: conditional on Fisher's Lemma 2.2 and Θ'₃ as t11 implements them (panel P1: holds,
   with gaps). See `t11_theta_Sigp_18313_120.txt`.
   - rank_indep's exact descent leaves a type-A shape:
     - E side: S'_2 = ⟨known (dim 2), 2, 4300728497⟩;
     - E′ side: all known (dim 1);
     - so the exact bound is 3.
   - Θ'₃ is alternating on S'_3 = S'_2 with the known classes in its kernel, so one value decides it.
   - **Θ'₃(2, 4300728497) = −1**, by two lifts:
     - y = 2: the V pair over ℚ(√2), with terms −1 exactly at 41, 73 and 110533;
     - y = 2·b0: the U pair over ℚ(√2), with a term −1 exactly at 110533.
   - The controls hold: Θ'₃(y, y) = 0, and the known classes pair to 0.
   - So S'_4 = known (dim 2), S_4 = S_3 (dim 1), and Lemma 2.2 gives rank ≤ 2 + 1 − 2 = 1.
2. **rank ≥ 1**: G = (26146446641273385766451713, 12384931011085265042093496634223655360) on the minimal model has
   6.595559 ≤ ĥ(G) ≤ 6.612273, an exact enclosure. PARI found G (a hint).
3. **Demjanenko–Manin in exact arithmetic, given rank 1** (`close_18313_exact.txt`):
   - the minimal model is checked to be sigma_exact.model(18313, 120, +2) with u = 1, r = −25157805421710684971511073;
   - every point of infinite order has ĥ ≥ 1/50, from g4k_exact.lower_height:
     - minimal at the 17 bad primes, m = 12;
     - the Cremona–Prickett–Siksek bound B∞ < 5.8392;
     - an exhaustive search of x = a/e² with |a|, e² ≤ 6119;
   - index bound K = 18;
   - G is saturated at every prime ≤ 18;
   - amax = 52, with 108 candidates. No t with F0, F8, GL, GU all square is non-degenerate.
   - The partner (18433,18193) closes with it (I8's pairing of a ratio and its partner).

**Status: conditional on Fisher's Lemma 2.2 / Θ'₃ as t11 implements them; everything else here is computed (exact).**
Run 11 said "conditional on a rank being 1, on PARI's saturation at primes ≤ 1000 and on floating-point heights".
What remains of that is the first part only, and that part now rests on Θ'₃, not on ellrank. The bound 1 is not
"proved".

What would make it unconditional: a machine-checked or refereed Θ'₃ (the same gap as every t11 bound), or a second
route to rank 1 that needs no Sha argument. No curve of the isogeny class has full rational 2-torsion, so H7's step
does not apply. Not tried: a 4-descent over ℚ(i).

All three "neither" ratios of I8 lie in the 484 residue classes of the census, so they are already excluded for a magic
square at tier A. This closure adds nothing to the census.

## Changes to t11 (`t11_r12.patch`)

- `t11_lib.py`: one CURVES entry, Sig+(18313,120), with I5's minimal model.
- `t11_theta.py`: `plan_18313`, the two-lift Θ'₃ computation above with its controls.
- `t11_hints.json`: two conic-point hints, 'Sig+(18313,120)#2|E|V' and 'Sig+(18313,120)#2b0|E'. The finders found
  them (PARI, explore/try_find.py), and t11_theta.py re-checks every one.
- `explore/explore_models.py`, a fix for the conductor: its REPO path was one level short (`'..', '..'` from
  `explore/` reaches `experiments/`), so `sd_pari` did not import. Now `'..', '..', '..'`.
- `explore/`: the level-3 records and logs of the finder runs (`l3_Sigp_18313_120_E_*.json`,
  `explore_rank_Sig+_18313_120.json`, `*.log`). Nothing rests on them.

## PARI versions

- PARI 2.19.1 (cypari2): t11_theta.py on Sig+(18313,120) and close_18313_exact.py, with their outputs.
- PARI 2.17.2 (cypari2 venv): both re-run without `--write` and print `# matches` (42 s and 9 s). CI's 2.17.4 was not available here.
- PARI is used only as a finder: the minimal model, the point G, the conic points, the level-3 lifts, and the
  factorisations, which are checked.

## Proposed CI lines (times on the 4-core machine, load about 5)

```
python3 -I experiments/census_extended/theta3_18313_120/t11_theta.py "Sig+(18313,120)"     # about 31 s
python3 -I experiments/census_extended/theta3_18313_120/close_18313_exact.py               # about 9 s
python3 -I experiments/census_extended/theta3_18313_120/close_18313_exact.py --negative    # about 35 s (2G, 3G, 5G, a point off the curve)
```

If the conductor applies the patch to conductor-t11 instead, the first line becomes
`experiments/census_extended/fisher_pairings_rank_one_rows/t11_theta.py "Sig+(18313,120)"`, and close_18313_exact.py moves with it unchanged.
