# Review r2 of the tier D → C proposals of writer w2

**Separate AI review (Claude), not a reading by a person.** 4 December 2026.

Material reviewed (read only, not edited): `tier-promotions/w2/` (`ITEM_REPORT.md`, `e08_selmer_rule/`,
`root_numbers/`), against the repository clone `magic-square-of-squares-lean`, branch `tierwork`, HEAD `2b489fc`
(`experiments/selmer_e08/…`, `reviews/review_rev25c.md`, `docs/G1_FULL_SYSTEM.md` Result 3, `LEDGER.md`), and the
final referee report `final-review/g1e_referee.md` §8.

Tools: Python 3.13.18; PARI/GP 2.19.1 through cypari2 (nothing else installed). Every program of this review is in
`scripts/`, every output in `outputs/`, the reruns of w2's programs in `rerun_of_w2/`; `SHA256SUMS` covers all files.
The curves in my checks are built by PARI's `ellfromeqn` from the quartics and the cubic exactly as the repository's
`parity_barrier/models.gp` does, then `ellminimalmodel`; they do **not** use w2's models or identities. My rule and
local factors are my own transcriptions of the theorems' statements.

How I worked: I checked every lemma by hand before looking at any program output; then the reruns; then PARI.

---

## 0. Reproduction of w2's files

- `sha256sum -c SHA256SUMS`: all 11 files of `e08_selmer_rule/` and all 9 of `root_numbers/` OK.
- Reruns (copies in `/home/claude/scratch_r2/w2`, `python3 -I -B`, exit 0 each): `identities.out` (both folders) and
  `selftest_descent.out` byte-identical; `compare_selmer.out` and `compare_rootnum.out` identical except the wall-time
  lines (`rerun_of_w2/`). So the writer's tables (18,901 ratio runs, 181,200 local images, 0 mismatches; 20,281 ratios
  A = B, 387,138 point-count confirmations, 0 disagreements; 10,092 ratios where (B) finds no semistable twist of `E′`
  at 2) reproduce.
- Writer's "documentation point" checked: `val2_pari.out` has 500 data lines, `fam_pari.out` 60;
  `xchk/all560.txt` = the 500 of `val2_pari.out` + 60 others, none of which is in `fam_pari.out`, and those 60 have no
  committed PARI output. `E08_SELMER_NOTE.md` line 54 and `experiments/selmer_e08/README.md` line 57 say 560 with
  `val2_pari.out` as the source. **The writer is right.** (See G1.2 for the wording.)

---

## Item 1: `E_08`'s 2-Selmer matrix rule (`e08_selmer_rule/PROOF.md`)

### Line by line

