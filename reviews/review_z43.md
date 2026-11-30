> Integrator's note (I16a, run 16): scripts, outputs and `LEAN_TARGETS_LOCAL_STEP.md` in `experiments/referee_z43/`. Paths under `/home/claude/conductor/` are the reviewer's working copies. Written by an AI model, not read by a person.

# z43 report

Written by an AI model (z43), not read by a person.

Started: Sun Nov 29 01:35:50 UTC 2026

## Log
- 01:36 read briefs; starting on LOCAL_STEP_SPEC.md.
- 01:39 Lean names of the spec: all 33 exist (grep); `quartic_b_degenerate` is in GaussDescent.lean (spec §5 puts it in SecondDescentIdentities.lean); 64 is not in `CoverDescentTable.masks` (spec §6 lists it among the masks).
- 01:39 own Python twin of Lean's four-class checker (`z43/fold4_twin.py`, 0.4 s): with lines at existing masks only, (195,28) needs `(2,3),(5,2)`, (440,279) `(2,3),(13,1)` for the class target R2 (2S·d0·d8 square); (223,167) class 37241 `(2,3),(17,1),(5,2)`; (719,161) class 115759 `(2,3),(5,1),(13,1),(17,1)`. Answers the spec's open question (Format A feasible, tiny). Controls fail as they should; degenerate classes in the final boxes.
- 01:45 WROTE `/home/claude/conductor/z43/LEAN_TARGETS_LOCAL_STEP.md` (T1–T7, data, controls). L4 can start.
- 01:47 own five-class residue test (`z43/five_local.py`, all primitive pairs, no normal form; split-prime map cross-checked against generic code at 17², 29²: equal): (195,28) cumulative 2⁶:2048 3²:512 5²:16 7²:8 17:4 37²:2 = local_bf_five.txt exactly; with N = 1 (2³ at 2): 2048, 512, 32, 24, 8, 2 — so 37¹ suffices for exclusion (spec §4 "not available"). Example: (1, 15i, 1+i, −1+i, 1+i) survives 2⁶, excluded at 3² by exhaustion of the 72 primitive pairs mod 9.
- 01:50 PARI recomputation (`z43/height_z43.py`, 112 s): every term of B, U, B_inf at (809,409), (609,200) agrees to 6 decimals; minimal models, u, r agree; Kodaira/c_p by elllocalred; m = 12, 24 agree; PARI ellheight(G) inside both enclosures; PARI normalisation = lim h(x(2^k G))/4^k.
- 01:52 Silverman 1990: NOT obtained (AMS PDF: client error through WebFetch; the scispace scan: fractions garbled, as the spec found). CPS preprint fetched by me: Table 1, Prop. 8, Thm 1, Thm 15 as HEIGHT_CONSTANTS.md records them.
- 01:54 new: B >= B'(CPS: Thm 15 upper side + Prop. 8/Table 1) EXACTLY at both ratios (`z43/cps_exact.py`: per-prime rationals r_p >= 0; B - B' = (1/2)log 2 at (809,409), 0 at (609,200)), also for the worst Tamagawa number of each type, and at the Theorem A curve of (627,364) (B = B'). So H1 no longer needs Silverman's unread fractions.
- 01:56 reran `local_step_sizes.py` (0.44 s, `# matches`), `height_readoff.py` (1.69 s, `# matches`); int16 `git status` clean.

## Final

Bottom line. (1) `LOCAL_STEP_SPEC.md`: every repository claim I checked holds (two small location errors); the
mathematical claim (only the exclusion half is used; reduction modulo `p^N` is sound for every `N`, so no Hensel)
**holds, with two gaps** (below). Its main open question is answered: **Format A works with masks that already
exist** — two lines per ratio for the class of `Q_b` at (195,28), (440,279), three or four at (223,167), (719,161)
— so the Lean target list (`/home/claude/conductor/z43/LEAN_TARGETS_LOCAL_STEP.md`, written 01:45) needs no new
checker, mask, normal form or Hensel lemma. (2) `HEIGHT_CONSTANTS.md`: every constant recomputed with PARI agrees;
Silverman 1990 was **not obtained** (AMS PDF refused, scan garbled), but the bound `B` that needed its unread
fractions is **implied exactly by Cremona–Prickett–Siksek** (Theorem 15 + Proposition 8 + Table 1, preprint fetched
by me) at both ratios and at the Theorem A curve. (3) Replacement texts below. No census count touched; nothing in
int16 edited (`git status` clean).

### Part 1. `LOCAL_STEP_SPEC.md`: verdicts

1.1 Repository facts. **Holds, two slips.** All 33 Lean names of §§2.1, 3, 5, 6, 7 exist where stated (grep:
`recs4` 2503, `exists_rec4` 2509, `line4` 2620, `exists_foldl_line4` 2651, `entryOk4` 2672, `no_point_of_entry4`
2682, `exists_classes4` 2373, `candA`/`candB` 2456/2460 of `CoverDescent.lean`; `table4` and `masks` in
`CoverDescentTable.lean` 326, 103; `alpha0_mem_D0` … `forms_of_fullSquares` in `GaussValuation.lean`; `inv25`,
`inv64`, `Q_scale`, `law16Check`, `exists_sq_modEq_pow`, `sq_lift`, `gsqM_lift_*`, `padic_*_of_forall` in the files
named). Slips: `quartic_b_degenerate` is in `GaussDescent.lean`, not `SecondDescentIdentities.lean` (§5); **64 is
not in `masks`** (§6 "masks exist for … and 64"): `sq64`, `gs64`, `mask64c` exist in `CoverDescent.lean` 1747–1750
for `law16Check` only, and `line4` silently skips a modulus without masks. `recs4` enumerates all `M²` pairs and
`kills` only `P¹` (read). Sizes: 3,428 / 3,812 / 5,864 / 6,632 (five) and 3,552 / 4,704 / 7,924 / 10,228 (four)
recomputed by hand from `(p^N + p^(N−1))·|R|`; primes of change equal `local_bf_five.txt`, `local_bf_four.txt`;
`|D_j|`, candidate sizes (1,024, 4,096) equal my twin's; 47/48 primes, 1.6·10⁷ / 2.8·10⁸, 1.9·10⁶ / 4.8·10⁶ and
"46 of 76" (`local_bf_mutation.txt`, last line) check. `local_step_sizes.py` rerun: `# matches`.

1.2 "Only the exclusion half is used; residues modulo `p^N` are sound for every `N`; no Hensel" (§§2.2, 2.3, 3.1).
Restated: for coprime `u, v ∈ ℤ` and `δ_j, β_j ∈ ℤ[i]` with `ℓ_j(u, v) = δ_jβ_j²`, the residues satisfy
`ℓ_j(u, v) ≡ δ_jβ_j² (mod p^N)` with `(u, v)` primitive mod `p`, for every `N ≥ 1`; so a tuple with no such residues
is the tuple of no solution. **Holds** (one line). The place in the chain: `SECOND_DESCENT_CHAIN.md` step 3, first
paragraph: "For every prime `p` some primitive `(u, v) ∈ ℤ_p²` must realise the five classes …" (the necessary
condition) and "Ingredients: Hensel's lemma (a unit `≡ 1 mod π⁵` of `ℤ_2[i]` is a square; a unit of `ℤ_p` that is a
residue is a square) **[by hand, standard]**". Hensel is used by the three programs to read a class off a residue
and for exactness, not by the exclusion itself. **Gaps:** (a) §2.2's "it implies the other two [forms]" needs `δ_j`
squarefree at `p` (then `v_w(β_j²) ≥ −1` forces `β_j` integral); true for every element of the `D_j`, unstated.
(b) Format B's check (c) looks a global `δ` up by its *local class*: without Hensel that identification needs either
the global `δ` itself in the residue test or a kernel-checked witness `δ ≡ ρ·s² (mod p^N)`; the sentence
"Soundness theorem: Lemma A, Lemma B, and the definition of the residue test … so no Hensel" is right only then.
**My test** (`z43/five_local.py`, own code from the definitions of §2.1, all primitive pairs, no normal form; the
split-prime map cross-checked against generic code at 17², 29²: equal): (195,28), five classes, cumulative
2⁶:2048 3²:512 5²:16 7²:8 17:4 37²:2 — equal to `local_bf_five.txt` — and the two survivors are the degenerate
tuples. Example: `(1, 15i, 1+i, −1+i, 1+i)` survives 2⁶ and is excluded at 3² (none of the 72 primitive pairs mod 9
has all five `ℓ_j ∈ δ_j·(ℤ[i]/9)²`). **New:** with `N = 1` at every odd prime and 2³ the count is
2048, 512, 32, 24, 8, **2**: `37¹` suffices for exclusion (§4 lists this as not available).

