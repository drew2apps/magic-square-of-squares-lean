> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): the report `wildC.md` of the research of 22–23 December 2026 on the surface W, copied from the research reports folder (sha256 a3320774b78141c9…) with only the machine paths of the workspace written `<workspace>/`. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W, continued") differ, `LEDGER.md` is right. The separate AI review rev_wildC ([reviews/review_rev_wildc.md](../../../../reviews/review_rev_wildc.md)): the swap reduction holds with wording gaps; the closure's bookkeeping holds; the conclusion "the 0.9.2 verdict may be wrong" fails; the pseudosquare sketch holds with gaps; no FATAL. Its replacement texts follow word for word, each marked with its finding; each replaces the passage of this report that the review names there, and the report below them is otherwise as delivered.
>
> [rev_wildC MUST 1, applied by INT094:]
> "With full factorizations (every prime certified), q = 130841 lies in the B-kernel on 1 of the 134 fibres with
> t <= 268 (t = 170) and on 2 of the 299 with t < 600 (t = 170, 598); on the other 7 fibres listed by `a2pseudo.py`
> a prime = 1 (mod 4) of W+ or W- above the trial-division bound excludes q (rev_wildC). On t = 170, 598 the pair
> (1, q) survives every good prime below 101 and is removed at 137, resp. 101."
>
> [rev_wildC MUST 2, applied by INT094:]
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
>
> [rev_wildC MUST 3, applied by INT094:]
> "2. **The Fermat closure needs less than law A (argued; already in fibre_laws 02:20).** At the level of the fake
> 2-Selmer set, (3″) 'for every non-special tau every tuple of the fake 2-Selmer set of F_tau has d3 d4 = 1 and
> d1 d2 != 1 modulo squares' implies that every point of W is degenerate: at a non-degenerate point
> (e_sigma, f_sigma) = (f_tau, e_tau), so law B on both fibres gives (e_tau, f_tau) = (1, 1), which A' excludes.
> For rational points instead of Selmer sets this is circular (review_closure finding 1). M4-H's witnesses
> (d1..d5) = (7,1,1,1,1), (2,14,1,1,2) have (e, f) = (7, 1): they break law A only, as rev010_B's own mapping says.
> So rev010_B FATAL 1 is right about (3′), but its sentence 'no hypothesis that is both non-circular and believed
> true' does not follow from M4-H. The verdict 'not a route' stands for another reason: (3″) is expected to be false
> under H as well (item 3; at the five-class level, rev_wildC)."
>
> [rev_wildC MUST 4, applied by INT094:]
> "1. **B2 need not be proved on the tau-fibres (argued; exact identities).** ... Hence B2 for every tau follows from
> A'' for every non-special sigma ('no point of F_sigma has pair class (1, f) with f != 1'); the converse fails (A''
> for all sigma is B2 for all tau together with law A on the classes (e, 1)). What the swap gains is slack per fibre:
> on F_sigma the class (1, f) contains no known point, so rank-0 and descent lemmas can close it fibre by fibre, which
> they cannot do for the degenerate class of F_tau; there are still infinitely many fibres."
>
> [rev_wildC SHOULD 5, applied by INT094:]
> "Law B on one fibre F_sigma excludes every point of W with this sigma whose tau-class has e_tau != 1 (in
> particular every point in a degenerate tau-class), whatever tau is; it says nothing about points with another sigma."
>
> [rev_wildC SHOULD 7, applied by INT094:]
> "2. **Done (rev_wildC, sketch):** at the five-class level the construction needs in addition chi_q(1+i) = +1
> (wildC's q = 130841 fails at p = q; 1889 and 259169 pass). With that condition the tuple kappa0 · (1,1,q,1,1),
> which has d3 d4 = q, is expected to lie in the five-class fake Selmer set of infinitely many fibres under H (same
> unchecked steps as item 3, with the five-class Weil window, which the repository has not written out). So law B is
> not expected to follow from the first descent on single fibres at either level, and no rank-free proof of c = 1 by
> that descent is expected."
>
> SHOULD 6 (credit law B to round 16's Claim M4-W, `SCOUTING_M4.md` §2 and `fibre_laws` 02:20), SHOULD 8 (under law B, A′ and A‴ coincide: state the hypothesis once, as (3″); Fermat is then not used in the implication) and SHOULD 9 (the sketch rests on the repository's Weil windows, argued, not checked; such q exist) are applied in `LEDGER.md` (rows "The swap τ ↔ σ and the Fermat closure (surface W)" and "Negative results (surface W)"). Not reviewed: the A″ residual densities (deep experiment 1), Corollary (iii) beyond its first step, the kills C1–C19.

# wildC: wild ideas for route B2 (a closure route on every fibre of the degenerate classes of W)

Written with Claude (an AI model). Research agent WILDC, 23 December 2026 (UTC). Tier D throughout: AI-written
arguments and computations; nothing here has been read by a person. Work folder `<workspace>/next/wildC/`;
everything else only read (the repository's `fibre_laws/goodimg.py` is imported read-only); nothing sent or pushed.
Status words: "exact" = sympy identity; "computed" = program output; "argued" = written argument here; "sketch" = an
argument with named unchecked steps; "killed" = the kill test failed the idea; "survived" = it passed its kill test.

## SUMMARY (final, 06:55 UTC; one restart at 06:30)

1. **B2 is not a necessary wall (argued; exact identities; built from the repository's own lemmas).** The swap
   tau <-> sigma preserves W and sends Z1, Z2, Z3, Z4 to Z3, Z4, Z1, Z2 (exact, `swap_sym.py`), so a point has pair
   classes (e_sigma, f_sigma) = (f_tau, e_tau) (repository: fibre_laws, search/joint). Both degenerate classes of F_tau
   have (e, f) = (core|ab_tau|, 1) (exact). So a non-degenerate point P in a degenerate class of F_tau lies on F_sigma
   in the class (e, f) = (1, core|ab_tau|), where core|ab_tau| != 1 by Fermat's right-triangle theorem. That class has
   slack on F_sigma. **Hence B2 (all tau) follows from A''(sigma) for all sigma: "no point of F_sigma has pair class
   (1, f) with f != 1"**, which follows from law B ("f = 1") or from A' ("e != 1") on F_sigma. Each sigma on which law B
   holds excludes degenerate-class points on ALL tau-fibres at once (tau unbounded).
2. **The Fermat closure needs law B and A''' only, not law A (argued).** G for c = 1 follows from law B on every fibre
   plus A''' = "(e, f) = (1, 1) never occurs". The repository marks the closure dead because law A fails at the Selmer
   level under Hypothesis H (M4-H); M4-H's witnesses are (d1..d5) = (7,1,1,1,1), (2,14,1,1,2), i.e. (e, f) = (7, 1):
   **they break law A only** (checked through the tower report's coordinate change against SCOUTING_M4's tuples).
   The repository's fibre_laws report already says A' + B suffice; SURFACE_W.md and BACKWARDS' tree do not.
3. **But pure descent is not uniform for law B either (sketch, mechanism computed).** If q is a prime = 1 (mod 8)
   that is a quadratic residue modulo every prime = 1 (mod 4) below the repository's Weil cut-off (good primes above
   about 1.5e5 cannot help; argued there, not checked), then on fibres tau = qt + i whose a, b, N, W are prime
   (Hypothesis H) the pair (e, f) = (e0, q) passes every bad prime by reciprocity and every good prime (the pattern
   (0, 0) lies in every good image), so law B fails at the pair level on infinitely many fibres. Computed
   (`a2pseudo.py`, q = 130841, a residue mod 5..89): q lies in the B-kernel on 8 of 134 fibres tau = qt + i, and the
   pair (1, q) survives every good prime below q's least good non-residue (101) on all 8, killed at 101-173. So the
   needed good prime is unbounded; law B, like law A, cannot be proved by descent alone (under H). The five-class
   (individual-class) descent was not tested on this construction (the repository's code skips bad primes > 5000).
4. **What survives (the useful reformulation).** The c = 1 wall is not "exact rank on every tau" (B2) but "global
   input on the descent residue": a point needs BOTH its fibres to survive descent in the coupled classes, and the
   degenerate-class case needs only the sigma-side class (1, f), which has slack and a proved uniform rank-0 lemma
   (Theorem A'-1: rank E_m(sigma) = 0 excludes e = 1). Numbers: the proved bad-prime lemmas leave A'' open on about
   0.15% of sigma (upper bound, r < 10^4, no decay) and every residual sigma tested is closed by good primes <= 101
   (deep experiment 1); law B is decided by good primes <= 173 on 105 fibres up to r = 10^5, including the M4-H family
   and adversarially chosen fibres (229 at most) (deep experiment 2). On about 70% of the A'' residual w(E_m) = -1, so
   Theorem A'-1 cannot help there; a slack route (rank < mu for a factor of the (1, f) class cover, or another rank-0
   lemma) is needed on those sigma.
5. **Idea table:** 21 ideas; 15 killed, 2 survived (swap route C12; weakened Fermat closure C20, then limited by C21),
   1 survives only as a necessary condition (coupling C13), 2 untested, and C21 (a falsifier sketch) succeeded. Every
   rank-based idea for a uniform B2 died: combining factors, heights, correlations, towers, quotients, fields, thin
   sets and p-adic budgets all reduce to a per-factor rank statement in a family of unbounded conductor.
6. **Recommendation (two directions):** (1) stop treating B2 as an "every tau" wall; state the c = 1 crux on the
   sigma-side as A'' on the descent residue, where slack makes rank-0 lemmas (Theorem A'-1, B6-type) usable; fastest
   falsifier: a residual sigma on which the class (1, f) survives descent and every slack route fails; (2) run the
   five-class descent on the pseudosquare construction of item 3: if individual classes kill (e0, q) structurally,
   law B might be uniform at the five-class level after all, which would re-open a rank-free proof for c = 1.
7. No novelty claimed: the swap, e_tau = f_sigma, Prop L, (D1), A', Theorem A'-1 and the Fermat closure are the
   repository's (fibre_laws, push2_aprime, search/joint, tower); new here: the bookkeeping (B2 and law A not needed),
   the A'' residual densities at larger r, the law-B stress tests and the pseudosquare sketch. One web search:
   nothing beyond Auel-Singer (arXiv:2609.09351) and Robertson, already cited by the repository.

**Memory note for the main session:** nothing about the user was learned or used.

## 1. The swap reduction (survivor C12)

Notation (repository): tau = r + si, sigma^2 = t1 + i t2; s1 + i s2 = tau^2; a = s1 + s2, b = s1 - s2;
Z1 = s1 sigma^2 + s2 conj(sigma)^2, Z2 = s1 sigma^2 - s2 conj(sigma)^2, Z3 = t1 tau^2 + t2 conj(tau)^2,
Z4 = t1 tau^2 - t2 conj(tau)^2; W: N(Z1), ..., N(Z4) squares; pair classes e = [Z1 Z2], f = [Z3 Z4]; by the gcd form
e = core gcd(s1^2 - s2^2, t1 t2), f = core gcd(s1 s2, t1^2 - t2^2).

Exact (`swap_sym.py`): Z_j(sigma, tau) = Z_{j+2}(tau, sigma); a^2 + b^2 = 2N^2; at sigma = 1, i: (Z1, Z2, Z3, Z4) =
+-(a, b, tau^2, tau^2); at sigma = 1 +- i: +-(2ib, 2ia, 2 conj(tau)^2, -2 conj(tau)^2). So both degenerate classes have
Z1 Z2 = ab and Z3 Z4 = 1 modulo squares: (e, f) = (core|ab|, 1). The degenerate points of F_sigma (tau = 1, i, 1 +- i)
have Z1 Z2 = 1 and Z3 Z4 = a_sigma b_sigma.

**Lemma SW (argued).** If (tau, sigma) is a point of W with s1 s2 t1 t2 != 0 whose tau-class is degenerate, its
sigma-class has (e, f) = (1, core|ab_tau|) with core|ab_tau| != 1; so it is not degenerate.
*Proof.* e_sigma = f_tau = 1 and f_sigma = e_tau = core|ab_tau| by the swap (classes are invariant under the normalising
symmetries: search/joint lemma). If core|ab_tau| = 1, then s1^4 - s2^4 = (s1^2 - s2^2) N^2 = +-square and Fermat gives
s1 s2 (s1^2 - s2^2) = 0. A degenerate class of F_sigma has e = core|ab_sigma| != 1 likewise. QED.

**Corollaries.** (i) B2 (all tau) <= A''(sigma) for all non-special sigma <= law B (all sigma), or A' (all sigma).
(ii) G for c = 1 <= law B (all fibres) + A''' (all fibres) (cases: f_tau != 1: B(tau); f_tau = 1, e_tau != 1: B(sigma);
(1, 1): A'''). (iii) Necessary conditions on a hypothetical P in kappa0(F_tau): every prime of core|ab_tau| divides
t1 t2(sigma) (equivalently X(P) = (conj sigma/sigma)^2 = +-1 modulo each such prime: P sits in the residue discs of the
degenerate points); every prime of N(sigma) is 1 mod 8 and (a_sigma b_sigma / p) = 1 at every p = 1 mod 4 of
t1 t2 N(sigma) W(sigma) (T'); every prime 5 mod 8 divides t1 to an even power ((D1)); rank E_m(sigma) >= 1 (Theorem A'-1).

## 2. Idea table (kill tests, each <= 10 min)

| # | Idea | Kill test | Result |
|---|---|---|---|
| C1 | Combined Demjanenko-Manin on several factors (curve in A = prod E^mu; Remond, Checcoli-Veneziano-Viada) | logic: Hom(E_i, E_j) = 0 between distinct Q-factors (the j = 1728 twists coincide), so f(P) lies in an algebraic subgroup of codimension sum_E max(0, mu_E - rank E); the archimedean "cone" over all NS classes splits by isotypic component | **killed**: total slack = sum of per-factor slacks |
| C2 | Quadratic Chabauty budget: finiteness if rank J(Q) < g + rho_NS - 1, i.e. budget mu((mu+3)/2 - rank) per factor | logic | **killed as uniform**: per fibre it only re-proves finiteness; X(Q_p)_2 not computable at genus 769; uniform version needs a uniform rank bound |
| C3 | Heights instead of ranks | logic: components of f(P) orthogonal to the forced lattice have height >= c h(P) | **killed**: lower bound on h(P) only |
| C4 | Rank-jump correlation (2-torsion gluing M4a-M6, Kramer, theta congruence) | wildA co-jumps 62 observed vs 59 expected; Selmer comparison controls parity only | **killed** (data) |
| C5 | Heegner/Kolyvagin in families | rankstones S4(i) | **killed** (duplicate) |
| C6 | Next cover raising mu_E | logic: new copies of E need E in the Prym of an etale cover; pull-backs give multiples of old maps; roots of new linear forms are not etale | **killed** |
| C7 | Quotients collapsing the degenerate points | rank E(Q) intrinsic, mu only drops | **killed** |
| C8 | Thin-set reduction of the bad set | logic + push4_rank2, wildA independence | **killed** as provable route |
| C9 | Selmer averaging | density statements only | **killed** |
| C10 | Larger base field | DM over K needs excess(+) + excess(-) <= 1 | **killed** |
| C11 | More fibrations per square | normalising symmetries keep tau, sigma and the classes (search/joint) | **killed**: two fibrations only |
| C12 | **Swap route**: degenerate tau-class -> class (1, f != 1) on F_sigma (slack) | exact identities, Fermat | **survived** (section 1; deep experiment 1) |
| C13 | Coupling sieve (residue discs of the degenerate points mod primes of core|ab_tau|) | as a closure: sublattice of index ~ prod l, lower height bound only | **killed as closure; necessary condition** |
| C14 | B2 falsifier via rank-raising subfamilies | not run (B2 no longer needed) | **untested** |
| C15 | Hybrid pair route | logic | subsumed by C12 |
| C16 | Function-field analogue | no transfer to Q | **killed** |
| C17 | Second degenerate class as extra forced points | rankstones: same span G_+- | **killed** (data) |
| C18 | Uniform covering system at small good primes | (0,0) in every good image (`a2control.py`); CRT | **killed** |
| C19 | Third fibration lambda = tau/sigma | no theory; fibres contain degenerate points | **untested** |
| C20 | **Fermat closure weakened to [law B + A''']** | M4-H witnesses have (e, f) = (7, 1); law-B stress test | **survived**, then limited by C21 |
| C21 | Falsifier of C20: pseudosquare classes f = q | `a2pseudo.py`: q in the B-kernel on 8/134 fibres tau = qt + i; (1, q) passes every good prime below q's least non-residue | **succeeded as a sketch** (needs H and the Weil cut-off; pair level only) |

## 3. Deep experiment 1: the A'' residual (survivor C12)

- `a2resid.py`: A'' fails to be forced by the proved bad-prime lemmas (T' for e = 1, (D1), non-trivial B-kernel) on
  5/3000 (r < 300), 5/3000 (r < 10^3), 11/8000 (r < 3000), 13/8000 (r < 10^4) random primitive sigma, and 0/3000 in a second run at r < 3000 (upper bounds: W factored partially). Of these 34,
  23 (68%) have w(E_m) = -1 (Theorem A'-1 impossible by parity).
- `aprime_resid.py`, `aprime_resid2.py` (A' only): (D1) passes 25-38%; T' and (D1) 0.1-0.5%; T', (D1) and
  w(E_m) = -1 0.07-0.33%, for r up to 10^6.
- `a2good.py`, `a2tail.py`: every residual sigma tested is closed by good primes: 14 random (r < 10^4; primes 17-53),
  8 adversarial (prefiltered with (ab/p) = 1 at p = 17, 29, 37, 41, 53; largest prime needed 101).
- Reading: transported to the sigma-fibres, the degenerate-class problem is decided by descent on every sigma tested
  and by uniformly proved lemmas on about 99.85% of sigma, whereas every B2 route needs a rank computation on every
  tau. The residue (~0.15%) does not decay, and by C21 descent cannot close it uniformly.

## 4. Deep experiment 2: law B stress test (survivor C20) and its falsifier (C21)

Method (`a2lawB.py`): Prop L kernels (A-kernel x B-kernel, conservative: W factored partially), then good primes
p = 1 mod 4 < 3000 with the repository's `good_pair_image`; law B holds at the pair level iff no (g_A, f) with f != 1
survives. Control (`a2control.py`, tau = 180 + 143i): (1, 1) is never removed; (core|ab|, 1) is first removed at
p = 97; "e = 1 whatever f" by no good prime < 3000; as in fibre_laws.

| fibres on which B is not forced by bad primes | n | law B holds | largest good prime needed |
|---|---|---|---|
| random r in [1000, 3000) | 25 (of 183) | 25 | 113 |
| random r in [3000, 10^4) | 25 (of 101) | 25 | 173 |
| random r in [10^4, 5*10^4) | 20 (of 95) | 20 | 73 |
| M4-H family tau = (s+1) + si, s in [10^3, 10^5) | 20 (of 245) | 20 | 113 |
| B-kernel of dimension >= 3, r in [1000, 2*10^4) | 15 (of 2,278) | 15 | 173 |
| adversarial: some f in the B-kernel a residue mod 17..73 (`a2lawB_adv.py`) | 10 (of 5,965) | 10 | 229 |
| adversarial: residue mod 13..113 (`a2lawB_adv2.py`) | 3 (of 113,995) | 3 | 157 |

C21 (`a2pseudo.py`): q = 130841 (= 1 mod 8, a residue mod 5, 13, ..., 89); fibres tau = qt + i, t even < 4000: q is in
the B-span on 8 of 134; on all 8 the pair (1, q) survives every good prime below 101 (q's least good non-residue) and
is removed at 101 (5 fibres), 109, 137 or 173. Sketch: a prime q that is a residue modulo every prime = 1 (mod 4) below
the Weil cut-off exists (Dirichlet), and Hypothesis H gives infinitely many t with a, b, N, W prime, where the bad-prime
conditions on q hold by reciprocity (mod q: N = s^2, a = b = -s^2, W = s^16). Then (e0, q) is in the pair-level fake
Selmer set. Unchecked steps: the cut-off (repository's argument), no fixed prime divisor for the family, the
five-class level.

Reading: law B is decided quickly on every fibre of realistic size, but no descent statement of this kind is uniform
under H. Any proof for c = 1 needs global input somewhere; the swap lets it sit on the slack side.

## 5. Recommendation (at most two directions)

**1. Re-state the c = 1 crux on the sigma-side (not B2 on every tau).** Target: for every sigma whose pair-level fake
Selmer set contains a class (1, f) with f != 1 (about 0.15% of sigma by the bad-prime lemmas, fewer after good primes),
show that class is empty by a slack route: Theorem A'-1 (rank E_m(sigma) = 0, already a proved uniform lemma), its
analogues for other factors of the (1, f) class cover (B6-type "rank 0 => class empty" lemmas), or Demjanenko-Manin
with rank < mu. Slack means wrong-parity factors also work, unlike B2. Together with law B on the residue of the
non-degenerate classes this is the whole of c = 1. **Fastest falsifier:** a residual sigma (from `a2good.py` without the
good-prime step, or built as in `a2pseudo.py` with also (ab/p) = 1 at the small primes) on which the class (1, f)
survives descent and every factor of its class cover has rank >= mu (all slack routes fail); one such sigma shows the
slack side needs the same kind of uniform rank statement as B2.

**2. The five-class test of C21 (cheap, decisive for a rank-free proof).** Run the full five-class descent (individual
classes, not pairs) on a pseudosquare fibre tau = qt + i with q a residue modulo many small primes, including the bad
primes above 5000 that `fibre_selmer.py` skips. **Fastest falsifier:** if the individual classes leave (e0, q) alive at
every bad prime, law B fails at the five-class level too (under H) and the rank-free route for c = 1 is closed; if some
bad prime kills it for a structural reason, write that reason as a lemma: it would make law B uniform at the
five-class level and, with A''', prove c = 1 without ranks.

Not recommended: any further uniform-rank route for B2 (C1-C10, C16, C17).

## Files (`<workspace>/next/wildC/`, `python3 -I`; PARI via cypari2, sympy)

| File | What |
|---|---|
| `swap_sym.py` | exact swap identities, classes of the degenerate points of both fibrations, a^2 + b^2 = 2N^2 |
| `aprime_resid.py`, `aprime_resid2.py` | densities of (D1), T', parity for A' (sigma up to 10^6-10^7) |
| `a2lib.py`, `a2resid.py`, `a2resid_big.log` | A'' residual under the proved bad-prime lemmas |
| `a2good.py`, `a2tail.py` | good-prime closure of A'' on residual sigma (random, adversarial) |
| `a2lawBlib.py`, `a2lawB.py`, `a2lawB_fam.py`, `a2lawB_adv.py`, `a2lawB_adv2.py` (+ `.log`) | law B stress tests |
| `a2pseudo.py` | the pseudosquare mechanism (C21) |
| `a2control.py`, `NOTE_controls.txt` | control against the repository's tau = 180 + 143i facts |

## Log
- 06:05 start; hard stop 10:00. Read rankstones, wildA, wildB, backwards, b1_108f; SURFACE_W.md; fibre_laws,
  push2_aprime, search/joint, tower reports (repository history, read only).
- 06:20 `swap_sym.py` (exact). 06:24 `aprime_resid.py`. 06:27 `aprime_resid2.py`.
- 06:30 server restart; report rewritten from notes.
- 06:32 `a2resid.py`; 06:33 `a2good.py`; 06:35 `a2tail.py`; 06:36 web search; 06:37 bookkeeping (law A not needed).
- 06:37-06:40 `a2lawB.py`, `a2lawB_fam.py`, `a2control.py`; 06:41 M4-H coordinates re-checked: SCOUTING_M4's
  (d0, d8, dL, dU; d4) = (2,1,1,7; 2), (2,1,14,2; 1) map to (d1..d5) = (7,1,1,1,1), (2,14,1,1,2): (e, f) = (7, 1).
- 06:40-06:43 adversarial law-B screens; 06:45 `a2pseudo.py` (C21).
- 06:55 final report. Nothing left running.