| step | verdict | notes |
|---|---|---|
| §0 setting, coprimality, `q ∣ b ⇒ q ≡ 1 (4)`, `γ = 1 + v₂(mn) ≥ 2` | holds | |
| `E_08 ≅ L` | holds, given T5 | identities S1a–c rerun; independently, PARI's `ellfromeqn` Jacobian is isomorphic over ℚ to `L` (c₄/c₆ scaling test) on 631/631 ratios (`controls.out` (1)); the test separates `L` from `L^(−1)` (200/200) |
| descent map, torsion images (♠) | holds | `δ(0,0) = (AB, −A)`, `δ(A,0) = (A, A(A − B))` are Silverman X.1.4's conventions; classes `(1, −1), (1, −1), (1, 1)` correct |
| T1–T5 as stated | correctly stated | T2's `dim Sel₂ = r + dim E(ℚ)[2] + dim Ш[2]` and T3's `|E(ℚ_v)/2E(ℚ_v)| = 2, 4, 8` (full 2-torsion, `Δ > 0`) are right; "⊆ a set of the right size ⇒ equal" uses T1's injectivity, correctly |
| Lemma 1 (isolated root) | holds | (a) does not use isolation (harmless); (b) a unit congruent to a unit has its class |
| Lemma 2 (∞) | holds | `f ≥ 0` exactly on `[0, A] ∪ [B, ∞)` |
| Lemma 3 (odd `p ∣ mn`) | holds | both sub-cases of (c) checked (`x ≢ A`: `(x−A)²(1 − c²/(x−A))`; `x ≡ a²`) |
| Lemma 4 (`q ∣ b`) | holds | `−a²c²` and `−a²` squares because `q ≡ 1 (4)` |
| Lemma 5 (`p ∣ a`, `p ≡ 1 (4)`) | holds | |
| Lemma 6 (`p ∣ a`, `p ≡ 3 (4)`), incl. `p = 3`, `p² ∣ a` | holds | the three ranges `0 < v(x) < α`, `= α`, `> α` are exhaustive and each argument is right; `d₁d₂ ∈ {±1}` is automatic for unit pairs, so the set has 4 elements |
| Lemma 7 (`p = 2`), `v₂(mn) = 1` and `4 ∣ mn` | holds | I redid every case: `v(x) < 0` (`k = 1`: factors `≡ 5 (8)`), `v(x) > 0` (`j` odd impossible; `j = 2`, `j ≥ 4`), `v(x) = 0` with `s < 2γ` (`h = 2γ − s`; `w(w − 2ʰu′) ≡ 1, 5, 3/7` for `h ≥ 3, 2, 1`), `s = 2γ`, `s > 2γ`; the collected sets `{1,5} × {±1, ±5}` and `{1} × ℚ₂*/ℚ₂*²` have 8 elements each and contain the torsion |
| Lemma 8 (good) | holds | |
| Theorem 1 | holds | valuation conditions give exactly the displayed shape (one shared `y_s`); the unit conditions give the four equation blocks; at 2 for `ε = 0` every `q, s ≡ 1 (4)` so `d₁ ≡ 1 (4)` is automatic, for `ε = 1` `d₁ ≡ 1 (8)` is the parity of factors `≡ 5 (8)`; `β` free; injectivity by squarefree representatives |
| §4 Algorithm G | holds | given T1–T4 and Lemma 8's argument; its own control `selftest_descent.py` reproduces; PARI gives the same congruent-number values (`controls.out` (2)) |
| Remark 2: `dim Sel₂ = 2 + R + s` from `ellrank` | holds (for comparison only) | I fetched pari-dev 2111/msg00012 itself: "s is the 2-rank of Sha[2]/2Sha[4] … old_R = new_R + s". Independently, `2 + R + s` equals the number of 2-covers returned by `ell2cover` on 150/150 ratios, and gives the classical values for `y² = x³ − N²x`, `N = 1, 2, 3, 5, 6, 7, 34` |

No mathematical error found.

### Independent computation (PARI 2.19.1, `scripts/r2_pari.py`, `r2_committed_sets.py`)

`dim Sel₂` from `ellrank` (`2 + R + s`) on the PARI-built Jacobian, against my transcription of Theorem 1:

| set | ratios | `v₂(mn) = 1` / `4 ∣ mn` | mismatches |
|---|---|---|---|
| all `n < m ≤ 150`, gcd 1, `m − n` odd | 4,582 | 2,304 / 2,278 | 0 |
| 1,500 random, `m < 10⁵` (seed 1) | 1,500 | 741 / 759 | 0 |
| 800 targeted, `m < 10⁵` (seed 2): `9 ∣ a`, `27 ∣ a`, `p² ∣ b`, a prime `≡ 3 (4)` to an even power in `a`, `12 ∣ mn`, `9 ∣ mn`, `16 ∣ mn`, `v₂(mn) = 1` with `3 ∣ a` (100 each) | 800 | 346 / 454 | 0 |
| `val2_pari.out` (500), rerun | 500 | — | 0 vs rule, 0 vs the committed `R, s` |
| the 60 ratios of `xchk/all560.txt` without committed PARI output | 60 | — | 0 |

Total **7,442 ratios, 0 mismatches** (dimensions 2 to 9 occur). Negative control: a rule with one unknown too few
when `4 ∣ mn` is caught on every such ratio of a test set (168/331 ratios, `controls.out` (3a)).

Local images, my own sampler (`r2_local_images.py`, exact rationals, 700 ratios `m < 160`): the image group generated by
sampled `ℚ_v`-points is contained in the lemma's set and reaches its full size at all **5,656** places (Lemma 3: 1,073,
of them `p = 3`: 366; Lemma 4: 1,269; Lemma 5: 764; Lemma 6: 1,150, of them `p = 3`: 334, `p² ∣ a`: 140; Lemma 7(i):
369; 7(ii): 331; Lemma 8: 700). 0 failures.

### Scope and wording

- Nothing is claimed beyond what is proved. The tier-E inputs T1–T5 are all named in the proposed row (T5 only for
  `E_08 ≅ L`). The meaning of `s` is needed only for the PARI comparison and is named.
- **G1.1 (row wording).** The column "independent checks" should replace "[review]" by this review and record the rerun:
  "review r2 (separate AI agent): every lemma holds; PARI 2.19.1 `ellrank` on the PARI-built Jacobian equals the rule on
  7,442 ratios (all 4,582 with `m ≤ 150`, 2,300 random or targeted with `m < 10⁵`, the 560 of `xchk/all560.txt`), 0
  mismatches; local images re-sampled at 5,656 places". Also the phrase "PARI's committed `ellrank` (`2 + R + s`) on 560
  ratios (500 in `val2_pari.out`, 60 in `fam_pari.out`)" is correct as written.
