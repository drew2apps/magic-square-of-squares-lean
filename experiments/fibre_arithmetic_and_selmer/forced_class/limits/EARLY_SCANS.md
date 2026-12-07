Written with Claude (an AI model), 5 December 2026 (UTC), research round r26 (the first forced-class scans, the "Dec 5 experiments"); five notes of that round's bundle, concatenated by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged under each file heading. Exploratory and unreviewed: tier D at best, as the notes say. The scripts and raw outputs (`mad/`, `timebox_dec5/`) are not in the repository; the later rounds superseded them (Theorem 1 replaces the scans of the local law; Theorem B the sign scans).


---

## From `r26_dec5_exp/README.md`

# r26 Dec 5 experiments (unreviewed)

Scripts and outputs from the Dec 5 push on the G1 wall (Cassels-Tate on E', survivor scans, surface S arrangement).
Brief: "Magic square of squares: what would finish the G1 problem" (Claude Doc).

- mad/            all working scripts and raw outputs (rounds 1-3)
- timebox_dec5/   timebox NOTE.md and helpers; ct_obstruction/ holds NOTE.md, NOTE2.md, NOTE3.md plus copies of the scripts

Dependencies: python3, cypari2 (PARI/GP), sympy.
ct.py imports the repo's scripts/census/g1_full/rank_second.py; set the path in ct.py to your checkout.
modp_classes.txt is copied from the repo.
Nothing here has been independently checked.

---

## From `r26_dec5_exp/timebox_dec5/NOTE.md`

# 30-minute exploratory push, 5 Dec 2026 (AI-written, one program, not read by a person; tier D at best)

Assumption: every result in r26 holds, in particular the tier-C E_08 2-Selmer matrix rule (selm.py).
Tooling: selm.py ported with a pure-Python factoriser (fac.py). Validated against val2_pari.out:
on all 500 rows, our dim Sel2 - 2 equals PARI's rank bound R plus its Sha bound s.

## Aim
Find an infinite family of admissible ratios closed by E_08 2-descent (direction 4 of the review),
by choosing ratios where every Legendre symbol in the Selmer matrix is forced by reciprocity.

## Findings
1. Prime-value families are self-defeating for E_08. With m = 4p, n = q, and m-n, m+n, m^2+n^2 all prime
   (one of them allowed to be 3 x prime), the identities among the forms force symbols such as (b/p) = 1 for p | mn,
   and dim Sel2(E_08) never reached the minimum 2: 175 members with p, q < 2500, minimum dimension 3
   (fam.py, fam_big.out). So a Schinzel or Green-Tao type prime pattern cannot by itself give an E_08 closure family.
   Computed, not proved.
2. E_08 is a weak closer on admissible ratios: Selmer dimension 2 on 1.6% of admissible ratios with m in [1000, 2000)
   (800 sampled), against 9.6% on ratios the edge-norm law already excludes; 0 of 576 admissible ratios with no
   prime = 5 mod 8 dividing m^2 - n^2 (consistent with DES-17 law (b)). The measured closure share of at least 0.42
   must come from E', E'' and E_LU.
3. Consequence: the tier-C E_08 matrix cannot power a family result. The enabler would be explicit 2-Selmer
   matrices (local images, proved) for E' and E'', the two quotients of multiplicity two, which also carry
   Demjanenko-Manin. That needs PARI to find the local images by sampling, as was done for E_08.

Nothing here is a theorem; nothing changes the census.

---

## From `r26_dec5_exp/timebox_dec5/ct_obstruction/NOTE.md`

# Cassels–Tate class obstruction on E′ (Dec 5, 2026)

Unreviewed computer experiment. Nothing here is proved or pushed to the repo.

## Finding
For ratio m:n (a=m²−n², b=m²+n²), take E′ = E_a (F0·F8·F4 in X=t²), model
Y² = (x−e1)(x−e2)(x−e3), c=2b, e1=−c m²n², e2=−c m⁴, e3=−c n⁴.
A magic square at m:n gives a point on E′ whose 2-descent class is c_t = (1, 2b).
So the ratio is closed if c_t ∉ Sel² or ⟨c_t, s⟩_CT ≠ 0 for some s ∈ Sel². No rank 0 needed.

## Numbers (random admissible ratios)
- c_t ∈ Sel²: 150/150 admissible, 0/150 edge-norm-excluded (observed equivalence).
- One CT pairing closes: [1e3,3e3) 112/200, 106/200; [1e4,3e4) 111/200; [1e5,3e5) 86/150. ~56%, flat in size.
- Parity-barrier ratios (all four root numbers −1): 31/50 closed.
- Union with rank-0 closures (ellrank R=0 on E08, ELU, Ep, Epp):
  - [1e3,3e3) N=200: CT 114, rank0 88, union 151 (75.5%), CT-only 63.
  - [1e4,3e4) N=150: CT 93, rank0 73, union 120 (80%), CT-only 47.
- Control: 71 ratios with trivial points (b or b/2 square): 0 false obstructions.
- ~3% of ratios error in the pairing (no local point at 2); counted undecided.
- Forced Selmer subspace: E′ = torsion + c_t; E08, ELU torsion only; E″ class trivial.

## Caveats
- Pairing code is the repo's rank_second.py DFull (tier D); class derivation is mine. Need a second implementation and seed-independence checks.
- Method is Kepler71's K71-CT (on 3 ratios); related to DES-12, CEN-12. New-looking: scale, stability, parity-barrier closures, c_t∈Sel ⟺ admissible.
- Not past the wall: all ratios would need a positive-proportion CT theorem plus the remaining ~20%.

## Files
ct.py (core), ctscan.py, union.py, desc.py, ep.py, forced.py, cand.py, pm.py, fac.py; outputs ctscan_*.txt, u1.out, u2.out.
Needs: pip cypari2; repo scripts/census/g1_full on sys.path (path hard-coded in ct.py).

---

## From `r26_dec5_exp/timebox_dec5/ct_obstruction/NOTE2.md`

# Round 2 (Dec 5, 2026, afternoon): pushing the class obstruction

Assumes round 1 is right (see NOTE.md). Unreviewed. Nothing pushed to the repo.

## What was added
1. The repo's real target is the tier-A survivors (ratios outside the 484 classes, no prime 5 mod 8 to an odd
   power in m²+n², b and b/2 not square): 119 non-degenerate ones for m ≤ 1000 (surv.py). The repo's own
   computations stop at m = 5000.
