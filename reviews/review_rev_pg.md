Written with Claude (an AI model) for this project (integrator's note by PACKQ, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_pg: integrator's note

**Source.** `bm_r3/review/rev_pg/rev_pg.md (research record of 24 December 2026)` (sha256 `22a837829ed3b5df9f035ce2eb0a3f4e5baa66b40ff1a73f038e50ca4dc62713`, 28671 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** The reports `proof_g` (Part 1) and `proof_g2` (Part 2) of agent PROOF_G, session bm_r3: the
Hilbert-reciprocity proof of the sign −1 theorem through `Γ′_d` and `β_d` (proof B of the sign law). Verdict: no
FATAL or SERIOUS error in either part; Part 1 alone conditional (objection 1); with Part 2, holds at tier D modulo S14
(`β_d`, cited from an unreviewed sketch of wildE: "holds with gaps"); minor objections 2–10 and P2-1.

**Applied, and where** (`experiments/exceptional_locus/surface_w/twists_sign/SIGN_LAW.md` §4, §5, §7). Objection 3:
the conclusion is stated as "no point of `U^(d)(𝔸_ℚ)` has total invariant 0" (§4.1), not as an obstruction on a smooth
proper model; objection 5: §4.1; objection 6 (the sign `s1s2 ≡ −iAB` on D3; harmless) and objection 7 (the branch
`y34 ≡ −c²` in one line): §4.4; objection 8 (C3 smooth mod p): §4.4; objection 9 (the two local facts behind `β_d`):
§4.5 and §7; objection 10 (L_2 independent of d): §4.4; P2-1 ("13 trivial + 12"): §4.4. Its verdict on S14 and on the
hand case analyses: §7.

**Not applied, and why.** Objection 4 (drop a sentence of proof_g §1): the sentence is not restated, so there is
nothing to drop. Objections 1 and 2 concern proof_g's own status table and blind test; they are superseded by Part 2
and by the review's own sets A to E, and are recorded in SIGN_LAW.md §7.

**Programs.** `reviews/checks/rev_pg/`: `pglib.py` (its evaluator of `Γ′_d`, `Γ_d`, `Γ1`, `β_d` on sampled local points
of `X^(d)`), `ident_pg.py` (the identities modulo 2^127 − 1), `l2_indep.py` with its output `l2_indep.out` (its
independent L_2 exhaustion; `check_sign.py` part 4 follows its method), `gauss_pg.py` (the assembly), `summ_pg.py`.
Standard library only; run each as `python3 -I -c "$(tail -n +2 FILE)"` (the first line is the provenance line).
The job outputs (`out_*.jsonl`) and its driver are not copied.

---

<!-- report: rev_pg.md -->

Written with Claude (an AI model)

# REV_PG: hostile review of PROOF_G (bm_r3), the Hilbert-reciprocity route through Gamma'_d and beta_d

Reviewer REV_PG, research session bm_r3, 24 December 2026 (UTC). Tier D: an AI review with AI-run computations. No
person has read it. Nothing was posted, pushed or sent, and no network was used. I ran Python 3.9 standard library with
`python3 -I`, one job at a time at `nice -n 10`. Everything I wrote is in this folder. I read REV_G1's `g1lib.py` in full
and reused its arithmetic (textbook Hilbert symbols, p-adic square roots, the geometry) and its deep sampler. Nothing
from `bm_r3/code` or `agents/proof_g` was imported. The new code is mine (`pglib.py`): the cover X^(d) for general d,
the classes Gamma'_d, Gamma_d (9 terms), Gamma1, the naive class and beta_d, a pointwise check of identity I3, extra
corner modes, and an implementation of the predicted constants from the rule as proof_g states it.

## Verdicts

| item | verdict |
|---|---|
| (1) Reduction S1 (constancy on U(Q_v) plus Hilbert reciprocity; rational points lie in U) | **HOLDS.** Minor wording problems: objections 4 and 5 |
| (2) Identities S2/S3 (I0–I7; `d(y3+X3)(y4+X4) = eta^2`; `Gamma_d = Gamma'_d + (d,−1)`) | **HOLDS.** Re-derived by hand; checked exactly over F_P, P = 2^127 − 1; I3 also checked pointwise on every Q_p-point I sampled |
| (3) Residues (i) in codimension 1 (§5.1, §5.2, including the corner `y3 = 0`) | **HOLDS.** The divisor list is complete; no divisor is missing. L_sing is open but is not used |
| (4a) c_inf = 0 (S6) | **HOLDS** |
| (4b) p \| k (S7), including composite k | **HOLDS.** Re-derived by hand; 0 mismatches in 105 (k, d, p) jobs (42,000 base points), deep points included |
| (4c) p = 2: reduction S8 to Gamma1 on X^(1), using lawq's lemma (a) | **HOLDS.** Lemma (a) is a complete short proof, valid for every 2-adic (tau0, sigma0) |
| (4d) L_2 (S9) | **Gap in Part 1, as the author says. CLOSED by Part 2 §A**, and reproduced by my independent exhaustion (Part 2 verdicts) |
| (4e) good p off the corner points (S10) | **HOLDS.** The step the author left "argued" (smoothness of C3 mod p) is proved here |
| (4f) L_good (S11) | **Gap in Part 1. Part 2 §C proves it by hand.** I re-derived the delicate corners and found one mislabel (P2-1, harmless); 0 failures in set C |
| (4g) L_d (S12) | **Gap in Part 1. Proved in Part 2 §B**, and independently in my §4; 0 failures in set E (132 jobs) |
| (5) Assembly S13 (flag a homomorphism; Gauss; totals) | **HOLDS.** Checked by hand, and by computer for every pi choice on 1,000+ k |
| (6) beta_d, cited from lawq/wildE (S14) | **HOLDS WITH GAPS.** The per-place argument is in wildE §2. It is a sketch with one unstated local step and is unreviewed. My data: 0 mismatches at every place tested |
| Overall: the theorem "sign −1 ⇒ W_k(Q) = ∅ by Hilbert reciprocity only" | **Part 1 alone: conditional** (objection 1). **With Part 2: holds at tier D, modulo S14**, which is cited from wildE's unreviewed β_d sketch (objection 9). No FATAL or SERIOUS error found in either part. "Cassels-free" is then accurate: the inputs are Hilbert and quartic reciprocity plus two independent exhaustive 2-adic computations |

## 1. Objections

**1 (SERIOUS for Part 1 as written; largely resolved by Part 2, see the Part 2 verdicts).** The title and S15 present "a Hilbert-reciprocity proof of the sign −1 theorem",
"proved modulo L_2, L_good, L_d and S14". Two of these are not small:

- **L_2.** The author proposes no proof. They point to finiteness (two 2-adic surfaces) and a hoped-for "level n plus
  self-similarity" argument. All the evidence is sampling (REV_G1's grids mod 2^6, my runs).
- **L_good.** It is a case analysis over 25 corner types, with valuation patterns and the tangencies of the corner
  curves (§3). The author did not start it.

So as it stands this is a Cassels-free *strategy*, with S1–S10, S13 and the residue computations done. Calling the
result Cassels-free is accurate only once L_2 and L_good are proved. The lawq chain it would replace is reviewed
(rev_lawq: holds, tier D) but uses Cassels' local constancy (tier E). Until then the Cassels-free version is not a
stronger result than lawq's. I found nothing that makes the theorem false.

**2 (MINOR, overstated test claim).** The status table says "Blind test of S3/S7/S8". In the blind run the large primes of
k (3593, 4561, 5233) were dropped, so S7 was tested only at p = 17 and 89 (k = 1513). The predicted totals for 3593 and
4561 use S7 untested. §6 discloses this ("(+ 3593 by S7)"), but the status table does not.

The samples are also small: 24 points per mode group, 38–146 per place. The deep corner run (34–50 points at 3 primes
of one surface) is described as "evidence for L_good and L_sing". That is weak evidence. `predictions.txt` lists
(977, 89), which was never run.

My runs fill the S7 gap: §3, set A.

**3 (MINOR, S15 wording).** "X^(d)(A)^{<beta_d, Gamma_d>} = ∅" presupposes that Gamma'_d lies in Br of X^(d), or of a
smooth proper model. That is exactly L_sing plus a model, and neither is done. What S1 actually proves is the correct
and sufficient statement: no point of U^(d)(A_Q) has total invariant 0, given constancy on U^(d)(Q_v). S15 should be
stated that way.

**4 (MINOR, §1 last paragraph).** "(i) and (ii) stand or fall together" is overstated. Unramifiedness in codimension 1 on
the normal, singular, non-proper X^(d) does not give constancy at the bad places 2, p | k and q | d. Constancy does not
prove (i) either. Only (ii) enters the proof, as the author says. The sentence should be dropped.

**5 (MINOR, S1 detail).** U^(d)(Q_v) contains points where y4 = 0 (or y1 = 0, y2 = 0). It also contains points that are
singular on X^(d) (over corner points, with y3 ≠ 0). The per-place arguments do not treat these points explicitly.
Constancy there follows from local constancy of the evaluation on U(Q_v), since all entries are non-zero and regular
there. This deserves one sentence. The claim that rational points avoid the removed set is correct for every k > 1
(re-derived):

- s1 s2 t1 t2 ≠ 0, since otherwise k would be a square;
- A, B, a, b ≠ 0, since otherwise 2k would be a square;
- F3 > 0;
- each of y3 ± X3, y3 ± Y3, y4 ± X4 and y34 ± X34 has a non-zero square as its product with its partner
  ((B s2)^2, (A s1)^2, (A s2)^2, (2 N(S) s1 s2)^2);
- N(tau0) > 0.

The descent W_k(Q) = ∪_d image X^(d)(Q) is also correct (Hilbert 90). The sign of y4 is fixed by N(ξ) = ±y34/d, and the
other sign gives X^(−d) ≅ X^(d) through I6.

**6 (MINOR, §5.2 sign).** On D3, A s1 = −i B s2 gives s1 s2 ≡ −i AB, not i AB. This is harmless, because i ∈ κ(D3) and
−1 = i^2. The I7 step needs one more sentence: Re ξ is regular and non-zero on D3. This holds because its square
2d(y34 + kN(tau0)^2 AB) restricts to 2dkN(tau0)^2 AB ≠ 0, even though ξ = ζ Z̄3/y3 has y3 in its denominator. With that
sentence the corner identity holds, and my independent F_P check agrees (§3, Part 2 of `ident_pg.py`).

**7 (MINOR, §4.2).** The branch y34 ≡ −c^2 can be done in one line: (k, Y34)_p = (k, 2 s1 s2 N(S))_p = (k, N(S))_p
= (k, k)_p = (k, −1)_p = 0. This uses 2 s1 s2 ∈ Q_p*^2 and N(S) ∈ k Q_p*^2 after any rescaling. The author's
valuation-by-valuation argument reaches the same value.

**8 (MINOR, §4.4).** "I did not prove that C3 mod p has no other singular point." This is easy. Write x = tau_+,
y = tau_-, X = sigma_+, Y = sigma_-. Then

2 Z3_+ = π_+^2 X^2x^2 + π_+π_− Y^2x^2 − ι π_+π_− X^2y^2 + ι π_−^2 Y^2y^2.

This is a diagonal biquadratic form whose coefficient determinant is αδ − βγ = 2ιk^2. That is a unit for p ∤ 2k, and
the partial derivatives then have no common zero. So C3^± is smooth mod p. I also re-derived the intersection list with
the lines and with each other: they meet only at corner points.

**9 (MINOR, the cited β_d argument).** wildE §2 gives inv_q β_d = (N(τ)/q) = χ_q(π) at q | d. This silently needs two
local facts at every Q_q-point of X^(d): q | s1 s2, and q ∤ N(τ0). lawq gets them from global five-class data. Both are
true locally:

- **q ∤ N(τ0).** Lemma (c) gives Z34 ∈ Q_q*^2 K_q*^2 when q | N(τ0), against v_q(d) = 1.
- **q | s1 s2.** Odd v(Z34_±) forces Z3 ≡ 0 or Z4 ≡ 0 in both components, hence A s1 ≡ B s2 ≡ 0 or
  B s1 ≡ A s2 ≡ 0.

Lemma (d) needs F1 to be a square. So β_d's constancy uses the full W_k and not just {F3, F4 squares}. The author's
sampler and mine both impose all four F_j. The source should state all of this. wildE's own test of β_d was small:
k = 977, 617; 25 points per place.

**10 (MINOR, S8 phrasing).** By lemma (a), every point of W_k(Q_2) with Y34 ≠ 0 lifts to X^(d)(Q_2) for every
d ∈ ±Q_2*^2, choosing the sign of y4. So L_2 is a statement about Gamma1 on all of W_k(Q_2), independent of d. Saying so
makes the reduction plainer. Lemma (a) itself is simpler than "argued" suggests. lawq's proof uses no surface condition:
Z3Z4 = T^2(t1^2 − t2^2 ρ^2) with ρ^2 ≡ 1 mod 16, and one of t1, t2 is odd while the other is ≡ 0 mod 4. My runs agree:
X^(3) and X^(5) have no 2-adic point (§3, set B).

## 2. What I re-derived by hand (summary)

- **I3.** From (y + Z)^2 = 2Z(y + X) and ζ^2 = Z34/d, η^2 = d(y3 + X3)(y4 + X4). Also η/η̄ = (Z3/y3)(Z4/y4)(y34/Z34) = 1.
  So (d, y4 + X4) = (d, −1) + (d, y3 + X3) in Br Q(X^(d)), and S3 follows.
- **I7.** I7 and the sign ε = +1 follow from N(ξ) = N(ζ) = y34/d and Re(Z4 Z̄3) = AB N(T).
- **Scaling (§4.2).** T → λT changes Gamma'_d by (2, λ) + (λ, (y3 + X3)(y3 + Y3)) = (2, λ) + (λ, 2) = 0. S → μS changes
  it by (2, μ).
- **Reductions at p | k.** The type I/II reductions, Z34_± ≡ c^2, F3 ≡ ±ιc^2 and (ζ8/p) = (−1)^{(p−1)/8} all check, so
  c_p = [p ≡ 9 mod 16] + [(d/p)_4 = −1].
- **Good p (S10).** The lines, the generic points of C3^±/C4^±, and the (2/p) = 1 forcing near C3 all check. So do
  (2kAB/p) = (d/p) from the cover and s1 s2 ≡ −ιAB(s2/A)^2, giving inv = n·[(ι/p) = −1] = 0, since p ≡ 1 mod 8 is
  forced there.
- **Residues, codimension 1.** The entries with odd valuation lie only over s1, s2, A, B, N(σ0) = 0 (from
  (y3 ± X3) = Y3^2/(y3 ∓ X3), and the same for Y3, Y34) and over F3 = 0. The cover is unramified over every base line,
  because the w34 branch locus has even valuation 2·v(Y34). Each residue is a square in the residue field, as in
  §5.1/§5.2.
- **Assembly.** Admissible π mod 8 lies in {±1, ±3} × {0, 4i}, with b b' ≡ 0 mod 16. [p ≡ 9 mod 16] = [a ≡ ±3 mod 8],
  and Gauss gives (2/p)_4 = 1 iff 8 | b. The total of Gamma'_d is [(2d/k)_4 = −1], and with β_d the sum is
  [(2/k)_4 = −1].

## 3. Computations (all mine, this folder)

`pglib.py` holds the evaluator and the extra modes; `drv.py` is the driver; `mkjobs.py` writes the job lists. Run each
file as `python3 -I -c "$(tail -n +2 FILE)"`, since the first line is the provenance line. The queues are `queue.sh`
(stopped while running set B), `queue2.sh` and `queue3.sh`. Outputs are `out_*.jsonl` and `log_*.txt`, and
`summ_pg.py` summarises them.

**How points are made.** Each base point has integer coordinates (r:s, u:v). All four F_j must be exact non-zero squares
in Q_p. y3 and y4 are taken as p-adic roots to about 900 bits, for every sign pair, and w34 comes from
2d(y34 + X34). When the 2d(y34 + X34) factor is imprecise I use the 2d(y34 − X34) factor instead, through
w34 w' = 2dY34. y3 ± X3, y3 ± Y3 and y4 ± X4 are handled the same way, through their products.

**Draw modes:**
- REV_G1's draw: uniform; valuation patterns; points near each base form to depth 12; Z_j^± curves with the first
  coordinate deep.
- My corner mode `c`: tau near a root of any of the 5 tau-forms AND sigma near a root of any of the 5 sigma-forms,
  independent depths up to 12. This covers all 25 corner types.
- `tZ` / `sZ`: one coordinate near a form root (depth 0–8), and the other on a corner curve Z_j^± through it (depth
  up to 12). These are the points on the corner curves near the corner points, including the tangency corners.

**Checks at every evaluation:**
- Gamma_d(9 terms) = Gamma'_d + (d, −1) pointwise;
- d(y3 + X3)(y4 + X4) ∈ Q_p*^2;
- the predicted constants, computed independently from the stated rule.

**Results.** In the table, "jobs" counts (k, d, p) triples, and "pts/evals" counts base points and the sign/branch
points over them.

| set | what | jobs with points | pts / evals | Gamma'_d | beta_d | identity checks |
|---|---|---|---|---|---|---|
| A: p \| k | 12 k (prime: 617, 977, 2713, 2753, 2857, 3089, 3593, 4561, 5233; composite: 1513 = 17·89, 1241 = 17·73, 697 = 17·41); 13 primes p \| k; 7 d with (d/p) = 1 per p | 105 | 42,000 / 168,000 | constant, = [p ≡ 9 mod 16] + [(d/p)_4 = −1] in 105/105 (both values occur across d at every p) | constant 0, 105/105 | 0 failures |
| A, emptiness | 2 d with (d/p) = −1 per p | 0 of 30 | — | no point found, as S7 predicts ("d ∈ Q_p*^2 forced") | | |
| B: p = 2 | k = 977, 2713; d = 1, 7, 15, 17, 23, 31, 47, 119 | 16 | 6,400 / 12,800 | constant = flag(pi) (977: 1, 2713: 0); value distribution of Gamma'_d = that of Gamma1 on every job (S8) | constant 0 | 0 failures |
| B, emptiness | d = 3, 5 (k = 977) | 0 of 2 | — | no 2-adic point, as lemma (a) predicts | | |
| E: q \| d | 10 k; d among 7, 17, 23, 31, 41, 47, 71, 73, 79, 89, 97, 103, 113, 119, 127, 161, 217, 799, 1003; q = each prime of d (q = 7 … 127) | 132 of 219 | 39,369 / 99,876 | **constant 0 in 132/132 (L_d)** | constant in 132/132; = [(q/k)_4 = −1] in 115/115 where defined (the other 17 have (q/p) = −1 for some p \| k, so d is not ELS and my predictor is undefined) | 0 failures |
| E, control | naive class Gamma1 + (d, y3) | non-constant in 96 jobs | | | | |
| E, emptiness | the 87 empty jobs | all have (k/q) = −1 | | as B.1 / §4 (F3) predicts | | |
| C: good p | see Part 2 §P2.2 (97 jobs, 0 failures) | | | | | |

Mode counts: in set E, 34,509 base points came from the two-sided corner mode and 1,960 from corner-curve modes.
All three sets were stopped early for time; see `queue.sh` and `queue2.sh`. Sets A and E are complete as listed. Set B
covers only k = 977 and 2713, but the exhaustion of Part 2 §A supersedes it.

**Exact identities and assembly**: Part 2 §P2.4 (they belong to Part 1's items (2), (3) and (5)).

## 4. L_d: a proof sketch (argued here, tier D)

Let q | d with q ∤ 2k, and let P ∈ U^(d)(Q_q). Then:

**(F1) q ∤ N(tau0).** If q | N(tau0) (so q ≡ 1 mod 4), lawq's lemma (c) makes Z34_± squares, against v_q(d) = 1.

**(F2) P lies over a corner point: either (s1 ≡ B ≡ 0) or (s2 ≡ A ≡ 0).** v_q(Z34) is odd (in each component at split
q), so Z3 or Z4 is ≡ 0 in both components. That gives A s1 ≡ B s2 ≡ 0 or B s1 ≡ A s2 ≡ 0. s1 ≡ s2 ≡ 0 would give
q | N(T) = kN(tau0)^2, and A ≡ B ≡ 0 would give q | S. Both are impossible.

**(F3) (k/q) = (2/q) = 1.** At (s1, B): N(T) ≡ s2^2 and F1 ≡ 2 s2^2 t1^2, a unit that must be a square. (s2, A) is the
same. Hence (2k, y3)_q = (k, w34)_q = 0, and only (d s1, y3(y3 + X3)) + (s2, y3(y3 + Y3)) is left.

**Corner (s1, B).** Write a = v(s1), b = v(B). s2, A and Z4 are units.

- **a < b.** y3 = ±A s1(1 + O(q^{2(b−a)})). Both branches give y3(y3 + X3) of even valuation in class 2 = 1, and
  y3(y3 + Y3) ≈ y3^2. Since v(d s1) = 1 + a is even (a = v(Z3) is odd), both symbols vanish.
- **a > b.** y3 ≈ ±B s2. y3(y3 + X3) ≈ y3^2, and y3(y3 + Y3) has even valuation with s2 a unit. Both vanish.
- **a = b, both components of Z3 of valuation a.** Every factor has even valuation 2a, and v(d s1) = 1 + a is even.
  Both vanish.
- **a = b, one component deeper by e > 0 (split q; e is even).** The two symbols together give
  ((d/q) s1' s2/q)^{e/2}. The cover condition on the other component, Z34_∓ ≡ q^a · (−2ι A^2 s1' s2) ∈ dQ_q*^2, gives
  (s1' s2/q) = (d/q') where d = q·d'. So the sum is 0.

**Corner (s2, A).** Write c = v(s2), c' = v(A). s1, B and Z4 are units. Now v(d s1) = 1 and v(s2) = c.

- **c' ≠ c.** Both terms vanish as above.
- **c = c', both components equal.** The sum is (g1 g2/q) = ((y3' + X')(y3' + Y')/q) = (2/q) = 1, by I2.
- **One component deeper by e.** The sum is (d' s1 s2'/q)^{e/2}(X3' Y3'/q), with X3' ≡ −ι Y3'. The cover gives
  (A'B/q) = (d'/q), and s1 s2' ≡ A'B mod squares. So the sum is 0.

Inert q is covered by the "both components equal" cases. So **inv_q Gamma'_d = 0 on all of U^(d)(Q_q)**. What remains
to be written out is the error terms (each "≈" is up to a factor 1 + O(q)). My data (set E) agree: §3.

## 5. One L_good corner checked by hand: (a = 0) × (S_+ = 0), split good p

This is the tangency corner: C3^+, C4^− and the line a = 0 are pairwise tangent there. In local terms δ = ρ_T − ι and
ε = S_+/S_−, with v(ε) even.

**Forced conditions.** The a-line has Q_p-points only if (2k/p) = 1, so (k/p) = (2/p) = (ι/p) =: χ. The cover forces
(d/p) = χ.

**The invariant.** With these, inv = [χ = −1](v(y3) + v(w34)), where w34 = d(α ± β), α^2 = Z34_+/d and
β^2 = Z34_−/d.

**Regimes.** In each regime v(y3) + v(w34) is even: it equals v(δ), v(ε), or e3/2 + v(ε)/2 with χ = 1. In the last
regime χ = 1 is forced, because only p ≡ 1 mod 8 has points near C3/C4. So the invariant is 0 at this corner.

**What could break.** The other 24 corner types, the (N(τ0), t1t2) tangency corners among them, need the same
treatment. That case analysis is L_good.

## 6. What I did not check

- Part 1 alone: L_2 and L_good were not proved, and my evidence for them was sampling only (§3). Sampling can miss a
  non-constancy; it cannot create one. For the state after Part 2, see the Part 2 verdicts.
- I did not check L_sing. It is unused.
- I did not check the global input to the identity [q/π]_4 = χ_q(π) (quartic reciprocity, tier E).
- I did not check lawq's identity 2.1 beyond the local reduction described in objection 9.
- Not run: the real place (proved in two lines; the author's and REV_G1's exact-sign runs exist), primes above ~420, and
  k > 5233.
- I did not re-run the author's scripts. I read them only.
- I did not attempt a prior-art search.

---

# Part 2: review of proof_g2.md (added at the coordinator's request)

I read proof_g2.md, l2_exhaust.py and l2.out in full. The order follows the coordinator's priorities.

## Part 2 verdicts

| item | verdict |
|---|---|
| §A.1: reduction of L_2 to π mod 4(1+i), 4 classes, flag constant on each | **HOLDS** (re-derived) |
| §A.2–A.4: exhaustion of P^1(Q_2)^2 (`l2_exhaust.py`); coverage and precision rules P1–P5 | **HOLDS.** Code read line by line; no hole found. **Reproduced with independent code** (`l2_indep.py` → `l2_indep.out`): 15 π (the author's 12, plus 37+12i, 31+60i, 55+8i), 1,632 leaves each, 0 undecided, 0 empty, all leaves in W, one value = flag(π). The mutation control (drop (2, y3)) gives both values |
| §B (L_d), B.1–B.3 | **HOLDS.** Matches my independent sketch (Part 1 §4) case by case. Set E: 0 failures in 132 jobs |
| §C.1 (C3 smooth mod p) | **HOLDS** (my own determinant 2ιk^2, objection 8, agrees) |
| §C.2–C.3 (15 + 4 corners) | **HOLDS WITH ONE MISLABEL** (P2-1): two corners called "units" are C3 ∩ C4 corners. They are covered by C.4's computation through the symmetry ι → −ι |
| §C.4, delicate case (a or b) × (S_± = 0) at p ≡ 5 mod 8 | **HOLDS.** I derived it independently before reading C.4 (Part 1 §5) and get the same forced constants and the same three regimes. The cancellation regime is excluded by F4 ≡ 2M^2 = b^2 N(S), which needs (k/p) = 1 |
| §C.5 (L_sing via the formal lemma) | **Argued; plausible; unused** |
| S13/S15 as restated in Part 2 | **Proved modulo S14 at tier D (unreviewed hand arguments plus a computation now reproduced)**. Wording as in Part 1 objection 3 |
| S14 (β_d) | unchanged: **HOLDS WITH GAPS** (Part 1 objection 9) |

**Net effect on Part 1's verdicts.**
- L_2 is now closed by two independent exhaustive computations that agree.
- L_d is proved in two independent write-ups (mine and B.3) that agree.
- For L_good, I re-derived these corners: the delicate (a, S_+) corner, the (T_±, t_i) corners and (s, A/B). I did
  not re-derive every one of the 25.
- My sampled corner tests at good p (set C below) found 0 failures.
- No FATAL or SERIOUS error was found in Part 2. Objection 1 of Part 1 is reduced to: "S14 is cited from an unreviewed
  wildE sketch, and the hand case analyses of B and C are unreviewed apart from this review".

## P2.1 Coverage and precision of l2_exhaust.py (priority 1)

**Partition.** The start cells are x mod 4 (chart (x:1), x ∈ Z_2) and y ∈ {0, 2} mod 4 (chart (1:y), y ∈ 2Z_2).
Together they cover P^1(Q_2) disjointly. Each split replaces t mod 2^n by t and t + 2^n mod 2^{n+1}; in chart 1 the
parity of y is kept. So the leaves partition P^1(Q_2)^2, and no point escapes. Over each base point both signs of y3
are evaluated. y4 and w34 do not enter Gamma1.

The set Y = {F3, F4 ∈ Q_2*^2, Z3Z4 ∈ K_2*^2} equals the image of X^(1)(Q_2) on U. The reason is that X34 = AB·ab and
Y34 = 2N(S)s1s2 never vanish on U at 2 (a, b, A, B have no Q_2-roots, since 2k ∉ Q_2*^2), so the sign argument of
Part 1 §1 applies.

**Precision.**
- *(P1) PA.mul.* The bound min(p_a + v_b, p_b + v_a) is a correct lower bound for the error. v is the exact valuation
  when the representative is non-zero (it is then < p), and p otherwise. The cross term 2^{p_a + p_b} is dominated.
  add, sub and scal are correct. Exact constants carry precision 10^6.
- *(P2) cls.* It reads u mod 8 only when v + 3 ≤ p.
- *(P3) sqrtPA.* `loc.unit_sqrt(u, 2, m)` returns w with w^2 ≡ u mod 2^{m+1}, and u is the true unit mod 2^m. Every
  root w' satisfies w' ≡ ±w mod 2^{m−1}: one of w' ± w has valuation exactly 1. So the stated precision
  P − v/2 − 1 is right.
- *(P4).* Valid on U.
- *(P5).* (s, α) = 0 for α ∈ Q_2*^2, whatever s is.
- *loc.cls_K2.* It requires v_λ/2 + 4 ≤ prec, while about (v_λ + 5)/2 is needed. That is conservative.
- *loc.hilb_Qp at 2.* It uses the (v, [u ≡ 3 mod 4], [u ≡ ±3 mod 8]) convention, consistent with `cls`.

**Termination.** The only unbounded valuations are v(s1) and v(s2) near their Q_2-roots, together with the branch
factors y3 ± X3 and y3 ± Y3, which are read through P4. Those cells are closed by P5. I checked by hand that a, b, A
and B have valuation 0 or 1, and that N(τ0) and N(σ0) have no root.

**Independent reproduction (`l2_indep.py`).** This is a different precision method. Each quantity is expanded exactly
as a polynomial in the cell variables (z1, z2), with x = t + 2^n z. That gives Q ≡ c00 mod 2^e with
e = min v(non-constant coefficients). It is rigorous and needs no bookkeeping. The Hilbert symbol at 2 is my own. The
K_2-square test is also my own: strip λ, then test the unit mod 8 against the 32 unit squares of Z[i]/8. A unit is a
square iff it is a square mod 8 = λ^6, by Hensel, since 6 > 2v_λ(2) = 4. Only the P3 root bound is shared, and I
re-proved it.

Results (`l2_indep.out`):
- All 15 π: 1,632 leaves, max level 6, 0 undecided, 0 empty leaves, all leaves in W (so F1..F4 and Z3Z4 are squares at
  every 2-adic point, which is lemma (a)), and a single value equal to flag(π). The 15 are 31+4i, 3+8i, 19+16i, 5+4i,
  53+28i, 1, −27+28i, 5+8i, 1+4i, 7+8i, 3+52i, 7+72i, 37+12i, 31+60i and 55+8i.
- Mutation control (drop (2, y3)) on 31+4i and 3+52i: both values, 672/960 leaves.

My leaf count differs from the author's 4,096 because my bounds are sharper. The outcome is the same. So **L_2 holds
for every admissible π**, at the level of two independent programs.

## P2.2 The delicate corner of C.4, and the other corner claims (priority 2)

**(a, S_+ = 0) at split good p.** My own derivation (Part 1 §5, written before I read C.4) uses δ = ρ_T − ι and
ε = S_+/S_−:

2Z3_+ ∝ iδ + ε(2 − ιδ), 2Z4_− ∝ δ + ε(2ι + δ), with Z3_−, Z4_+ units and Z4_+/Z3_− ≡ −ι.

The forced constants are (2k/p) = 1 (the a-line has Q_p-points) and (d/p) = (ι/p). This gives
inv = [(k/p) = −1](v(y3) + v(w34)). Here w34 = d(α ± β), α^2 = Z34_+/d, β^2 = Z34_−/d, and
Z34_+/Z34_− = 1 − 4ιε/δ + O(ε^2).

| regime | v(y3) | v(w34) | v(y3) + v(w34) |
|---|---|---|---|
| m < 2j (m = v(a) even) | m/2 | m/2 or 2j − m/2 | m or 2j |
| m > 2j | j | j | 2j |
| m = 2j, no cancellation | j | j | 2j |
| m = 2j, cancellation | j + f/2 | j | needs F4 ≡ 2M^2 = b^2 N(S) to be a square, i.e. (k/p) = 1, so [k] = 0 |

These agree with C.4 line by line. The sum is even in every regime, or the factor [k] vanishes. So 0. (b, S_±) and
(a, S_−) follow by ι → −ι.

**(T_± = 0) × (t1 or t2).** P2-1 (MINOR): C.2 lists "(T = 0, t1) and (Tbar = 0, t2)" as corners where all entries are
units. That is false. Z̄3 = t1T̄ + t2T and Z̄4 = t1T̄ − t2T both vanish at T = 0, t1 = 0, so F3 = F4 = 0 there: in split
coordinates (T_+ = 0, t1 = 0) lies on C3^− ∩ C4^−. These two corners are the ι → −ι mirrors of C.4's (Tbar = 0, t1)
and (T = 0, t2), and C.4's computation applies verbatim. I checked (T_+, t1) by hand: (k/p) = 1 from N(S) ≡ t2^2;
(d/p) = 1 from Z34_+ ≡ −t2^2T_−^2; s1 s2 ≡ ιT_−^2/4; w34 a unit. So inv = v(y3)([2] + [ι]) = 0. The conclusion of C
is unaffected. The count "15 trivial + 10" should read 13 + 12.

**Other corner claims.** I also checked by hand (a, t1), (a, A), (s1, N_σ), (s1, B) and (s2, A). The last two are as
C.3, with e even at good p.

**Numerics (set C, `out_C.jsonl`).** 97 (k, d, p) jobs:
- (977, 7), (977, 119), (1513, 47), (617, 47), (2713, 17);
- every good p < 30, plus 41, 53, 73, 89, 97, 113, 137, 193, 233, 241, 257, 281, 313, 337 and 353;
- 17 jobs at p ≡ 5 mod 8 and 61 at p ≡ 1 mod 8;
- 11,961 base points and 42,696 evaluations, 5,777 of the base points from the two-sided corner and corner-curve modes.

Gamma'_d was 0 at every point and β_d was 0. The naive class was non-constant in 10 jobs (5, 13, 29, 37), so the
sampler does reach the ramified corners.

## P2.3 B.3 (priority 3)

B.1 gives four configurations (I)–(IV). Its (2/q) = 1 argument (one of F3, F4 ≡ 0, so the other ≡ 2M^2) is neater than
my use of F1. B.2 uses α β ≡ 2 ≡ 1 mod squares to get inv = (d s1 s2, α)_q. B.3 then runs through the configurations.
All of this agrees with my independent sketch (Part 1 §4), including the split sub-case with one deeper component,
where the cover condition on the other component gives (d'/q) = (s1' s2/q). The remaining work is the bookkeeping of
the "≡ … (1 + O(q))" error terms. It is routine and is not written out.

Data, set E: Gamma'_d = 0 at every point of 132 (k, d, q) jobs, q = 7 … 127, including composite d (119, 161, 217,
799). The naive class was non-constant in 96 of them. All 87 empty jobs have (k/q) = −1, as B.1 predicts.

## P2.4 Identities and assembly (my exact checks)

Part 1 (P = 2^127 − 1, so F_P[i] is a field and "η is real" is a real test): I0, I1, I2, I4 (norms and (y + Z)^2 = 2Z(y + X)), I5, I3 (ζ^2 = Z34/d, N(ζ) = y34/d, η real, η^2 = d(y3 + X3)(y4 + X4)), I6, I7 (both parts) and the S3 argument d(y3 + X3)(y4 + X4) ∈ F_P*^2: **0 failures in 12,000 points** over 8 (k, d), incl. composite k = 1513, 1241 and d = 119, 799, 1. Part 2 (corner residue on D3+ = {Z3_+ = 0}, parametrised by solving for sigma, unlike the author who solved for tau): 49 (k, d, q), 37,913 F_q-points: F4 = 2M^2, X34 ≠ 0 and 2kd s1 s2 a non-zero square at every point; control (2k s1 s2 / q) = (d/q) at every point, a real control on the 31 triples with (d/q) = −1. (A first run had a bug of mine, pi of k = 1513 reduced mod 2^127 − 1 before reduction mod q; it gave F4 ≠ 2M^2 and a failing residue at q = 257, 281, i.e. the check does detect a wrong surface; fixed and re-run.) `gauss_pg.py`: flag(pi) + #{p | k: p ≡ 9 mod 16} ≡ #{p | k: (2/p)_4 = −1} (mod 2) for 1,184 k (1–3 primes ≡ 1 mod 8 below 3000) and all 12,224 admissible pi (every conjugate choice and sign): 0 failures.

## P2.5 What I did not check in Part 2

- C.5 (L_sing): not checked beyond plausibility. It is unused.
- The 25 corners of C: not all re-derived by hand; P2.2 lists the ones I did.
- B.3: error terms not written out.
- Set C covers p ≤ 353 for five (k, d) only.
- I did not run the author's `corner_test.py`, and did not read its output beyond the summary in proof_g2.md.
- S14 (β_d): still only as in Part 1 objection 9. It is now the only cited, unreviewed input to the theorem.
