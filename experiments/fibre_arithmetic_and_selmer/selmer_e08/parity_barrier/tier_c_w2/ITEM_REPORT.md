# Tier D → C promotions, writer "w2": two items

**Written by an AI model (Claude), not read by a person; proposed tier C.** 4 December 2026; revised 5 December 2026
after review r2 (a separate AI agent, `tier-promotions/reviews/r2/REVIEW.md`: both items hold; gaps G1.1–G1.3 and
G2.1–G2.6, all wording or naming, addressed as listed in `FIXES.md`; no mathematical change, no program changed).
Repository read (not edited): `magic-square-of-squares-lean`, branch `tierwork` (081e699 + three docs patches,
HEAD 2b489fc). Source of the task: final referee report `final-review/g1e_referee.md` §8. Every program here is a
second implementation written from the PROOF.md beside it; none imports, copies or adapts `selm.py`, the `.gp` files
or `parity_barrier_check_*.py` (only their committed **outputs** are read). Python 3.13.18, standard library only,
exact arithmetic for every decision; nothing installed; PARI/SymPy not used and not needed by this writer. Review r2
ran PARI/GP 2.19.1; its counts are quoted below and in the PROOF.md files (§5a, §7a) as the reviewer's data.

Each item folder has a `SHA256SUMS` (`cd <folder> && sha256sum -c SHA256SUMS`) and a `RUNLOG.txt` (commands, exit
codes, wall times of the recorded runs).

---

## Item 1: E_08's 2-Selmer matrix rule — `e08_selmer_rule/`

**Status: proved (written proof), all checks pass.** Local images at every place (real, 2 in both cases
`v₂(mn) = 1` and `4 | mn`, odd `p | mn`, `q | b`, `p | a` with `p ≡ 1` and `≡ 3 mod 4`, good primes), each with a
proof, and Theorem 1: `dim Sel₂(E_08) = N − rank M` (the rule of `E08_SELMER_NOTE.md` §3).

- **Proposed path (081e699 layout):** `experiments/selmer_e08/e08_selmer/tier_c_w2/` (this folder as is).
- **Proposed LEDGER wording** (a new tier C row, to replace the matrix part of the "Selmer sessions" row once
  reviewed): "**`E_08`'s 2-Selmer group is the kernel of an explicit `F₂`-matrix of Legendre symbols** (unknowns
  `β, γ′, x_q, z_p, y_s`; `dim Sel₂ = N − rank M`), with the local image at every place proved in prose
  (`e08_selmer/tier_c_w2/PROOF.md`, Lemmas 1–8, Theorem 1) | **C** (written proof; given the standard descent facts
  T1–T4 and, for `E_08 ≅ L`, the Jacobian-of-a-quartic formula T5, tier E; read by no person) |
  `experiments/selmer_e08/e08_selmer/tier_c_w2/` | a second exact program, a generic certified 2-descent
  (`descent2.py`, local images from explicit `ℚ_v`-points and the size of `E(ℚ_v)/2E(ℚ_v)`), equals the rule on
  18,901 ratio runs, every one of 181,200 local images equals the lemma's; PARI's committed `ellrank` (`2 + R + s`) on
  560 ratios (500 in `val2_pari.out`, 60 in `fam_pari.out`); `selm.py`'s committed output on 58 more; review r2
  (separate AI agent): every lemma holds; PARI 2.19.1 `ellrank` on the PARI-built Jacobian equals the rule on 7,442
  ratios (all 4,582 with `m ≤ 150`, 2,300 random or targeted with `m < 10⁵`, the 560 of `xchk/all560.txt`), 0
  mismatches; local images re-sampled at 5,656 places".
- **Rests on (tier E):** (T1) injectivity of the descent map (Silverman AEC X.1.4); (T2) definition of `Sel₂` and
  `dim Sel₂ = r + 2 + dim Ш[2]` (AEC X.4); (T3) `|E(ℚ_v)/2E(ℚ_v)| = 2, 4, 8` (∞, odd p, 2); (T4) Hensel for squares
  (Serre II.3.3); (T5) for `E_08 ≅ L` only: Jacobian of `y² = quartic` is `y² = x³ − 27Ix − 27J` (Cremona 2001; An
  et al. 2001). All **stated from memory, not re-read** in this session. For the PARI comparison only: the meaning of
  `ellrank`'s `s` ("old_R = new_R + s", pari-dev 2111/msg00012, read through a web-page summary; review r2 fetched the
  message itself and quotes the same sentence).
