Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (the "wall" session); sections 0, 1, 2, 5 and 8 of `r30/NOTE.md` of that round's bundle (the recount by partner classes, the partner swap, the 4-descent attempt, and how close this is), copied by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph, except: the separate AI review REV-L's replacement texts (reviews/review_revl.md) applied by INT31, each marked "[REV-L item k, applied by INT31]". The other sections of that note are in this repository as [../theorem_b/PROOF.md](../theorem_b/PROOF.md) (§3), [../positive_proportion/POSITIVE_PROPORTION.md](../positive_proportion/POSITIVE_PROPORTION.md) (§4), [../sign_laws/OP_ANALOGUE.md](../sign_laws/OP_ANALOGUE.md) (§6) and the DFull fix (§7; scripts/census/g1_full/README.md). One phrase reworded by INT31b after the referee REF091 (item 20: the owner's given name written "the owner"), unmarked. Not checked by a person; the partner swap (§2) is under the separate AI review REV-L. The scripts and data are in [recount/](recount/) and [descent4/](descent4/).

# Round 30: recount by partner classes, Theorem B for a referee, and the wall

AI-written and unreviewed. Status words are no stronger than what was shown. Nothing was pushed or sent, and no company
connectors were used. Every script takes its paths as arguments and runs under `python3 -I`.

## 0. Correction to round 29

Round 29 §2 said "Theorem B closes about 15% of all tier-A survivors". That counted ratios. [REV-L item 1, applied by INT31] In a partner class {odd m:n, OP (m+n)/2 : (m−n)/2}, closing the OP member closes the odd member always
(`fullSquares_partner_half`; t = 1 is never a solution at the odd member), and closing the odd member closes the OP
member whenever (m² + n²)/2 is not a square (`fullSquares_partner` with `not_fullSquares_one`; always true on F, by (F2)).
Counted by classes, Theorem B's heuristic share is 0.4533 (PROOF.md §10.3). The 15% figure is withdrawn.

## 1. Recount by partner classes (goal 1)

Each class was run through every tool on both members:
- c ∈ Sel², and ⟨c, s⟩ for every Sel² basis element (r27 cassels_own);
- PARI rank 0 on E08, ELU, E′ and E″;
- ellrank (r, R) on E′, and whether c lies in the span of the points found;
- the predictions of Theorem B, B′ and the OP analogue.

A class is closed if either member closes. It is a ceiling if both members have r = R and c ∈ Sel², and undecided
otherwise.

**Extra tool this round: rank 0 anywhere in the isogeny class** (descent4/undecided.py). Rank is an isogeny invariant,
but 2-descent bounds are not. Running ellrank on every curve that ellisomat returns closed 7 of the 29 undecided
classes: 6/14 at m 1k–2k, 0/6 at 4k–8k, 1/9 at 16k–32k.

| m range | classes | closed | ceiling | undecided |
|---|---|---|---|---|
| [1000, 2000) | 120 | 112 (0.933, Wilson 95% [0.874, 0.966]) | 0 | 8 |
| [4000, 8000) | 120 | 114 (0.950, [0.895, 0.977]) | 0 | 6 |
| [16000, 32000) | 100 | 92 (0.920, [0.850, 0.959]) | 0 | 8 |
| pooled | 340 | 318 (0.935, [0.904, 0.957]) | 0 ([0, 0.011]) | 22 (0.065) |

- **Paused at the owner's request** (03:09 UTC). The [64000, 128000) bin was stopped after 4 of 24 classes: 3 closed and
  1 undecided (rc_64k_paused_partial.jsonl). Rows finish out of order, so those 4 lean toward the fast cases. The
  [256000, 512000) bin was not run. Its sample of tier-A classes is ready (s256k.txt), and so is s64k.txt.
- **No trend with height** is visible across the three bins: the intervals overlap. Per ratio, rounds 29–30 saw 72–89%
  closed. Per class, 92–95%.
- **What closes.**
  - A −1 pairing on either side closes 87–93% of classes.
  - Rank 0 on either side's four curves closes 48–53% (overlapping).
  - Theorem B, B′ and the OP analogue predict −1 on 54% of classes (185/340, against a heuristic 0.520). The
    prediction was never wrong.
- **No class was a ceiling.** In 340 classes, no class has both members at r = R with c ∈ Sel² and every pairing
  trivial. Per ratio, round 29's "about 7% ceiling" is real (4–7% of members here), but in every such case the other
  member closed. So goal 6 (an explicit point on D_c for both members of a ceiling class) has no target in these samples.

## 2. Structure: the partner swaps the two elliptic quotients (new this round; partly proved)

With t = (τ+1)/(τ−1):
- ff0(R,S,t) = ffL(m,n,τ)/(4(τ−1)²);
- ff8(R,S,t) = ffU(m,n,τ)/(4(τ−1)²);
- ff4(R,S,t) = ff4(m,n,τ)/(τ−1)².

Consequences:
- E08 of the OP member is isomorphic to ELU of the odd member. The genus-2 curves y² = ff0·ff8·ff4 (R,S) and
  y² = ffL·ffU·ff4 (m,n) are isomorphic.
- [REV-L item 2, applied by INT31] (bullets 2–4 of this list replaced)
- E′ of the OP member and E″ of the odd member are two elliptic quotients of that genus-2 curve, by lifts of τ ↦ 1/τ
  and τ ↦ −τ. They are 2-isogenous over ℚ: the lifts generate a dihedral group of order 8 in Aut(C), so Jac(C) is
  isogenous to the square of any of its elliptic quotients (REV-L item 2). Checked exactly (PARI ellisomat) on 60
  classes, isogeny degree 2 in all 60. Likewise E′ of the odd member is 2-isogenous to E″ of the OP member.
- So the four curves of the rank-0 test are the same on both members up to isomorphism (E08 ↔ ELU) and 2-isogeny
  (E′ ↔ E″): the partner adds rank-0 information only through different 2-descent bounds. The two Cassels tests of
  a class are on E′(m:n) and on a curve 2-isogenous to E″(m:n); these are quotients of two different genus-2 curves
  and are not isogenous in general.

## 5. 4-descent on the smallest classes undecided on both sides (goal 4)

After the isogeny closer, the smallest undecided classes are 1015:713 / 864:151, 1175:393 / 784:391 and
1351:519 / 935:416.

- **Full Cassels–Tate matrix on Sel²(E′), both members** (descent4/ctmatrix.py; undecided.py has a column for it).
  - 1015:713 and 864:151: dim 5, matrix rank 0 on both sides.
  - 1175:393 is rank 0 (dim 6). 784:391 has dim 7 and rank 2, so the rank bound falls by 2, but c's row is still
    trivial.
  - 1351:519 and 935:416: dim 5 and 4, both rank 0.
- **So in every case c lies in the image of Sel⁴ → Sel².** c does not pair −1 at the level that can be computed here.
- **Rank bounds over the isogeny class** (best of ellrank effort 1, then effort 3 and 6 on 1015:713).
  - 1015:713's E′ has upper bound 1 (on one isogenous curve). The lower bound 1 comes from parity, not a point; none
    was found at effort 6, and the conductor is 5.6·10²⁴.
  - 1175:393: E′ ≤ 2.
  - 1351:519: E′ ≤ 3.
  - With Sel²(E′) of dimension 5–6, these curves have Sha[2] ≠ 0 inside 2·Sha[4] (if the rank equals the bound), or a
    larger rank.
- **Not done: the Sel⁴ pairing itself** (whether c's 4-lift pairs −1, or the rank rises). PARI has no 4-descent. The
  next step is Magma's FourDescent plus CasselsTatePairing on these three classes. Alternatively, for E′ with full
  rational 2-torsion, the second 2-descent can be done by hand through ℚ(√(c_i c_j)) and their class groups
  (Bremner–Cassels / Heath-Brown style).
- **descent4/exact.py** tries to decide c directly when the rank is pinned by the isogeny class: map found points back
  through the dual isogenies, 2-saturate, and test c against the Kummer image. It decided nothing, because no class
  has a pinned rank with a known generator (ex_1k.jsonl).

## 8. How close this is to the whole problem

- **Proved (AI-written, unreviewed):** Theorem B, Corollaries 1–4 and Part C. Proposition P is an outline at a positive
  proportion (≈45%, ≈52% with B′ and the analogue). Those families are proved to have no FullSquares solution.
- **Computed, class by class:** 92–95% of sampled tier-A partner classes are closed by some pairing or rank-0 bound, at
  m up to 32,000. None is a ceiling.
- **The wall** is now the 5–8% of classes where c lifts to Sel⁴ on both quotients and no rank-0 curve exists in any
  isogeny class.
  - Next: a real 4-descent on those classes.
  - If c pairs −1 on Sel⁴, they close.
  - If the rank turns out positive with c realised on both quotients, they are a genuine ceiling for every argument
    that uses only the covers D_c, and different input would be needed.
- Nothing here proves that no magic square of squares exists. What is proved is only that ratios in the covered
  families are excluded.
