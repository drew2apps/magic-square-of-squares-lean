Written by an AI model, not read by a person.

> Integrator's note (run 17, I17a): since run 16 the census counts (195,28) and (223,167) as closed (Lean, end to end: `LeanRank.NoMSS195Final.no_mss_195_28`, `no_mss_223_167`; the owner's decision of 29 November 2026, `docs/DECISIONS.md`): 425 listed, 418 closed, 7 open. `LEDGER.md`'s row "9 open" is now the row "7 open". The ratio(s) of this file stay open. The text below is as delivered.
>
> Integrator's note (run 17, i17f): since run 17 the census also counts (991,263), (627,364), (719,161) and (440,279) as closed (Lean, end to end: `LeanRank.NoMSS991Census`, `LeanRank.NoMSS719Census`, the census's form `|b + d| : |h + f|`, both orders; X9's case split with the five-class local step; the owner's decision of 30 November 2026, `docs/DECISIONS.md` §2): 425 listed, 422 closed, 3 open. `LEDGER.md`'s row "7 open" is now the row "3 open". Three of the nine stay open: (609,200), (809,409), (861,620).
>
> Integrator's note (run 17, i17i): since the third decision of run 17, the same day (`docs/DECISIONS.md` §3), the census also counts (861,620), (609,200) and (809,409) as closed (Lean, end to end: `LeanRank.NoMSS861Final`, `LeanRank.NoMSS809Closed`, the census's form, both orders; the rank 0 of their curves by build agent K8's full 2-descents over `ℚ × ℚ(i)` and `ℚ × ℚ(√2)`): 425 listed, 425 closed, 0 open; none of the nine is open, and `LEDGER.md` has no row of open ratios.

# The height statements behind (809,409) and (609,200), with their sources

28 November 2026 (UTC), agent `spec` (research round 10). A citation check, not a proof and not a certificate.
**Nothing here changes the census; both ratios stay open** (`LEDGER.md`, tier B, row "9 open"). The argument
checked is the one the sheets chose: Demjanenko–Manin on `E_a` (`experiments/census/ea_dm/`, tier D; `SHEET_809_409.md`
steps 5, 6, 8; `SHEET_609_200.md`). No mathematics was recomputed: the numbers are those of `ea_dm.txt`, split term
by term by `height_readoff.py` in this folder (it calls the repository's own functions and asserts that the terms
add up to what they return).

Status words used in the last column of the tables:

- **matches**: the repository's value equals the source statement *as I read it through a fetch tool* (an AI
  reading of a PDF, not a person's; the copy opened is named);
- **differs**: it does not;
- **could not be checked**: the source, or the relevant fraction in it, could not be read.

"Matches" is therefore weaker than "checked by a person". The one-hour checklist at the end is for a person.

## 1. Sources: what was opened, and how

