# review_fixes_r12_r13: round 14's fixes to rounds 12–13b (run 16)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `NOTES.md`: a one-line patch of `seven_cyclotomic/update_residual.normal_form` (z41's F1: the third sign of a
2a support; `normal_form.patch`, `check_normal_form.py`) and errata for reviews z41, z47, z48, written from the
conductor's summaries (the session had not seen the reviews).

**Status.** Not applied. Review z51: the patch is right but superseded — the tree already has z41's fix R14 in another
form, equal to the patch and to round 13b's `elim7.normal_form` on 428 of 428 patterns (`patch --dry-run` fails), and the
conductor reran `update_residual.py` after R14 (residual byte-identical); errata 3, 4, 5 and 7 are already in the tree;
erratum 6's sentence on (HC2) is outdated (now rerun to `10⁹`, `experiments/seven_squares/fixed_cofactor_sweeps_extended/`). Kept as a record.

**Tier.** D.
