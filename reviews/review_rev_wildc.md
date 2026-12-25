> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report of rev_wildC, the separate hostile AI review (23 December 2026, 06:51–07:20 UTC) of the swap reduction, the Fermat closure and the pseudosquare sketch (the research report `wildC`), copied from the research reports folder (`reports/rev_wildC.md`; sha256 2281c689e81e06a6…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev_wildc/](checks/rev_wildc/README.md). Its corrected wording for the row "Negative results (surface W)" is applied word for word in `LEDGER.md` (that row, section "The surface W"; the sentence it replaces is kept in `reviews/review_rev010b.md`), and for `docs/SURFACE_W.md` §2 and "What this is not" there; its MUST 1–4 and SHOULD 5 and 7 word for word in the integrator's note at the head of `history/surface_w_2026-12-23/negative/swap/wildC.md`, SHOULD 6, 8, 9 (no replacement text) in `LEDGER.md` in its own words; the swap reduction is the row "The swap τ ↔ σ and the Fermat closure (surface W)" of the section "The surface W, continued". Tier D; not read by a person.

# rev_wildC: hostile review of wildC (swap reduction, Fermat closure, pseudosquare sketch)

Written with Claude (an AI model). Hostile reviewer, 23 December 2026 (UTC). Tier D throughout; nothing here has been
read by a person. Work folder `<workspace>/next/rev_wildC/` (own code, `python3 -I`, PARI via cypari2,
sympy); everything else only read; wildC's `a2pseudo.py` was run once, unchanged, for comparison; the repository's
`goodimg.py` was loaded once by a comparison harness only. Nothing sent or pushed.

## VERDICT (final, 07:20 UTC)

| Claim | Verdict |
|---|---|
| 1. Swap reduction | **Holds** as an implication (identities exact, all 16 unit pairs, symmetries, both degenerate classes, Fermat step) **with wording gaps**: "B2 is not a necessary wall" overstates it; A'' for every sigma is strictly stronger than B2 for every tau (MUST 4, SHOULD 5). |
| 2. Closure needs only law B + A''' | **The bookkeeping holds** (exact mapping reproduced; the M4-H witnesses have (e, f) = (7, 1) and break law A only; B + A' (= B + A''') at the Selmer level suffice), but it was already in the repository's record (fibre_laws 02:20; SCOUTING_M4 §2 "does not touch M4-W"; rev010_B: law B = M4-W). **The conclusion "the 0.9.2 verdict 'not a route' may be wrong" fails**: rev010_B FATAL 1 is right about (3′) and its last sentence is unsupported as written, but the verdict stands for a different reason: law B is itself expected to fail under H (claim 3, and at the five-class level below) (MUST 3). |
| 3. Pseudosquare sketch | **Holds with gaps.** The mechanism reproduces with certified factorizations on 17 fibres (3 values of q), but wildC's computed support is wrong (1 of its 8 fibres, not 8; MUST 1), "W prime" is impossible and "every bad prime by reciprocity" is false for p = q and the primes of s1 s2 (MUST 2). **New here:** at the five-class level wildC's own q = 130841 is killed at p = q (a hand-proved local obstruction, chi_q(1+i) = -1), but the obstruction depends only on q: for q with chi_q(1+i) = +1 (1889, 259169) the five-class tuple passes at q, so the sketch extends to five classes (SHOULD 7). wildC's recommendation 2 is thereby answered negatively (under H, sketch). |

No FATAL finding. Net effect: the release-0.9.2 status "the Fermat closure is a remark, not a route" stands; its
stated reason (law A via M4-H) should be completed by the weaker hypothesis (3″) and the law-B construction (text in
section "Corrected wording").

## Findings

