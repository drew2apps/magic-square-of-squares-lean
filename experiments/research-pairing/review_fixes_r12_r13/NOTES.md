Written by an AI model, not read by a person.

# Fixes to rounds 12, 13 and 13b after the reviews z41 and z47 (round 14, 29 November 2026)

Tier D. The delivered folders are not edited here; this folder holds the corrections as a patch and as errata, for
the conductor to apply. Nothing was committed, pushed, posted or sent. No census count changes. The review texts
themselves were not available to this session (only the conductor's summaries in the round-13 addendum and the
round-14 prompt), so each item says how the finding was read.

## 1. z41 F1: the third sign of a 2a support (code fix)

`seven_cyclotomic/update_residual.py`, function `normal_form`, returned the signs `(1, ea*eb, 1)` for shape 2a. The
inequalities of 7C-A and 7C-B do not depend on the third sign; the pinch relation 7C-P does. Fix: `(1, ea*eb, ea*ec)`
(`normal_form.patch`, one line; apply with `git apply` from the repository root). The list lines of shape 2a are
`(k, −l) (k, l) (m, −n′)` with signs `(ea, eb, ec)`; conjugating `σ` gives the lines `(k, l), (k, −l), (m, n′)` with the same
signs, and division by `ea` gives the stated triple.

`check_normal_form.py` (under 1 s; `# matches`): on the 428 sign patterns of the 107 non-side supports of the round-10
list the patched function agrees with `seven_goal_eliminations/elim7.normal_form` (written independently in round
13b) on 428 of 428; the round-12 function differs on 106 (all of shape 2a with normalised third sign −1).

Effect, as already reported: round 13b solved the pinch systems with the true signs (`seven_goal_eliminations/
repro_round12.py`, 42 s) and all close; the conductor reports the same from z41's own engine and from z47
("86 → 54 reproduced one-to-one"). **Not done here:** the patched `update_residual.py` was not re-run end to end
(its outputs `residual_k6_l6_round12.txt` and `closed_round12.txt` are superseded by the round-13b list).

## 2. z41 F2: two supports left open without a log line (no code fix; superseded)

`(3,−5),(3,5),(2,−4)` and `(5,−3),(5,3),(4,−2)` have a cofactor bound of 44, above round 12's cap of 40, and were left
open silently. They are closed in round 13b (`closed_round13b.txt`); the conductor reports them among the 32. A
script that skips a case because of a cap must log it: the round-13b engine does (`run_elim.txt`, "undecided: 0").

## 3. z41: two wrong sentences in SEVEN_CYCLO.md (errata)

- §5, "`j, h ∈ {1, 2}`": false. Two cones of the `(6,6)` supports have `(j, h) = (3, 1)` and `(1, 3)`.
- 7C-Q2, "`z = i` gives `T = 3`": needs `k + m` odd.
- The corollary "no `p²q⁴`, `p⁴q²`, `p³q³`" is a computed statement, conditional on the sweep (HC2) and on PARI; with F1
  its proof in round 12 was incomplete for 10 sign patterns in 8 pinch supports and is completed by item 1.

## 4. z47: 7G-W (b), the sign in the passage to the second prime (erratum, as this session reads the finding)

`seven_goal_cones/CONES.md`, proof of 7G-W (b), reads: "At `q` replace line 2 by its conjugate (`x₂ → −x₂`, `y₂`
unchanged), which turns `T₀` into `T₂`". As written this does not turn `T₀` into `T₂ = T₀ − 2Y₂`. Corrected sentence:
"At `q` replace line 2 by its conjugate **and change its sign `e₂`**: then `X₂ = e₂x₂` is unchanged, so the relation
`I = 0` is the same, and `Y₂ = e₂y₂` changes sign, which turns `T₀` into `T₂`; repeat the argument with `e₂` replaced by
`−e₂`." The statement of (b) (`S_q = T₂`) and the planted test (`web_planted.py`) are not affected. The conductor's
summary says only "flip line 2's sign"; if z47 meant something else, this item is wrong and should be replaced.

## 5. z47: the number of planted solutions (erratum in the notes, not in the files)

`ROUND13B_NOTES_2026-11-28.md` says "146 planted solutions (none excluded)". The control file
`seven_goal_eliminations/elim_control.txt` has 20 + 15 + 15 + 48 + 48 + 48 = **194** planted solutions, none
excluded; 146 counted only part of them. The notes are wrong, the file is right.

## 6. z47: status words (errata)

- 7G-N (the four negative results on cones) are argued remarks, not theorems.
- 7G-B5 is conditional on Yu's theorem as quoted from a secondary source; the constant was not checked against Yu's paper.
- The 32 closures of round 13b depend on (HC2) (17 of them directly), rerun to 10⁹ by L8 and review z51
  (byte-identical).

## 7. z48: the expected count for the τ± sieve (erratum)

`weak_form_tau/LG.md` §11 and the round-13b notes give 1.18 expected survivors of the table primes for `m ≤ 3·10⁸`;
z48 computes 1.22. The observed count (1) and the conclusion are unchanged. z48 also reports that the three rules
this session listed as "tested" or did not list (`p² | Q₁, Q₂`; `13 | Q₁`; `13 ‖ m² + n²`) are proved by exact finite
decisions, so the statement "no ratio with `m ≤ 3·10⁸` passes every prime" needs only LL-2, LL-5, LL-7.

## Files

| file | what |
|---|---|
| `normal_form.patch` | the one-line fix of item 1 |
| `check_normal_form.py`, `.txt` | the check of item 1 (428 of 428; `# matches`) |
