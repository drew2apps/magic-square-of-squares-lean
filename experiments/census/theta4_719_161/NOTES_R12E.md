> **Reading order (run 13): read `NOTES.md` of this folder and the review (`reviews/review_z18.md`) first; this
> file is committed unchanged apart from this line and the integrator's note of run 15 under "PARI versions".**

# Round 12b, priority E: Fisher's pairings on the three 2-isogenies of the curve of (440,279) / (719,161)

Written by an AI model (Claude, long-running session); not read by a person. **Experiment, not counted; tier D.**
Nothing here changes the census, and no census closure or "first" is claimed.

The curve is E: y² = x(x + 161²)(x − 719²), with roots −25921, 0 and 516961 (`scripts/census/second_descent/rank0_ct.txt`).

## Result

Each 2-isogeny is φ: E → E_T = E/⟨T⟩. rank_indep runs on E_T, because it refuses E itself (a² − 4b is a square there).
Its "E′ side" is E again: x ↦ 4x, checked.

| isogeny | after the descents (rank_indep, exact) | Θ₂ | Θ₃ | Θ₄ | bound |
|---|---|---|---|---|---|
| φ1, T = (−25921, 0) | open: −719 (E side), 521 (E′ side); 2 | 0 (both ways, 2 lifts each) | 0 (one open class each side, alternating) | **Θ₄(521, −719) ≠ 0**: 3 level-4 lifts (of 521 and of 1042), each with K5 | **0** |
| φ2, T = (0, 0) | open: 521 (E side), −719 (E′ side); 2 | 0 (both ways, 2 lifts each) | 0 (as φ1) | **Θ₄(719, 521) ≠ 0**: 2 level-4 lifts (two level-3 lifts of 719, ξ = 1 and ξ = −1), each with K5 | **0** |
| φ3, T = (516961, 0) | E side trivial; E′ side ⟨521, 719⟩ over the known ⟨−1, 2⟩; 2 | 0 (the E side is trivial) | **Θ₃(521, 719) = 0**: 4 computations (two lifts × the U and V pushouts) | 0 (pairs with the trivial side) | **2** |

So **rank E ≤ 0, twice, by φ1 and by φ2 independently**: Lemma 2.2 gives 1 + 1 − 2 = 0, since Θ₄ ≠ 0 leaves only
the known torsion class on each side. All the curves of the isogeny class have the same rank.

- **Status: conditional on Fisher's Thm 2.1, Thm 3.1 and Lemma 2.2, and on the pushout construction (Lemma 7.1), as
  t11 and rank_fisher_theta4_gen implement them.** review_y5 judged rank_fisher_theta4_gen "holds with gaps".
- Everything else is computed (exact): the descents, the hint checks, the identities (I1)–(I4), and the local points
  at R and at every prime of S (p-adic precision asserted). Outside S the good-reduction argument is written in
  rank_fisher_theta4, not checked here.
- With L(E,1) > 0, this would give a second route to rank 0 that does not use Magma. It would also be one that does not
  use L(E,1), modularity or Kolyvagin. It is not "proved": it carries the same gap as every t11 bound.

**φ3 stops at 2 through level 4.**
- Θ₃ = 0 there, and Θ₄ pairs with the trivial side, so it is 0.
- The next level that could act is Fisher's Θ₅ on the E′ side. The pipeline does not compute it.
- So φ3 gives no bound below 2 with this pipeline.

## Controls (all in `e_theta.txt`)

- **Θ₂:** both directions, two checked level-2 lifts each; the same values.
- **Θ₃ (φ3):**
  - Θ₃(y, y) = 0;
  - the known classes −1 and 2 pair to 0;
  - the U and V pushouts give the same row;
  - Θ₃(521, 719) = Θ₃(719, 521).
- **Θ₄:**
  - K2: the known class of the paired side pairs to 0;
  - K5: another g0 gives the same value;
  - the value is the same on every level-4 lift with found local points, across different level-3 lifts and across
    the classes x and x·(known): 521 and 1042; −719 and 719 paired.
- **Negative tests** (`e_theta_negative.txt`), 7 of 7 refused:
  - a wrong isogenous curve;
  - a lift of a class outside the Selmer group;
  - a paired class outside it;
  - a pushout conic point moved off its cone;
  - a forged level-4 twist;
  - a Θ₃ class outside the Selmer group;
  - a missing hint.
- **Not done here:** the positive control of rank_fisher_theta4_gen on (72,65). It is in the repository's own CI and
  is the same code.

## Where the pipeline did not go, and why

- **Lifts on the E side fail.** On each E_T the E side's quartics break rank_fisher5's hypothesis (19), "a pair of
  singular quadrics splits: not the case treated", so classes there cannot be lifted to level 3.
  - Every level-3 and level-4 lift is therefore on the E′ side. There, the torsors are those of E, with full 2-torsion,
    and (19) holds.
  - So Θ₄ is computed one way only. rank_fisher_theta4_gen's E-side branch is untested in any case.
- **Some level-4 twists give no local point.** The sampler proposes level-4 twists Ξ for which c4_points finds no
  local point at one prime: 719 for φ1; 5, 137 or 521 for φ2.
  - Those Ξ are reported as "not used" and nothing rests on them.
  - For the lift −719 on φ2, no Ξ of either ξ had found points, so the two φ2 lifts are both lifts of 719.
- **Q(i)-specific code is not reached.** rank_fisher's pin_images assumes a² − 4b = −square. It is not reached: every
  local image is decided by rank_indep at every bad prime (2, 7, 23, 521, 719) on all three curves.
- **No PARI choice reaches the result.**
  - Conic points: from `e_ri_hints.json` (rank_indep's conics) and `e_hints.json` (the pushout cones), each re-checked.
    The checked run refuses a missing hint rather than calling qfsolve.
  - The finders that made them are `explore_common.py` (qfsolve, with a second point where qfsolve's has N = 0) and
    `explore/find_e.py` (t11_lib.find_conic).

## Files

- `e_theta.py`: the checked computation; `--write`, `--negative`.
- `e_theta.txt` and `e_theta_negative.txt`: its committed outputs.
- `e_hints.json` and `e_ri_hints.json`: the hints.
- `explore_common.py`: finder code.
- `explore/`: the exploration scripts, the level-3 records and the finder logs. Nothing rests on them.
- Imports, unchanged: `experiments/census_extended/fisher_pairings_rank_one_rows` (t11_lib, t11_theta) and `scripts/census/g1_full`.

## PARI versions and times

- PARI 2.19.1 (cypari2): wrote the outputs. Run: 49–61 s; `--negative`: 3–4 s.
- PARI 2.17.2 (cypari2 venv): both re-run without `--write` and print `# matches` (61 s and 4 s).
- The machine: 4 cores, shared with the three I8 workers (load about 4).

> **Integrator's note (run 15; I15a, an AI model; not read by a person).** The outputs are pinned to PARI 2.17.4,
> the version of CI (`cypari2==2.2.9`, `REPRODUCE.md` §2); the session's lines above say they were written under
> 2.19.1. Under PARI 2.19.1 the second-twist control of this folder differs (reported by an outside reviewer; not
> reproduced here). CI's run is the reference.

Proposed CI lines (with `hm`):

```
python3 -I experiments/census/theta4_719_161/e_theta.py               # about 60 s
python3 -I experiments/census/theta4_719_161/e_theta.py --negative    # about 4 s
```