**MUST 1 (claim 3, computed support).** wildC's "q lies in the B-kernel on 8 of 134 fibres tau = qt + i" is
wrong. `a2lawBlib.kernels` trial-divides W only to 10^6 and silently drops composite cofactors, so conditions at
large primes of W are lost. Full factorization (`r5_wildC8.py`, every prime certified) of wildC's 8 fibres
t = 24, 34, 72, 76, 88, 170, 210, 268: on 7 a prime p = 1 (mod 4) of W+ or W- has (q/p) = -1 and excludes q at the
bad primes (e.g. 738757 | W- at t = 268; 2873557 | W- at t = 210). Certified: 1 of 134 (t = 170); 2 of 299 with
t < 600 (t = 170, 598). Replacement (wildC SUMMARY item 3, §4 C21 paragraph, table row C21):
> "With full factorizations (every prime certified), q = 130841 lies in the B-kernel on 1 of the 134 fibres with
> t <= 268 (t = 170) and on 2 of the 299 with t < 600 (t = 170, 598); on the other 7 fibres listed by `a2pseudo.py`
> a prime = 1 (mod 4) of W+ or W- above the trial-division bound excludes q (rev_wildC). On t = 170, 598 the pair
> (1, q) survives every good prime below 101 and is removed at 137, resp. 101."
(The law-B stress tests of wildC §4 use the same `kernels`; there dropping conditions only enlarges the kernels, so
"law B holds" stays valid, but the counts "B not forced by bad primes" are upper bounds and should say so.)