| source | what was opened | what could be read |
|---|---|---|
| **[Sil90]** J. H. Silverman, *The difference between the Weil height and the canonical height on elliptic curves*, Math. Comp. 55 (1990), no. 192, 723–743 | the AMS page `ams.org/journals/mcom/1990-55-192/S0025-5718-1990-1035944-5/` (title, author, volume, pages, abstract: confirmed); the AMS PDF could **not** be opened (client error); a third-party scan (`scispace.com/pdf/the-difference-between-the-weil-height-and-the-canonical-yxtav121kp.pdf`) was read through the fetch tool | Theorem 1.1 is on p. 725, for a number field `K` and a Weierstrass equation with coefficients in the ring of integers; its shape is `−(·)h(j) − μ(E) − 0.973 ≤ ĥ(P) − ½h(x(P)) ≤ μ(E) + 1.07`, with `μ(E)` built from `h(Δ)`, `h_∞(j)`, a `b₂` term and `log 2*`; Theorem 4.1 (p. 730, non-archimedean, attributed to Tate); Theorem 5.5 (p. 737, archimedean), with the constants 0.973 and 1.07. **The fractions (1/8, 1/12, 1/24, 1/2) were garbled in the scan and could not be read.** |
| **[CPS]** J. E. Cremona, M. Prickett, S. Siksek, *Height difference bounds for elliptic curves over number fields*, J. Number Theory 116 (2006), no. 1, 42–68 | the authors' preprint on Siksek's page (`samirsiksek.github.io/siksek.github.io/papers/cps7.pdf`, marked as submitted 13 February 2005), read through the fetch tool. **Not the printed article**: theorem numbers in print could differ. One cross-check of the numbering: Müller–Stoll (below) cite "[CPS06, Proposition 8]" for the same statement | equations (1), (6), (8), (11); Theorems 1, 2, 15; Propositions 3, 8; Lemma 4; Table 1 (details in §3) |
| **[CS]** J. Cremona, S. Siksek, *Computing a lower bound for the canonical height on elliptic curves over ℚ*, ANTS VII, Lecture Notes in Computer Science 4076 (2006), 275–286 | the authors' preprint (`warwick.ac.uk/~maseap/papers/heightlb9.pdf`); the Warwick repository record (bibliographic data) | Lemma 1 (local height on `E₀(ℚ_p)`), Lemma 3 (archimedean constant `α`, for `E₀(ℝ)`), Proposition 2, Theorem 1, and the remark in the introduction that a bound `μ` on the points of good reduction gives `μ/c²` for all non-torsion points, `c` the l.c.m. of the Tamagawa indices. **Not cited by the repository**; listed because `lam_exact` follows the same plan |
| **[Sik95]** S. Siksek, *Infinite descent on elliptic curves*, Rocky Mountain J. Math. 25 (1995), 1501–1538 | the author's preprint (`samirsiksek.github.io/siksek.github.io/papers/infart2.pdf`, dated 5 February 1995); journal, volume and pages are **as given in the task brief, not confirmed** from the copy | Theorem 3.1 (index bound), the Hermite constants (`γ₁ = 1`), the normalisation `ĥ = lim 4⁻ⁿ h(2ⁿP)`. **Not cited by the repository** |
| **[MS]** J. S. Müller, M. Stoll, *Computing canonical heights on elliptic curves in quasi-linear time* (LMS J. Comput. Math., 2016, going by the publisher's file name in a search result; journal data not confirmed) | the author's copy (`mathe2.uni-bayreuth.de/stoll/papers/ellheights-arXiv-v2.pdf`) | Remark 3.1: their normalisation is that of [CPS], twice Silverman's; the proof of Lemma 4.3 quotes [CPS, Proposition 8] |
| Dem'yanenko, Doklady 171(6) (1966); Manin, Izv. 3(3) (1969) | **not opened**; listed in `REFERENCES.md` (lines 62, 63) | nothing; and no statement of theirs is used (§2, H5) |
| Bruin–Stoll, two-cover descent (Math. Comp. 78 (2009), arXiv:0803.2052) | **not opened** | not used at these two ratios (it enters `GAUSS_DESCENT.md` §4 and Theorem A only) |
| Kodaira–Néron (component groups) | **not opened**; the repository names it without a reference | see H4 |

`scripts/census/g1_full/height_sides.py` (its docstring) says of the repository's own reading: the statements of [CPS]
were read from the paper by an AI model, and Silverman's paper "has not been seen", only its quotation in
[CPS, Theorem 15]. `REFERENCES.md` marks [CPS] "citation from memory" (line 159) and [Sil90] "Verified" (line 74;
the row verifies the reference, not the constants). `SHEET_809_409.md` step 5 cites Silverman's Theorem 1.1 "as
quoted in `height_sides.py`" and repeats "Verified"; but `height_sides.py` quotes only [CPS, Theorem 15], not
Theorem 1.1, so the chain of quotation for the lower side of Theorem 1.1 (the term `h(j)/12` of `B`) ends at
`sigma_exact.py` and `exact_last_pair.py`, with no record of who read it.

## 2. The statements the argument uses

Curve and points (`ea_dm.py` lines 11–16, 81–88): `c = 2Sm²n²`, `E_a: Y² = (X + c)(X + 2Sm⁴)(X + 2Sn⁴)`, an integral
model with `a₁ = a₃ = 0`; `C: y² = F0·F8·F4`; `φ₁(t, y) = (ct², 2cy)`, `φ₂(t, y) = (c/t², 2cy/t³)`, so
`X(φ₁)·X(φ₂) = c²`. Heights: `h(x) = log max(|a|, |b|)` for `x = a/b` in lowest terms (`sigma_exact.hnaive`), and
`ĥ(P) = lim 4⁻ᵏ h(x(2ᵏP))` ("PARI's normalisation", twice Silverman's). `G` is the stored point
(`ea_dm_hints.json`), checked to lie on `E_a`.

- **H1 (two-sided bound on this model).** For every `P ∈ E_a(ℚ)`, `P ≠ O`: `−U ≤ h(x(P)) − ĥ(P) ≤ B`, with
  `B = log|Δ|/6 + log⁺|j|/6 + log⁺|b₂/12| + log 2* + h(j)/12 + 1.946` and
  `U = log|Δ|/6 + log⁺|j|/6 + log⁺|b₂/12| + log 2* + 2.14` (`2* = 2` if `b₂ ≠ 0`, else 1; `Δ`, `j`, `b₂` of this
  model). Code: `exact_last_pair.height_bounds`, lines 289–294. Cited there: Silverman 1990, "Thm 1", doubled.
- **H2 (enclosure of `ĥ(G)`).** `(h(x(2ᵏG)) − B)/4ᵏ ≤ ĥ(G) ≤ (h(x(2ᵏG)) + U)/4ᵏ`, from H1 at the point `2ᵏG` and
  `ĥ(2ᵏG) = 4ᵏĥ(G)`; `2ᵏG` is computed exactly (`ea_dm.enclose`, lines 213–221; `k = 8`, resp. 7).
- **H3 (points in `E₀` everywhere, minimal model).** On a model that is integral and minimal at every prime, for
  `Q ∈ E(ℚ)`, `Q ≠ O`, with `Q ∈ E₀(ℚ_p)` for every `p`: `h(x(Q)) − ĥ(Q) ≤ B_∞ := log⁺|j|/4 + log⁺|b₂/12| + log 2* +
  1.946`. Code: `exact_last_pair.lam_exact`, lines 391–411. Cited there: [CPS] Theorems 2 and 15; Silverman 1990 p. 737.
- **H4 (multiples land in `E₀`).** With `m = lcm(12, v_p(Δ_min) for the primes of multiplicative reduction)`, `mP ∈
  E₀(ℚ_p)` for every `p` and every `P ∈ E(ℚ)` (`lam_exact`, lines 407–409; "Kodaira–Néron", no reference: `I_n` has
  a cyclic component group of order `n`, or of order at most 2 when non-split; additive types have component
  groups of order at most 4).
- **H4′ (lower bound for non-torsion points).** If a point `P` of infinite order had `ĥ(P) < need`, then `Q = mP`
  would have `h(x(Q)) < m²·need + B_∞ =: hb`, so `x(Q) = a/e²` with `|a|, e² ≤ X0 := ⌊exp(hb)⌋`; an exhaustive search
  finds no rational point with such an `x`. Hence `ĥ(P) ≥ need` for every point of infinite order. Here
  `need = ĥ_hi(G)/100²` (`ea_dm.py` line 313).
- **H4″ (index).** With rank 1: `G = k·G₁ + T`, `k² = ĥ(G)/ĥ(G₁) ≤ ĥ_hi(G)/need = 100²`. Saturation at every prime
  `≤ 97` then gives `k = 1`. (This is the rank-one case of [Sik95, Theorem 3.1]; no geometry of numbers is needed
  and the repository cites nothing for it.)
- **H5 (the Demjanenko–Manin inequality).** For a point of `C` with `t ≠ 0, ∞`, `P = φ₁ = aG + T`, `P′ = φ₂ = a′G + T′`:
  `|(a² − a′²)·ĥ(G)| = |ĥ(P) − ĥ(P′)| ≤ B + U + 2 log c`, because `|h(c²/x) − h(x)| ≤ log c²` for a non-zero
  rational `x` and the integer `c`, and H1 at `P` and `P′`. If `|a| ≠ |a′|` then
  `max(|a|, |a′|) ≤ amax := ⌊((B + U + 2 log c)/ĥ_lo(G) + 1)/2⌋` (`ea_dm.py` lines 42–46, 252–256). This inequality is
  derived in the script's docstring; **no theorem of Dem'yanenko or Manin is quoted or needed** for it (their
  names are used for the method: two maps to a curve of rank 1).

## 3. What the sources say (as read through the fetch tool; paraphrased)

**[CPS], preprint.**

- Normalisation (§§3–4, equations (6), (8), (11)): the naive height is the logarithmic height of `x(P)` (no factor
  ½), the canonical height is the sum of their local heights, and it is twice Silverman's; their local height is
  `2λ^{Sil, paper}`, equal to `2λ^{Sil, book} + (1/6)·log|Δ|_v`.
- Equation (1): `h(P) − ĥ(P)` is the normalised sum over all places of bounded functions `Ψ_v`
  (naive local height minus canonical local height).
- Theorem 1: lower bound by archimedean constants `δ_v` only; upper bound by archimedean constants `ε_v` plus, at each
  finite place, `(α_v + (1/6)·ord_v(Δ/Δ_min))·log q_v`, `α_v` from Table 1.
- Theorem 2: for a point lying in `E₀(K_v)` at every finite place, the same two-sided bound holds with the finite
  places removed.
- Proposition 3: `Ψ_v` vanishes identically at a finite place of good reduction. Proposition 8: at a finite place,
  `inf Ψ_v = 0` and `sup Ψ_v = (α_v + (1/6)·ord_v(Δ/Δ_min))·log q_v / n_v`; in its proof `Ψ_v` is zero on `E₀(K_v)`
  (minimal model; other models through Lemma 4).
- Theorem 15, attributed to Silverman's paper, page 737, for `E/ℂ` and every `P ∈ E(ℂ)`:

      −(1/6)log⁺|Δ| − (1/6)log⁺|j| − log⁺|b₂/12| − log 2* − 2.14
          ≤ log max{1, |x(P)|} − λ(P) ≤
      (1/6)log⁺|Δ⁻¹| + (1/4)log⁺|j| + log⁺|b₂/12| + log 2* + 1.946,

  with `2* = 2` if `b₂ ≠ 0` and 1 otherwise.
- Table 1: `α_v` by Kodaira type and Tamagawa index: 0 when the index is 1; `I_m`: `m/4` (`m` even, index 2 or `m`),
  `(m² − 1)/(4m)` (`m` odd, index `m`); III: 1/2; IV: 2/3; `I*₀`: 1; `I*_m`: 1 (index 2) or `(m + 4)/4` (index 4);
  IV*: 4/3; III*: 3/2.

**[Sil90], scan.** Theorem 1.1 (p. 725), Theorem 4.1 (p. 730), Theorem 5.5 (p. 737) exist with the shapes given in
§1; the constants 0.973 (lower side) and 1.07 (upper side) of `ĥ − ½h` are legible in Theorem 1.1 and in Theorem
5.5; the fractions are not. The repository's "Theorem 1" is the paper's **Theorem 1.1**; its "p. 737" is the page
of Theorem 5.5.

**[Sik95], preprint.** Theorem 3.1: if no point of infinite order has canonical height at most `λ` and `P₁, …, P_r`
span a sublattice of full rank of `E(K)` modulo torsion, the index is at most `R(P₁, …, P_r)^{1/2}·(γ_r/λ)^{r/2}`,
`γ₁ = 1`. For `r = 1` this is `k ≤ (ĥ(G)/λ)^{1/2}`.

**[CS], preprint.** Lemma 1: on `E₀(ℚ_p)` the local height is `log max{1, |x|_p}` (so the local difference is zero
there); the passage from points of good reduction to all points divides the bound by `c²`.

## 4. Constant by constant

| constant | where used | value there | source statement | status |
|---|---|---|---|---|
| 2.14 in `U` | `exact_last_pair.py:294`; `sigma_exact.py:184`; `height_sides.py:100` | `214/100` | [CPS, Thm 15], lower side: 2.14 (= 2 × Silverman's 1.07, legible in the scan) | **matches** |
| coefficients of `U`: `1/6`, `1/6`, `1`, `1` on `log|Δ|`, `log⁺|j|`, `log⁺|b₂/12|`, `log 2*` | `exact_last_pair.py:293` | as written | [CPS, Thm 15], lower side, with `log⁺|Δ| = log|Δ|` for a non-zero integer `Δ`; and no finite place contributes because `inf Ψ_v = 0` [CPS, Prop. 8] | **matches** |
| 1.946 in `B` and in `B_∞` | `exact_last_pair.py:294`, `:411`; `sigma_exact.py:183` | `1946/1000` | [CPS, Thm 15], upper side: 1.946 (= 2 × Silverman's 0.973, legible in the scan) | **matches** |
| `B_∞ = log⁺|j|/4 + log⁺|b₂/12| + log 2* + 1.946` (H3) | `exact_last_pair.py:411` | (809,409): 4.109321; (609,200): 5.172382 | [CPS, Thm 15] upper side with `log⁺|Δ⁻¹| = 0` (integer `Δ`), and `Ψ_v = 0` on `E₀` at every finite place of a minimal model [CPS, Thm 2 and the proof of Prop. 8] | **matches**, with a remark: [CPS, Thm 2] is printed with their own constant `ε_v` at the real place; replacing it by Theorem 15's bound is legitimate (both bound `sup Ψ_∞`) but the combined inequality is not one printed statement |
| archimedean part of `B`: `log⁺|j|·(1/6 + 1/12)`, `log⁺|b₂/12|`, `log 2*`, 1.946 | `exact_last_pair.py:293–294` | — | [CPS, Thm 15] upper side: `1/4 = 1/6 + 1/12` | **matches** |
| non-archimedean part of `B`: `log|Δ|/6 + (1/12)·(finite part of h(j))` | same lines | (809,409): 40.883626 + part of 7.111955 | Silverman, Theorem 1.1 (the term `(1/12)h(Δ)` of `μ(E)` and the coefficient of `h(j)` on the lower side, doubled), i.e. Theorem 4.1(a) at each finite place | **implied by [CPS]** (review z43): with the archimedean parts equal, `B − B′ = Σ_p (v_p(Δ_min)/6 + max(0, −v_p(j))/12 − α_p) log p ≥ 0` term by term (Table 1, PARI's `elllocalred`): `½ log 2` at (809,409), `0` at (609,200). Silverman's Theorem 1.1/4.1 still not read (AMS PDF unreachable) |
| `h(j)/12` in `B` | `exact_last_pair.py:294` | (809,409): 7.111955; (609,200): 6.440035 | Silverman, Theorem 1.1, lower side: coefficient of `h(j)`, doubled (the repository takes it to be 1/24) | **implied by [CPS]** (review z43): with the archimedean parts equal, `B − B′ = Σ_p (v_p(Δ_min)/6 + max(0, −v_p(j))/12 − α_p) log p ≥ 0` term by term (Table 1, PARI's `elllocalred`): `½ log 2` at (809,409), `0` at (609,200). Silverman's Theorem 1.1/4.1 still not read (AMS PDF unreachable) |
| `B` | `ea_dm.txt` (4) | (809,409): 92.352 (exact enclosure 92.352208); (609,200): 87.955 (87.955001) | H1 | value reproduces from the terms (`height_readoff.txt`); source status as in the three rows above |
| `U` | `ea_dm.txt` (4) | (809,409): 85.434 (85.434254); (609,200): 81.709 (81.708966) | H1 | value reproduces; **matches** [CPS] |
| `m = lcm(12, n_p)` | `exact_last_pair.py:407–409` | (809,409): 12 (multiplicative at 409, 641, 809 with `v_p(Δ_min) = 4`); (609,200): 24 (multiplicative at 3, 5, 7, 29, 641 with `v_p = 4, 8, 4, 4, 4`) | Kodaira–Néron classification of component groups; the repository gives no reference | consistent with PARI's `elllocalred` (z43): all `c_p` listed in review z43 §2.2; no source opened |
| `need = ĥ_hi(G)/100²` | `ea_dm.py:313`, `:76` | (809,409): 0.000334466; (609,200): 0.000669622 | a choice (101 is the next prime after 97, the last one saturated), not a quoted constant | nothing to check against a source |
| search bound `X0` | `ea_dm.txt` (5) | (809,409): 63 (`hb = 4.157484`); (609,200): 259 (`hb = 5.558084`) | H4′: `hb = m²·need + B_∞` | value reproduces; rests on H3, H4 |
| index bound 100; primes `≤ 97` | `ea_dm.py:76`, `ea_dm.txt` (5), (6) | 100; 25 primes | [Sik95, Thm 3.1] with `r = 1`, `γ₁ = 1` (or two lines by hand) | **matches** (the repository does not cite it) |
| `2 log c` | `ea_dm.py:254–255` | (809,409): 79.462763; (609,200): 74.078955 | elementary: `|h(c²/x) − h(x)| ≤ log c²` | no source needed; to be checked by hand (checklist 6) |
| `B + U + 2 log c` | `ea_dm.txt` (7); `SHEET_809_409.md` step 8 | (809,409): 257.249 (257.249225); (609,200): 243.743 (243.742922) | H5 | value reproduces |
| `amax` | `ea_dm.txt` (7) | (809,409): 38; (609,200): 18 | `⌊((B + U + 2 log c)/ĥ_lo(G) + 1)/2⌋` with `ĥ_lo = 3.341943`, resp. 6.685869 | value reproduces |
| `ĥ(G)` | `ea_dm.txt` (4) | (809,409): [3.341943, 3.344656], `k = 8`; (609,200): [6.685869, 6.696225], `k = 7` | H2 | value reproduces; the width is `(B + U)/4ᵏ` |
| normalisation "PARI's, twice Silverman's" | `ea_dm.py:30`; sheets | — | [CPS, §4]: their canonical height is twice Silverman's; [MS, Remark 3.1] says the same of [CPS] | **matches**; PARI's own documentation was **not opened**, and is not needed: the code defines `ĥ` by the limit |
| Theorem numbers "Silverman 1990, Theorem 1" | `exact_last_pair.py:290`, `ea_dm.py:33`, `SHEET_627_364.md` (Lemma 1), `experiments/census/ea_dm/NOTES.md` | "Theorem 1", "Thm 1" | the paper numbers it **Theorem 1.1** (as `SHEET_809_409.md` step 5 has it) | **differs** (in the label only) |
| "Cremona–Prickett–Siksek … Theorems 2 and 15, Proposition 8" | `SHEET_809_409.md` step 6; `experiments/census/ea_dm/NOTES.md` | — | the preprint has these numbers with these contents | **matches** for the preprint; **could not be checked** against the printed article |

No value in the repository was found to differ from a source statement that could be read; the fractions of
Silverman's Theorems 1.1 and 4.1 were not read, and are not needed at these two ratios (review z43: `B` is at
least the bound of [CPS] Theorem 15, Proposition 8 and Table 1). No reference for the component groups was opened.

**How much rests on the unread part.** `B` enters H2 (the lower end of `ĥ(G)`) and H5. It does not enter the lower
bound for heights (H3 uses `B_∞`, which matches [CPS]) nor `U`. If the finite part of `B` were too small by `x`, the
listing bound would grow by about `x/(2·ĥ(G))` multiples: at (809,409) one more multiple per 6.7 units of `x`, at
(609,200) per 13.4. `experiments/census/ea_dm/NOTES.md` records a listing to `a ≤ 150` with no further point, and says
itself that this is "not in the files"; review z26 is recorded as having compared `B`, `U` with Sage's Silverman
bound. Neither was repeated here.

## 5. The two ratios

**(809,409)** (`S = 2·641²`): rank of `E_a` by a plain 2-descent (`dim Sel² = 3`); heights as in the tables;
156 candidate `X`, the points of `C` among them have `t = 0`. All height statements H1–H5 are used.

**(609,200)** (`S = 641²`): the sheet takes the Lean partner map to (809,409) (`t ≠ 1`), which adds **no** height
statement. The direct route in the same script uses H1–H5 on its own curve: `B ≤ 87.955`, `U ≤ 81.709`,
`ĥ(G) ∈ [6.685869, 6.696225]` (here `X(G) = c`, the point of `t = ±1`), `B + U + 2 log c ≤ 243.743`, `amax = 18`,
`m = 24`, `X0 = 259`, 75 candidates; its rank needs the Cassels–Tate pairing (`dim Sel² = 5`, pairing of rank 2),
which is why the sheet does not choose it.

## 6. A checklist for a person (about one hour)

Have at hand: `experiments/census/ea_dm/ea_dm.txt`, `height_readoff.txt` (this folder), Silverman's paper (Math. Comp. 55,
pp. 725, 730, 737) and the Cremona–Prickett–Siksek paper (J. Number Theory 116; Theorems 1, 2, 15, Proposition 8,
Table 1, and the paragraph on normalisations).

1. **Normalisation (5 min).** In [CPS] §4: is their canonical height twice Silverman's, and the naive height
   `log H(x(P))` without a factor ½? Then every constant below is Silverman's doubled.
2. **Silverman, Theorem 1.1, p. 725 (10 min).** Read off: the coefficient of `h(j)` on the lower side (the
   repository uses 1/24); `μ(E)` (the repository uses `(1/12)h(Δ) + (1/12)h_∞(j) + (1/2)h_∞(b₂/12) + (1/2)log 2*`);
   the constants 0.973 and 1.07; the hypothesis (integral coefficients; any number field). Double everything and
   compare with `B` and `U` in H1. *This is the step no AI reading has completed: the fractions.* (Optional since review z43: `B` follows from [CPS] items 3–5.)
3. **[CPS] Theorem 15 (5 min).** Compare with the display in §3 above: coefficients `1/6, 1/6, 1, 1`, constant 2.14
   on the lower side; `1/6` (of `log⁺|Δ⁻¹|`), `1/4, 1, 1`, constant 1.946 on the upper side; valid for all complex
   points.
4. **[CPS] Theorem 2 and Proposition 8 (10 min).** Is the local difference zero on `E₀(K_v)` at a finite place for a
   model minimal there (so H3 holds with the archimedean term alone), and is its infimum 0 at every finite place
   for any integral model (so `U` has no finite term)? Is Theorem 15's upper side a valid replacement for their
   `(1/3)log ε_v`?
5. **Component groups (5 min).** In a table of Kodaira types (for example Silverman, *Advanced topics*, IV §9, table
   of reduction types: a citation from memory): multiplicative `I_n` has `E(ℚ_p)/E₀(ℚ_p)` cyclic of order `n` or of
   order at most 2; additive types have order at most 4. Then `m = lcm(12, n_p)` kills every component group.
   Check that `v_p(c₄) = 0` at a bad prime of a minimal model means multiplicative reduction with `n = v_p(Δ)`.
6. **Arithmetic of the terms (10 min).** In `height_readoff.txt`, for (809,409): `40.883626 + 1.442214 + 40.275266 +
   0.693147 + 7.111955 + 1.946 = 92.352208` and `… + 2.14 = 85.434254`; `2 log c = 79.462763`; the sum 257.249225;
   `257.249225/3.341943 = 76.975947`, `⌊77.975947/2⌋ = 38`; `B_∞ = 2.163321 + 1.946 = 4.109321`;
   `hb = 144·0.000334466 + 4.109321 = 4.157484`, and `e^{4.157484}` lies between 63 and 64. The same for (609,200)
   with 24² = 576. Check by hand `|h(c²/x) − h(x)| ≤ 2 log c` and `|a² − a′²| ≥ 2·max(|a|, |a′|) − 1` for `|a| ≠ |a′|`.
7. **The model (5 min).** `E_a` is integral with `a₁ = a₃ = 0` (so Silverman's hypothesis holds for H1), and the
   minimal model of step (5) of `ea_dm.txt` is obtained by `x = u²x′ + r` with the printed `u²`, `r`; `b₂ = 4a₂`.
8. **Logic of the lower bound (10 min).** Read H4′ and H4″ against `lam_exact`'s docstring: the search is over
   all `x = a/e²` with `|a|, e² ≤ X0` and finds *no rational point at all*; `Q = mP` is not `O` because `P` has
   infinite order; the real place needs no component condition because Theorem 15 holds for every complex point.

If steps 2 and 5 hold as the repository states them, every height constant of the two sheets is confirmed against
its source; the remaining risks of the argument are then the ones the sheets list (one implementation; the rank
step; the listing).

## 7. What was not done

No paper was read by a person. Silverman's fractions were not read (scan garbled; AMS PDF not reachable). The
printed version of [CPS] was not opened (preprint only). Dem'yanenko, Manin, Bruin–Stoll, Kodaira–Néron and PARI's
documentation were not opened. No height, rank, saturation or listing was recomputed beyond calling the
repository's functions for the term-by-term split (`height_readoff.py`, 1.4 s); `ea_dm.py --negative` was not run.
The second-descent route to these two ratios, which uses no height, was not looked at here.