- **G1.2 (the documentation slip, repo files).** Fix `E08_SELMER_NOTE.md` §3 (line 54) and `experiments/selmer_e08/README.md`
  (line 57). The writer's suggested replacement ("the 500 of `val2_pari.out` and the 60 family members of
  `fam_pari.out`") blurs two kinds of agreement: `fam_pari.out` is PARI against the family's predicted `dim Sel₂ = 2`
  (NOTE line 74), and `selm.py`'s own output on those 60 is not committed. Suggested: "agrees with PARI's `ellrank` on
  the 500 ratios of `val2_pari.out` (m ≤ 20000) and on the 60 family members of `fam_pari.out`; the other 60 ratios of
  `xchk/all560.txt` have no committed PARI output (PARI 2.19.1 agrees on them, review r2)".
- **G1.3 (LEDGER "Selmer sessions" row).** When the new row is added, that row's "written proofs of the local images
  unchecked" and "PARI agrees with `selm.py` on 560 ratios" must be changed to point to the new tier C row.

**Verdict, item 1: holds, with gaps G1.1–G1.3 (all wording; no mathematical change).** It may be raised to tier C
with the proposed wording after G1.1 (and G1.2–G1.3 in the same commit).

---

## Item 2: closed forms of the root numbers (`root_numbers/PROOF.md`)

### The cited results

