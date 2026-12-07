> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Build
> agent B2's folder, merged from branch `run13_b2`. Read the review first: `reviews/review_z26.md` (its checks in
> `../../../reviews/checks/z26/`). Committed as received apart from this note, four corrections in the text below (marked "(z26)")
> and one printed message of `ea_dm.py` (below). Experiment, not counted: (195,28), (223,167), (609,200), (809,409)
> stay open in the census; whether and how they are counted is the owner's decision.**
>
> Integrator's note (run 17, I17a): since run 16, by the owner's decision, (195,28) and (223,167) are counted closed on
> their Lean proofs (`LeanRank.NoMSS195Final`, not on this folder; `docs/DECISIONS.md`); (609,200), (809,409) stay open.
>
> Integrator's note (run 17, i17i): since the third decision of run 17 (`docs/DECISIONS.md` §3) (609,200) and (809,409)
> are counted closed too, on their Lean proofs (`LeanRank.NoMSS809Closed`), not on this folder: none of the four is open.
>
> **Verdict (z26): holds.** At (223,167), (609,200), (809,409): rank `E_a(ℚ) = 1` (`dim Sel²` 5, 5, 3; pairing rank 2,
> 2, 0; at (809,409) the plain 2-descent suffices; `rank_second.py`, review z7's separate code, PARI and eclib's
> `mwrank` agree), `G` generates (the exact route; eclib's saturation and a Cremona–Siksek lower bound agree
> independently), and the bound and listing (`amax` 39, 18, 38, and the case `|a| = |a′|`) were recomputed and
> reproduced by the reviewer's own exact listing in Sage: only `t = 0` or `t = ±1`, degenerate. (195,28): holds
> through the partner map (`G1.partner_forms`, tier A, for `t ≠ 1`; `t = ±1` there are degenerate, `S = 197²`), and
> **also directly**: rank 1 on an explicit 2-isogenous curve by `rank_second.py`'s own pairing, then this folder's
> steps (4)–(7), in exact arithmetic (`../../../reviews/checks/z26/iso195_exact.py`, 10 s; review z26). **Status: computed (exact),
> resting on quoted theorems** (Mazur; reduction on torsion; the Cassels–Tate pairing in its Brauer–Manin form as
> `rank_second.py` computes it, for (223,167), (609,200) and the direct (195,28); Vélu's formula and the isogeny
> invariance of the rank for the direct (195,28); Silverman 1990; Cremona–Prickett–Siksek 2006, Theorems 2 and 15;
> Kodaira–Néron); **tier D; reviewed by a separate AI agent (z26): holds.** A second route to these four ratios that
> uses none of steps 2–9 of `SECOND_DESCENT_CHAIN.md` (no class step, no local step, no curve of the second descent;
> it shares steps 1 and 11, and step 10 for (195,28) through its partner).
>
> **Corrections (z26).** The partner step needs `t ≠ 1` (the Lean lemmas assume `t − 1 ≠ 0`), and `t = 1` is a
> degenerate value: `ea_dm.py`'s closing message now says so (integrator; the message printed the partner of a ratio
> not in its table in the wrong form, and `ea_dm.txt` was regenerated with `--write`: only those three lines changed;
> `# matches` and `--negative` 16 of 16 after it). The partner map is Lean (tier A), not "quoted".
> `ea_rank_table.txt`'s "1 ≤ rank ≤ 2" for (627,364): PARI finds two independent points on the minimal model, so rank
> `E_a` = 2 there (finder level; the lower bound in the table comes from the non-minimal model). (195,28): `E_a`'s own
> `Sel²` gives only `1 ≤ rank ≤ 3`, but a 2-isogenous curve gives rank 1 (above). NOTES' "PARI's float `ellheight`
> lies in each enclosure (a check)" checks the doublings, not the constants `B`, `U` (z26 checked those against Sage's
> Silverman bound). **Gap that stays:** no non-degenerate planted point in a proved rank-1 setting (none exists in
> B2's or z26's searches); z26's independent listing is the substitute check.