- **Error found in the repo:** no mathematical error (NOTE_4DEC_PART2 §3's proofs hold case by case). A
  **documentation point** (confirmed by review r2): "agrees with PARI on 560 ratios (`val2_pari.out`)" — `val2_pari.out`
  has 500 ratios; the other 60 PARI ratios are the family in `fam_pari.out` (PARI against the family's predicted
  `dim Sel₂ = 2`); `xchk/all560.txt` is a different 560-set whose extra 60 have no committed PARI output.
- **Same commit, repository wording (G1.2, review r2's wording adopted):** `E08_SELMER_NOTE.md` §3 line 54 and
  `experiments/selmer_e08/README.md` line 57: replacement texts in `e08_selmer_rule/PROOF.md` §6.
- **Same commit, LEDGER "Selmer sessions" row (G1.3):** in its tier column, "written proofs of the local images
  unchecked" becomes "`E_08`'s local images and matrix rule: proved, see the tier C row "`E_08`'s 2-Selmer group is
  the kernel of an explicit `F₂`-matrix …""; in its checks column, "PARI agrees with `selm.py` on 560 ratios" becomes
  "PARI agrees with `selm.py` on the 500 ratios of `val2_pari.out` (for the matrix rule itself see the tier C row
  "`E_08`'s 2-Selmer group is the kernel …": PARI on 7,442 ratios, review r2)".
- **Could not do:** rerun PARI myself (not installed; my comparison uses committed outputs only; review r2 ran
  PARI 2.19.1, `e08_selmer_rule/PROOF.md` §5a); re-read Silverman/Serre.
- **Rerun** (from the folder; `<repo>` = the clone):
  - `python3 -I -B identities.py > identities.out` — 0.05 s
  - `python3 -I -B selftest_descent.py > selftest_descent.out` — 0.06 s
  - `python3 -I -B compare_selmer.py <repo>/experiments/selmer_e08/e08_selmer 300 > compare_selmer.out` — 130 s
    (the second argument is the bound `m ≤ 300` for the exhaustive part; the 500 + 60 + 60 ratios take 8 s)

## Item 2: closed forms of the root numbers — `root_numbers/`

**Status: proved for `E_08` and `E_LU` at every ratio and for `E′` when `4 | mn`** (Theorems 1–3, local factors at
every place, including `p = 2` and `p = 3`). **Not done:** `E″` (any ratio) and `E′` with `v₂(mn) = 1` — there no
quadratic twist semistable at 2 was found (search, not proved: 10,092 ratios here; 845 by conductor exponents in
review r2), so Rohrlich's (R3)/(R4) are not known to apply; Rizzo's / Dokchitsers' 2-adic tables would be needed. Those factors stay "from data".

- **Proposed path:** `experiments/selmer_e08/parity_barrier/tier_c_w2/` (this folder as is).
- **Proposed LEDGER wording** (new tier C row; the "Selmer sessions" row would keep `E″` and `E′` at `v₂(mn) = 1` as
  tier D, from data): "**Closed forms of the global root numbers (the product of the local root numbers) of `E_08`,
  `E_LU` (every coprime opposite-parity ratio) and `E′` at every ratio with `4 | mn` (which includes every admissible
  ratio)**: PARITY_NOTE.md Result 1 for these three, with every local factor
  derived (`parity_barrier/tier_c_w2/PROOF.md`: models by exact identities, odd primes by the node's tangent and
  quadratic twists of semistable curves, `p = 2` by the Frey-shape model and the same twist lemma) | **C**, given
  Rohrlich 1993 Props. 1, 2(iv), 3 and the twist formula in the proof of Prop. 5(i) (tier E; read through a
  PDF-to-text tool, the PDF itself not seen; the quotations checked again by review r2 through a page reader, same
  limitation, the formulas of Prop. 2(iii), 2(v) and the display of Prop. 3(ii)'s odd case illegible there; every
  local factor used recomputed by PARI per place in review r2, 1,271,390 factors), Hilbert-symbol formulas, Tate
  curves, minimal models and reduction types from `c₄`, `Δ` (Silverman AEC III.1, VII.5.1), and for `E_08`, `E_LU`
  the Jacobian-of-a-quartic formula (tier E, from memory); `w` is not used as the sign of the functional equation
  (that needs modularity, Breuil–Conrad–Diamond–Taylor 2001, tier E); read by no person | `experiments/selmer_e08/parity_barrier/tier_c_w2/`
  | a generic local computation on the explicit models (`rootnum.py` (B)) equals the closed forms on 20,281 ratios
  (all 18,281 with `m ≤ 300`, 2,000 random with `m < 10⁷`), 387,138 split decisions confirmed by point counts; the
  closed forms equal PARITY_NOTE's on all 18,281 ratios with `m ≤ 300`; review r2 (separate AI agent): every step
  holds; PARI 2.19.1 on PARI-built curves, per ratio and per place, equals the closed forms and their local factors
  on 42,881 ratios (all 18,281 with `m ≤ 300`, 24,600 random or targeted with `m < 10⁹`): 107,362 global and
  1,271,390 local root numbers (every factor at 2 and at 3 among them), 0 mismatches". This also answers REV25-C's "Steps 3–4 only read": PRIME2_NOTE Steps 1–5 are re-derived
  in full (§5 of PROOF.md) and hold (review r2: "PRIME2_NOTE Steps 1–5 hold", its own derivation).
- **Rests on (tier E):** Rohrlich 1993 (Compositio 87, 119–151): (R0) product formula, (R1) Prop. 1, (R2) Prop. 2(iv),
  (R3) Prop. 3(ii),(iii), (R4) the sentence "W_p(E_d) = χ_{d,p}(−1) W_p(E) for all d" in the proof of Prop. 5(i) —
  **read only through WebFetch's PDF-to-text extraction and its small-model quotations** (displayed formulas partly
  illegible there; `curl` to numdam was refused by the proxy; review r2 confirmed the quotations through a page
  reader of the same kind, the PDF again not seen). (H) Hilbert symbols (Serre III Thm 1); (TC) Tate curves
  and the split/non-split tangent criterion (Silverman); (TC′) a model with `c₄` a unit is minimal, good iff `Δ` is a
  unit, multiplicative otherwise (Silverman AEC III.1 Table 3.1, Prop. VII.5.1; named at review r2's request, G2.3);
  (T5) Jacobian of a quartic (only for `E_08 ≅ L`, `E_LU ≅ L^(−1)`). Not used: the identification of the global root
  number with the sign of the functional equation (modularity, Wiles; Taylor–Wiles; Breuil–Conrad–Diamond–Taylor 2001,
  tier E, LEDGER row "Modularity of elliptic curves over ℚ …"); the parity barrier's use of the signs needs the
  2-parity theorem (LEDGER tier E, Monsky 1996, Dokchitser–Dokchitser 2010), outside this item (G2.2).
  Rizzo 2003 was not needed and not read.
- **Error found in the repo:** none for these three curves. PARITY_NOTE's "additive factors … read off data" is now
  superseded for them (the additive odd cases are ramified twists of semistable curves).
- **Same commit, LEDGER "Selmer sessions" row (G2.6):** "the parity barrier (closed forms of the four root numbers,
  found from data; …" gets "(for `E_08`, `E_LU` and `E′` when `4 \| mn` since proved: tier C row "Closed forms of the
  global root numbers …")" after "found from data"; and "the prime-2 factors of the closed forms proved by hand
  (AI-written, tier D) for `E_08`, `E_LU` and `E′` (the last when `4 \| mn`, every admissible ratio)
  (`parity_barrier/prime2/`; REV25-C: Steps 2 and 5 hold), `E″`'s from data" becomes "the prime-2 factors of
  `E_08`, `E_LU` and of `E′` when `4 \| mn`: see the tier C row "Closed forms of the global root numbers …"
  (`parity_barrier/tier_c_w2/`, which also re-derives `parity_barrier/prime2/`); `w₂(E″)` and `E′`'s factor at 2
  when `v₂(mn) = 1` from data".
- **Same commit, PARITY_NOTE.md I-note (G2.6),** after the I25 notes at line 34 ("additive cases were read off data
  tables") and line 66 ("Not proved: 2-adic and additive local factors"): "[I-note: for E08, ELU, and E' when
  4 | mn, every local factor, the 2-adic ones and the additive odd cases included, is proved in
  `tier_c_w2/PROOF.md` (LEDGER tier C row "Closed forms of the global root numbers …"); E'' and E' with
  v2(mn) = 1 stay from data.]"
- **Could not do:** run PARI myself (the committed outputs are only aggregate mismatch counts; review r2 ran PARI
  2.19.1 per ratio and per place, `root_numbers/PROOF.md` §7a; `bigchk.out`'s
  random sample cannot be regenerated without PARI's RNG); read the Rohrlich PDF directly; `E″`, `E′` at `v₂(mn) = 1`.
- **Rerun** (from the folder):
  - `python3 -I -B identities.py > identities.out` — 0.04 s
  - `python3 -I -B compare_rootnum.py <repo>/experiments/selmer_e08/parity_barrier 300 2000 3000 > compare_rootnum.out`
    — 83 s (arguments: `m ≤ 300` exhaustive, 2,000 random ratios, point counting for `p < 3000`)

## Independence and limits of the checks (for the reviewer)

- Item 1: `descent2.py` uses no lemma of PROOF.md; it certifies each local image from explicit points and the order
  `|E(ℚ_v)/2E(ℚ_v)|` (T3). `rule.py` implements Theorem 1 and the predicted images. Agreement of the two is a check of
  the lemmas on every place met, not a proof for all ratios; the proof is the prose.
- Item 2: (B) uses the same local rules (R0)–(R4) as the proof (it has to: they define the root number), but none of
  its per-curve case analysis; it finds reduction types from the models, decides split/non-split twice (tangent and,
  for `p < 3000`, point count) and at 2 searches all twists for a semistable Frey model. Negative controls: (B)
  rejects deliberately wrong variants of Theorem 1 on about half the ratios; `identities.py` reports a planted
  non-identity as failing.
