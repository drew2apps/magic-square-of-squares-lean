# Controls for the genus-one certificate

These are runs of `line_cert.py` that must **not** certify. They test that the program fails when the input is
wrong or the line is outside the hypotheses of the proof. None of them is a step of the proof.

| file | line and option | what is changed | expected | result |
|---|---|---|---|---|
| `7_3_--drop_alpha_0.json` | y = 7x + 3, `--drop alpha=0` | the special point on alpha = 0 is treated as non-special | FAIL | FAIL (26889 < 27184) |
| `7_3_--drop_x+y_0.json` | y = 7x + 3, `--drop x+y=0` | the special point on x + y = 0 is treated as non-special | FAIL | FAIL (24619 < 27184) |
| `7_3_--perturb.json` | y = 7x + 3, `--perturb` | one tensor coefficient changed | FAIL | FAIL (22957 < 23244) |
| `m1_0_--force.json` | y = -x, `--force` | slope -1: the line is the special line x + y = 0 | FAIL | FAIL (a minor combination vanishes on the line) |
| `1_0_--force.json` | y = x, `--force` | slope 1: the line is the special line alpha = 0 | FAIL | FAIL (a resultant vanishes mod p) |
| `3_0_--force.json` | y = 3x, `--force` | through the triple point (0, 0), where special points coincide | FAIL | FAIL (28074 < 28154) |
| `m1_1_--force.json` | y = -x + 1, `--force` | slope -1: parallel to the special lines x + y = const, through a point of two special lines | FAIL | FAIL (28006 < 28110) |
| `planted_7_3.txt` | y = 7x + 3 | a conic planted in the rank locus (`controls_planted.py`) | FAIL at the conic | non-special part of the gcd has degree 18, exactly at the two points of the conic on the line; the null run certifies |

The three logs are successive runs of the same controls, kept as the record:

- `controls_run1.txt`: the first run. The three `--force` lines through special points ended with an unhandled
  `ZeroDivisionError`, because coinciding special points were not handled. Superseded.
- `controls_run2.txt`: after the crash was fixed. On the forced lines y = 3x and y = -x + 1 two special points
  coincide, and each was counted separately, so the sum of the lower bounds exceeded the upper bound and the
  program reported `VERDICT: ERROR (lower bound exceeds the mod-p upper bound: a bug)`. Superseded.
- `controls_run3.txt`: the record. Coinciding special points are merged and the best single bound is used
  (`line_cert.py`, the comment "distinct points only"), and both lines FAIL, as they must.

Runs 1 and 2 concern only lines outside general position, which the proof never uses: every line of the pencil list
passes `line_cert.general_position`, and on such a line all special points are distinct.
