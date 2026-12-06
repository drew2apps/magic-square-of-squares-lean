Written by an AI model, not read by a person.

> Integrator's note (run 17, I17a): since run 16 the census counts (195,28) and (223,167) as closed (Lean, end to end: `LeanRank.NoMSS195Final.no_mss_195_28`, `no_mss_223_167`; the owner's decision of 29 November 2026, `docs/DECISIONS.md`): 425 listed, 418 closed, 7 open. `LEDGER.md`'s row "9 open" is now the row "7 open". The other seven stay open. The text below is as delivered.
>
> Integrator's note (run 17, i17f): since run 17 the census also counts (991,263), (627,364), (719,161) and (440,279) as closed (Lean, end to end: `LeanRank.NoMSS991Census`, `LeanRank.NoMSS719Census`, the census's form `|b + d| : |h + f|`, both orders; X9's case split with the five-class local step; the owner's decision of 30 November 2026, `docs/DECISIONS.md` §2): 425 listed, 422 closed, 3 open. `LEDGER.md`'s row "7 open" is now the row "3 open". Three of the nine stay open: (609,200), (809,409), (861,620).
>
> Integrator's note (run 17, i17i): since the third decision of run 17, the same day (`docs/DECISIONS.md` §3), the census also counts (861,620), (609,200) and (809,409) as closed (Lean, end to end: `LeanRank.NoMSS861Final`, `LeanRank.NoMSS809Closed`, the census's form, both orders; the rank 0 of their curves by build agent K8's full 2-descents over `ℚ × ℚ(i)` and `ℚ × ℚ(√2)`): 425 listed, 425 closed, 0 open; none of the nine is open, and `LEDGER.md` has no row of open ratios.

# The nine open census ratios: one route each, with what every step rests on

29 November 2026 (UTC), agent `nine`, research round 14. It changes nothing: the nine ratios stay open in the census
(`LEDGER.md`, tier B, row "9 open") and no count changes; whether any of this is counted is the owner's decision.
No priority is claimed. The routes of rows 3 to 8 below are this agent's independent re-derivation of a lead (a
four-line summary of a conductor agent's result; its files were not available here).

Tags, as in `SECOND_DESCENT_CHAIN.md` and the sheets of `nine_ratios_sheets/`: **[Lean]** kernel-checked;
**[exact script]** exact arithmetic ending in assertions, with the number of implementations; **[PARI, trusted]**
an output of PARI 2.17 (`ellrank`, `ell2cover`) that nothing here re-derives; **[quoted]** a published theorem;
**[by hand]** prose read by no person; **[NR-1]** the lemma of `NR_LEMMA.md` (a written proof, read by no person).
**[GRH]**: used nowhere below. Tiers of `LEDGER.md`: A Lean, C written proof, D computed.

## The table

