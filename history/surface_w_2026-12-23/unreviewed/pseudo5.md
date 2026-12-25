> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): **not reviewed.** The report `pseudo5.md` of the research of 22–23 December 2026 (pseudosquare constructions for five classes), copied from the research reports folder (sha256 5c4c894081101456…) with only the machine paths of the workspace written `<workspace>/`; its programs are not in the repository. No separate review has read it, so no row of `LEDGER.md` rests on it, except where a row names it as an input, and it is not evidence for any tier. Tier D at most; not read by a person.

# pseudo5: five-class descent on pseudosquare fibres (law B at the five-class level)

Written with Claude (an AI model). Research agent PSEUDO5, 23 December 2026 (UTC). Tier D: AI-written arguments and
computations, not read by a person. Work folder `<workspace>/next/pseudo5/`; everything else read only
(the repository's `fibre_selmer.py` is copied unchanged as `fs_repo.py`; WILDC's `a2pseudo.py`, `a2lib.py`,
`a2lawBlib.py` copied and run); nothing sent or pushed. Status words: "exact" = sympy identity; "computed" = program
output; "argued" = written argument here; "sketch" = argument with named unchecked steps.

## VERDICT (final)
**Some survive. The five-class descent kills the pseudosquare class structurally for exactly half of the primes
q = 1 (mod 8), not for the rest; so law B is not uniform at the five-class level either (under H), and the rank-free
route for c = 1 through "law B by first descent" stays closed.**
1. **Structural kill (argued; exact identities; checked on exact images).** For q = 1 (mod 8) with q || 2rs, every
   lift of the pair (e0, q) to the five classes is killed by the primes of s1 s2 alone (q and the odd primes l != q of
   s1 s2) when **1 + i is a non-square mod q** (and, computed on 3 fibres with q = 1889, not when it is a square);
   1 + i is a non-square mod q exactly when [q = 1 mod 16] != [q = x^2 + 64 y^2] (2 a quartic residue): density 1/2.
   Mechanism: Lemma Q (at q, on the only disc where v_q(d3) is odd, Z4 = s1(1+i)Wt mod q, so d4 d5 = s1(1+i)) plus
   Lemma S (at an odd l != q of s1 s2, v_l(d3), v_l(d4) are never both odd, so h' lies in <2, q>). It is a local
   (quartic) condition at q, not a reciprocity identity; it depends on q only, for every fibre with q || 2rs.
   **WILDC's q = 130841 (= 9 mod 16, 2 a quartic residue) is of this kind: on all 8 of its fibres every lift of
   (e0, q) (8192 to 131072 per fibre) is removed at the bad primes, the last ones at q or at an odd prime of s1 s2**
   (computed with all bad primes, incl. 3 fibres whose W has an unfactored 112-117 digit cofactor, not needed).
2. **Survivors (computed; argued for the mechanism).** If q = 7 (mod 8), or q = 1 (mod 8) with 1 + i a square mod q,
   the trivial lift L = (|b|, |a|, 2q, 2, 1) (pair class (e0, q)) passes q (computed exactly: q = 7, 23, ..., 127
   (q = 7 mod 8) and q = 41, 113, 137, 1889 (1 + i a square)),
   and at every other prime where q is a +-square it has the same class as the rational point (0:1) (Lemma E), so it
   lies in every such local image. On 9 new fibres with q in the pair-level B-kernel computed with ALL bad primes
   (q = 1889: 3 fibres; q = 919: 4; q = 3319: 2; W fully factored, every prime certified by PARI), **exactly 4 lifts
   of (e0, q) survive every bad prime** on each (deg0 and deg1, times q on d3 or on d4) and they die first at the good
   prime 37, 41 or 53: the least good primes p = 1 (mod 4) with (q/p) = -1 (1889 and 919 are residues mod 5, 13, 17,
   29; 3319 also mod 37, 41). Good primes p < 12000 that exclude L (exact images, 4 fibres): 25-30 of about 350
   non-residue primes, the largest 1693-3433; none above. The degenerate classes survive every prime on every fibre.
3. **Consequence (sketch).** Take q = 7 (mod 8) (or q = 1 mod 8 with 1+i a square) that is a residue modulo every
   prime p = 1 (mod 4) below the five-class Weil cut-off (argued about 9.5e6: the twists are unramified (Z/2)^5 covers
   of the genus-49 fibre, genus 1537), and fibres tau = q t + i (t even) with a, b, N, W prime (Hypothesis H):
   then (q/p) = 1 at the primes of a b N W by reciprocity, L passes every bad and every good prime, and the five-class
   fake Selmer set contains the class L with d3 d4 = q != 1. Unchecked steps: H for this family (no fixed prime
   divisor, irreducible factors of W(t)); the cut-off argument; Chebotarev for q (the conditions live in Q(zeta_8)
   (or Q(zeta_16, 2^(1/4))) and the Q(sqrt p), ramified at disjoint primes). So the five-class level does not rescue law B: a rank-free proof for c = 1
   needs input beyond the first descent on F_tau (e.g. the coupling with the sigma-fibre, or global input).
4. What the five-class level does add: one extra local condition at q (item 1), which kills half of the
   q = 1 (mod 8) and none of the q = 7 (mod 8); Lemma S restricts which lifts can carry the class, but for the trivial
   lift L nothing is added at any prime other than q (Lemma E).

## Table (per fibre; all bad primes; good primes p = 1 mod 4 < 200 (q = 130841) or < 400)
Lifts = the lifts deg0*(h,h,h'q,h',g5) of (e0, q); "bad" = number surviving every bad prime; "last/first killer" =
where the last lifts die (WILDC fibres) or where the bad-prime survivors die; pair = first good prime removing the
pair (e0, q) by WILDC's pair code (`a2pseudo.py`, `pair_cmp.py`). Control (lifts of (e0, 1)): exactly the two
degenerate classes survive every prime on all 17 fibres.

| tau | q (type) | lifts | bad | last / first killer (count) | pair |
|---|---|---|---|---|---|
| 3140184 + i (t = 24) | 130841 (9 mod 16, chi(1+i) = 1) | 32768 | 0 | q (32) | 101 |
| 4448594 + i (t = 34) | 130841 | 32768 | 0 | q (8) | 101 |
| 9420552 + i (t = 72) | 130841 | 32768 | 0 | 2953 (4), q (4) | 101 |
| 9943916 + i (t = 76; W cofactor 112 dig.) | 130841 | 32768 | 0 | q (24), 3314639 [prime of s1] (8) | 173 |
| 11514008 + i (t = 88) | 130841 | 131072 | 0 | q (4) | 101 |
| 22242970 + i (t = 170; W cof. 117 dig.) | 130841 | 131072 | 0 | 3967 [prime of s1] (8), q (8) | 137 |
| 27476610 + i (t = 210) | 130841 | 16384 | 0 | q (4) | 101 |
| 35065388 + i (t = 268; W cof. 117 dig.) | 130841 | 8192 | 0 | q (4) | 109 |
| 1889 + 202i | 1889 (1 mod 16, = 17^2 + 64*5^2, chi(1+i) = 0) | 8192 | 4 | good 37 (4) | 37 |
| 1889 + 340i | 1889 | 8192 | 4 | good 37 (4) | 37 |
| 1889 + 1632i | 1889 | 4096 | 4 | good 41 (4) | 41 |
| 919 + 684i | 919 (7 mod 8) | 8192 | 4 | good 41 (4) | 53 |
| 919 + 832i | 919 | 32768 | 4 | good 41 (4) | 41 |
| 919 + 918i | 919 | 2048 | 4 | good 37 (4) | 37 |
| 920 + 919i | 919 | 4096 | 4 | good 37 (4) | 37 |
| 6638 + 333i | 3319 (7 mod 8) | 8192 | 4 | good 53 (4) | 53 |
| 6638 + 1301i | 3319 | 16384 | 4 | good 53 (4) | 53 |

Earlier killers on the WILDC fibres are the small primes 2, 3, 5, 7, 13, 17, ... (full histograms in `out_fw_*.json`).
The 4 bad-prime survivors are always deg0*(1,1,q,1,1), deg0*(1,1,1,q,1) (= (|b|,|a|,2,2q,1)) and the same two times
(2|ab|, 2|ab|, 1, 1, 2), i.e. deg1 with q on d3 or d4; e.g. on 1889 + 202i: (2764361, 4290673, 3778, 2, 1).
How the images were obtained: exact (repository disc code, cap raised, 0 undetermined discs) at bad primes <= 30000
whose forms have only simple zeros (primes of N, W) and <= 2500-3400 at primes of a, b, s1, s2 (double zeros cost
about p^2 discs), and at all good primes used; above that, images from random p-adic points near every root of every
component (a certified lower bound; on every one of about 50 small (tau, p) compared, the sampled image equalled the exact one). So every
"survives" above is certified (the class is the class of an actual Q_p-point or of an exact image); kills at
sampled primes (q = 130841, 2953, 3314639, 3967) are certified by the argued Lemmas Q and S, not by the program.

## The mechanism (argued; identities exact; lemmas checked on exact images)
Notation as in the repository: tau = r + si, s1 + i s2 = tau^2, a = s1 + s2, b = s1 - s2, Z1 = a t1 + i b t2,
Z2 = b t1 + i a t2, Z3 = s1(t1+t2) + i s2(t1-t2), Z4 = s1(t1-t2) + i s2(t1+t2), Wt = t1 + i t2; d_j = class of
w_j + X_j (= 2 kappa(Z_j)), deg0 = (|b|, |a|, 2, 2, 1) = class of the rational point (0:1), deg1 = (2|a|, 2|b|, 2, 2, 2)
= class of (1:0). The lifts of the pair (e0, q) are exactly deg0*(h, h, h' q, h', g5), h | rad(2ab), h' | rad(2 s1 s2),
g5 | 2 (d1 d2 = e0, d3 d4 = q modulo squares).
Exact identities (`ident_q.py`): Z4 = s1(1+i)Wt - i b(t1+t2); Z3 = s1(1-i)Wt + i a(t1-t2); Z1 = s1 Wt + s2 conj(Wt);
Z2 = s1 Wt - s2 conj(Wt).
- **Lemma E (local equality; argued, trivial).** At every prime p != q with q in +-Q_p*^2 (p = 2 when q = +-1 mod 8,
  every p = 3 mod 4, every p = 1 mod 4 with (q/p) = 1), L = deg0*(1,1,q,1,1) has the same class in
  (Q_p*/+-Q_p*^2)^5 as the rational point (0:1), so L is in the local image. Hence only q itself and the primes
  p = 1 (mod 4) with (q/p) = -1 can remove L: at such primes of a b N W the pair level already removes it (Prop. L,
  L2), so q must be in the pair-level B-kernel; at such primes of s1 s2 d3 is free and L passes (computed on every
  such prime met: e.g. 41 and 241 on 1889 + 202i); at good primes it may be removed (point-count accidents).
- **Lemma Q (argued from the identities).** q = 1 (mod 8), q || s2, q not dividing s1 (then s1 = -s^2 or r^2 mod q).
  v_q(d3) odd forces q | t1 + t2; there, mod q, Z4 = s1(1+i)Wt and Z1 = Z2 = s1 Wt with all of them units, so
  d4 d5 = s1(1+i) and d1 d5 = d2 d5 = s1 in Q_q*/Q_q*^2 (symmetrically v_q(d4) odd: q | t1 - t2, d3 d5 = s1(1-i)).
  For a lift: chi_q(h g5) = 0 and chi_q(h' g5) = chi_q(1+i). Conversely the disc contains points of both unit classes
  of d3/q (the conic s1^2 z^2 + (s2/q)^2 (2 t1)^2 = square has points with either symbol), so these relations are the
  whole q-adic condition on the odd-valuation lifts (computed exactly: q = 17, 41, 73, 89, 97, 113, 137 on 3-7 fibres
  each, `qadic.py`, `qadic2.py`; q = 1889 on 3 fibres, `checkQ.py`, all with 0 undetermined discs).
- **Lemma S (argued).** At an odd prime l != q of s1 s2, Z3 = s1(t1+t2) (l | s2) or i s2(t1-t2) (l | s1) mod l and
  Z4 likewise with t1 -+ t2, so v_l(d3) odd needs l | t1 + t2 (resp. t1 - t2) and v_l(d4) odd needs the other: never
  both (t primitive, l odd). A lift with l | h' has both odd, so every lift surviving these primes has h' in <2, q>,
  and then chi_q(h') = 0 (chi_q(2) = 0). Checked on 39 local images (35 exact), 0 violations (`checkS.py`).
- **Theorem K (argued; the structural kill).** If q = 1 (mod 8), q || 2rs and 1 + i is a non-square mod q, then no
  lift of (e0, q) lies in all local images at q and the odd primes of s1 s2: the five-class descent removes the class
  (e0, q) on every such fibre, whatever the other primes do. chi_q(1+i) = 0 <=> [q = 1 mod 16] == [2 is a quartic
  residue mod q] <=> [q = 1 mod 16] == [q = x^2 + 64y^2] (0 mismatches over the 556 primes q = 1 mod 8 < 20000,
  `findq7.py`). Density 1/2 among q = 1 (mod 8). WILDC's q = 130841 = 9 mod 16 with 2 a quartic residue: killed.
- **q = 7 (mod 8).** Units are trivial modulo +- at q and the disc t1 = -t2 has points (2 is a square mod q), so the
  q-adic condition is empty: L passes q (computed exactly, q = 7, 23, 31, 47, 71, 79, 103, 127 on 6 fibres each,
  `qadic7.py`). For tau = q t + i (t even) a, b = 7 (mod 8), so a, b, N, W prime gives no condition on q (reciprocity:
  N = 1, W = 1 mod q).

## The pseudosquare survivor (characterisation)
For q = 7 (mod 8), or q = 1 (mod 8) with 1 + i a square mod q, the survivor is the class
L = (|b|, |a|, 2q, 2, 1) (with its three companions), i.e. the class of the rational point (0:1) twisted by q in the
coordinate of C3: pair class (e, f) = (core|ab|, q). It lies in every local image at which q is a +-square (Lemma E),
passes q (Lemma Q / q = 7 mod 8), passes the odd primes of s1 s2 (d3 is free there), and is removed only at primes
p = 1 (mod 4) with (q/p) = -1: at the primes of a b N W already by the pair (so q must be in the pair-level
B-kernel; reciprocity gives this when a, b, N, W are prime) and at good primes by point-count accidents (observed up
to 3433; impossible above about 9.5e6, argued). A rank-free proof would need global input exactly on these classes:
first descent on F_tau cannot remove them on a pseudosquare fibre.

## Scripts (all in `<workspace>/next/pseudo5/`; mine start with the authorship line, WILDC's three are unchanged copies)
`fs_repo.py` (repository `fibre_selmer.py`, unchanged copy), `a2pseudo.py`, `a2lib.py`, `a2lawBlib.py` (WILDC's,
unchanged; reproduction `a2pseudo_repro.txt`); `five.py` (engine: exact and sampled five-class images, lift codes),
`run_fibre.py` (driver), `show.py`; `factor_fibre.py`, `findfib.py`, `findfib2.py` (fibres with q in the B-kernel, W
fully factored); `findq.py`, `findq7.py` (choice of q; quartic criterion check); `qadic.py`, `qadic2.py`, `qadic7.py`,
`qexact.py`, `qdisc.py` (q-adic images); `ident_q.py` (sympy identities); `checkS.py`, `checkQ.py`, `checkbad.py`
(lemma checks; the repository's bad primes equal the primes of 2 s1 s2 a b N W on 178 fibres r < 30); `goodscan.py`,
`pair_cmp.py`. Data: `fac_wildc_*.json`/`fw_*.json`, `f1889_*.json`, `f919_*.json`, `f3319_*.json` (factorisations),
`out_*.json` (results), `*.imgcache` (local images, pickled).

## Limits (honest list)
- Tier D throughout; nothing read by a person. Lemmas E, Q, S and Theorem K are short written arguments (above), with
  exact identities and exact-image checks, not formal proofs.
- Images at large bad primes are sampled lower bounds; the kills there rely on the argued lemmas.
- The new fibres have small q (residues only up to 29 or 41), so their survivors die at 37-53; deeper pseudosquares
  (q = 44249, 259169, 14551) gave no fibre with W fully factorable in the time allowed.
- The H / Chebotarev / Weil steps of the sketch (verdict item 3) are not checked.
- Not tested: pairs (e0, q l) with two pseudosquares (for q with chi_q(1+i) = 1 they can escape Lemma Q if
  chi_q(l) = 1); the joint (tau, sigma) coupling.

Memory note for the main session: nothing about the user was learned or used.

## Log (times UTC)
### 07:10 progress
- Task 1 reproduced (`a2pseudo.py` copy, `a2pseudo_repro.txt`): q = 130841, the same 8 fibres t = 24, 34, 72, 76, 88,
  170, 210, 268, pair (1, q) killed at good primes 101 (x5), 173, 109, 137, as WILDC reported.
- q-adic rule (computed, `qadic.py`, `qadic2.py`, exact disc images, undet 0): for q in {17, 41, 73, 89, 97, 113, 137}
  and tau = qt + i (t = 2, 4, 6) and tau = q + 2i, q + 4i, q + 6i, 3q + 2i, 2 + qi, 4 + qi, q + (2q+2)i: a lift
  deg0*(h,h,h'q,h',g5) [or with q on d4] lies in the q-adic image iff chi_q(h) = 0 and chi_q(h') = chi_q(1+i).
- Factorisations of WILDC's 8 fibres (`fac_wildc_*.json`): W fully factored on 5 (t = 24, 34, 72, 88, 210), composite
  cofactor of 112-117 digits on 3 (t = 76, 170, 268).
- Candidate q for new fibres (`findq.py`; q = 1 mod 8, 1+i a square mod q, (q/p) = 1 for p = 1 mod 4 <= B):
  B = 30: q = 1889 (least non-residue 37); B = 60: 44249 (61); B = 90: 259169 (97).

### 07:25 first five-class results (q = 1889: 1+i a square mod q; least p = 1 mod 4 non-residue 37)
`run_fibre.py` (all bad primes: exact disc images <= 30000, certified lower bounds by p-adic points above; good primes
p = 1 mod 4 < 400 exact). Fibres with q in the pair-level B-kernel using ALL bad primes (W fully factored):
- tau = 1889 + 202i and 1889 + 340i: control family (lifts of (e0,1), 8192 each): exactly the two degenerate classes
  survive. Test family (lifts of (e0, q), 8192 each): **4 lifts survive every bad prime**, namely deg0 and deg1 times
  q on d3 or on d4, e.g. (2764361, 4290673, 2q, 2, 1); all 4 are killed first at the good prime 37 (q's least good
  non-residue). So on these fibres the five-class descent kills the pseudosquare class only where the pair descent
  does: at a good non-residue prime.

### 07:31 the mechanism at q (argued + computed)
**Lemma Q (argued; checked exactly for q <= 137 and q = 1889).** Let q = 1 (mod 8) be a prime with q || s2 = 2rs
(so q does not divide s1 a b N; a = b = s1 = +-square mod q). At a Q_q-point of F_tau with v_q(d3) odd one has
q | t1 + t2, and mod q: Z4 = s1(t1 - t2) = 2 s1 t1, Wt = t1 + i t2 = t1(1 - i), Z1 = Z2 = s1 t1 (1 - i) (componentwise),
so d4 d5 = s1 (1 + i) and d1 d5 = d2 d5 = s1 in Q_q*/Q_q*^2 (symmetrically for v_q(d4) odd, disc t1 = t2).
For a lift deg0*(h, h, h' q, h', g5) of (e0, q) this forces chi_q(h) = 0 and **chi_q(h') = chi_q(1 + i)** (chi_q(2) = 0).
**Lemma S (argued).** At an odd prime l != q of s1 s2, v_l(d3) and v_l(d4) are never both odd (v odd needs l | t1 + t2,
resp. l | t1 - t2). So a lift surviving the odd primes of s1 s2 has h' in <2, q>, hence chi_q(h') = 0 (q = 1 mod 8).
**Consequence.** If chi_q(1+i) = 1 every lift of (e0, q) is killed by the primes of s1 s2 (incl. q): a structural kill,
depending on q alone. chi_q(1+i) = 0 <=> [q = 1 mod 16] == [q = x^2 + 64 y^2] (2 a quartic residue), checked for all
556 primes q = 1 mod 8 < 20000 (`findq7.py`). WILDC's q = 130841 = 9 mod 16 has chi_q(1+i) = 1: **its 8 fibres are
killed at the five-class level by this mechanism** (being confirmed by `run_fibre.py`).
If chi_q(1+i) = 0, or if q = 7 (mod 8) (then units are trivial modulo +-; computed: the trivial lift lies in the q-adic
image for q = 7, 23, 31, 47, 71, 79, 103, 127 on 6 fibres each, `qadic7.py`), the trivial lift L = (|b|, |a|, 2q, 2, 1)
passes q, and at every other prime where q is a +-square it has the class of the rational point (0:1).

### 07:34 exact identities (sympy, `ident_q.py`, all TRUE) and good-prime depth
Z4 = s1(1+i)Wt - i b (t1+t2), Z3 = s1(1-i)Wt + i a (t1-t2), Z1 = s1 Wt + s2 conj(Wt), Z2 = s1 Wt - s2 conj(Wt).
So on the disc q | t1 + t2 (the only one where v_q(d3) can be odd when q || s2): Z4 = s1(1+i)Wt, Z1 = Z2 = s1 Wt mod q,
which is Lemma Q (d4 d5 = s1(1+i), d1 d5 = s1 in Q_q*/Q_q*^2). Symbolic in tau: any tau with q || 2rs.
- 1889 + 1632i: as the other two (4 lifts survive every bad prime; killed first at the good prime 41; 37 does not
  kill there).
- Good primes that exclude the trivial lift (`goodscan.py`, exact images, p = 1 mod 4, (q/p) = -1, p < 12000):
  1889 + 202i: 25 of 359 such primes, the largest 2081; 1889 + 340i: 30, the largest 3433. None in (3433, 12000).
  Weil bound at the five-class level (argued): the twist D_d is an unramified (Z/2)^5 cover of the genus-49 fibre,
  genus 32*48 + 1 = 1537, so every good p > (2*1537)^2 = 9.45e6 has the trivial lift in its image (the pair-level
  cut-off 1.5e5 of the repository becomes about 9.5e6 here).

### 07:39 more fibres; checks of the lemmas
- q = 919 (= 7 mod 8, a residue mod 5, 13, 17, 29; `findq7.py`), four fibres 919 + 684i, 919 + 832i, 919 + 918i,
  920 + 919i (q in the B-kernel with all bad primes, W fully factored): on each, 4 lifts of (e0, q) survive every bad
  prime (deg0 or deg1 times q on d3 or d4), killed first at the good prime 37 or 41; control = the 2 degenerate classes.
- WILDC's fibre t = 24 (q = 130841, chi_q(1+i) = 1): all 32768 lifts of (e0, q) die at the bad primes (last 32 at q);
  control = the 2 degenerate classes. Remaining WILDC fibres running.
- Lemma S against the cached images (`checkS.py`): 39 images at odd primes of s1 s2 (35 exact, 4 sampled), 0 classes
  with v(d3), v(d4) both odd. Lemma Q against the exact (undet 0) images at q = 1889 on 3 fibres (`checkQ.py`): every
  class with v_q(d3) odd (4 per fibre) or v_q(d4) odd (4) obeys the relations; 0 violations.