# E_a with two maps: Demjanenko–Manin at (195,28), (223,167), (609,200), (809,409)

Written with Claude (an AI model) for this project (agent builder b2, run 13, 28 November 2026 UTC). Experiment, not
counted: nothing here changes a census count. The owner decides whether and how it is counted.

## What is claimed

For each of (223,167), (609,200), (809,409): **if** the quoted theorems below hold, every rational `t` at which
`F0, F8, F4, L, U` are all squares is degenerate (`t ∈ {0, ±1, ∞}`). With the partner map
(`G1.partner_forms`, `G1.partner_forms_half` in Lean, tier A (z26); for `t ≠ 1`, and `t = 1` is degenerate), the same holds at (195,28), the partner of (223,167).
(609,200) and (809,409) are partners of each other and each is also done directly. This is a second route to these
four ratios, independent of the second descent of `SECOND_DESCENT.md` (it uses neither its class step nor its
curves); it shares with other closures in the repository the routines named below.

Status in `LEDGER.md` terms: an exact-arithmetic computation resting on quoted theorems (rank via the Cassels–Tate
pairing as `rank_second.py` computes it; Silverman's and Cremona–Prickett–Siksek's height bounds as the repository
quotes them). Not reviewed by anyone. I would put it in the same tier as `experiments/census_extended/theta3_18313_120/close_18313_exact.py`.

## The argument

`C: y² = F0·F8·F4` (in `t = u/v`), `S = m² + n²`, `c = 2Sm²n²`,
`E_a: Y² = (X + c)(X + 2Sm⁴)(X + 2Sn⁴)`, which is `y² = 2S(T+1)(n²T+m²)(m²T+n²)` (reviews z24) and `f0·g4·f8` of
`G1_FULL_SYSTEM.md` Result 3 after `X = cT`. Two maps `C → E_a`: `φ₁(t, y) = (ct², 2cy)`, `φ₂(t, y) = (c/t², 2cy/t³)`,
so `X(φ₁)·X(φ₂) = c²` (identities in `Z[m, n, t]`, checked by sympy in `ea_dm.py`).

