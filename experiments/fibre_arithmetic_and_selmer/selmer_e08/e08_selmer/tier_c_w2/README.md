Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# `E_08`'s 2-Selmer group as the kernel of an explicit matrix, written proof (tier C since 0.9.0)

**Statement** (`PROOF.md`, Lemmas 1–8 and Theorem 1): for every coprime opposite-parity ratio, the 2-Selmer group of
`E_08` (`y² = x(x − a²)(x − b²)`) is the kernel of an explicit `𝔽₂`-matrix `M` of Legendre symbols in the unknowns
`β, γ′, x_q, z_p, y_s`, so `dim Sel₂ = N − rank M` (the rule of `../E08_SELMER_NOTE.md` §3), with the local image at
every place proved (real place; 2 when `v₂(mn) = 1` and when `4 | mn`; odd `p | mn`; `q | b`; `p | a` with `p ≡ 1` and
`≡ 3 (mod 4)`; good primes).

**Tier:** C (a written proof, a second exact program, the separate AI review r2 and a separate pass confirming its
fixes), **passed by 0.9.0's hostile review REV09-T, a separate AI review** ([`review_rev09t.md`](../../../../../reviews/review_rev09t.md): all seven promotions hold). Row "`E_08`'s 2-Selmer group is the kernel of an explicit `𝔽₂`-matrix of Legendre symbols" of
`LEDGER.md`, section "Tier promotions of 0.9.0"; it replaces the matrix part of the row "Selmer sessions".

## What is here

Copied unedited from the tier-promotion bundle of 5 December 2026 (writer w2, its folder `w2/e08_selmer_rule/`):
`PROOF.md`; the programs `rule.py` (Theorem 1 and the predicted local images), `descent2.py` (a generic certified
2-descent: local images from explicit `ℚ_v`-points and the size of `E(ℚ_v)/2E(ℚ_v)`, using no lemma of `PROOF.md`),
`compare_selmer.py`, `identities.py`, `selftest_descent.py` and the helper `arith.py` (Python 3.13 standard library,
exact arithmetic; written from `PROOF.md`, not from `selm.py` or the `.gp` files, whose committed outputs only are
read); their outputs; `RUNLOG.txt`; `SHA256SUMS`. Also the writer's `ITEM_REPORT.md` and `FIXES.md` (of `w2/`): they
cover this item and the root numbers (`../../parity_barrier/tier_c_w2/`, where identical copies are; `arith.py` and
`identities.py` are byte-identical there too).

- `SHA256SUMS`: the writer's file is its first 11 lines (that file had sha256
  `a7f7f409b7a6d883ec2947d392be1fce54e551a5a6ed5a4155e8b175ebb8dbd1`); the integrator appended 2 lines, for
  `ITEM_REPORT.md` and `FIXES.md`. This README is not listed. `sha256sum -c SHA256SUMS` passes.
- The files name the paths of release 0.8.5 (`experiments/selmer_e08/` is now
  `experiments/fibre_arithmetic_and_selmer/selmer_e08/`): read them with `history/MOVED_IN_0.9.0.md`.
- PARI: the writer did not run PARI; review r2 ran PARI/GP 2.19.1: `ellrank` on the PARI-built Jacobian equals the
  rule on 7,442 ratios, 0 mismatches (`PROOF.md` §5a, the reviewer's data; its programs and outputs in
  `reviews/tier_promotions_0.9.0/r2/`).
- The "560 ratios" of `../E08_SELMER_NOTE.md` §3 are 500 + 60 (`PROOF.md` §6): the 500 of `../val2_pari.out` and the 60
  family members of `../fam_pari.out` (where PARI's `dim Sel₂ = 2` is the family's prediction). Corrected in 0.9.0 in
  `../E08_SELMER_NOTE.md` §3, the folder README `../../README.md` and `LEDGER.md`'s row "Selmer sessions".
- Review trail: `reviews/tier_promotions_0.9.0/r2/` (review r2: both items hold; gaps of wording only) and
  `reviews/tier_promotions_0.9.0/CONFIRM.md` (every gap addressed).

## Rerun

From this folder, Python 3.13 (the programs put their own folder on `sys.path`, so `-I` works):

    python3 -I -B identities.py | cmp - identities.out                    # 0.05 s
    python3 -I -B selftest_descent.py | cmp - selftest_descent.out        # 0.06 s
    python3 -I -B compare_selmer.py .. 300 | sed 's/; [0-9.]* s$//' | diff - <(sed 's/; [0-9.]* s$//' compare_selmer.out)   # 1.5-2 min
    sha256sum -c SHA256SUMS

`compare_selmer.py`'s first argument is the folder `e08_selmer/` (it reads `val2_pari.out`, `fam_pari.out`,
`xchk/r560.out`, `xchk/all560.txt` there), the second the bound `m ≤ 300` of the exhaustive part; its output's lines
end with their times. Rerun at integration (0.9.0), on a fresh clone: all three equal (modulo the times), exit 0;
`compare_selmer.py` took 94 s.

## Rests on (tier E)

(T1) injectivity of the descent map (Silverman, AEC X.1.4); (T2) `Sel₂` and `dim Sel₂ = r + 2 + dim Ш[2]` (AEC X.4);
(T3) `|E(ℚ_v)/2E(ℚ_v)| = 2, 4, 8` at ∞, odd `p`, 2; (T4) Hensel for squares (Serre II.3.3); (T5), for `E_08 ≅ L` only,
the Jacobian of `y² = quartic` is `y² = x³ − 27Ix − 27J` (Cremona 2001; An et al. 2001). All stated from memory, not
re-read.