| ratio | partner | route chosen (fewest and weakest inputs) | curves and ranks used | methods for the rank | what a referee must trust |
|---|---|---|---|---|---|
| (195,28) | (223,167) | second-descent chain, direct (unchanged: `SHEET_195_28.md`) | `y² = x(x + 223²)(x − 167²)`, rank 0 | descent via 2-isogeny; fits the Lean checker `RankZeroGen` | nothing beyond Lean, Mathlib and EllipticCurves in the run-16 Lean tree (K2); in the chain: step 3, the `σ`-equation |
| (223,167) | (195,28) | Lean partner map → (195,28) (unchanged). **New second route:** NR-1 with `L1L3L4L6`, `d = −223` | new: `y² = (x − 15782522781480)(x − 17684119744200)(x − 62848260361965)`, rank 0 | new: complete 2-descent, full 2-torsion, `dim Sel² = 2` | as (195,28); for the new route: step 3 with five classes, the descent script |
| (440,279) | (719,161) | **new:** Lean partner map → (719,161) | — | — | as (719,161) |
| (719,161) | (440,279) | **new:** NR-1 with `q₊L3L5` (case 0) and `q₊L2L5` (case ∞), `d = ∓322` | `y² = x(x² − 179676x + 408405464644)`, rank 0 | descent via 2-isogeny alone: Selmer sets `{1, b}` and `{1, −1}`, bound 0 | step 3 with five classes; the 2-isogeny descent (one script here, PARI agrees); no `L`-value, no modularity, no `Θ₄` |
| (609,200) | (809,409) | **new:** Lean partner map → (809,409) | — | — | as (809,409) |
| (809,409) | (609,200) | **new:** NR-1 with `L1L3L4L5` (case 0) and `L1L2L3L6` (case ∞), `d = ∓809` | Jacobian `F` (full 2-torsion, `dim Sel² = 4`: not enough) and its 2-isogenous `E′: y² = x(x² + 3729952748x + 286616173619549764)`, rank 0 | complete 2-descent on `E′` over `ℚ × ℚ(√2)`: `dim Sel² = 1`; rank is an isogeny invariant [quoted] | step 3 with five classes; the descent over `ℚ × ℚ(√2)` (one script here, PARI agrees); no Cassels–Tate pairing, no height |
| (627,364) | (991,263) | **new:** Lean partner map → (991,263) | — | — | as (991,263) |
| (991,263) | (627,364) | **new:** NR-1 with `L1L2L3L5` (case 0) and `L1L3L4L6` (case ∞), `d = −263` | `y² = x(x − 42978642333)(x + 43697445792)`, rank 0 | complete 2-descent, full 2-torsion: `dim Sel² = 2 = dim E(ℚ)[2]` (the three 2-isogeny bounds are 2, 4, 2: not enough alone) | step 3 with five classes; the complete 2-descent (one script here, PARI agrees); no explicit Mordell bound, no height, no sieve |
| (861,620) | (1481,241), beyond 1000 | second-descent chain, direct (unchanged: `SHEET_861_620.md`) | Jacobian of `713842·q₊L2L3`, rank 0 | complete 2-descent over `ℚ × ℚ(i)` | step 3 (class from Lean's `structTable`); that descent |

Counts: 9 ratios; 6 of them (three pairs) get a new route through NR-1 on the twice-square member; (223,167) gets a
new second route; (195,28) and (861,620) are unchanged (for (1481,241), the partner of (861,620), no new
plain-2-descent curve was found: PARI needs `s > 0` on every case-0 candidate except the chain's own `q₊L2L3`).
With these, every one of the nine has a route whose rank inputs are 2-descents without the Cassels–Tate pairing,
without `L`-values and without heights. **All nine rest on step 3 of the chain.** In the run-16 Lean tree (L4's
`CensusLocalStep.lean`, K2's `NoMSS195Final.lean`; merged by I16b, in this tree since run 16) step 3 is kernel-checked
in
its four-class form for the quartic `Q_b = L1L3L5L6` at (195,28), (440,279), (223,167), (719,161), and (195,28),
(223,167) are closed end to end. The NR-1 routes of (719,161), (809,409), (991,263) and the second route of (223,167)
use a quartic with exactly one of `L5`, `L6` and need the five-class step (F1), which no Lean theorem supplies;
(861,620)'s quartic `q₊L2L3` needs only four classes (Lean `structTable`).

## The NR-1 route, step by step (the same nine steps for (719,161), (809,409), (991,263), and (223,167))

Data per ratio: `NR_sheets.json`, `sheet_<m>_<n>.md`; run: `NR_routes.py`, output `NR_routes.txt`.

1. **[Lean]** A magic square of squares with ratio `m : n` gives a rational solution `t0 = u/v` of the five forms
   (`IsMSS.fullSquares`).
2. **[Lean, and three lines by hand]** Each of the five Gaussian forms is `δ_j·β_j²` with `δ_j` in an explicit
   finite set (`SECOND_DESCENT_CHAIN.md` step 2). **[NR-1(1), by hand]** `δ4 ∈ {1, i}`, decided by the parity of `u`.
3. **[exact script: the five-class implementations only]** The local step: the tuple of `t0` is `τ0` or `τ∞`.
   `gauss_descent.py`, `indep_class.py` (`indep_class.txt` lists the four twice-square members with the two tuples,
   `δ4 = i` and `δ4 = 1`), the five-class runs of `experiments/census/local_step_exhaustion/local_bf.py` and of review z21. **Not** supported
   by `tuple_descent.py` or Lean's `structTable` (four rational classes; finding F1 of `NR_LEMMA.md`). Not re-run here.
4. **[NR-1(1); Lean for the factor `q₊`]** In case 0 (`u` even) `Q(0)·Q(s0)` is a square in `K`; in case `∞`
   `lc(Q*)·Q*(s0)` is, for the mirror quartic `Q*`.
5. **[exact script, one; the general model is Lean's `quartic_root_weierstrass`]** `C: Y² = dQ(s)`, its Weierstrass
   model, `x = A/(s − r)`, checked at 9 rational points (an identity of degree 4). The Jacobians of the two cases are
   isomorphic over `ℚ` (`c4, c6`).
6. **[exact script, one, with a brute-force recheck of every local image or exclusion; and PARI, trusted]**
   `rank E(ℚ) = 0`:
   - (991,263): complete 2-descent over `ℚ³`, bad primes 2, 3, 5, 7, 11, 13, 19, 29, 263, 991, `dim Sel² = 2`, the
     Selmer set is the four torsion images. PARI: upper bound 0 with `s = 0`, 2 `ell2cover` quartics.
   - (719,161): descent via 2-isogeny, bad primes 2, 5, 11, 157, 241, 719, 2698453, both Selmer sets of order 2
     (the images of `(0,0)`). PARI: upper bound 0 with `s = 0` on both curves of the class, 1 `ell2cover` quartic.
   - (809,409): on `E′` (2-isogenous to the Jacobian), complete 2-descent through `L = ℚ(√2)`: bad primes 2, 3, 7,
     29, 409, 641, 809, `L(S,2)` of rank 13, `dim Sel² = 1`, the class of `(0,0)`. PARI: upper bound 0 with
     `s = 0`, 1 `ell2cover` quartic, on that curve; on the full-2-torsion curve PARI needs `s = 2`.
     **[quoted]** isogenous curves have equal rank.
   - (223,167): complete 2-descent over `ℚ³`, bad primes 2, 3, 5, 7, 13, 167, 197, 223, `dim Sel² = 2`.
   **[quoted, standard]** the descent theorem (`E(ℚ)/2E(ℚ)` embeds in `Sel²`; Silverman, *AEC*, X.4); the order of
   the local images (`#E(ℚ_p)/2E(ℚ_p) = #E(ℚ_p)[2]/|2|_p`); for the 2-isogeny, that the two local images are exact
   annihilators under the Hilbert symbol (so orders multiply to 4, 8, 2). Named from memory, not opened here.
7. **[exact script, one]** `E(ℚ)_tors = E(ℚ)[2]` (order 4, 2, 4, 4): the gcd of `#E(𝔽_p)` over 8 good primes is a
   power of 2 (**[quoted]** *AEC* VII.3.1), and no point of order 2 is in `2E(ℚ)` (its descent image is not trivial).
8. **[NR-1(2), (3); exact script, one]** `σP = T − P`, `T ∈ E(ℚ)_tors`. `T = O` gives `t0 ∈ {0, ∞}`. For each `T` of
   order 2 the polynomial `F_T` (degree 2 or 3) is non-zero and the real and imaginary parts of `F_T(−it)` have no
   common rational root. Both cases run: rational `t` returned `{0, ∞}`, 8 of 8 runs (4 ratios, 2 cases).
   Rational roots by sympy's factorisation over `ℚ`.
9. **[Lean; by hand]** The partner (`partner_forms`, `partner_forms_half`, `t ≠ 1`): the square-type member has only
   `t = ±1` (NR-1(5)). `t ∈ {0, ±1, ∞}` give repeated entries (`G1_FULL_SYSTEM.md`; not in Lean).

Is anything beyond a 2-descent used? No class group computation (the base fields are `ℚ` and `ℚ(√2)`, whose ring of
integers is Euclidean with units `±(1 + √2)^k`: **[quoted, classical]**), no `bnfcertify`, no GRH, no point search
(rank 0 needs no point; the torsion points are roots of the cubic), no `L`-value, no pairing. Inside PARI's
`ellrank` a `bnfinit` is called; its documentation calls the Selmer rank unconditional; that was not examined, and
this folder's own descents do not use it.

## The alternative routes (second routes, all already in the repository)

| pair | alternative | status in the repository |
|---|---|---|
| (195,28)/(223,167) | chain with `L1L3L5L6` on either member; Demjanenko–Manin on `E_a` | tier D; `E_a` needs the Cassels–Tate pairing and two height bounds |
| (440,279)/(719,161) | chain on (440,279) with rank 0 from `L(E,1) > 0` (modularity, Kolyvagin: [quoted]) or Fisher's `Θ₄` | tier D, resp. C |
| (609,200)/(809,409) | chain with `q₊L1L4`, rank 0 only with the Cassels–Tate pairing (`rank0_ct.py`); Demjanenko–Manin on `E_a` (no class step; two height bounds) | tier D |
| (627,364)/(991,263) | Theorem A of `LAST_PAIR.md` (explicit Mordell bound of Checcoli–Veneziano–Viada, a sieve) | tier C; stays as a second route |
| (861,620) | none other in the repository | — |

For (609,200)/(809,409) the `E_a` route is the only one of all those listed that avoids step 3; its price is two
height bounds. Which of "step 3 + plain 2-descent" and "no step 3 + heights" is weaker is a judgement; the table
takes the first because every computation in it is a finite exact check.

## How the (991,263) curve relates to `last_pair_ranks/LP.md`

`LP.md` found `rank E1 = 1` and `1 ≤ rank ≤ 2` for `E2`, `E1′`, `E2′`, and left `E(14, d)`, `E(23, −d)` undecided.
The curve used here is none of them (`NR_identify.py`, `NR_identify.txt`): it equals the summary's
`y² = x(x − 42978642333)(x + 43697445792)` (exact), and for each of the 22 curves compared (at both ratios:
`E(13, ±d)`, `E(14, ±d)`, `E(23, ±d)`, `d = 521266`, and `Ea, …, Ee` as this agent reconstructed them from
`LP.md` §3) some `a_p`, `p ≤ 23`, differs **[PARI, trusted]**. In `LP.md`'s notation it would be `E(1235, −263)` at
(991,263): a quartic with a root of the centre form `F4` (`L5 = i·γ̄4/v`), which no `Q_key` of `LP.md` has; `LP.md`'s
curves are all built from roots of `F0, F8, GL, GU` and carry the class `d = 521266`. In the coordinate of
(627,364) (`M = 627`, `N = 364`) it is the twist by `M(M − N)` of `y² = x(x − (M² − N²))(x + 2N²)` (exact), and
its conductor has only the primes 2, 3, 5, 7, 11, 13, 19, 29, 263, 991: neither 23490241 nor 395249137273 nor 37,
181. So `LP.md`'s rank results stand and are not used.

## Where a step is weaker than claimed

1. **The task summary:** "each case may use its own `d`" must read "its own quartic": with the same quartic the
   second case needs the Cassels pairing at (991,263) and (809,409) and has no rank-0 summand at (719,161)
   (`NR_LEMMA.md` F2). With the mirror quartic the summary's three curves and three Selmer dimensions are
   reproduced exactly (3 of 3). "Step 8 returns only `t = 0`": it returns `0` and `∞`.
2. **The summary, (719,161), "a 2-isogeny bound of 0":** holds on the curve itself. (A first run of this folder's
   script gave 2, on a quadratic twist produced by a scaling error of the script; found because PARI disagreed;
   fixed. Recorded in `NOTES.md`.)
3. **The sheets** `SHEET_719_161.md`, `SHEET_991_263.md`, `SHEET_609_200.md` say that the partner map is the only
   argument for (719,161), (991,263), resp. route (609,200) through (809,409)'s `E_a`: no longer the only ones.
   `SUMMARY.md` §3.1 (class from `structTable`) does not extend to the NR-1 routes (F1).
4. **Step 3 for these routes** has fewer independent supports than for the chain's quartics: only the five-class
   programs. Round 12's `LOCAL_STEP_SPEC.md` was not re-read against the five-class requirement here.
5. **This folder's rank step** is one implementation by an AI model, agreeing with PARI; its local images are
   rechecked by a second routine of the same author. That is weaker than "exact script, three implementations".

## Not done

Step 3 not re-run. No Lean build. The existing Lean checker `RankZeroGen` was not run on the (991,263) and
(223,167) curves (they are in its format `y² = x(x − e₂)(x − e₃)`; with moduli up to 991 its tables would be
large; the per-class certificate was not generated). No second program for the last step. `(1481,241)` not
closed by a new route. The references are named from memory.

---

# Follow-up (round 14b, 29 November 2026): step 3 re-run with five classes, and the ratios beyond the census

Added by the same agent after the coordinator's follow-up. Sections above are unchanged; where they say "step 3 was
not re-run", this section supersedes them for the four twice-square members. Nothing here changes the census or any
count of the repository.

## A. Step 3 for the NR-1 routes (`NR_step3.py`, `NR_step3.txt`)

Three five-class programs were run on (719,161), (809,409), (991,263), (223,167): the repository's
`scripts/census/second_descent/indep_class.py` and `scripts/census/gauss_descent/gauss_descent.py`, and a test written for this
folder (`NR_step3.own_step3`: the classes of the five forms with `δ4` kept, a Hensel-lifted search over
`λ(x, 1)`, `λ(1, py)` with wildcards at the maximal depth, 2 and the odd primes up to 61 and the bad primes; no code
shared with the other two; the sets `D_j` are taken from the Lemma of `GAUSS_DESCENT.md` §1, so the three share that
specification).

| ratio | `|D_j|`, tuples | own test: tuples left after 2, 3, 5, …; last prime that removes one | `indep_class.py` | `gauss_descent.py` | tuples left | exactly `{τ0, τ∞}`, `δ4 = i` at `τ0`, `1` at `τ∞` |
|---|---|---|---|---|---|---|
| (719,161) | 16, 16, 2, 32, 32; 524288 | 8192, 2048, 128, 96, 96, 16, 4, …, 2; last 41 | 2 left, last change 41 | 2 left, last change 41 | `(719, 161, i, −1+i, −1+i)`, `(161i, 719i, 1, −1+i, −1+i)` | yes (3 of 3 programs) |
| (809,409) | 8, 8, 2, 32, 32; 131072 | 2048, 512, 64, 32, 32, 8, 4, …, 2; last 29 | 2 left, last change 29 | 2 left, last change 29 | `(809, 409, i, 1+i, 1+i)`, `(409i, 809i, 1, 1+i, 1+i)` | yes (3 of 3) |
| (991,263) | 8, 8, 2, 64, 64; 524288 | 8192, 2048, 256, 192, 48, 8, 4, …, 2; last 37 | 2 left, last change 37 | 2 left, last change 37 | `(991, 263, i, 1+i, 1+i)`, `(263i, 991i, 1, 1+i, 1+i)` | yes (3 of 3) |
| (223,167) | 8, 8, 2, 32, 32; 131072 | 2048, 512, 16, 8, 8, 8, 4, …, 2; last 37 | 2 left, last change 37 | 2 left, last change 37 | `(223, 167, i, 1+i, 1+i)`, `(167i, 223i, 1, 1+i, 1+i)` | yes (3 of 3) |

The own test's counts after each prime are those of `indep_class.txt` for (719,161) and (223,167), prime by prime
(compared by eye for these two; the script compares the final tuples as classes: products of entries are squares
in `ℤ[i]`, 4 of 4). Control inside the own test: every primitive pair modulo `2⁵, 3³, 5², 7²` with decided labels
matches a pattern of the search, with no scaling rule used (0 unmatched of 55 to 60 decided patterns per ratio).
Run times here (machine shared, loaded): own test about 3 s per ratio; `indep_class.py` 15 s and
`gauss_descent.py` 68 s for (719,161) alone; the whole script about 9 minutes.

So `τ0` has `δ4 = i` and `τ∞` has `δ4 = 1`, as NR-1(1) proves, and the classes of the route quartics at the two
tuples are `|Q(0)|`, `|lc Q|` by the factor identities.

**"What a referee must trust", updated for rows (719,161), (809,409), (991,263) and the new route of (223,167):**
step 3 with five classes now rests on three programs that agree (two of the repository, one of this folder), all
written by AI models from one specification: the sets `D_j` (Lean except three lines by hand) and the rule "some
primitive `(u, v) ∈ ℤ_p²` realises all five classes at every place above `p`". Remaining trust: that
specification; this folder's one descent script (agreeing with PARI); the standard facts quoted in step 6.
Finding F1 stands: the four-class programs and Lean's `structTable` do not support these routes.

## B. Beyond the census: the 45 ratios left with `1000 < m ≤ 3000` (`NR_beyond.py`, `NR_beyond.txt`)

Input: the line "left:" of `wide_open.py` (45 ratios). They have 31 distinct twice-square members (14 pairs lie
wholly in the list); 11 ratios have a member with `m > 3000`.

**The table** (`NR_beyond.txt`, one line per ratio: status, quartic, `d`, curve or PARI row, last step):

| status | ratios | members | meaning |
|---|---|---|---|
| closed-plain-own | 27 | 17 | step 3 (own test) leaves `{τ0, τ∞}`; rank 0 by this folder's exact descent (complete over `ℚ³`, via 2-isogeny, or over `ℚ × ℚ(√2)` on a 2-isogenous curve); last step returns `{0, ∞}` in both cases |
| closed-plain-PARI-only | 9 | 7 | the same, but the plain bound 0 (`s = 0`) is PARI's only: the curve has algebra `ℚ × ℚ(i)` or `ℚ × ℚ(√D)`, `D ≠ 2`, for which this folder has no descent |
| closed-with-pairing-exact | 5 | 4 | no plain candidate; rank 0 by the repository's exact complete 2-descent with the Cassels–Tate pairing (`rank_second.py`, as `rank0_ct.py` uses it) on a full-2-torsion curve: `dim Sel² = 4`, pairing of rank 2 (three members), `6` and `4` (one) |
| needs-pairing | 4 | 3 | PARI's bound is 0 only with `s = 2` or `4`, on a curve with one rational point of order 2; no exact pairing was run |
| step-3-fails | 0 | 0 | — |

(i) Step 3: the own test (2, odd primes up to 199, bad primes below 5000, stopping when 2 tuples are left) leaves
exactly `{τ0, τ∞}` for **31 of 31 members** (last prime that removes a tuple: 17 to 109). `indep_class.py` was also
run in the session on the members (a shell loop, not a script of this folder): 31 of 31 members finished,
31 of 31 with 2 tuples left and "left == the degenerate tuples: True". `gauss_descent.py` was not run on them.
(ii) Rank input: `NR_beyond_table.jsonl` holds PARI's `[upper bound, s, torsion]` for all 21 non-even quartics, case
0, both signs, every curve of the 2-isogeny class, for the 31 members (case `∞` is case 0 of the mirror).
(iii) The last step was run for all 45 (also for "needs-pairing"): rational `t` returned `{0, ∞}`, 45 of 45.

**Reconciliation with X9's "31 of 45, 14 left" (review z51).** X9 (`plain_descent_routes/LEANABLE_ROUTES.md` §7)
closes a square-type ratio only through a partner inside the list: its 31 are this table's 30 ratios "plain, member
with `m ≤ 3000`" and (2793,424), which X9 closes directly by a sextic quotient; its 14 left are this table's 9 without
a plain candidate and the 5 ratios whose member lies beyond `m = 3000` ((2077,1764), (2257,1176), (2624,657),
(2775,2128), (2805,212), members (3841,313), (3433,1081), (3281,1967), (4903,647), (3017,2593)). That 31 is also the
number of distinct members is a coincidence.
Which ratios are left under each reading is printed at the end of `NR_beyond.txt` (9, 11 and 32 ratios).

**What the unclosed ones have in common.** The three members that need a pairing, (2399,2207), (4079,721),
(4817,1169) (ratios (2303,96), (2399,2207), (2400,1679), (2993,1824)): every rank-0 candidate is a quartic
`q₊·L·L`, so every class has two curves with torsion `ℤ/2` (algebras `ℚ × ℚ(i)` and `ℚ × ℚ(√D)`, `D` of 14 digits),
none with full 2-torsion; PARI's rows are `[0, s, 2], [2, 0, 2]` with `s = 2` (two members) or `4` (one): one curve has
plain bound 2, the other bound 0 only after the pairing. The repository's exact pairing needs full 2-torsion and does not apply. Needed: a
Cassels–Tate pairing or a second descent on a curve with one rational point of order 2 (the general engine of
`explore3/cassels.py`, or Fisher's `Θ`-type descents as in `theta4_440_279/`); not attempted. The seven
"PARI-only" members are also all `q₊·L·L`: there a complete 2-descent over `ℚ × ℚ(i)` (the repository has one in
`indep_rank.py`; not run here) or over `ℚ × ℚ(√D)` would replace PARI.

**Weaker than it may look.** "closed" is a status of this experiment. For the 45: step 3 by one program of this
folder (plus `indep_class.py` for the 31 members, session run), each rank by one script (no brute-force recheck of the local images
here, unlike the four routes), the last step by one script. 11 ratios have their member beyond `m = 3000`.