I fetched Rohrlich 1993 (numdam PDF, `CM_1993__87_2_119_0`) through a page reader (the same kind of PDF-to-text tool;
`curl` to numdam was refused by this session's proxy too, so I also did not see the PDF itself). It confirms the
writer's quotations: Prop. 1 `W_∞(E) = −1`; Prop. 2(iv) good ⇒ `W_p = 1`; Prop. 3 for potentially multiplicative `E`
(the twist of `E_Tate` by `d`): (ii) additive ⇔ `χ_{d,p}` ramified, then `W_p(E) = χ_{d,p}(−1)`; (iii) multiplicative ⇔
unramified, then `−1` split, `+1` non-split; the twist `E_d : dy² = x³ + ax + b`, `χ_{d,p}` the character of
`ℚ_p(√d)/ℚ_p`; and in the proof of Prop. 5(i), under "E acquires good reduction over some abelian extension of `ℚ_p`",
"`W_p(E_d) = χ_{d,p}(−1) W_p(E)` for all `d ∈ ℚ_p^×`", with **no restriction on `p`** (only Prop. 2(v) needs `p > 3`).
So (R1)–(R4) are stated correctly and give what is used, including at `p = 2, 3`. Independently of the extraction, (R4)
for `F` good is the standard Weil–Deligne computation `ε(μ₁χ)ε(μ₂χ) = μ₁μ₂(π^{a(χ)})·ε(χ)²`, whose sign is
`χ(−1)`; and Prop. 3(ii)/(iii) is the standard `sp(2) ⊗ χ` computation (as PRIME2_NOTE (F2) says).

Hilbert-symbol consequences checked by hand from Serre III Thm 1: `(−1, −1)₂ = −1`, `(2, −1)₂ = 1`, `(5, −1)₂ = 1`,
`(u, −1)₂ = (−1)^{(u−1)/2}`, `(d, −1)_p = (−1/p)^{v_p(d)}` for odd `p`. `χ_{d,2}` is unramified exactly for
`d ∈ {1, 5}`. Correct.

### Line by line

| step | verdict | notes |
|---|---|---|
| Step 1 models (S0–S7) | holds | rerun identical; independently, PARI's `ellfromeqn` curves are ℚ-isomorphic to `L`, `L^(−1)` and `D^(2ab)` on 631/631 ratios each (`controls.out` (1)) |
| `E_LU ≅ L(m−n, m+n) ≅ L^(−1)` | holds | substitution `x = 4(b² − u)`, `y = 8v` redone by hand (`b² − 4m²n² = a²`) |
| Lemma T(a), (b) | holds | `F` multiplicative: `F ≅ E_Tate^{(d₀)}`, `d₀` unramified, `(d₀, −1)_p = 1` at odd `p` and at 2 (`d₀ ∈ {1, 5}`); split of `F^{(d)}` iff `dd₀` a square ⇔ (F split) xor (d non-square) |
| Lemma O | holds | `c₄ ≡ 16(eᵢ − e_l)²` a unit ⇒ minimal, multiplicative; tangents `±√(eᵢ − e_l)(x − eᵢ)` |
| odd factors of `E_08` (`p ∣ a`, `p ∣ b`, odd `p ∣ mn`) | holds | any valuation; `p = 3` included |
| odd factors of `E_LU` | holds | `p ∣ a`: always split after the twist; odd `p ∣ mn`: `−(−1/p)` |
| odd factors of `E′` (all six cases) | holds | at `p ∣ m` the class of `2ab` is `−2`, split iff `(2/p) = 1`; at `p ∣ n` class `2`; `p ∣ b` with `v` odd ramified, `(−1/p)^v = 1`; `v` even: `2a ≡ 4m²`, class `b_p`; `p ∣ a`: good, ramified iff `v_p(a)` odd |
| Lemma F (Frey model at 2) | holds | substitution, `a₂ = (β − α − 1)/4`, `a₄ = −αβ/16`, `b₂ = β − α` odd, `Δ = α²β²(α+β)²/256` redone by hand; singular point `(0,0)` over `𝔽₂`, tangent cone `T² + T + ā₂`. PRIME2_NOTE (F1) writes `−(β − α − 1)/4`: immaterial over `𝔽₂`, not an error |
| `w₂(E_08)` (Step 3) | holds | `a₂ = (A − 1)/4 − (mn)²` even when `4 ∣ mn` |
| `w₂(E_LU)` (Step 4) | holds | `L` semistable at 2 in both cases, `−1` ramified: `(−1, −1)₂ = −1` |
| `w₂(E′)`, `4 ∣ mn` (Step 5, both parities) | holds | `ab ≡ 1 (16)` resp. `−ab ≡ 1 (16)` |
| assembly, Theorems 1–3 | holds | they equal PARITY_NOTE Result 1 (`formula.gp`: `wE08`, `wELU`, `wEp` with `bprod(m,n,1)`) restricted for `E′` to `4 ∣ mn` |

This also settles REV25-C's "Steps 3–4 only read": PRIME2_NOTE Steps 1–5 hold (my own derivation above).
No mathematical error found.

### Independent computation (PARI 2.19.1, `scripts/r2_pari.py`)

Global root numbers (`ellrootno`) and **every local root number** (`ellrootno(E, p)` at 2 and every prime of the
minimal discriminant) of the PARI-built curves, against my transcription of the theorems' local factors:

| set | ratios | `E_08` | `E_LU` | `E′` (`4 ∣ mn`) | local factors compared |
|---|---|---|---|---|---|
| all `n < m ≤ 300` | 18,281 | 18,281 | 18,281 | 9,169 | 388,827 |
| 3,000 random `m < 10⁷` (seed 3) | 3,000 | 3,000 | 3,000 | 1,545 | 99,792 |
| 1,600 targeted `m < 10⁷` (seed 4; the eight features above, 200 each) | 1,600 | 1,600 | 1,600 | 907 | 54,436 |
| 20,000 random `m < 10⁹` (seed 5) | 20,000 | 20,000 | 20,000 | 9,979 | 728,335 |

Total **42,881 ratios; 107,362 global root numbers; 1,271,390 local factors (all `p = 2` and `p = 3` factors among
them); 0 mismatches.** Negative controls caught: `w₂(E_08)` flipped (300/300), `E_LU`'s `(−1/p)` at odd `p ∣ mn`
dropped (151/300) (`controls.out` (3b), (3c)). The comparison with PARI is now direct, per ratio and per place, not by
transitivity through `chkf.out`.

### Scope and wording

- `E″` and `E′` with `v₂(mn) = 1` are correctly left at D. Check: on 845 ratios with `v₂(mn) = 1`, the conductor
  exponents at 2 of `E′`, `E′ ⊗ χ₋₁`, `E′ ⊗ χ₂`, `E′ ⊗ χ₋₂` are `(6, 6, 3, 4)` every time (unramified twists by 5 do not
  change them), so no quadratic twist is semistable there (`outputs/ep_v2one.out`). That agrees with the writer's
  search, but it is evidence, not a proof.
- **G2.1 (over-claim in ITEM_REPORT, Item 2 "Not done").** "there no quadratic twist is semistable at 2" is stated as a
  fact; it is a search result (writer: 10,092 ratios; this review: 845 by conductor exponents). Write "no quadratic twist
  semistable at 2 was found (search, not proved)". PROOF.md §6 already says this correctly.
- **G2.2 (what "root number" means; a tier-E input to name).** The theorems compute `∏_v W_v` (Rohrlich's (R0), and
  PARI's `ellrootno`). If the row or PARITY_NOTE uses it as the sign of the functional equation (the "parity barrier"),
  that identification needs modularity (Breuil–Conrad–Diamond–Taylor 2001), tier E, and it should be named; or the row
  should say "global root number (the product of the local root numbers)".
- **G2.3 (tier-E list incomplete in one small point).** Lemmas O and F use "a model with `c₄` a unit is minimal, and its
  reduction is good iff `Δ` is a unit, multiplicative otherwise" (Silverman VII.5.1, Tate). Add it to (TC). The
  ℚ-isomorphism criterion `c₄′ = u⁴c₄`, `c₆′ = u⁶c₆` (AEC III.1) is used for all three curves, not only with T5:
  `E′ ≅ D^{(2ab)}` and `E_LU ≅ L^{(−1)}` are explicit substitutions, so this is fine as written.
- **G2.4 (Rohrlich, how read).** Add to the row that the quotations were checked again by review r2 through a page
  reader (same limitation: the PDF itself not seen; formulas of Prop. 2(iii), 2(v), the display of Prop. 3(ii)'s odd case
  illegible there), and that every local factor used was recomputed by PARI per place (1,271,390 factors).
- **G2.5 (wording).** "`E′` (when `4 ∣ mn`, every admissible ratio)" reads as if admissibility were a further
  hypothesis. Write "`E′` at every ratio with `4 ∣ mn` (which includes every admissible ratio)". Also replace "[review]"
  by this review and the PARI counts above, and drop "by transitivity" phrasing (the PARI comparison is now direct).
- **G2.6 (LEDGER "Selmer sessions" row).** Its "prime-2 factors … (AI-written, tier D) … REV25-C: Steps 2 and 5 hold"
  must point to the new row for `E_08`, `E_LU`, `E′` (`4 ∣ mn`), keeping `w₂(E″)` and `E′` at `v₂(mn) = 1` "from data",
  and PARITY_NOTE's "additive cases … read off data" gets an I-note pointing to the new row.

**Verdict, item 2: holds, with gaps G2.1–G2.6 (wording and one unnamed standard input; no mathematical change).** It may
be raised to tier C after the fixes G2.1–G2.5 (G2.6 in the same commit); not as worded now, because of G2.1 and G2.2.

---

## Summary

| item | verdict | tier C? | PARI agreement (this review) |
|---|---|---|---|
| 1. `E_08` 2-Selmer rule | holds, with gaps G1.1–G1.3 (wording) | yes, after G1.1 (G1.2–G1.3 with it) | `ellrank` on 7,442 ratios, 0 mismatches; 5,656 local images re-sampled |
| 2. root numbers of `E_08`, `E_LU`, `E′` (`4 ∣ mn`) | holds, with gaps G2.1–G2.6 | yes, after G2.1–G2.5 (G2.6 with it) | 42,881 ratios: 107,362 global and 1,271,390 local root numbers, 0 mismatches |

Neither item contains a mathematical error that I could find. The writer's documentation point (500 + 60) is right.

## Files

- `scripts/r2_pari.py` — curves by `ellfromeqn` (as `models.gp`), my rule, my local factors; modes `sel`, `rn`.
- `scripts/r2_controls.py` — isomorphism tests, `ellrank` vs `ell2cover`, congruent-number values, negative controls.
- `scripts/r2_local_images.py` — exact sampling of local images (no PARI).
- `scripts/r2_committed_sets.py` — PARI rerun on `val2_pari.out` and `xchk/all560.txt`.
- `scripts/r2_ep_v2one.py` — conductor exponents at 2 of twists of `E′` when `v₂(mn) = 1`.
- `outputs/*.out` — outputs (the line "PARI stack size …" removed); wall times: Selmer runs 245–608 s each, root-number
  runs 10–401 s, controls 42 s.
- `rerun_of_w2/` — outputs and logs of w2's programs rerun here.

Commands (from `scripts/`): `python3 -I r2_pari.py sel exh 150`, `… sel rand 1500 100000 1`, `… sel targ 800 100000 2`,
`… rn exh 300`, `… rn rand 3000 10000000 3`, `… rn targ 1600 10000000 4`, `… rn rand 20000 1000000000 5`,
`python3 -I r2_controls.py`, `python3 -I r2_local_images.py`,
`python3 -I r2_committed_sets.py <repo>/experiments/selmer_e08/e08_selmer`, `python3 -I r2_ep_v2one.py`
(the scripts import `r2_pari` from `/home/claude/scratch_r2/mine`; adjust the path in `sys.path.insert` to run elsewhere).