**MUST 2 (claim 3, statement).** (a) W is never prime: X^8 + 14X^4Y^4 + Y^8 = (X^4 - 2X^3Y + 2X^2Y^2 + 2XY^3 + Y^4)
(X^4 + 2X^3Y + 2X^2Y^2 - 2XY^3 + Y^4) (sympy; 4W = (N^4 + J1^2)(N^4 + J2^2) in the repository's notation). (b) The
primes of s1 s2 = (r^2 - 1)·2r and p = q are not passed "by reciprocity": at them the target differs from the
degenerate class locally when (q/p) = -1 and needs a local point. Replacement for wildC's sketch sentence:
> "If q is a prime = 1 (mod 8) that is a quadratic residue modulo every prime = 1 (mod 4) below the Weil window, then
> on the fibres tau = 2qu + i on which a, b, N and the two quartic factors W+- = s1^4 +- 2 s1^3 s2 + 2 s1^2 s2^2
> -+ 2 s1 s2^3 + s2^4 of W are prime (Hypothesis H: the five polynomials in u are irreducible, have positive leading
> coefficient and take the values -1, -1, 1, 1, 1 at u = 0, so there is no fixed prime divisor), the pair (e0, q)
> lies in the local image at every prime: at the primes of a b N W+- by reciprocity (each value is = +-1 mod q, and
> every prime of W+- is = 1 mod 4); at 2, 5, 13 and every good prime below the window because q is then a local
> square, so the target is locally the degenerate class; at p = q by a local computation (witnesses found on 17
> fibres); at the primes p = 1 (mod 4) of s1 s2 with (q/p) = -1 (all above the window) by a character-sum count
> (argued by rev_wildC: for p | s2 the conditions are four independent quadratic characters of x mod p, e.g.
> chi(x +- i) = 1, chi(x + 1) = -chi(s1), chi(x - 1) = chi(s1) at the five-class level; not written out); above
> the window by the repository's Weil argument (argued, not checked)."

**MUST 3 (claim 2, level and conclusion).** wildC never says at which level law B + A''' is assumed; at the level of
rational points it is circular (review_closure finding 1). And its conclusion contradicts its own claim 3.
Replacement for wildC SUMMARY item 2:
> "2. **The Fermat closure needs less than law A (argued; already in fibre_laws 02:20).** At the level of the fake
> 2-Selmer set, (3″) 'for every non-special tau every tuple of the fake 2-Selmer set of F_tau has d3 d4 = 1 and
> d1 d2 != 1 modulo squares' implies that every point of W is degenerate: at a non-degenerate point
> (e_sigma, f_sigma) = (f_tau, e_tau), so law B on both fibres gives (e_tau, f_tau) = (1, 1), which A' excludes.
> For rational points instead of Selmer sets this is circular (review_closure finding 1). M4-H's witnesses
> (d1..d5) = (7,1,1,1,1), (2,14,1,1,2) have (e, f) = (7, 1): they break law A only, as rev010_B's own mapping says.
> So rev010_B FATAL 1 is right about (3′), but its sentence 'no hypothesis that is both non-circular and believed
> true' does not follow from M4-H. The verdict 'not a route' stands for another reason: (3″) is expected to be false
> under H as well (item 3; at the five-class level, rev_wildC)."

**MUST 4 (claim 1, wording).** "B2 is not a necessary wall" and "Hence B2 (all tau) follows from A''(sigma) for all
sigma" overstate what is gained. A'' for every sigma is, by the swap, the statement "no non-degenerate point of W has
f_tau = 1 and e_tau != 1": B2 for every tau plus the part of law A on the classes with f = 1. Replacement for wildC
SUMMARY item 1, first sentence and the "Hence" sentence:
> "1. **B2 need not be proved on the tau-fibres (argued; exact identities).** ... Hence B2 for every tau follows from
> A'' for every non-special sigma ('no point of F_sigma has pair class (1, f) with f != 1'); the converse fails (A''
> for all sigma is B2 for all tau together with law A on the classes (e, 1)). What the swap gains is slack per fibre:
> on F_sigma the class (1, f) contains no known point, so rank-0 and descent lemmas can close it fibre by fibre, which
> they cannot do for the degenerate class of F_tau; there are still infinitely many fibres."

**SHOULD 5 (claim 1).** "Each sigma on which law B holds excludes degenerate-class points on ALL tau-fibres at once"
-> "Law B on one fibre F_sigma excludes every point of W with this sigma whose tau-class has e_tau != 1 (in
particular every point in a degenerate tau-class), whatever tau is; it says nothing about points with another sigma."

**SHOULD 6 (priority).** Credit the record: law B is round 16's Claim M4-W (d0 d8 = 2 <=> d3 d4 = 1; rev010_B's
mapping; rev010_B log "law B = M4-W"); SCOUTING_M4 §2 says M4-H "does not touch Claim M4-W" and names, as not
examined, "a CRT construction without a base ratio" that would attack M4-W under H; C21 is such a construction.
fibre_laws 02:20 already says A can be replaced by A'. Add to wildC item 7.

**SHOULD 7 (claim 3, five classes; new).** Candidates kappa0 · (1, 1, q^a3, q^a4, q^a5) (a3 + a4 odd; kappa0 either
degenerate tuple) equal a degenerate tuple locally wherever q is a local square, so only p = q and the large primes of
s1 s2 matter. **At p = q (hand proof):** v_q(z3 z4) is odd only over x = +-1 (mod q) (z3+ z4+ = s1^2 (x^2 - 1) mod q),
and there z1+, z2+, z5+ are units with classes chi_q(1+i) (a = b = s1 = -1 mod q; z1+ = -(1+i) or 1-i,
z5+ = 1+i or i(1+i)), while the candidates have trivial unit classes there (and a1 = a2 = 1 or a5 = 1 would need odd
valuations of units). So no such candidate passes q when chi_q(1+i) = (2/q)_4 (-1)^((q-1)/8) = -1. Computed: q = 130841
(= 9 mod 16, chi = -1; wildC's q): none at q on t = 170, 598 (150,000 samples; the 4 odd-f classes all have
(d1, d2, d5) = non-residue); q = 1889 and 259169 (chi = +1): kappa0 · (1,1,q,1,1) and kappa0 · (1,1,1,q,1) realized at
q on 5 certified fibres, and at the large prime 26080973 | s1 s2 (q = 130841, t = 598). Replacement for wildC's
Recommendation 2:
> "2. **Done (rev_wildC, sketch):** at the five-class level the construction needs in addition chi_q(1+i) = +1
> (wildC's q = 130841 fails at p = q; 1889 and 259169 pass). With that condition the tuple kappa0 · (1,1,q,1,1),
> which has d3 d4 = q, is expected to lie in the five-class fake Selmer set of infinitely many fibres under H (same
> unchecked steps as item 3, with the five-class Weil window, which the repository has not written out). So law B is
> not expected to follow from the first descent on single fibres at either level, and no rank-free proof of c = 1 by
> that descent is expected."

**SHOULD 8 (claim 2, form).** Under law B, A' and A''' coincide (f = 1 makes "(e, f) != (1, 1)" the same as
"e != 1"); state the hypothesis once, as (3″). Fermat is then not used in the implication; it is what makes the
degenerate tuples (class (core|ab|, 1), core|ab| != 1) satisfy (3″).

**SHOULD 9 (claim 3, dependence).** Say in the statement that the sketch rests on the repository's Weil windows,
which are argued, not checked (pair level: about 1.5·10^5, genus-193 twists, irreducibility not verified, fibre_laws;
five classes: not written out, SCOUTING_M4 §1), and that q must be a residue modulo every prime = 1 (mod 4) below
the window (such q exist: q = 1 mod 8·prod p, and with chi_q(1+i) = 1 by Chebotarev in Q(zeta_16, 2^(1/4), ...)).

Not reviewed: wildC's A'' residual densities (deep experiment 1), the necessary conditions in its Corollary (iii)
beyond the e_tau = core G1 step, and the idea table's kills C1-C19.

## Corrected wording (tier D), for the integrator

**LEDGER, row "Negative results (surface W)".** Replace the sentence "So laws A and B, if true, are not consequences
of the first 2-descent on single fibres." by:
> So law A, if true, is not a consequence of the first 2-descent on single fibres. [wildC, rev_wildC:] The closure
> needs only law B and A′: the conclusion also follows from (3″) "for every non-special `τ` every tuple of the fake
> 2-Selmer set of `F_τ` has `d3d4 = 1` and `d1d2 ≠ 1` modulo squares" (at a non-degenerate point the swap gives
> `(e_σ, f_σ) = (f_τ, e_τ)`, so law B on both fibres forces `(e_τ, f_τ) = (1, 1)`, which A′ excludes; Fermat's
> theorem is what makes the degenerate tuples, of class `(core|ab|, 1)`, satisfy A′;
> `history/surface_w_2026-12-08/fibre_laws/REPORT.md`, 02:20). M4-H's witnesses have `(d1d2, d3d4) = (7, 1)` and
> keep (3″) (law B is round 16's Claim M4-W, which `SCOUTING_M4.md` §2 says M4-H does not touch). **(3″) is expected
> to be false under Hypothesis H as well (a sketch, not proved):** for a prime `q ≡ 1 (mod 8)` with
> `χ_q(1+i) = (2/q)₄(−1)^((q−1)/8) = 1` that is a quadratic residue modulo every prime `≡ 1 (mod 4)` below the
> Hasse–Weil window, on the fibres `τ = 2qu + i` on which `a`, `b`, `N(τ)` and the two quartic factors
> `W± = s1⁴ ± 2s1³s2 + 2s1²s2² ∓ 2s1s2³ + s2⁴` of the octic are prime (Hypothesis H; the five polynomials in `u` are
> irreducible and take the values `−1, −1, 1, 1, 1` at `u = 0`), the five-class tuple `κ0·(1, 1, q, 1, 1)` (so
> `d3d4 = q`) passes the primes of `abNW` by reciprocity, the small and good primes by the choice of `q`, the prime `q`
> by a local computation (it fails there when `χ_q(1+i) = −1`, e.g. `q = 130841`), and the large primes of `s1s2` by
> a character-sum count (argued, not written out). Computed with certified factorizations: on 17 fibres
> (`q = 1889, 130841, 259169`) the pair `(e0, q)` passes every bad prime and is first removed at a good prime that is
> a non-residue of `q`; on 5 of them (`q = 1889, 259169`) the five-class tuple is in the local image at `q`. Not
> checked: the Hasse–Weil windows (pair level about 1.5·10⁵, argued in `fibre_laws`; five classes, not written out).
> So, under H, neither law A nor law B is expected to follow from the first 2-descent on single fibres, and the
> closure has no hypothesis known to be both non-circular and believed true.

Same row: after "if Hypothesis H holds law A fails on the fake Selmer set of infinitely many fibres (M4-H, given
M4-H's unreviewed inputs; rev010_B SHOULD 10)" add ", and law B is expected to (the sketch above)". Review column:
add "rev_wildC: the closure's hypothesis weakens to (3″) (holds); (3″) expected false under H (sketch; 17 fibres)".

**docs/SURFACE_W.md, §2, first bullet**, replace by:
> - The hypothesis (3′) of the **Fermat closure** is false, and law A fails on the fake 2-Selmer set of infinitely
>   many fibres (round 16's M4-H, given its unreviewed inputs). The closure needs only law B and A′ (hypothesis (3″)),
>   which M4-H does not touch, but law B is expected to fail as well on infinitely many fibres `τ = 2qu + i` (a sketch
>   with unchecked steps, computed on 17 fibres). So the closure is a remark, not a route. Row "Negative results".

**docs/SURFACE_W.md, "What this is not"**: replace "the Fermat closure's hypothesis is false under Hypothesis H" by
"the Fermat closure's hypothesis (3′) is false under Hypothesis H, and its weaker form (3″) is expected to be false
under H (a sketch)".

## What was checked (own code, `<workspace>/next/rev_wildC/`)

| File | Result |
|---|---|
| `r1_identities.py` | swap Z_j(sigma,tau) = Z_{j+2}(tau,sigma) exact; for all 16 unit pairs (u, u') the square built from (tau, sigma) is magic and its corners are {N(Z1..Z4)} as polynomials; degenerate points: Z1Z2 = ab or -4ab, Z3Z4 = tau^4 or -4 conj(tau)^4, so both degenerate classes are (core|ab|, 1) (five-classes differ: (d3, d4) = (1, 1) vs (2, 2)); symmetries sigma -> i sigma, conj sigma, (1+i) sigma, i conj sigma (same for tau) multiply Z1Z2, Z3Z4 by 1 or -4 (possibly conjugated): pair classes invariant; rev010_B's five gamma identities exact (2i, -2i squares, 2 = i mod squares), so (d0, d8, dL, dU; d4) = (2d3, d4, d2, d1; 2d5); M4-H tuples -> (7,1,1,1,1), (2,14,1,1,2), (e, f) = (7, 1); the octic factors into two quartics |
| `r4_hyph.py` | the five polynomials of C21 in u (q = 1889, 130841): irreducible, positive leading coefficients, values -1, -1, 1, 1, 1 at u = 0 and mod q |
| `r2_pseudo.py` (+ `r2_q1889.log`, `r2_q130841.log`) | certified Prop-L criterion; exact good-prime pair images (agree with the repository's goodimg on 142/142 cases, `r3_cmp_goodimg.py`); p-adic sampler: q = 1889: 12 of 966 fibres, witnesses at every prime needing one (q; 373, 19709, 331777), all killed at 37; q = 130841: 2 of 299, killed at 137, 101 |
| `r5_wildC8.py` | MUST 1 |
| `r6_fiveclass.py`, `r7_qimage.py`, `r8_newq.py`, `OUTPUTS.txt` | SHOULD 7 (q = 259169: t = 6, 104, 174 certified, five-class witnesses at q, killed at 97, 101, 149) |

Fermat step checked by hand: ab = s1^2 - s2^2 is odd (s1 odd, s2 even for r - s odd), so core|ab| != 2, and
|ab| = k^2 gives s1^4 - s2^4 = +-(kN)^2 with s1 s2 kN != 0, impossible; core|ab| = 1 cannot occur for non-special tau.
Points with t1 = +-t2 do not exist (t(1 +- i) is never a square times a rational), so "non-special sigma" = t1 t2 != 0.

## Log
- 06:51 start; read wildC.md, LEDGER rows, SURFACE_W.md, rev010_B FATAL 1 and log, review_closure finding 1,
  SCOUTING_M4 §§1-2, fibre_laws REPORT, wildC's a2pseudo / a2lawBlib / a2lib / swap_sym.
- 06:58 `r1_identities.py`. 07:00 `r2_pseudo.py` q = 1889; `r3_cmp_goodimg.py`; q = 130841 (background).
- 07:03 wildC's `a2pseudo.py` re-run for comparison (same 8 fibres as its report). 07:04 `r4_hyph.py`.
- 07:05 `r5_wildC8.py` (MUST 1). 07:07 `r6_fiveclass.py`, `r7_qimage.py` (SHOULD 7). 07:10 `r8_newq.py`.
- 07:20 final report. Nothing left running.

Memory note for the main session: nothing about the user was learned or used.
