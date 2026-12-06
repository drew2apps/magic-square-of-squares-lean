Written by an AI model, not read by a person. Reviewed in run 15 by a separate hostile AI agent (z39: holds with fixes; texts
applied). A documentation item: no ratio changes tier, no count changes.

> Integrator's note (run 17, I17a): since run 16 the census counts (195,28) and (223,167) as closed (Lean, end to end: `LeanRank.NoMSS195Final.no_mss_195_28`, `no_mss_223_167`; the owner's decision of 29 November 2026, `docs/DECISIONS.md`): 425 listed, 418 closed, 7 open. `LEDGER.md`'s row "9 open" is now the row "7 open". The other seven stay open. The text below is as delivered.
>
> Integrator's note (run 17, i17f): since run 17 the census also counts (991,263), (627,364), (719,161) and (440,279) as closed (Lean, end to end: `LeanRank.NoMSS991Census`, `LeanRank.NoMSS719Census`, the census's form `|b + d| : |h + f|`, both orders; X9's case split with the five-class local step; the owner's decision of 30 November 2026, `docs/DECISIONS.md` §2): 425 listed, 422 closed, 3 open. `LEDGER.md`'s row "7 open" is now the row "3 open". Three of the nine stay open: (609,200), (809,409), (861,620).
>
> Integrator's note (run 17, i17i): since the third decision of run 17, the same day (`docs/DECISIONS.md` §3), the census also counts (861,620), (609,200) and (809,409) as closed (Lean, end to end: `LeanRank.NoMSS861Final`, `LeanRank.NoMSS809Closed`, the census's form, both orders; the rank 0 of their curves by build agent K8's full 2-descents over `ℚ × ℚ(i)` and `ℚ × ℚ(√2)`): 425 listed, 425 closed, 0 open; none of the nine is open, and `LEDGER.md` has no row of open ratios.

# The nine open census ratios: one sheet each, and what a kernel could check today

28 November 2026 (UTC), agent `nine` (research round 10). It changes nothing: the nine ratios stay open in the
census (`LEDGER.md`, tier B, row "9 open"), and no count changes. Whether they are counted is the owner's decision.
Nothing here is new mathematics; it is a reading of the repository at `2a58aee`, with the cheap scripts re-run.

## 1. The nine, their partners, and the arguments that exist (from `LEDGER.md`, `SECOND_DESCENT_CHAIN.md`, `LAST_PAIR.md`, `experiments/census/ea_dm/NOTES.md`)

