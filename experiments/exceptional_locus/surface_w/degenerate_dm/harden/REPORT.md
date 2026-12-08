> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push4_harden.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 845650ed7d24a205…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. rev010_A MUST-1 (citations), MUST-2 (Lemma S) and MUST-3 ("an infinite family") are applied in `THEOREM_108.md` and `NONARCH_PROOFS.md`, marked; "Theorem U" is renamed Theorem 108-ρ (surface W) and "Theorems 1–3" of `NONARCH_PROOFS.md` are Propositions NA-1..3 (surface W) (SHOULD-6). In this report (verdict (C)) "an infinite family" and the CITATIONS note are superseded by those texts.

# push4_harden: the degenerate-class near-theorem, hardened (gap G4)

Written with Claude (an AI model). Tier D: nothing here has been read by a person; unrefereed. "Proved" = a written
argument here (citing standard theory); "certified" = ball-arithmetic output; "computed" = other machine output.
No novelty claimed. Nothing sent, pushed or committed. Work folder: `next/push4/harden/`. Times UTC, 8 Dec 2026.

## VERDICT (FINAL, 15:09 UTC)
**Theorem 108 is now proved (Tier D, unrefereed): on each of the 108 rank-1 fibres r <= 40 the degenerate class
consists of exactly the 8 degenerate points** -- modulo standard Neron and Berkovich theory (cited, S1-S4), push3's
certified archimedean sups, and PARI's rank/generator computations. Statement, 7-step proof and dependency table:
`next/push4/harden/THEOREM_108.md`. It no longer uses PARI's h(G) or the Mordell-Weil sieve.
**(A) PASSED, exactly: g_2^(c) = 0 identically on Y^an(C_2), c = 1, i (B2 = 0).** Written proof
(`next/push4/harden/NONARCH_PROOFS.md`, Theorem 1), no model at 2 needed. Criterion: v_p(s1) != v_p(s2) implies
g_p = 0. Key step: t -> (s1/s2)/t lifts to an automorphism of D (exact identity), so the image xi of the canonical
(genus-1) point of E^an in the t-line is fixed by it; xi = 1/xi would make xi fixed by t -> (s1/s2) t, which fixes no
type-II point when |s1/s2|_p != 1. Hence no point of Y^an has pr1 = pr2 = zeta; then Q_tau^* delta_zeta =
pr1^* delta_zeta + pr2^* delta_zeta for all four tau, the chi-sum of Delta g_p vanishes, g_p is harmonic on a compact
curve, constant, and 0 by oddness. Numerical re-check: on 3 new fibres (8+3i, 16+i, 4+3i; v_2(s2) = 4, 5, 3) the
non-archimedean part of 8 Psi_c at informative cubic points has coefficient 0 on log 2 and on p | s1 s2 (lindep).
**No numerical contradiction with any earlier certified or computed number was found.**
**(B) PASSED: F8 (a)-(c) as written proofs (Theorems 1-3).** p | s1 s2 odd: Theorem 1. p | c_h and p | ab: the
skeleton is two genus-1 vertices x+-, joined by 4 edges of length v log p (each two annuli of length (v/2) log p
through a genus-0 point; genus 1 + 1 + 3 = 5); eps = -1 at p | c_h (an involution with 4 fixed points), sigma =
[+-i] + b at p | ab (sigma^2 = hyperelliptic involution); masses m_c = 8 Re(c alpha); vertex value |m_c| v log p / 4,
i.e. 2 v log p (c = 1 at p | c_h, c = i at p | ab) or 0. Good primes: 0. **Quantitative check (computed): the
skeleton's prediction from the p-adic position of t and the sheet reproduces exactly all 12 lindep values on 6
fibres** (review_r3c's 2+i, 4+i, 7+4i and the 3 new ones), signs included; 4+3i (v_5(c_h) = 4, value -(16/3) log 5)
rules out the edge length (v/2) log p. Citations: Silverman ATAEC VI Thms 1.1, 2.1, 4.1, Thuillier (Thm 3.2.10, Sec.
2.3, 3.2), Baker-Rumely Ch. 4-5, Sec. 9, ABBR Thm 1.2 confirmed via secondary sources; the "local degree = residue
degree at type-II points" and BPR skeleton facts are cited from memory (not checked).
**(C) kill test PASSED ([0.5, 0.504]: 0 uncovered boxes, sup|g^(1)| <= 1.3998, sup|g^(i)| <= 3.216).** With the
combined rho-derivative per term (and an exact rho-derivative at the branch points), push3's cover certifies whole
rho-intervals; containment self-tests 1062 checks (rho in [0.06, 0.062], [0.3, 0.32], [0.49, 0.51], [0.5, 0.504],
[0.7, 0.705], [0.86, 0.8615]; T and branch charts), 0 misses. **Certified (0 uncovered boxes, every interval's bound
< 11.42; 158+ intervals, `rho/aggregate.log`): rho in [0.06, 0.891125], sup|g_oo^(1)| <= 10.88, sup|g_oo^(i)| <= 6.70**
(the c = 1 bound is loose in a few intervals; typical 1.4). Since g_2 = 0 and 11.42 is the proved threshold
(c_h >= 25), heights F9 holds there, so **Theorem U: for every primitive tau with rho* = min(s1,s2)/max(s1,s2) in
[0.06, 0.891125], rank 1 and S(Q(i)) = Z[i] G + E[2], the degenerate class is exactly the 8 degenerate points** ([rev010_A
MUST-3 and MUST-2, applied by INT010; they replace "an infinite family; rho <-> 1/rho by a proved symmetry":] Theorem 108-rho
(surface W) applies to every primitive tau with rho* in [0.06, 0.891125] (infinitely many tau) that satisfies the
per-fibre hypotheses rank E_n(Q) = 1 and S(Q(i)) = Z[i] G + E[2]; whether infinitely many tau satisfy them is not known;
rho <-> 1/rho is Lemma S, written out in `THEOREM_108.md`). Open: rho* < 0.06 and rho* > 0.891 (the
108 fibres reach 0.026 and 0.9986); the balls loosen towards both ends (narrower rho-widths help: 0.001-0.002 is both
faster and tighter than 0.008-0.016), and a uniform theorem needs asymptotic bounds at the ends, e.g.
sup|g_oo| <= A + B log(1/rho*) near 0 and <= A + B log(1/(1 - rho*)) near 1 with B < 10, which nobody has.

## Log
- 13:27 start; read prompt_2.md, heights.md, review_r3c.md, push3_certify.md, push3_cm1.md (verdict).
- 13:35 (A) criterion found. 13:38 `alg_checks.py` (sympy; `alg_checks.log`): alpha(t, y) = (mu0/t, i mu0 y/t^2) is an
  automorphism of D; reductions at p | c_h and p | ab as claimed; sigma in Aut(D~), sigma^2 = hyperelliptic involution
  at p | ab; mu0^2 - mu0^-2 = ab c_h/(s1 s2)^2; degree table m_c = 8 Re(c alpha) (all TRUE).
- 13:39 `NONARCH_PROOFS.md` written (Theorems 1-3, facts S1-S4). Launched `global2/run_global.py` (reviewer's
  cubic-point recipe, copied with PARI stack 1.4 GB) on 8+3i (v_2(s2) = 4), 16+i (5), 4+3i (3).
- 13:42 global checks done (`global2/cubic_{8_3,16_1,4_3}.log`): see verdict (A). 
- 13:43 (C) `rho/rho2.py` (FibRho2: centre_tau with the combined derivative D_tau = a1 dR(R1) + c a2 dR(R2) - (1+c) dR(O);
  eval_cf2 = push3's eval_cf with per-term centre values). Self-test (T charts): 318 containment checks, 0 misses.
  [0.5, 0.504]: 0 uncovered, 31.9 s, sup1 <= 1.3998, supi <= 3.2160 (`rho/rho2_results.jsonl`).
- 13:45 first adaptive run (width 0.016) gave sup1 <= 5.30 from branch-chart boxes at sigma ~ 0 (valid but loose: the
  separately enclosed dR blows up like w/sigma). Fix: for the vanishing coordinate, dR = -cx sigma/(4 rho cv Shat om_ref)
  exactly (the branch point is fixed in the reference model); branch-chart self-test 384 checks, 0 misses. Rerun:
  [0.5, 0.516] sup1 <= 1.3995, supi <= 3.282.
- 13:48 s1 <-> s2 symmetry (needed to use rho* = min/max): |g| for (s1, s2) = (3, 4) (Fib(2,1)) and for rho = 3/4
  (FibRho2) agree to 1e-6 at 6 points (also under t -> 1/t, it, conj t). Computed only (heuristic reason: |g| is
  intrinsic to (Y, O, kappa, Z_c), see THEOREM_108 'Uniform statement').
- 13:50 `THEOREM_108.md` written (statement, 7-step skeleton, dependency table).
- 13:56 (B) `global2/predict_skeleton.py`, `predict_review.py` (+ .log): prediction g_p = sgn max(0, 2v - 2a) log p
  from Theorem 3's skeleton, averaged over embeddings, equals the lindep value in all 12 cases (table in
  NONARCH_PROOFS.md). A first version gave nonsense because nfinit returned [nf, c] for a non-monic polynomial and a
  GP one-line function definition swallowed the following assignments; both fixed, asserts added.
- 13:56 (C) width 0.016 got slow above rho = 0.58 (133 s per interval); restarted at 0.612 with width 0.008
  (about 25 s per interval). Certified so far: [0.5, 0.612] (width 0.016) and [0.612, 0.652] (width 0.008), all with
  0 uncovered boxes; sup|g^(1)| <= 2.61 (loosest interval), sup|g^(i)| <= 4.10.
- 14:05 (C) the c = 1 bound loosened above rho = 0.69 at width 0.008 (sup1 <= 2.36 at [0.708, 0.716], valid but loose,
  and 69 s per interval under load average ~6); restarted at 0.716 with width 0.004 (33 s, sup1 <= 1.3999). Aggregated
  (`rho/aggregate.py`): **certified rho in [0.5, 0.724], 23 intervals, 0 uncovered boxes, sup|g^(1)| <= 2.61,
  sup|g^(i)| <= 4.66**. Rigour notes for the rho-intervals: (1) the discs around t0 = +-1, +-i keep push3's maximum-
  principle bound with rho-balls; the inner-circle m = 0 test is replaced by the fact that m = 0 for every rho (the
  divisor identity div F_c = 2 Z_c is a polynomial identity in s1, s2; its sign is constant in rho and certified on the
  108 fibres); (2) the branch-chart skip test uses rhoB - bw, so each chart covers D(b(rho), rhoB) for every rho.
- 14:00 THEOREM_108 'Uniform statement': rho <-> 1/rho symmetry proved (isomorphism (t, v) -> (1/t, i v/t^2) between
  D_(s2,s1) and D_(s1,s2) commuting with everything; g' = g o Phi since both are odd under tau1), threshold
  max(X_1, X_i) < 11.42 suffices for every tau (c_h >= 25).
- 14:24 upward run stopped at 0.827 (slow above 0.81: splits needed, 56 and 216 uncovered boxes at width 0.004 were
  refined by halving). [0.808, 0.812] was accepted with a loose c = 1 bound 44.5 (a branch-chart box below hmin), so it
  is excluded from the threshold range and queued for a re-run at width 0.001.
- 14:24-14:50 downward run from 0.5 (width 0.008, `rho/adapt_down.jsonl`): all OK down to 0.068 (bounds ~1.5);
  [0.06, 0.068] accepted with loose bounds (3918, 378): excluded, queued for a re-run at width 0.002; stopped there.
- 14:50 queued (sequential, ends by 15:13): fix [0.808, 0.812], fix [0.06, 0.068], extend from 0.827 at width 0.002.
- 14:54 fixes: [0.808, 0.812] at width 0.001 (4 intervals, sup1 <= 1.3999, supi <= 5.52) and [0.06, 0.068] at width
  0.002 (sup1 <= 1.42, supi <= 1.28): narrow rho-widths are both faster and tighter. Extension from 0.827 at width 0.002
  reached 0.8675 (one loose interval [0.863, 0.865], bound 38.0, re-run at width 0.001). adapt.py now also splits an
  interval whose bound is >= 11.42.

## Files (all in `next/push4/harden/`, each "Written with Claude (an AI model)")
- `NONARCH_PROOFS.md`: Theorems 1-3 (every prime; p = 2 exact), standard facts S1-S4 with citations, the
  quantitative skeleton check table. `alg_checks.py` / `.log`: sympy identities used there.
- `THEOREM_108.md`: Theorem 108 (statement, proof skeleton, dependency table) and Theorem U (rho*-range), the
  rho <-> 1/rho symmetry, the threshold 11.42, the open targets at the ends.
- `global2/`: copies of the reviewer's cubic-point recipe (`cubicpts.py`, `global2.py`, PARI stack 1.4 GB), wrapper
  `run_global.py`, logs `cubic_{8_3,16_1,4_3}.log`; skeleton predictions `predict_skeleton.py`, `predict_review.py`
  (+ .log; cubic points of 2+i, 4+i, 7+4i regenerated in `cubicpts_*.log`).
- `rho/`: `rho2.py` (FibRho2 with the combined rho-derivative, eval_cf2, CertRho2, `selftest`), `selftest.log`,
  `adapt.py` / `adapt_down.py` (adaptive drivers), results `rho2_results.jsonl`, `adapt_*.jsonl` (+ .log),
  `aggregate.py` (merges certified intervals; run it to reproduce the ranges). Imports push3's `certify/` code read-only.
- 15:00-15:07 re-run of [0.863, 0.865] at width 0.001 (tight); extension 0.8675 -> 0.891125 at width 0.0015 with the
  split-on-loose rule; stopped at 15:07. End self-tests (`rho/selftest_ends.log`): rho in [0.06, 0.062] and
  [0.86, 0.8615], 168 T-chart + 192 branch-chart containment checks, 0 misses. Final aggregate (`rho/aggregate.log`):
  usable range [0.06, 0.891125], sup1 <= 10.873, supi <= 6.700.
- 15:09 final verdict. Nothing running.