2. In X = t², F0, F8, F4 and X are each linear and each a square at a magic square. Every triple of them gives a
   full-2-torsion elliptic curve with a forced class (ctlin.py): F0·F8·F4 is E′ (class (1,2b)); X·F0·F8 is
   always torsion (no information); X·F0·F4 and X·F8·F4 (centre-type, mirror images) are new forced classes.
   LU is an irreducible quadratic in X; its curves give no rank-0 closure on the 17 hard ratios (more0.py).
3. Controls: 121 ratios with b or b/2 square (m < 400): 0 false closures on any of the four curves (ctrl2.py).

## Coverage of tier-A survivors (E′ pairing, centre pairing, rank 0 on E08/ELU/E′/E″)
| range | survivors | E′ pairing | + rank 0 | + centre pairing |
|---|---|---|---|---|
| m ≤ 1000 (all) | 119 | 70 | 91 | 102 (86%) |
| [1e4, 1e5) sample | 100 | 61 | 71 | 79 (79%) |
| [1e5, 1e6) sample | 80 | 55 | 62 | 73 (91%) |
Beyond 5000: 152 of 180 sampled survivors closed (84%). The repo has no computation there.

## The ceiling (why E′ alone cannot tear the wall down)
- At 143:28 (admissible, but excluded by tier A) the class (1,2b) is the class of a rational point (rank 2):
  X = 5217/37249 makes F0, F8, F4 all rational squares (pt.py). So the genus-1 curve D can have points; the E′ route
  closes a ratio exactly when its class lies in Sha(E′)[2].