1.3 Format A (§6), the open question. **Answered: feasible at existing masks.** My twin of Lean's checker
(`z43/fold4_twin.py`, from the Lean source, Lean order, no dedup in `step4`): lines `(2,3),(5,2)` at (195,28) leave 8
boxes with `(d0, d8) ∈ {(1,2), (7,14)}`; `(2,3),(13,1)` at (440,279) leave 4 with `{(2,1), (62,31)}`; `2S·d0·d8` is a
square in all. (223,167): `(2,3),(17,1),(5,2)`, class 37241; (719,161): `(2,3),(5,1),(13,1),(17,1)`, class 115759.
With all 16 masked moduli the four-class fold leaves exactly the two degenerate tuples at all four ratios. Controls:
any one line fewer fails; the exact classes of the degenerate points lie in the final boxes; `Vb` identities by sympy.
Targets T1–T7, data, forged controls: `LEAN_TARGETS_LOCAL_STEP.md`.

1.4 Smaller points. **Hold** as written: Lemma C, C1, C2, Lemma Q (read step by step; Q3's case split correct; not
on the critical path). Remark: for Gaussian classes `|R| = 1` suffices at inert `p` (rational units are squares in
`ℚ_{p²}`) and `|R| = 2` at 2 (−1 = i²), so the sizes of §4 are upper bounds.