| ratio | `S = m² + n²` | degenerate solutions | partner | arguments in the repository (tier) |
|---|---|---|---|---|
| (195,28) | `197²` | `t = ±1` | (223,167) | second descent, `L1L3L5L6`, `d = 1`, rank 0 by 2-isogeny descent (D); `E_a` through the partner (D), and directly on a 2-isogenous curve (review z26's script; D) |
| (223,167) | `2·197²` | `t = 0, ∞` | (195,28) | second descent, `d = 37241`, rank 0 by a full 2-descent on an isogenous curve (D); `E_a`, pairing of rank 2 (D) |
| (440,279) | `521²` | `t = ±1` | (719,161) | second descent, `d = 1`, rank 0 by `L(E,1) > 0` (D) or Fisher's `Θ₄` (C) |
| (719,161) | `2·521²` | `t = 0, ∞` | (440,279) | the partner map (Lean) to (440,279) only |
| (609,200) | `641²` | `t = ±1` | (809,409) | second descent, `q₊L1L4`, `d = 661762`, rank 0 only with the Cassels–Tate pairing (D); `E_a`, pairing of rank 2 (D) |
| (809,409) | `2·641²` | `t = 0, ∞` | (609,200) | second descent, same curve as (609,200) (D); `E_a`, plain 2-descent (D) |
| (861,620) | `1061²` | `t = ±1` | (1481,241), beyond 1000 | second descent, `q₊L2L3`, `d = 713842`, rank 0 by a full 2-descent over `ℚ × ℚ(i)` (D) |
| (627,364) | `725²` | `t = ±1` | (991,263) | Theorem A (C), with the class 521266 from Lean (A) |
| (991,263) | `2·725²` | `t = 0, ∞` | (627,364) | the partner map (Lean) to (627,364) only |

Four pairs of partners and one ratio alone. The brief's list agrees with this, with one difference of label: it
calls `Θ₄` tier D; the ledger's row for `Θ₄` on the curve of (440,279) is in tier C ("computed (exact), conditional
on Fisher 2017"), and the `L`-value row is in tier D.

## 2. The table asked for

"Computations" excludes one-line arithmetic and the `ring` identities marked K0 in the sheets. "Certifiable now"
means: with Lean statements and checkers that exist in the repository, and data computed here or trivially
(nothing was built: no Lean toolchain in this session).

| ratio | argument chosen | computations | finite exact | certifiable now | what blocks the rest |
|---|---|---|---|---|---|
| (195,28) | second descent, direct | 5 | 5 | 2 (rank 0 in the existing `RankZeroGen` format; the class value) | the local step of the five Gaussian classes (new Lean theory); `E` over `ℚ(i)` in Lean (torsion, the `σ`-equation) |
| (223,167) | Lean partner map → (195,28) | 0 (+1 line) | — | the step itself | as (195,28) |
| (440,279) | second descent + `L(E,1) > 0` | 5 | 4 | 1 (the class value) | the local step; the `L`-value (modularity and Kolyvagin are not formalised: cannot be certified now; `Θ₄` would need Fisher's descent formalised) |
| (719,161) | Lean partner map → (440,279) | 0 (+1 line) | — | the step itself | as (440,279) |
| (609,200) | Lean partner map → (809,409) | 0 | — | the step itself | as (809,409) |
| (809,409) | Demjanenko–Manin on `E_a`, plain 2-descent | 7 | 5 | 1 (the two maps), and the lower half of the rank | two height bounds (no canonical heights in Lean: cannot be certified now); a `rank ≤ 1` checker with primes 409, 641, 809; reduction maps for the saturation |
| (861,620) | second descent with the class from Lean `structTable` | 4 | 4 | 1 (the curve), and the class is already kernel-checked | the 2-descent over `ℚ × ℚ(i)` with the prime 17755657 (no per-class certificate exists yet); `E` over `ℚ(i)` |
| (627,364) | Theorem A with the class from Lean | 10 | 5 | 0 (the class is already kernel-checked) | the explicit Mordell bound of Checcoli–Veneziano–Viada (cannot be certified now); heights; the descents of Lemma 1 |
| (991,263) | Lean partner map → (627,364) | 0 (+1 line) | — | the step itself | as (627,364) |

Totals over the five base arguments: 31 computations, 23 finite exact checks, 8 not (1 `L`-value, 6 height
bounds, 1 Mordell–Weil sieve, the last exact in every operation); 5 certifiable now, plus 4 partner implications
and 3 identification identities that need no data.

## 3. Findings that are not in the documents read

1. **(861,620), (440,279), (719,161) are rows of Lean's `structTable`**, beside (627,364), (991,263)
   (`cert_probe.txt` (A): 5 of 9). For (861,620) the table's class, 713842, is the class of the closing quartic
   `q₊·L2·L3` of the second descent, so its class step is already tier A up to one ring identity
   (sympy, not yet in Lean) and one line by hand, exactly as
   for Theorem A; `SECOND_DESCENT_CHAIN.md`, `SECOND_DESCENT.md` and `audit/SECOND_DESCENT_SHEET.md` do not say so
   (no occurrence of `structTable` in them). For (440,279)/(719,161) the table's class, 231518, belongs to quartics
   that close nothing. Tested on these cases only: the product identities of `cert_probe.py` (B) are identities in
   `ℤ[i][m, n, u, v]` (sympy); nothing was proved in Lean.
2. **The existing Lean rank-0 checker accepts the closing curve of (195,28)** (`cert_probe.txt` (C); 1 curve of 1
   tried that should close; the predicate was re-implemented in Python from the generator, not run in Lean). It
   does not accept the curve of (223,167) with tables up to 2500 (1 curve, six orderings), and, as it must, it
   does not accept the curve of (440,279) (1 control).
3. **(223,167) can be reduced to the second descent of (195,28)** by the Lean partner identities; the documents
   read close it directly, and use the partner step for (719,161), (991,263), for (195,28) in the `E_a` route, and
   (`ea_dm.txt`) for (609,200) from (809,409). With this, five base arguments carry the nine.

## 4. Where documents or outputs disagree

- Tier of `Θ₄` for (440,279): C in `LEDGER.md` and in `audit/SECOND_DESCENT_SHEET.md`; D in the brief of this task.
- `LAST_PAIR.md` §3 prints the older constants of Lemma 4 (`c₁ = 236.45`, `c₂ = 216.64`, `h₂(C) ≤ 7.78·10⁵`) and the
  older proof of Lemma 1; §18, `exact_last_pair.txt` and `audit/THEOREM_A_SHEET.md` have 197.623, 177.860,
  `7.0104·10⁵`, 13406. The audit sheet says so; the text of §3 was not changed. §3's Lemma 5 and §4's table also keep `6.03·10⁹` and `a, b ≤ 14,175`
  (§18: `5.39·10⁹`, `13,406`).
- `experiments/census/ea_dm/NOTES.md`: the body says "Not reviewed by anyone", the conductor's note above it says review
  z26 holds. `experiments/census/theta4_440_279/NOTES.md`: the body says "not reviewed" and "17 s", the
  note above says z18 and "14 s". The notes above are the later ones.
- `REFERENCES.md` marks Cassels 1998 and Skorobogatov §6.2 as "citation from memory; not opened by anyone in this
  project"; `audit/SECOND_DESCENT_SHEET.md` lists them as quoted without that remark.
- Outputs: every script re-run reproduced its committed file; three differ only by a final `# matches` line or a
  PARI stack notice that the committed file does not hold (`ea_dm.txt`, `e_theta.txt`, `local_bf_five.txt`).
  Run times here are shorter than the sheets' (for example `indep_class.py` 71.6 s against 92 s): another machine.

## 5. What was not done

No Lean build and no kernel timing. No reference was opened (all citations are the repository's; where it says a
paper was read through a summary, the sheets repeat that). No web search, since nothing is claimed as new. The long
runs were not repeated (list in `NOTES.md`). Data sizes for certificates that do not exist yet are estimates, said
so where they appear. The polynomials of the `σ`-equations were not extracted.