- On 120 admissible ratios m < 1000 (ceil2.out): pairing closes 75, Sha shown by exact rank 11, class realized 1,
  undecided 33 (rank bounds differ by 2).
- No simple quartic-symbol rule predicts closure in the family m²+n² prime (2,093 ratios, mine.py); closure tracks
  the Selmer dimension (never at the minimum dimension 4).

## Where this leaves the wall
Each forced class closes a ratio only when it lands in Sha (or a quotient has rank 0). Several independent
quotients push coverage to ~85–90% at every size tested, but nothing forces one of them to work at every ratio;
a uniform proof still needs either a theorem that some quotient always has its class in Sha (no tool exists) or
Bombieri–Lang-type input. The remaining ~10–20% need per-ratio work (higher descent, Mordell–Weil sieve on the
genus-5 diagonal curve, or the repo's tuple descent).

---

## From `r26_dec5_exp/timebox_dec5/ct_obstruction/NOTE3.md`

# Round 3 (Dec 5, 2026, 3 PM): can the wall be torn down for every ratio at once?

Unreviewed. Nothing pushed to the repo.

## Finding in one line
A proof for every ratio is the Bombieri–Lang conjecture for one simply connected surface of general type. Every
unconditional route I could test is closed by an invariant, and the repo and Auel–Singer (arXiv:2609.09351) already
have most of these invariants.

## What was computed
1. The G1 surface S ((Z/2)^5 cover of P¹×P¹ branched on F0, F8, L, U, F4): abelian-cover formulas give q = 0,
   p_g = 111, K² = 576; the branch arrangement (8 graphs of octahedral Möbius maps + 4 fibres) has 44 nodes and
   16 ordinary triple points and no tangencies (sing.py), giving 64 A1 points. General type.
2. The (Z/2)^4 tuple torsor T → S (the repo's descent) is étale, and over Q(i) is the exponent-2 cover branched on
   ten (1,1)-graphs: q(T) = 0 as well. So the "Faltings on an étale cover" route fails at exponent 2.
3. Fibrations onto hyperbolic orbifold curves (Chevalley–Weil + Faltings, which would give finiteness): searched
   every pencil of bidegree up to (4,1), (3,2), (2,2) spanned by products of branch curves (arr.py, arr2.py). Best:
   the pencil ⟨F0, F8⟩ contains F4 (F0 + F8 = F4/2; also L + U = 2F4), three double fibres, orbifold (2,2,2):
   spherical, one short of hyperbolic.
4. A clean model (checked numerically): with u = cos(2θ−2φ), w = cos(2θ+2φ), s = tanθ, t = tanφ, the G1 system is
   equivalent to rational u, w with 1±u, 1±w and 2(2±u±w) all squares: a (Z/2)^8 cover of P² branched on nine
   lines, K² = 576, 8 triple points giving 256 A1 points. This is V itself (Auel–Singer's degree-256 Lucas map;
   the repo's nine-line model). Equivalently: points (a,b), (c,d) on x²+y² = 2 with a²+c², a²+d², b²+c², b²+d²
   each twice a square.
5. Prior art (repo PRIOR_ART.md): Ṽ has q = 0 and π1 = 1, so no étale cover and no Albanese map exists; Kepler71
   argued it is not a diagonal product-quotient; the repo's G1E lists all curves of genus ≤ 1 (the Lang
   exceptional set), so Bombieri–Lang for V would finish the G1 problem.

## What would actually tear the wall down
- Bombieri–Lang for V (or just non-density of V(Q)): no known method for a simply connected surface of general type.
- An unconditional substitute: integral-point versions (repo FABLE_INTEGRAL_POINTS: one S-unit cell gives
  finiteness), or a proof that some descent/Brauer class obstructs every non-special adelic point of V uniformly.
  Round 2 data (85–90% coverage by forced classes, never 100%, and D(Q) ≠ ∅ at 143:28) argue against a single
  uniform class.