### Part 2. `HEIGHT_CONSTANTS.md`: verdicts

2.1 Recomputed (PARI 2.17.4 via cypari2, `z43/height_z43.py`, 112 s), both ratios: `log|Δ|/6`, `log⁺|j|/6`,
`log⁺|b₂/12|`, `log 2*`, `h(j)/12`, `B = 92.352208 / 87.955001`, `U = 85.434254 / 81.708966`, `B_∞ = 4.109321 /
5.172382`: **agree** (≤ 5·10⁻⁷). Minimal models (`u = 25640`, `r = −309974405294991364`; `u = 641`,
`r = −42180483610395521`), the lists of multiplicative/additive primes with `v_p(Δ_min)`, and `m = 12 / 24`:
**agree**. `ellheight(G) = 3.343186 ∈ [3.341943, 3.344656]`, `6.691320 ∈ [6.685869, 6.696225]`; PARI's normalisation
is the limit `h(x(2^k G))/4^k` (`k = 10`: differences 1·10⁻⁵, 3·10⁻⁶). Sanity: `h − ĥ ∈ [−U, B]` on `kG + T`, `k ≤ 12`.

2.2 Component groups (H4). **Holds by PARI's Tate algorithm** (`elllocalred`): (809,409): 2 `I₂*`, 3, 7, 29 `I₀*`
(all `c_p = 4`), 409, 641, 809 `I₄` (`c_p = 4`); (609,200): 2 `I₁₂*` (4), 3 `I₄` (2), 5 `I₈` (2), 7 `I₄` (4), 29 `I₄`
(2), 409, 809 `I₀*` (4), 641 `I₄` (4). Multiplicative `c_p | n_p`; additive `c_p ≤ 4`; so `m` kills every component
group. Ogg's formula agrees at 2 (`22 = 6 + 17 − 1`, `12 = 6 + 7 − 1`). PARI is not a proof; the citation (a table of
Kodaira types) stays unopened.

