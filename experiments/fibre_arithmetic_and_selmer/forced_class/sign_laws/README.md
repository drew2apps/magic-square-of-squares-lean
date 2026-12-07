Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1, from research rounds r30, r31 and r32. Not checked by a person.

# `sign_laws/`: more sign laws for the forced class

Tier C since the owner's decision of 7 December 2026 (written proofs checked by separate AI reviews: Theorem B′ without hypothesis, Theorem OP, Lemma F1, Theorem R), except Theorem S, an outline, tier D. Round 31 and round 32 assumed rounds 27–30 true, as their instructions
said. The separate AI review **REV-L** ([reviews/review_revl.md](../../../../reviews/review_revl.md); its programs in
[reviews/checks/revl/](../../../../reviews/checks/revl/README.md)) found that Lemma A′ (so Theorem B′ without hypothesis),
Theorem OP (O1–O4), Lemma F1, Theorem R, Lemma H and Proposition R3 hold, with wording gaps in Theorem OP; that Theorem S
is an outline; and that `⟨c, s_δ⟩·(2/δ)₄` was constant in `d` on 8 values of `d`. Its replacement texts are applied in
LAWS.md, O4.md and R2.md, each marked "[REV-L item k, applied by INT31]". REV-P also read Theorem OP in full (holds).
REV-B reviewed Theorem B′ as a conditional statement only.

| Result | File | Status (the round's own word) |
|---|---|---|
| **Theorem B′ without hypothesis** (Lemma A′: (E1) and (E2) imply `s0 ∈ Sel²(E′)`), so outside F: `⟨c, s0⟩ = (−1)^{s/4 + Σ_{p≡5(8)} v_p(N)/2}`, and −1 excludes both members of the partner class | [LAWS.md](LAWS.md) §1 | proved (r31) |
| **Theorem OP** for the opposite-parity member, `⟨c, s0′⟩ = (−1)^{Σ_{p≡5(8)} v_p(N)/2}` when `s0′ ∈ Sel²`: Lemmas O1 (`c ∈ Sel²`), O2 (local terms 1 outside `2d`), O3 (the Selmer criterion), O4 (the transfer of Cassels' formula) | LAWS.md §2; [O4.md](O4.md) §1–§2 (Lemma T for any `δ`, Lemma O4); first form [OP_ANALOGUE.md](OP_ANALOGUE.md) (r30) | O1–O3 proved (r31); O4 outlined in r31, proved in r32 |
| **Lemma F1**: `c` is not a torsion class on `E′` of either member (so a magic square needs positive rank on `E′`); `E″` not covered | [O4.md](O4.md) §3 (and r31's form in [../limits/FINISH.md](../limits/FINISH.md) §1) | proved (r32) |
| **Theorem R**: the exact formula for `⟨c, s_δ⟩` (Rédei classes); Lemma H; Proposition R3 | [R2.md](R2.md) §1–§4 | proved (r32) |
| **Theorem S**: classes with a non-trivial Selmer `s_δ` have density zero, so the `s_δ` route adds nothing to κ; round 31's `κ ≥ 0.6` estimate withdrawn | R2.md §5–§6 | outlined (r32) |
| Proposition R′ (shape of the law); R2 as stated in round 31 (`⟨c, s_δ⟩ = (2/δ)₄·ρ(δ, δ′)`) | R2.md §3 | outlined; R2 not proved, may be incomplete |
| Rédei classes: local conditions at `p \| d` | LAWS.md §3 | proved at `p \| d`, other places open (r31) |

## Checks (`op_checks/`, round 30)

`<programs>` is `../programs`.
- `verify_op_t.py`: every sampled local value of the OP formula at 2 and at each `p | N`, at two random local points,
  against `<programs>/cassels_own.py`: `python3 -I -B verify_op_t.py <programs> d32000b.txt 6 11 vt.txt` (900 s
  timeout; 5 of 6 ratios done, 0 BAD: `vt.txt`). Its input `d32000b.txt` (4 MB, round 29's density run at `H = 32000`)
  is not in the repository; `../positive_proportion/density/density.py` regenerates it.
- `s0_local.py`: the failing place of `s0′` for the four non-Selmer ratios of round 29 is the prime `≡ 5 (mod 8)`
  with `(2d/p) = −1`: `python3 -I -B s0_local.py <programs> 20000 14113:7484 20888:11059 30564:1799 5308:3131 > s0_local.txt` (about 1 s).
- Theorem B′'s checks are in [../theorem_b/beyond_F/](../theorem_b/beyond_F/) (round 28: 137 of 137 in group E,
  29 of 29 in group E2, both programs).