1. Torsion: `E_a(Q)_tors = E_a[2]` (gcd of `#E(F_q)` over good `17 ≤ q < 1000` is 4).
2. Rank 1: complete 2-descent and Cassels–Tate pairing of `scripts/census/g1_full/rank_second.py`; lower bound from the
   Kummer image of a point `G` (a PARI finding, checked). Second program: review z7's own descent and pairing
   (`reviews/checks/z7/ct_mine.py`, written from z7's derivation) gives the same dimensions, pairing ranks and
   rank 1, with two seeds (`ea_rank_z7.py`; its real place is evaluated in mpmath, so a cross-check). PARI's
   `ellrank` gives `[1, 1]` at all three (a third program, as a check).
3. `ĥ(G)` enclosed exactly (doublings, Silverman's two-sided bounds on this model); every point of infinite order has
   `ĥ ≥ ĥ(G)/100²` (`exact_last_pair.lam_exact` on a minimal model reached by a checked change of coordinates); `G`
   saturated at 2 (Kummer map) and at every odd prime ≤ 97. So `G` generates `E_a(Q)` modulo torsion.
4. A point of `C` with `t ≠ 0, ∞` gives `P = aG + T`, `P' = a'G + T'` with `|(a² − a'²)ĥ(G)| ≤ B + U + 2 log c`. If
   `|a| ≠ |a'|` then `max(|a|, |a'|) ≤ amax`; the points `aG + T`, `a ≤ amax`, are listed. If `|a| = |a'|`,
   `X(P)·X(P + T'') = c²` for a torsion `T''`, which gives at most two values of `X` per `T''`. Every candidate with
   `X/c` a square gives `t = ±√(X/c)`, tested exactly on `C` and in the five forms.

| ratio | dim Sel² | pairing rank | ĥ(G) in | B + U + 2 log c ≤ | amax | candidates X | points of C found | five forms |
|---|---|---|---|---|---|---|---|---|
| (223,167) | 5 | 2 | [2.6986, 2.7008] | 212.531 | 39 | 160 | t = 0 (X(2G + T)) | t = 0 only (degenerate) |
| (609,200) | 5 | 2 | [6.6859, 6.6962] | 243.743 | 18 | 75 | t = ±1 (X(G) = c) | t = ±1 only (degenerate) |
| (809,409) | 3 | 0 | [3.3419, 3.3447] | 257.249 | 38 | 156 | t = 0 (X(2G + T)) | t = 0 only (degenerate) |

(195,28) itself: `dim Sel² = 5`, pairing 0, so only `1 ≤ rank ≤ 3`; it is closed through its partner (and, by review z26, directly through a 2-isogenous curve of rank 1: `../../../reviews/checks/z26/iso195_exact.py`).
The other open ratios (`ea_rank_table.txt`): rank E_a ≥ 2 at (440,279), (719,161), (991,263), bound 2 or 3 elsewhere;
the method does not apply there.

## Inputs, by kind

- **Quoted theorems:** Mazur's bound on torsion; injectivity of reduction on prime-to-q torsion; injectivity of the
  Kummer map on `E(Q)/2E(Q)`; the complete 2-descent and the Cassels–Tate pairing on Sel² as computed by
  `rank_second.full_selmer2`, `rank_second.DFull.pairing` (Cassels 1998; Skorobogatov §6.2; reviewed in
  `reviews/review_t2.md`, and through `rank0_ct.py` by z7); Silverman 1990 Theorem 1.1 and Cremona–Prickett–Siksek 2006
  (Theorems 2, 15, Proposition 8) as quoted in `sigma_exact.py`, `height_sides.py`, `exact_last_pair.lam_exact`
  (component groups: `I_n` cyclic of order n or ≤ 2, additive of order ≤ 4); the partner map (Lean, tier A (z26)).
- **PARI (cypari2) as a finder only:** the point `G` (ellrank, ellsaturation), the change of coordinates to a minimal
  model (ellminimalmodel), conic points inside `rank_second.py` (qfsolve). All three are checked exactly; they are
  stored in `ea_dm_hints.json` (except the conic points).
- **Floating point:** none in the conclusion. The printed decimals are roundings of exact rationals.

## Controls (`ea_dm_negative.txt`, 16 of 16 as required)

Refused: `2G`, `2G + T1`, `3G`, `11G`, `97G` in place of `G`; a point off the curve; a 2-torsion point as `G`; a
non-integral and a non-minimal minimal-model hint; the height search on `y² = x³ − 2` (it must see `(3, 5)`);
(195,28), where the exact rank bound is 3. A classifier forged to call `t = 0` a solution gives `ALERT`. Found: the
degenerate points of `C` at all three ratios (by the listing, at `a = 2, 1, 2`); a non-degenerate planted point
`t0 = 3` on the twist `y² = d·F0F8F4` of (11,2) with `d = 171601` (the listing finds it at `a = 1`; rank, minimal
model and saturation of that twist are not established, so this is a control of the listing only; in a rank-1
situation a point of `C` is rare, and none was found for `m < 120` with small multiples).

Extra check, not in the files: the listing extended to `a ≤ 150` finds no further point of `C` at any of the three.

## Files

- `ea_dm.py`, output `ea_dm.txt` (about 12 s here), `--negative` → `ea_dm_negative.txt` (about 60 s).
- `ea_rank_table.py`, output `ea_rank_table.txt` (about 14 s; uses PARI for the lower bounds' points).
- `ea_rank_z7.py`, output `ea_rank_z7.txt` (about 6 s): the rank step by z7's separate implementation.
- `ea_dm_hints.json`: the checked PARI hints.

Run from the repository root: `python3 -I experiments/census/ea_dm/ea_dm.py` (prints `# matches ea_dm.txt`).
Needs sympy and, for the conic points of `rank_second.py`, cypari2.