2.3 Silverman 1990. **Not obtained**: WebFetch of the AMS PDF: client error; the scispace scan: Theorem 1.1, 4.1,
5.5 fractions illegible (the same as the spec found); a secondary source (arXiv 1607.04558) does not restate it. So
the non-archimedean part of Theorem 1.1/4.1 is **not checked**. CPS preprint (my own fetch): Table 1, Proposition 8
(`inf Ψ_v = 0`, `sup Ψ_v = (α_v + ord_v(Δ/Δ_min)/6) log q_v`, no minimality assumed), Theorem 1, Theorem 15 and "our
canonical height is double Silverman's" read as §3 of the spec records them (an AI reading of a preprint).

2.4 **New: `B` does not need Silverman's fractions.** On the same model, `B′ := [Theorem 15 upper side] + Σ_p
(α_p + ord_p(Δ/Δ_min)/6) log p` bounds `h − ĥ` (CPS eq. (1) + Prop. 8). The archimedean parts of `B` and `B′`
coincide, so `B − B′ = Σ_p r_p log p`, `r_p = v_p(Δ_min)/6 + max(0, −v_p(j))/12 − α_p` (exact rationals,
`z43/cps_exact.py`): all `r_p ≥ 0`; `B − B′ = ½ log 2` at (809,409) (from 2, `I₂*`), `0` at (609,200), and also `0`
at the Theorem A curve of (627,364) (`B = 57.298`, `ĥ(G) = 20.0067` inside its enclosure). Also true with the worst
Tamagawa number of each type. Hence H1 (both sides) holds given CPS (as read) and PARI's Kodaira symbols. Rows 125–126
of the table ("could not be checked") can be replaced (text below).

2.5 Label "Theorem 1" vs "Theorem 1.1": **differs, label only** (confirmed in the scan's heading). Places:
`exact_last_pair.py` 290 (docstring), 763 and 856 (**printed**: changing them changes `exact_last_pair.txt`),
`ea_dm.py` 33, `experiments/ea_dm/NOTES.md` 87, `SHEET_627_364.md` 58, `LEDGER.md` 192.

### Part 3. Exact replacement text

R1. `SHEET_809_409.md` step 5, "**(a) cited:** Silverman, Math. Comp. 55 (1990), Theorem 1.1, as quoted in
`scripts/g1_full/height_sides.py` (read by AI models; `REFERENCES.md`: "Verified")." →
"**(a) cited:** `U`: Cremona–Prickett–Siksek, J. Number Theory 116 (2006), Theorem 15 (lower side, Silverman's
archimedean bound) and Proposition 8 (`inf Ψ_p = 0`), as quoted in `scripts/g1_full/height_sides.py`; `B`: the form
of eclib's `htconst.cc` (Silverman, Math. Comp. 55 (1990), Theorem 1.1, doubled), a paper nobody in this project
has read (`height_sides.py`: "Silverman's paper has not been seen"; its fractions are illegible in the only scan
opened, `nine_ratios_specs/HEIGHT_CONSTANTS.md` §1); `B` is at least the bound of Cremona–Prickett–Siksek Theorem
15 (upper side) with Proposition 8 and Table 1 on this model, with PARI's Kodaira symbols and Tamagawa numbers
(`92.006 ≤ 92.352`; review z43). Both read by AI models in the authors' preprint of 13 February 2005."
R2. `HEIGHT_CONSTANTS.md` §4, rows "non-archimedean part of `B`" and "`h(j)/12` in `B`", status column → "**implied
by [CPS]** (review z43): with the archimedean parts equal, `B − B′ = Σ_p (v_p(Δ_min)/6 + max(0, −v_p(j))/12 − α_p) log p
≥ 0` term by term (Table 1, PARI's `elllocalred`): `½ log 2` at (809,409), `0` at (609,200). Silverman's Theorem
1.1/4.1 still not read (AMS PDF unreachable)". Row "`m = lcm(12, n_p)`", status → "consistent with PARI's
`elllocalred` (z43): all `c_p` listed in review z43 §2.2; no source opened". §4 last paragraph, first sentence →
"No value in the repository was found to differ from a source statement that could be read; the fractions of
Silverman's Theorems 1.1 and 4.1 were not read, and are not needed at these two ratios (review z43: `B` is at
least the bound of [CPS] Theorem 15, Proposition 8 and Table 1)."
R3. `HEIGHT_CONSTANTS.md` §6 item 2, append: "(Optional since review z43: `B` follows from [CPS] items 3–5.)"
R4. Labels: in `exact_last_pair.py` 290 "(Silverman 1990, Thm 1," → "(Silverman 1990, Thm 1.1,"; 763 "(Silverman
1990, Thm 1)" → "(Silverman 1990, Thm 1.1)"; 856 "'Silverman 1990 Theorem 1; " → "'Silverman 1990 Theorem 1.1; ", then
regenerate `exact_last_pair.txt` with `--write` (about ten seconds with the stored hints) and the manifest; `ea_dm.py`
33 and `experiments/ea_dm/NOTES.md` 87 "Silverman 1990 Theorem 1" → "Silverman 1990 Theorem 1.1"; `SHEET_627_364.md`
58 "Theorem 1);" → "Theorem 1.1; the form of `B` as in `SHEET_809_409.md` step 5, implied by Cremona–Prickett–Siksek
Theorem 15, Proposition 8 and Table 1 on this curve, review z43);"; `LEDGER.md` 192 "Silverman 1990, Theorem 1;" →
"Silverman 1990, Theorem 1.1 (not read by anyone in the project; where its non-archimedean part enters `B`, at
(809,409), (609,200) and Theorem A, `B` is at least the [CPS] bound, review z43);".
R5. `ea_dm.py` 30–33, "from exact doublings and Silverman's bounds … Silverman 1990 Theorem 1, Cremona-Prickett-Siksek
2006)." → "from exact doublings and the bounds h - hhat <= B, hhat - h <= U on this integral model
(exact_last_pair.height_bounds; U: Cremona-Prickett-Siksek 2006 Theorem 15 and Proposition 8 as quoted in
height_sides.py; B: eclib's form of Silverman 1990 Theorem 1.1, and at least the Cremona-Prickett-Siksek bound of
Theorem 15, Proposition 8 and Table 1 on this model, review z43)." (docstring only; `ea_dm.txt` unchanged.)
R6. `SECOND_DESCENT_CHAIN.md` step 3, "Ingredients: Hensel's lemma (…) **[by hand, standard]**;" → "Ingredients: for
the exclusion of a tuple only reduction modulo `p^N` (a solution's residues satisfy every congruence, for every `N`;
`nine_ratios_specs/LOCAL_STEP_SPEC.md` Lemma A; review z43 recounted (195,28) this way by exhaustion, and found
`37¹` enough); Hensel's lemma (…) **[by hand, standard]**, used by the programs to read a class off a residue and for
exactness;".
R7. `LOCAL_STEP_SPEC.md` §5: "`quartic_b_degenerate` (`SecondDescentIdentities.lean`)" → "(`quartic_b`,
`coords_quartic_b`: `SecondDescentIdentities.lean`; `quartic_b_degenerate`: `GaussDescent.lean`)". §6 Format A,
"masks exist for 5, 8, 13, 17, 25, 29, 37, 41, 53, 61, …, 113, and 64 (`sq64`, `gs64`)" → "`masks` has 5, 8, 13, 17,
25, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113; 64 has `sq64`, `gs64` but is not in `masks` (a line `(2, 6)` is
skipped)". §6 Format A, "*Obstacle:* … It is the thing to try before any Lean work, …" (to the end of the bullet) →
"*Not an obstacle* (review z43, a Python twin of `line4`): lines `(2,3),(5,2)` at (195,28) and `(2,3),(13,1)` at
(440,279) leave only boxes with `2S·d0·d8` a square; `(2,3),(17,1),(5,2)` at (223,167) and `(2,3),(5,1),(13,1),(17,1)`
at (719,161) give the classes 37241, 115759; `z43/LEAN_TARGETS_LOCAL_STEP.md`." §2.2, after "it implies the other two
for every `N` (§3.1)" insert "(for `δ_j` squarefree at `p`, as every element of the `D_j` is: then `β_j` is integral)".
§6 Format B, "*Soundness theorem:* Lemma A, Lemma B, and the definition of the residue test" → "*Soundness theorem:*
Lemma A, Lemma B, the definition of the residue test, and either the residue test on the global `δ` or a
kernel-checked witness `δ ≡ ρ·s² (mod p^N)` for its local representative `ρ` (without one of them the lookup by local
class needs Lemma C)". §4 "Not available" bullet: after "whether `37¹` or `13²` suffices" insert "(at (195,28), five
classes, `37¹` and `N = 1` at every odd prime, with `2³`, suffice: review z43)"; after "whether a smaller set of primes
suffices for the reduced target R2" insert "(yes: `8` and `25` at (195,28), `8` and `13` at (440,279), four classes in
Lean's candidate lists: review z43)". `NOTES.md` finding 3, "whether its lines at moduli up to about 128 suffice at
(195,28), (440,279) is not known and was not computed." → "its lines at 8 and 25, resp. 8 and 13 suffice at
(195,28), (440,279) (review z43)."

### LEDGER row proposals (Tier D; documentation; no count changes)
- New: "**The class of `Q_b = L1·L3·L5·L6` from the four-class Lean checker at existing masks (Format A), a target
  list** (run 16; review z43): the fold of `line4` from `candA × candA × candB × candB` with lines `(2,3),(5,2)` at
  (195,28), `(2,3),(13,1)` at (440,279), `(2,3),(17,1),(5,2)` at (223,167), `(2,3),(5,1),(13,1),(17,1)` at (719,161)
  leaves only boxes with `2S·c·d0·d8` a square (`c` = 1, 1, 37241, 115759); computed by a Python twin of the Lean
  checker, not yet kernel-checked; when T1–T7 are built, step 3 of the chain **as used by step 4** is tier A at these
  four ratios (not the five-class two-tuple statement) | `z43/LEAN_TARGETS_LOCAL_STEP.md` | `fold4_twin.py`, `fold4_min.py`, `cert_data.py`".
- The `nine_ratios_specs/` row: "reviewed by a separate AI agent (z43): holds with gaps (two location slips; two
  unstated hypotheses in §§2.2, 6); Format A feasible at existing masks; `37¹` suffices at (195,28); the height
  constants recomputed with PARI agree; `B` implied by Cremona–Prickett–Siksek, so Silverman 1990's unread fractions
  are not needed; Silverman 1990 still not obtained".
- Row 157 (Demjanenko–Manin on `E_a`): after "Silverman 1990 and Cremona–Prickett–Siksek 2006, Theorems 2 and 15,"
  insert "(since review z43 `B` and `U` rest on Cremona–Prickett–Siksek alone: Theorem 15, Proposition 8, Table 1 with
  PARI's Kodaira symbols and Tamagawa numbers)".
- Row 192 (Tier E): as R4.

### CI lines (2 shared cores, `nice -n 10`, `PYTHONDONTWRITEBYTECODE=1`)
- `python3 -I experiments/research-pairing/nine_ratios_specs/local_step_sizes.py` — 01:55 UTC, 0.44 s, `# matches`.
- `python3 -I experiments/research-pairing/nine_ratios_specs/height_readoff.py` — 01:55 UTC, 1.69 s, `# matches`.
- Review scripts in `/home/claude/conductor/z43/` (outputs `*.txt` beside them), 01:56 UTC: `fold4_twin.py` 0.5 s,
  `fold4_min.py` 0.4 s, `cert_data.py` 0.02 s, `degen_check.py` 0.02 s, `vb_check.py` 0.4 s, `five_local.py` 1.9 s,
  `five_split_check.py` 31 s, `height_z43.py` 112 s (PARI), `height_627.py` 0.06 s, `cps_exact.py` 0.06 s.

### Not done
No Lean written or built (the kernel will decide T1–T7). Silverman 1990 not read. The printed CPS article not opened
(preprint only). Five-class exclusion tested on (195,28) only. `exact_last_pair.py` not rerun.
