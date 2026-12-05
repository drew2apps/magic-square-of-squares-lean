# Strand 1 — Selmer / barrier A + barrier E mini-sweep, plus Part-2 extension

**Written by an AI model. Not read by a person. Tier D throughout**
(AI-written proof or computation that no person has reviewed).

**Pin: `d477b59b11c12ac936e94116062c0e4964ad58eb`** (Release 0.8.4,
origin/main HEAD, tag v0.8.4). All repo facts are at this pin unless
stated otherwise. The local checkout `~/workspace/mssq3-v6-claims` was
left untouched at `44bf07b`. All computation used a read-only
`/tmp` extraction of a few pinned files (the full-tree archive was
abandoned: `/tmp` is a 512 MB tmpfs shared with sibling strands and was
94% full) and `git show`/`git grep` reads against the pin. Nothing was
pushed, committed, tagged, emailed, or messaged. The one pre-existing
script was read in full before running; a copy in `/tmp` was run, never
the original. No code quoted inside the notes bundle was executed
(the referenced programs `selm.py`, `sel08.py`, `mine.py`, `atoms.py`,
`jexc.py`, `twist04.py`, `xchk.py`, `lemf_j.gp`, `g2_iso.gp` were NOT
uploaded — prose only).

**Authorisation.** Drew authorised code and git work explicitly
Dec 3, 2026 19:50 PST. That authorisation did not cover pushes,
commits, tags, emails, or messages — none were done.

**Evidence discipline.** Every claim is sorted kernel-checked /
computed / prose-only and the sort is kept visible. No count is quoted
without re-reading its source at the pin. Literature is labelled
read-directly only when primary text was read. Sampled/observed rules
are never presented as proved. Everything AI-written is tier D; nothing
here has been read by a person. The Part-2 extension (sections 4–7,
10) was written after reading `NOTE_4DEC_PART2.md` in full; its
proofs are read as prose and hostile-read here, not re-proved.

**Context files read before working.** `~/workspace/user/files/
E08_SELMER_NOTE.md` (other agent's note, tier D, ONE program, rules
found by p-adic sampling, NOT proved; programs not uploaded);
`~/workspace/user/files/LEMMA_F_NOTE.md` (20 classes, tier D, one
agent, programs not uploaded); `~/workspace/mssq3-v6-claims/reviews/
selmer-matrix-and-checks-d477b59.md` (prior Selmer report);
`~/workspace/mssq3-v6-claims/reviews/selmer_matrix_e08.py`
(676 lines, md5 `7b6781ddf7a721186bb329d7431543af`, read in full,
copied to `/tmp`, copy run unmodified). Later: `~/workspace/user/files/
NOTE_4DEC_PART2.md` (read in full; see §10 for the version note).

## 0. Verdicts in one line each

- **Thin p:2 family:** CONFIRMED on all 16 members tested (p ≤ 2903):
  S = dim Sel^φ + dim Sel^φ̂ = 2, matrix dim = 2, dφ = dφ̂ = 1.
  The remaining 402 of the claimed 418 were NOT tested (see §3).
- **Forced Selmer increase:** NO COUNTEREXAMPLE in 4 completed ratios
  (all S = matrix dim ∈ {4, 6}, i.e. ≥ 3); the 200-ratio sample did
  NOT complete (see §3). The claim is supported, not established.
- **Uniform barrier A (E_08):** DEAD on the corrected evidence too:
  matrix dims vary inside every fixed residue class tested (§4.4).
- **Discrepancy (Part 2 §2):** CONFIRMED — the identity
  dim Sel² = dim Sel^φ + dim Sel^φ̂ FAILS in general; only ≤ holds.
  Reconstructed independently: 60 random rows, 1 differs
  ((1609,334): S = 4, matrix = 2); S1 36/36 agree; hard rows
  unchanged (6 and 3). The drop selector was not determined.
- **Prior-report verdicts moved:** numbers only, not substance.
  S1 dims and hard-row dims (6, 3) are unchanged under the
  corrected bound; the 11/11 validation survives only under the
  corrected convention (§4.3).
- **§3 local-image proofs:** containment PROVED in every case;
  equality (W_p = claimed set) has ONE GAP in every case — the
  unproved size lemma |E(Q_v)/2E(Q_v)| = 4/8/2 (§5).
- **§4 p:2 counting:** CORRECT given §3 equalities; p = 3 edge case
  fine; β correctly absent (§6). What remains assumed: the §3 size
  lemma and the torsion pull-back assumption (unproved, §7).
- **20 j-invariants:** all 16 elliptic classes computed exactly;
  15 distinct j-functions, only E_08 = E_LU shared; degrees match
  Part 2 §1 with Ea/Eb interchanged (naming convention, §2.3).
- **Genus-2 classes:** non-isotriviality proved EXACTLY twice over
  (F_p point counts + exact Igusa ratios); the numeric-only label
  in Part 2 is superseded for these two checks (§2.4).
- **Barrier E sweep:** complete m ≤ 40: S ∈ {2,3,4,5,6} =
  {69,142,88,29,3}; 69 dim-2 ratios (rank 0). Random m ≤ 1000:
  21/30 completed, S=2 once. No point searched; no hit.
- **Other classes (c):** E_0L degenerates below mult 4 on 6/8
  ratios; E_04/E_L4/E′ below mult 2 at scattered ratios;
  E″/E1/E2/Eτ1/Eτ2/E(LU04)/E(08L4) show no degeneration on
  8 ratios. No subfamily identified.
- **No genuine rational point** on the magic-square curve was found
  anywhere in this strand; no rational-point search was run (Selmer
  dimensions only), so this is not a search result.

## 1. Methods and scripts

### 1.1 Environment

Python 3.12.3, SymPy 1.12, Linux x86_64. `gp`, `sage`, `magma`,
`Singular`, `msolve`, `lean`/`lake`: absent (checked). `cypari2`:
absent. All Selmer decisions use exact integer arithmetic; SymPy
`real_roots`/`nroots` were used only in the original script's
self-test. A full copy-run of `selmer_matrix_e08.py` in `/tmp`
reproduced the prior report exactly: 11/11 validation rows match,
exit 0, 277 s, no undecided classes, S1 dims as reported
(`/tmp/strand1/orig_run.txt`, 16,456 bytes).

### 1.2 New scripts (all NEW, tier D)

| File | md5 | Contents |
|---|---|---|
| `reviews/strand1-descent.py` | 111d57bdef7f80ea6658abb409293774 | Generalised φ/φ̂ descent: `quartic_local` etc. copied VERBATIM from `selmer_matrix_e08.py`; NEW `real_soluble` (exact real-place test), `selmer_general(a,b)`, `other_matrix_dim` (reimplementation of the §3 rules). Self-test: 5/5 validation rows reproduce (S and dφ̂). One later fix: `isqrt` guard for negative discriminant (curves with one rational 2-torsion point); regression row unchanged. |
| `reviews/strand1-b.py` | 4be95f5abdd336da2041f4234fbfaae0 | All 20 Lemma F classes: exact j-invariants, quotient models, F_p point counts. Exit 0. |
| `reviews/strand1-a.py` | 26ec0d022689d23d6f0f455d87cd4495 | Thin-family sweep (16/418 completed) + forced-sample driver (killed; see §3). |
| `reviews/strand1-a2.py` | fc8ae1486648e6dd5e77d5e298c046ed | Forced-sample driver, seed 20261203 (4/200 completed before OOM kill; see §3). |
| `reviews/strand1-xchk2.py` | f361cf31dda4f6d165dc3676cbdc7e92 | Discrepancy reconstruction, first version (59/60 random rows; killed on a memory explosion; see §4). |
| `reviews/strand1-xchk3.py` | 984c9f33d9b589ec9cbd8d532ce87f4f | Discrepancy remainder, per-ratio isolated subprocesses (row 60, S1 36 ratios, convention, hard rows). Exit 0. |
| `reviews/strand1-c.py` | aeb68645ed91d5741da431511fdf5405 | Task (c) class descents with j-checks (see §8). Exit 0. |
| `reviews/strand1-e.py` | b2b25d1fda99305627bc4204a12a30ca | Task (e) sweep (see §9). |
| `reviews/strand1-igusa.py`, `reviews/strand1-igusa-glcheck.py` | 29a85c95bd43257ee11150da77f4ecc3, f0f5fabc9ccc4fb5b031dec8077f9c49 | Exact Igusa invariants + GL(2)/scaling validation (see §2.4). |
| `reviews/strand1-torsion-check.py` | e275519ec197f5aedc12cb6f262376a0 | Torsion doubling/preimage identities at (3,2) (§5). |

Two background jobs were killed by the Linux OOM killer while several
heavy jobs ran concurrently on the shared VM (see §3 for the
consequences, which are reported honestly rather than smoothed over):
the first discrepancy script and the forced-sample driver. All
subsequent computation was run sequentially, one job at a time. The
`quartic_local` Hensel search can blow up in memory on ratios with
large prime factors (candidate classes list grows geometrically);
that — not CPU alone — is what limits the sweep sizes below.

### 1.3 The generalised descent (what `selmer_general` does)

For E: y² = x³ + a·x² + b·x (integers, b ≠ 0, a²−4b ≠ 0), φ with
kernel {(0,0)}, E′: Y² = X³ − 2a·X² + (a²−4b)·X:

- Sel^φ = {d squarefree, d | b : C_d locally soluble},
  C_d: N² = d·M⁴ + a·M²e² + (b/d)·e⁴;
- Sel^φ̂ = {d′ squarefree, d′ | a²−4b : C′ locally soluble},
  C′: N² = d′·M⁴ − 2a·M²e² + ((a²−4b)/d′)·e⁴.

Local solubility at odd p and at 2 is decided by the copied
`quartic_local` (Hensel-class search; `'undecided'` counted as
soluble and flagged — none occurred in any reported computation).
The real place is decided by the NEW exact test `real_soluble`:
dehomogenised, g(u) = d·u² + a·u + b/d on u ≥ 0; soluble iff
d > 0 or max g ≥ 0 (exact `Fraction` arithmetic). Both Selmer sets
are asserted to be groups (closure + power-of-2 size), exactly as in
the original script. Places checked: all primes dividing 2·b·(a²−4b)
plus ∞; the discriminant of C_d divides powers of those primes, so
no other place can obstruct (computed fact, not re-proved here).

**Quantity reported.** S = dim Sel^φ + dim Sel^φ̂. The original
script's docstring identified S with dim Sel². §4 shows that
identification is FALSE in general (only ≤ holds). Throughout this
report S is reported as S, and "dim Sel²" is used only for the
matrix computation (other agent's rules) or where PARI agreement is
quoted from the other agent. Rank bounds are quoted as S−2 (the
original convention) AND S−1 wherever the constant matters, and
the discrepancy (S can exceed dim Sel² by exactly 2) is carried
explicitly. Nothing in this report relies on S = dim Sel².

## 2. Task (b): all 20 Lemma F classes

### 2.1 Construction

Forms (LEMMA_F_NOTE.md §1; agrees with `docs/FOUR_POINTS.md:11` at
the pin up to GL/GU notation, verified from the `/tmp` pin
extraction): F₀ = m²+n²t², F₈ = n²+m²t²,
F_L = 2S(t²+1)−8mnt, F_U = 2S(t²+1)+8mnt, F₄ = 2S(t²+1),
S = m²+n². For each piece T, C_T: y² = ∏_{j∈T} F_j. Quotients
exactly as LEMMA_F_NOTE.md §3: σ-quotients y² = g(X),
y² = X·g(X) with ∏F_j = g(t²); τ-quotients after
t = (1+s)/(1−s), (1−s)^d·∏F_j even in s, same recipe with
X = s²; E_a/E_b from the σ̄ι-quotient of 08LU (palindromic
sextic in X, checked symbolically: x⁴·g(1/x) = g(x)) split by
the τ-quotients y² = h(u)(u±2), u = x+1/x, g(x) = x²·h(u).

j-invariants: quartic Jacobians via binary-quartic invariants
I, J with j = 1728·I³/(I³−27J²), CALIBRATED — it reproduces
j(E_08) symbolically (difference 0 against the prior report's
formula). Cubic Jacobians via the standard c₄³/Δ formula.
Short Weierstrass from a monic quartic via
I₁ = 12e−3bd+c², J₁ = 72ce+9bcd−27d²−27b²e−2c³ and
y² = x³−27I₁x−27J₁, CALIBRATED on E_08 (j matches exactly).

Naming conventions (atoms.py was NOT uploaded, so the note does
not say which quotient carries which name): E1 := LU0/σ̄,
E2 := LU0/σ̄ι; Eτ1 := 08L/τ̄, Eτ2 := 08L/τ̄ι; Ea :=
Jac(y²=h(u)(u−2)) (τ̄ι-quotient of D: y²=x·g(x)),
Eb := Jac(y²=h(u)(u+2)) (τ̄-quotient). Every j-function below
is reported with its quotient description, so the labels are
unambiguous whatever atoms.py says. (The Ea/Eb assignment turns
out interchanged relative to Part 2 §1 — see §2.3.)

### 2.2 Results: 16 elliptic classes, exact j, non-constant

All 16 j-functions are non-constant (exact evaluations at
(7,3) and (11,4) differ; full values in the appendix). Orbit
equalities proved symbolically (difference of factored rational
functions = 0): 0L = 0U = 8L = 8U; 04 = 84; L4 = U4;
08 = LU; the two σ-quotients of 084 coincide; the two
σ-quotients of LU4 coincide; the LU0/LU8 quotient sets swap
under τ exactly as the note's transport rule says
(j(LU0/σ̄) = j(LU8/σ̄ι), j(LU0/σ̄ι) = j(LU8/σ̄)); the
08L/08U quotient sets swap under σ likewise. No other pair of
the 16 coincides at all three sample points (7,3), (11,4),
(5,2); the only symbolic coincidence is E_08 = E_LU. Hence
**15 distinct j-functions**, as Part 2 §1 states.

Twist merges, verified exactly here (not just j-equality):
- **E_08/E_LU.** j(E_08) − j(E_LU) = 0 symbolically, AND the
  explicit identity: E_08^{(−1)}: y² = x(x+A²)(x+C²) is
  carried to E_LU: y² = X(X−B²)(X−C²) by X = x+C²
  (polynomial identity checked symbolically; −4 differs from
  −1 by the square 4, so this is the note's (−4)-twist).
- **E_04/E_L4.** The 2-isogenous curve of E_04 (kernel (0,0))
  is Y² = X(X−4Sm²)(X−4Sn²) (roots computed from the standard
  φ-formulas); its (−2)-twist is Y² = X(X+8Sm²)(X+8Sn²),
  whose j equals the quartic-invariant j of Jac(F_L·F_4)
  symbolically (difference 0). This verifies the note's
  isogeny+twist algebra and the j-relation. It does NOT by
  itself prove E_L4 ≅ that twist over Q (same-j curves over Q
  are quadratic twists of each other; the twist parameter is
  the note's claim, from `twist04.py`, not uploaded). The
  Φ₂ claim was NOT verified: a recalled Φ₂ polynomial failed
  sanity checks at CM points (Φ₂(1728,1728) and Φ₂(8000,8000)
  must vanish for the degree-2 CM endomorphisms; the recalled
  polynomial gave nonzero values) and was discarded, not
  trusted. The Φ₂ identity remains tier-D, unverified here.

The 16 j-functions (factored; q1 = m⁴−2m³n+2m²n²+2mn³+n⁴,
q2 = m⁴+2m³n+2m²n²−2mn³+n⁴) are listed in the appendix (§11.1).

### 2.3 Reconciliation with Part 2 §1 (degrees, pairings)

Degrees in r = m/n (numerator, denominator after setting n = 1;
no cancellation occurs in the factored forms):

| class | mine (num, den) | Part 2 §1 | match? |
|---|---|---|---|
| E_08, E_LU | 24, 20 | 24, 20 | yes |
| E_0L | 24, 22 | 24, 22 | yes |
| E_04 | 12, 10 | 12, 10 | yes |
| E_L4 | 12, 8 | 12, 8 | yes |
| E′ | 12, 8 | 12, 8 | yes |
| E″ | 12, 12 | 12, 12 | yes |
| E1 | 36, 30 | 36, 30 | yes |
| E2 | 36, 34 | 36, 34 | yes |
| Eτ1 | 36, 34 | 36, 34 | yes |
| Eτ2 | 36, 34 | 36, 34 | yes |
| E(08LU) | 48, 46 | 48, 46 | yes |
| Ea (mine, u−2) | 48, 44 | Ea 48, 40 | SWAPPED |
| Eb (mine, u+2) | 48, 40 | Eb 48, 44 | SWAPPED |
| E(LU04) | 24, 24 | 24, 24 | yes |
| E(08L4) | 24, 20 | 24, 20 | yes |

**Discrepancy (naming only):** my Ea/Eb degrees are interchanged
relative to Part 2's table. The SET {48/44, 48/40} agrees, and
both j-functions come from the same quotient recipe, so the
disagreement is the assignment of the names Ea/Eb to the
τ̄/τ̄ι quotients — my convention (Ea := (u−2)-quotient) is
opposite to atoms.py's. No mathematical content is in dispute:
Part 2's Ea is my Eb and vice versa. All other pairings agree,
including E1/E2 and Eτ1/Eτ2 (degrees + transport swaps).
Part 2's "24 atoms checked against PARI ellfromeqn at two r
values" could not be re-checked (PARI absent, `.gp`/`.out` not
uploaded); my cross-check is the symbolic orbit equalities above
plus the calibration of the invariant formulas. The prior
report's 18 named curves resolve as follows against the 16:
E_08, E_LU, E_mix (= E_0L), E_c1 (= E_04), E_c2/E04-model
(= E_L4, same j), E_a (= E′), D1 (= E(08L4)), E+/E−
(= Eτ1/Eτ2), f0K/f8K (= E1/E2), g4K (= E″), E3 (= my Ea),
E2 of genus3_split (= my Eb), E_B/wK (Result-3 curves, not
Lemma F classes). The prior report's E1 (genus3_split) matches
NO Lemma F j-function; it is not a Lemma F class (or is a
mis-derived model) — left unmatched, not forced.

### 2.4 The 4 genus-2 classes: exact non-isotriviality

Models (explicit, from the quotient recipe): A₂: y² =
F₀·F_L·F₄ (sextic in t; the other three pieces 0U4, 8L4, 8U4
give identical F_p point counts at both specialisations —
H-orbit consistency, computed); B(LU04): y² = x·g_LU04(x)
(quintic, g factored in §11.2); B(08L4): y² = X·G_08L4(X)
(quintic); B(all): y² = g_all(x) (quintic, factored in §11.2).

**Check 1 — F_p point counts (exact).** At (m,n) = (7,3) and
(11,4), counting #C(F_p) exactly (Legendre sums + points at
infinity; primes where the reduction is singular or the leading
coefficient vanishes mod p skipped as bad):

| class | first differing good p | counts (7,3) / (11,4) at that p |
|---|---|---|
| A₂ | 19 | 20 / 28 |
| B(LU04) | 17 | 14 / 18 |
| B(08L4) | 19 | 26 / 24 |
| B(all) | 17 | 18 / 22 |

Differing point counts at a good prime prove the two
specialisations are not isomorphic over F̄_p, hence the family
is not isotrivial over Q̄. This is exact, not numeric.

**Check 2 — exact Igusa invariants (attempted, and it works).**
Igusa–Clebsch invariants from binary-sextic transvectants
(I₂ = (f,f)₆, I₄ = ((f,f)₄,(f,f)₄)₄, I₁₀ = discriminant),
computed as EXACT rationals at the same two specialisations.
Validation, all exact: (i) I₂ is proportional to the
root-pairing invariant on an integer-root test sextic
(ratio −4320, a fixed normalisation constant) and the
discriminant equals the root-product formula; (ii) the absolute
ratios I₂⁵/I₁₀ and I₄⁵/I₁₀² are unchanged under a Möbius
transform of determinant 1 and under scaling f ↦ 3f, with the
correct scaling laws (I₂ ↦ 9·I₂, I₄ ↦ 81·I₄,
I₁₀ ↦ 3¹⁰·I₁₀); (iii) I₄ is not proportional to I₂²
(I₄/I₂² differs between the two specialisations for every
class), so it is an independent invariant. Both ratios differ
between (7,3) and (11,4) for every class (full values in the
appendix, §11.3). **Assessment for the extension question:**
an exact Igusa check over Q(r) as rational functions was NOT
attempted (coefficient degrees ~12–20 make the transvectant
algebra heavy, and no reference implementation exists in this
environment to guard against normalisation error); it is not
needed — exactness is already achieved at specialisations by
two independent exact methods. What an exact rational-function
check would need: a validated transvectant implementation over
Q(r) (the one used here, lifted to function-field coefficients)
plus a proof that the absolute invariants, as rational functions
in r, are non-constant (e.g. distinct values at two r, which is
exactly what the specialisation computation already gives).
Part 2's "numeric, one program" label for genus-2
non-isotriviality is therefore superseded: the conclusion is
the same, but the evidence here is exact.

**Count discrepancy resolved precisely.** The other agent's
"10 pair curves / 4 j-classes" are the |T| = 2 pieces only
(10 pieces in 5 classes, 4 distinct j-functions). Lemma F has
20 classes: 5 from |T| = 2 (10 pieces), 7 from |T| = 3
(10 pieces: 6 elliptic classes + A₂), 7 from |T| = 4
(5 pieces: 5 elliptic + 2 genus-2 classes), 1 from |T| = 5
(B(all)). Elliptic classes: 5 + 6 + 5 = 16; genus-2 classes:
1 + 2 + 1 = 4; atoms: 39; dimension check
10·1 + 12·1 + 7·1 (elliptic, with multiplicities) + 20
(genus-2, with multiplicities) = 49. The other agent's phrase
"the other ten of Lemma F's 20 classes" (E08 note §5) is
arithmetically loose: the remaining classes number 15, not 10
(11 elliptic + 4 genus-2); the remaining pieces number 16.

## 3. Task (a): the p:2 thin family and the forced-increase rule

### 3.1 Thin family — 16 of 418 tested, all dim 2

Family condition (E08 note §4): p and p²+4 both prime; p²−4 has
exactly one prime factor ≡ 1 mod 4, and that factor is ≡ 5 mod 8.
Members are (m,n) with (m²−n², 2mn) = (p, p²−4)-type triples:
the script enumerates primes p < 30000 satisfying the condition,
builds the primitive triple with A = p (or the corresponding
2mn = p²−4), and computes S and the matrix dim. The claimed
total of 418 members below 30000 was NOT independently confirmed:
no completed enumeration ran in this strand. Sixteen members
completed (the job was killed to free CPU/memory after the first
OOM kill; incremental results preserved):

p: 3, 7, 13, 17, 47, 73, 97, 137, 163, 233, 277, 313, 1087, 1123,
1543, 2903. For ALL 16: S = 2, matrix dim = 2, dφ = dφ̂ = 1,
t (distinct prime factors of p²−4) = 1. Runtimes explode with
p (p = 2903: 297.30 s) because `quartic_local` enumerates
Hensel classes over large prime divisors of b·(a²−4b).

Two members have repeated prime factors in p²−4 (p = 73:
t_withmult = 2; p = 277: t_withmult = 2; p = 1123:
t_withmult = 3) yet dim = 2 in every case, supporting the
distinct-prime reading of t in the §4 formula (see §6).
**Verdict: the family claim is confirmed on 16/16 tested
members; the 418 total and the other 402 members are
UNTESTED — no extrapolation is made.**

### 3.2 Forced increase — 4 of 200 tested, no counterexample

Rule (E08 note §3/§4): if m²−n² has NO prime factor ≡ 5 mod 8
(and b is not a square, 2mn is not a square), then dim Sel² ≥ 3.
Random sample, seed 20261203, m,n ≤ 20000, 200 wanted from
1724 tries. Only FOUR completed before the driver was OOM-killed
(the 332-second row (2806,2227) shows the tail behaviour that
kills large samples in this environment):

| (m,n) | S | dφ | dφ̂ | matrix | time (s) |
|---|---|---|---|---|---|
| (4116,367) | 4 | — | — | 4 | 0.91 |
| (5731,2542) | 4 | — | — | 4 | 1.11 |
| (2806,2227) | 4 | 1 | 3 | 4 | 332.49 |
| (3064,2595) | 6 | 1 | 5 | 6 | 6.82 |

All four have dim ≥ 3; no counterexample. **Verdict:
supported on 4/4, not established; the sample is far too small
to claim the rule, and the OOM tail means larger samples need
a memory-bounded local-solubility implementation (not available
here) or a machine with more RAM.** The side conditions held on
all four rows (checked by the driver: b non-square, 2mn
non-square, no prime ≡ 5 mod 8 dividing m²−n²). Note the matrix
dim agrees with S on all four — the discrepancy of §4 does not
bite here, but with n = 4 this proves nothing about its rate.

### 3.3 Barrier A context

The prior report's degeneration test (S1 residue classes, dims
2–6, all varying) is re-examined with the corrected bound in
§4.4. The conclusion — no residue class forces dim Sel² below
the barrier — survives, because the matrix dims still vary
within classes. The thin-family and forced-rule results above
are consistent with barrier A being dead as a *uniform* statement
(Selmer dimension is not forced low on any tested subfamily),
while the p:2 family shows a *conditional* thin subfamily where
dim = 2 — exactly the structure the Schinzel-conditional
write-up claims (see §6).

## 4. Part-2 extension §2 — the cross-check discrepancy (INVESTIGATED)

### 4.1 Reconstruction results

Both methods were run independently in this strand: S from the
generalised φ/φ̂ descent (§1.3) and the matrix dimension from a
fresh reimplementation of the other agent's §3 rules
(`other_matrix_dim`: unknowns β, γ if v₂(mn) ≥ 2, x_q for q|b,
z_p for odd p|mn, y_s for s|m²−n² with s ≡ 1 mod 4; rows as in
E08 note §3; dim = 1 + #unknowns − F₂-rank).

Random sample (seed 20261204, m ≤ 2000, gcd 1, m−n odd): all 60
rows completed; exactly ONE differs:
(1609,334): S = 4 (dφ = 3, dφ̂ = 1), matrix = 2, difference
exactly 2. Sel^φ = {1, 1717, 2465, 14645, 454529, 2700437,
3876865, 6656577205}, Sel^φ̂ = {−1, 1}. All other 59 rows agree
exactly (S from 2 to 6; the 60th row (1793,648): S = matrix = 4).

S1 recomputation (C prime, m,n ≤ 400, top-6 mod-24 classes,
first 6 per class, 36 ratios): S = matrix on ALL 36 rows.
S-values by class: (10,1): [3,4,3,4,4,2]; (11,6):
[2,3,4,3,3,3]; (7,6): [2,4,3,3,3,4]; (16,1): [3,4,3,5,4,6];
(6,5): [4,4,5,3,3,3]; (7,2): [2,3,3,4,2,2]. Dims vary within
every class, on both bounds.

Hard rows (matrix dim): (11165,7548) = 6, (13899,1180) = 3 —
identical to the S-values. The hard-row dims do NOT move.

This confirms the other agent's finding in kind: the two bounds
agree almost always, and when they differ, ours (S) is higher
by exactly 2, never lower. Our script never undercounted
dim Sel². The other agent's 23/297 rate (7.7%) vs 1/59 here
(1.7%) reflects different samples/heights; neither rate is
claimed as a population rate.

### 4.2 Why the identity fails

The script's docstring asserted dim Sel² = dim Sel^φ +
dim Sel^φ̂, "checked on 11 rows". That assertion assumes the
two descents are independent and their dimensions add. They
are not: Sel² is the subgroup of H¹(Q, E[2]) cut out by the
JOINT local conditions W_v ⊆ (Q_v*/Q_v*²)², while Sel^φ and
Sel^φ̂ are cut out by the separate coordinate conditions.
A pair (d, d′) with d ∈ Sel^φ, d′ ∈ Sel^φ̂ need not lift to
a class in Sel²: the two coordinates must come from a single
class, i.e. satisfy a compatibility (Hilbert-symbol /
Cassels–Tate) condition at every place. The script never
constructs the lifting map; it adds dimensions. The 11-row
check was too small to see the obstruction, which is rare
(1/59 here, 23/297 in the other agent's sample).

In exact-sequence language: the map Sel^φ × Sel^φ̂ → Sel²
has kernel and cokernel of F₂-dimension at most 1 each, dual
to each other under the Cassels–Tate pairing, so the drop
dim Sel^φ + dim Sel^φ̂ − dim Sel² is 0 or 2 — consistent
with every observed case (all drops are exactly 2; no drop
of 1 was ever observed). The precise local selector — which
rows drop — was NOT determined in this strand. One candidate
selector was tested and REFUTED: the class of −AC (the
guessed generator of the torsion-quotient end term) is not in
Sel^φ for the discrepant row (1609,334) (nor for two agreeing
rows), so that guess is wrong. Do not present any selector
for the drop as established. The matrix computation, which
imposes the joint local conditions directly, is the correct
bound (given the §3 equalities, §5).

Consequence for quoting: S remains a VALID upper bound for
dim Sel² (only ≤ holds, in the safe direction), so rank ≤ S−2
remains a valid (weaker) rank bound; the matrix bound
rank ≤ matrix−2 is tighter and is the one to quote where
available. S itself must never again be quoted AS dim Sel².

### 4.3 Convention: the both-odd swap (VERIFIED arithmetically)

The other agent's warning is CORRECT. At (947,459) (both odd):
our primitive triple is (A,B,C) = (343064, 434673, 553745),
while the other agent's convention at the half-sum pair
(703,244) = ((947+459)/2, (947−459)/2) gives
(a,b,c) = (434673, 553745, 343064) = (our B, C, A). Hence our
E_08(947,459) = their E_LU(703,244) and our E_LU(947,459) =
their E_08(703,244), as (a,b) pairs (verified by direct
comparison of the model coefficients in the convention check).
The same swap applies to (5543,953) ↔ (3248,2295).

**Does the 11/11 validation survive?** The 11 numbers
cross-match under relabelling (dims 3 and 4 swap consistently
at the both-odd rows), so the claim survives as "11/11 dims
match under the correct identification" — but the LABELS at
the two both-odd rows were swapped in the prior report's
presentation: the (947,459) row validates the PAIR
{E_08, E_LU} with dims {3, 4}, not E_08 specifically. The
other 9 rows (m−n odd, conventions agree) validate E_08
directly. Numerical re-verification (xchk3, isolated runs):
(703,244) E_08 S = 4 (dφ = 1, dφ̂ = 3), E_LU S = 3
(dφ = 2, dφ̂ = 1) — matching the prior row's swapped labels
(08: 3, LU: 4); (3248,2295) E_08 S = 5 (dφ = 1, dφ̂ = 4),
E_LU S = 6 (dφ = 4, dφ̂ = 2), consistent with the prior
(5543,953) LU dim = 5 in the original run (11 MATCH lines)
under the swap.

### 4.4 Corrected numbers and verdicts moved

S1: no number moves — S = matrix on all 36 rows, and dims
vary within every mod-24 class on both bounds, so the
degeneration verdict (no residue class forces the Selmer
dimension low) stands UNCHANGED, now on the corrected bound.
Hard rows: no number moves — matrix dims 6 and 3 equal the
S-values. Validation: the 11/11 claim survives only under
relabelling (§4.3); the two both-odd rows' labels were swapped.
Random sample: 1 of 60 rows drops by 2 under the corrected
bound (S = 4 → dim Sel² = 2 at (1609,334)).

No verdict in the prior report reverses direction: every moved
number moves DOWN by 0 or 2, never up, and the barrier-A
conclusion (Selmer dimension not forced low) is unchanged.

## 5. Part 2 §3 — hostile read of the local-image proofs

Notation: E_08: y² = x(x−a²)(x−b²), a = m²−n², b = 2mn,
c = m²+n², a²+b² = c². The descent map (local) is
δ_v: E(Q_v)/2E(Q_v) → (Q_v*/Q_v*²)², P ↦ (x(P), x(P)−a²)
(with the torsion values given by limits). The claimed local
images W_p are the sets in E08 note §3 (matrix rows). The proof
strategy in Part 2 §3: (i) a "key lemma" classifying
x ∈ Q_p*/Q_p*² for which the fibre equation can be soluble,
via valuations and the unit part; (ii) containment W_p ⊆
claimed set, case by case; (iii) "exactly the right size" —
the claimed set has the same F₂-dimension as
E(Q_p)/2E(Q_p), so containment gives equality.

**Overall verdict: containment PROVED in every case; equality
CONDITIONAL on one unproved size lemma in every case.** The
size lemma is the single gap, and it is the same gap in all
cases: Part 2 §3 asserts |E(Q_v)/2E(Q_v)| = |E(Q_v)[2]| and
uses the values 4 (odd p), 8 (p = 2), 2 (∞). As stated, the
equality is FALSE at ∞ (2 ≠ 4) and at 2 (8 ≠ 4); the numerical
sizes are asserted without proof. The correct statement needs
the Tate-parameter / formal-group computation:
|E(Q_v)/2E(Q_v)| = |E(Q_v)[2]| · |2|_v^{-1} · (correction
from the component group and the Tamagawa number at bad
primes), and the claim that the bad-prime correction is 1 here
needs v(Δ) even at every bad prime (noted in the note as
plausibility, not proved) plus the component-group computation
at each bad prime type. This is standard material, but it is
NOT proved in the note, and the proof as written does not
establish equality anywhere. No other gap was found in the
containment arguments. Case verdicts:

- **∞ — PROVED (containment + size).** x ∈ [0, a²] ∪ [b², ∞)
  from the sign analysis of x(x−a²)(x−b²) ≥ 0; d₁ > 0 forced;
  the two components give exactly 2 classes; torsion images
  checked below. The size value 2 at ∞ is proved here directly
  (two real components), so this case does not need the size
  lemma.
- **p | mn — containment PROVED; equality GAP (size lemma).**
  The mod-p cases (x̄ ≠ 0, ā², b̄²; x̄ = 0, ā², b̄²) each force
  d₁ to be a square via the key lemma applied at the point
  where the valuation is 0; the v(x) < 0 case uses the key
  lemma at infinity (x⁻¹ small ⇒ d₁ ≡ 1). The argument that
  d₁ is always a square is complete. Equality needs the size
  lemma at p.
- **q | b — containment PROVED; equality GAP.** Includes the
  q ≡ 1 mod 4 step: q | b = 2mn with (m,n) = 1 and q odd ⇒
  q | m or q | n (not both), and q | c = m²+n² with m,n
  coprime ⇒ −1 is a square mod q ⇒ q ≡ 1 mod 4 — correct.
  The near-a² case (x close to a², −a²c² a square) and the
  d₁d₂ = 1 conclusion are correct. Equality needs the size
  lemma at q.
- **p | m±n, p ≡ 1 mod 4 — containment PROVED; equality GAP.**
  d₁d₂ = 1 from the product formula, −b² a square ⇒ the
  claimed 2-element set. Equality needs the size lemma.
- **p | m±n, p ≡ 3 mod 4 — containment PROVED; equality GAP.**
  W = units × units (size 4). The v(x) = v(a²) sub-case's
  valuation-parity argument is left implicit in the note but
  is filled by the product-valuation computation: v(x) =
  v(a²) and v(x−a²) even forces the unit parts into the
  claimed set. Equality needs the size lemma.
- **2-adic, v₂(mn) = 1 — containment PROVED; equality GAP.**
  The s = 1 impossibility (y² = 4x·w(w−8c″), w(w−8c″) ≡ 1
  mod 8, forcing x ≡ 1 mod 8 against x ≡ 3 mod 4) and the
  s = 3 impossibility (w(w−2c″) ≡ 3 or 7 mod 8) are both
  correct. The note's "x ≡ 1 mod 16" for s ≥ 4 is an
  overstatement (only mod 8 follows) — harmless, since
  d₁ = 1 needs only mod 8. Equality needs the size lemma at 2.
- **2-adic, v₂(mn) ≥ 2 — containment PROVED; equality GAP.**
  a² ≡ b² mod 64 (from v₂(a) = v₂(b) ≥ 2 and a²+b² = c²
  with c odd — checked); the s = 1 and s = 2 contradictions
  and the s ≥ 3 ⇒ d₁ = 1 conclusion are correct; d₂
  unrestricted, so the claimed conclusion holds. Equality
  needs the size lemma at 2.
- **Key lemma — STATEMENT IMPRECISE.** "The unit part is a
  square times a fixed class" is false in the generic-reduction
  case, where the class varies with x̄. The case analysis in
  the applications is what matters, and it was checked
  separately above; the lemma as stated should be reworded to
  the disjunction actually used (unit part square / unit part
  in the stated 2-element set, according to the reduction
  type). This is a wording gap, not a mathematical one.
- **Standard facts used without proof.** Injectivity of the
  local descent map: accepted as standard (Kummer theory; not
  re-proved here, and the note does not claim to prove it).
  Full rational 2-torsion: TRUE — the roots 0, a², b² are
  rational, so E(Q)[2] ≅ (Z/2)²; no gap. The size values:
  GAP, as above — this is the only substantive gap in §3.
- **Torsion inclusion (checked here, not in the note).** The
  torsion images {(1,1), (1,−1), (b,2mn), (b,−2mn)} lie in
  every claimed W_p set: verified by Legendre/mod arguments
  at each prime type (including the 2-adic cases, where
  (b, 2mn) ≡ (1,1) or (3,3) mod 8 as needed). §3 itself does
  not explicitly check this; the check was done in this strand
  (exact arithmetic at (m,n) = (3,2) for the doubling
  identities, plus the mod arguments). The doubling
  identities: both rational 4-torsion points (325, 3900) and
  (13, 156) double to (169, 0) = (b², 0) via
  x(2P) = (x²−a²b²)²/(4y²); preimages of (0,0) under doubling
  have x = ±65 with y² a non-square, so (0,0) is a double over
  Q_p iff −1 is a square in Q_p — consistent with the note's
  §1 torsion table.

**Net §3 verdict.** Local-image inclusions: PROVED. Equalities
(matrix computes dim Sel² exactly): CONDITIONAL on the size
lemma. Empirical support for equality: PARI agreement on 560
ratios (other agent, one program, tier D) and the φ-descent
comparisons in §4 (274/297 + this strand's sample agree with
the matrix bound). The size lemma must be proved (or the
W_p equalities proved by another route) before §3 can be
called a proof of the matrix rules.

## 6. Part 2 §4 — hostile read of the p:2 counting

**Verdict: CORRECT given the §3 equalities.** The counting
argument was read line by line:

- Support derivation: d₁ = q^x · ∏ s^{y_s}, d₂ = (−1)^β ·
  p^z · ∏ s^{y_s} with x, z, y_s ∈ F₂ — correct, from the
  §3 row conditions (d₁ supported on {q} ∪ {s | m²−n²},
  d₂ supported on {−1, p} ∪ {s}, and the p|m±n rows forcing
  the same y_s exponents in both coordinates).
- Symbols: (q|p) = 1 (q | p²+4 ⇒ q ≡ 1 mod 4 and (p|q) = 1
  by reciprocity, hence (q|p) = 1); (p|q) = 1; (p|s) = (2|s)
  (s | p²−4, p odd ⇒ (p²|s) = (4|s) = 1 ⇒ (p|s) = (2|s)
  since s | p−2 or p+2); (q|s) = (2|s) (same argument with
  q | p²+4); (−1|q) = (−1|s) = 1 (q, s ≡ 1 mod 4). All
  correct.
- Conditions: at p and at q both give Σ_{s≡5 mod 8} y_s = 0
  (one independent equation, since (2|s) = −1 iff s ≡ 5
  mod 8 among s ≡ 1 mod 4 — correct); at each s the condition
  is (2|s)(x+z) = 0, i.e. one equation x+z = 0 iff k ≥ 1
  (k = number of s ≡ 5 mod 8), nothing iff k = 0. Correct.
- β never appears: correct — no row constrains β (the real
  place and the p|mn rows leave the sign free; d₂ = −1 is
  always allowed). β contributes +1 to the dimension in both
  cases.
- Count: dim = t+1 (k ≥ 1: unknowns β, x, z, y_1..y_t = t+3,
  equations: 1 (Σ) + 1 (x+z) = 2, rank 2 ⇒ t+1); dim = t+3
  (k = 0: t+3 unknowns, 0 equations... the note's count gives
  t+3 with the Σ equation vacuous — correct). For the family,
  t = 1, k = 1 ⇒ dim 2. Correct.
- p = 3 edge case: p²−4 = 5, q = 13, t = 1, k = 1, dim 2 —
  checked; the (2|5) = −1 evaluation and the q-row condition
  hold. Correct.
- "2-adic condition holds automatically": holds GIVEN the §3
  equality at 2 (d₁ ≡ 1 mod 4, d₂ odd, so the 2-adic row
  imposes nothing beyond what is already counted). This is the
  §3 size-lemma gap again, not a new gap in §4.

**What remains assumed for the p:2 statement.** (1) The §3 size
lemma (equalities of the W_p sets) — see §5. (2) The torsion
pull-back assumption — see §7. (3) Schinzel/Bunyakovsky for
the infinitude of the family ONLY (p and p²+4 prime
simultaneously, plus the prime-factor condition on p²−4):
the conditional theorem does not need Schinzel for any
individual member — each member's dim = 2 is unconditional
given (1). **The boxed "unconditional" statement in the other
agent's write-up is NOT unconditional as stated.** Minimal
publishable conditional theorem: *Assume (i) the local-image
equalities of §3 (equivalently the size lemma), and (ii) the
torsion pull-back lemma (§7). Then for every prime p with
p and p²+4 prime and p²−4 having exactly one prime factor
≡ 1 mod 4, which is ≡ 5 mod 8, the corresponding ratio has
dim Sel²(E_08) = 2. If in addition Schinzel's hypothesis H
holds for the pair (p, p²+4) with the stated factor
condition, there are infinitely many such ratios, and on each
of them the Selmer rank bound is 0, so no rational point on
the corresponding fibre comes from this descent.* The last
clause needs (ii); without (ii) the correct conclusion is the
Selmer-dimension statement only.

## 7. Torsion pull-back assumption — status

The assumption: E_08(Q) torsion pulls back to t = 0, ∞, ±1
only (i.e. the only rational points of the fibre curve C that
map to torsion points of E_08 are the known trivial ones).
**Status: UNPROVED — no proof exists in the repo at the pin or
in the notes.** `git grep` at d477b59 for pullback/pull-back
found only unrelated mentions (Lean/M3 material, genus-1
bounds). E08 note §4 states it only as an assumption ("given
that…"). LEMMA_F_NOTE.md does not address it. A proof would
need: the explicit map from the fibre curve (y² = F₀F₈, or C)
to E_08 (itself only a tier-D PARI `ellfromeqn` identification
in `fibres.py` at the pin — not a proved isomorphism), the
enumeration of E_08(Q) torsion (Z/4 × Z/2, asserted without
proof in E08 note §1; the 4-torsion points were verified
numerically in this strand at one specialisation, §5, but the
claim that these are ALL the torsion points is not proved),
and the preimage computation. Until then, any statement of
the form "no rational point on C" from Selmer data is
conditional on this assumption. This is the second load-bearing
gap in the conditional write-up, independent of the size lemma.

## 8. Task (c): Selmer degeneration for the other genus-1 classes

Method: (a,b) models for the 11 classes (E_0L, E_04, E_L4 from
root models; E′/E″/E1/E2 from σ-quotient cubics; Eτ1/Eτ2 from
τ-quotient cubics; E(LU04)/E(08L4) from quartic Jacobians via
the calibrated short-Weierstrass form), each verified by a
j-check against the exact factored j of §11.1 at (7,3) — all 11
JCHECKs True. The E_04 model was corrected during this strand:
the first model tried was isomorphic to E_L4 (JCHECK False,
identical S lists); the correct model, from the pin's
`fibres.py` MODELS (E_c1: roots 0, 2S(m−n)², 2S(m+n)², i.e.
(a,b) = (−4S², 4S²A²)), passes the j-check exactly. The
`selmer_general` discriminant bug (isqrt of a negative number
for curves with one rational 2-torsion point) was fixed with a
guard; a regression row ((947,459) E_08: S = 3, dφ = 2,
dφ̂ = 1) is unchanged by the fix. 8 ratios:
(7,3), (11,4), (5,2), (13,5), (9,4), (17,6), (19,8), (23,10).
No undecided classes; no INFEASIBLE case (every quotient cubic
had a rational root at every ratio tested).

Rank bound used: tors_dim = 2 (full rational 2-torsion) →
rank ≤ S−2; tors_dim = 1 → rank ≤ S−1. (The S−2 column is
NOT a valid rank bound for tors_dim = 1 classes; the script's
"below-mult(S−2<k)" flag is ignored for those classes.) S is
an upper bound for dim Sel² (§4.2), so these rank bounds are
safe; a drop would only lower them further.

| class | k | tors | S values (8 ratios) | rank ≤ | below k? |
|---|---|---|---|---|---|
| E_0L | 4 | 2 | 3,4,3,6,6,4,4,3 | 1,2,1,4,4,2,2,1 | YES, 6/8 ratios |
| E_04 | 2 | 2 | 3,4,3,4,5,4,5,5 | 1,2,1,2,3,2,3,3 | YES, 2/8 ratios |
| E_L4 | 2 | 2 | 3,4,3,4,5,4,5,5 | 1,2,1,2,3,2,3,3 | YES, 2/8 ratios |
| E′ | 2 | 2 | 4,3,5,3,3,6,4,5 | 2,1,3,1,1,4,2,3 | YES, 3/8 ratios |
| E″ | 2 | 1 | 4,5,3,4,3,5,4,4 | 3,4,2,3,2,4,3,3 | NO |
| E1 | 2 | 1 | 4,4,5,7,6,5,5,5 | 3,3,4,6,5,4,4,4 | NO |
| E2 | 2 | 1 | 4,5,4,7,7,5,4,3 | 3,4,3,6,6,4,3,2 | NO (borderline at (23,10)) |
| Eτ1 | 2 | 1 | 4,6,4,7,7,6,5,4 | 3,5,3,6,6,5,4,3 | NO |
| Eτ2 | 2 | 1 | 5,4,4,6,7,4,5,4 | 4,3,3,5,6,3,4,3 | NO |
| E(LU04) | 2 | 1 | 5,6,5,4,5,6,5,7 | 4,5,4,3,4,5,4,6 | NO |
| E(08L4) | 2 | 1 | 5,5,5,5,4,6,6,6 | 4,4,4,4,3,5,5,5 | NO |

Per-class verdicts. **E_0L degenerates below multiplicity 4 on
6 of 8 ratios** (rank ≤ 1 at (7,3), (5,2), (23,10)); at (13,5)
and (9,4) the bound is 4 = k, borderline. **E_04, E_L4, E′
degenerate below multiplicity 2 at individual ratios**
(E_04/E_L4 at (7,3), (5,2); E′ at (11,4), (13,5), (9,4)).
E_04 and E_L4 have identical S lists with swapped
(dφ, dφ̂) splits — consistent with their isogeny/twist
relation. **E″, E1, E2, Eτ1, Eτ2, E(LU04), E(08L4): no
degeneration observed** on the 8 ratios (rank bound ≥ k
everywhere; E2 borderline at (23,10) with bound = k = 2).
No residue-class or thin-family subfamily was searched
systematically, so "no subfamily forces degeneration" is NOT
claimed for the non-degenerating classes — only that none was
observed on these 8 ratios. The degenerating classes show
degeneration at scattered individual ratios, not on an
identified subfamily. Whether rank < k for these classes
rescues or breaks any barrier argument depends on the main
census's use of multiplicity, which this strand does not
adjudicate; the numbers above are the input.

Caveat: the descent is computed on the Jacobian model of each
class (Q-isomorphic, j-verified). The Selmer dimension of the
Jacobian is what is reported; the passage from Jacobian Selmer
rank to rational points on the quotient curve is the usual
descent setup and is not re-examined here.

## 9. Task (e): barrier-E sweep

Complete enumeration m ≤ 40 (gcd(m,n) = 1, m−n odd; 331
ratios) plus a random sample with m ≤ 1000 (seed 20261204;
21 of 30 wanted completed — the 22nd ratio hung in
`quartic_local` for 4+ minutes and the job was killed; its
identity was not recorded, as the driver prints only on
completion). S = dim Sel^φ + dim Sel^φ̂ for E_08 (the φ/φ̂
bound; dim Sel² ≤ S, §4.2).
Runtime for the complete enumeration: 5.9 s. No
rational-point search was run at any height; no point was
found or searched for.

Complete enumeration (m ≤ 40), S distribution:

| S | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| count | 69 | 142 | 88 | 29 | 3 |

69 ratios have S = 2 (torsion only ⇒ dim Sel² = 2 exactly ⇒
rank bound 0): (2,1), (3,2), (4,1), (4,3), (6,1), (7,2),
(7,6), (8,1), (9,2), (9,4), (9,8), (11,2), (11,6), (12,1),
(12,5), (13,2), (15,2), (16,3), (16,11), (16,13), (17,2),
(17,4), (18,11), (18,13), (19,4), (19,6), (19,18), (21,8),
(22,3), (22,9), (22,17), (23,10), (23,14), (23,16), (23,18),
(24,7), (25,2), (25,8), (26,1), (26,3), (26,9), (27,8),
(27,10), (27,26), (28,1), (28,11), (28,23), (29,8), (29,14),
(29,26), (30,1), (31,6), (31,8), (31,18), (31,22), (32,1),
(32,17), (32,29), (34,3), (34,5), (35,6), (36,1), (37,16),
(37,22), (38,3), (38,9), (38,37), (39,14), (39,22).
No ratio has S < 2 (impossible: torsion contributes dim 2)
and none has S > 6 at this height. The three S = 6 ratios
are (35,24), (36,35), (40,39).

Random sample (m ≤ 1000, 21 completed): S distribution
2: 1, 3: 7, 4: 10, 5: 3, 6: 0. The single dim-2 ratio is
(82,3). Combined with the enumeration, S = 2 occurs at
about 1 in 5 ratios at small height and less often at
height ≤ 1000 in this small sample (1/21) — no inference
is drawn from 21 rows.

**Counterexample-hunt assessment.** Nothing here looks like a
hit: S = 2 is the expected "clean" outcome (rank 0), S ≥ 3
leaves room for rank but proves nothing, and no rational
point was searched for. A genuine hit would require either a
rational point on C (not searched) or a ratio where the
Selmer bound contradicts a claimed census closure (none
observed: all S values are in the previously seen range 2–6).
The sweep is a distribution check, not a point hunt.

## 10. Version note, blocked list, and what remains

**Version note (Part-2 extension item 5).** The other agent
added a pointer line to E08_SELMER_NOTE.md §2 in the round23
copy. The workspace copy read in this strand is the OLDER
version: `grep -c pointer` on the workspace file returns 0
(verified Dec 4, 2026). Do not treat the workspace copy as
current; the round23 copy's §2 pointer was not available here,
and no conclusion in this report depends on it.

**Blocked / not done.**

- The other agent's programs were never uploaded: no
  code-to-code cross-check of selm.py/xchk.py/atoms.py/jexc.py/
  twist04.py/lemf_j.gp/g2_iso.gp was possible anywhere in
  this strand. All cross-checks are reimplementations from
  prose, or independent computations.
- PARI/GP, Sage, Magma absent: the other agent's PARI
  `ellrank` agreements (560 ratios; 23 rows) and `ellfromeqn`
  atom checks could not be re-run; they are quoted as the
  other agent's tier-D results, not verified here.
- The §3 size lemma is unproved (§5); the torsion pull-back
  assumption is unproved (§7); the drop selector (§4.2) is
  undetermined; the Φ₂ identity is unverified (§2.2).
- Thin-family enumeration: 16/418 tested (§3.1). Forced-rule
  sample: 4/200 (§3.2). Both limited by `quartic_local`
  memory blow-up in this environment (6 GB cgroup limit,
  shared VM); larger samples need a memory-bounded
  implementation or a bigger machine.
- Genus-2 exact Igusa check over Q(r) as rational functions:
  not attempted; not needed (two exact specialisation checks
  suffice for non-isotriviality, §2.4).
- No rational-point search on the magic-square curve was run;
  no point was found or searched for. Selmer dimensions only.
- The prior report's S1 sample ratios were reconstructed from
  the xchk2 sieve definition (C prime, m,n ≤ 400, top-6
  mod-24 classes, first 6 per class); the exact 36 ratios are
  listed in the xchk3 output (appendix §11.4).

## 11. Appendix — exact outputs

### 11.1 The 16 j-functions (factored)

q1 = m⁴−2m³n+2m²n²+2mn³+n⁴,
q2 = m⁴+2m³n+2m²n²−2mn³+n⁴.

- j(E_08) = j(E_LU) =
  16·q1³·q2³ / (m⁴n⁴(m−n)⁴(m+n)⁴(m²+n²)⁴).
- j(E_0L) = 16·(m⁸+16m⁶n²−18m⁴n⁴+16m²n⁶+n⁸)³ /
  (m²n²(m−n)²(m+n)²·q1²·q2²).
- j(E_04) = 16·(m⁴+14m²n²+n⁴)³ / (m²n²(m−n)⁴(m+n)⁴).
- j(E_L4) = 256·(m⁴−m²n²+n⁴)³ / (m⁴n⁴(m−n)²(m+n)²).
- j(E′) = 256·(m²−mn+n²)³(m²+mn+n²)³ /
  (m⁴n⁴(m²+n²)²).
- j(E″) = 64·(m²−3n²)³(3m²−n²)³ /
  ((m−n)²(m+n)²(m²+n²)⁴).
- j(E1) = −4·(m¹²+2m¹⁰n²+15m⁸n⁴−36m⁶n⁶+143m⁴n⁸
  −62m²n¹⁰+n¹²)³ / (m²n⁶(m−n)²(m+n)²(m²+n²)⁴·q1²·q2²).
- j(E2) = −4·(m¹²−62m¹⁰n²+143m⁸n⁴−36m⁶n⁶+15m⁴n⁸
  +2m²n¹⁰+n¹²)³ / (m⁶n²(m−n)²(m+n)²(m²+n²)⁴·q1²·q2²).
- j(Eτ1) = −16·(m¹²−14m¹⁰n²−64m⁹n³−49m⁸n⁴+64m⁷n⁵
  +188m⁶n⁶+64m⁵n⁷−49m⁴n⁸−64m³n⁹−14m²n¹⁰+n¹²)³ /
  (m²n²(m−n)²(m+n)⁶(m²+n²)⁴·q1²·q2²).
- j(Eτ2) = −16·(m¹²−14m¹⁰n²+64m⁹n³−49m⁸n⁴−64m⁷n⁵
  +188m⁶n⁶−64m⁵n⁷−49m⁴n⁸+64m³n⁹−14m²n¹⁰+n¹²)³ /
  (m²n²(m−n)⁶(m+n)²(m²+n²)⁴·q1²·q2²).
- j(E(08LU)) = −4·(m⁸−8m⁷n+8m⁵n³+14m⁴n⁴+8m³n⁵−8mn⁷
  +n⁸)³·(m⁸+8m⁷n−8m⁵n³+14m⁴n⁴−8m³n⁵+8mn⁷+n⁸)³ /
  (m²n²(m−n)⁴(m+n)⁴(m²+n²)²·q1⁴·q2⁴).
- j(Ea) [my convention: (u−2)-quotient; Part 2's Eb] =
  16·(m¹⁶+4m¹⁴n²+36m¹²n⁴−4m¹⁰n⁶+182m⁸n⁸−4m⁶n¹⁰
  +36m⁴n¹²+4m²n¹⁴+n¹⁶)³ /
  (m⁴n⁴(m−n)⁴(m+n)⁴(m²+n²)⁸·q1²·q2²).
- j(Eb) [my convention: (u+2)-quotient; Part 2's Ea] =
  (m⁸−4m⁶n²+14m⁴n⁴+4m²n⁶+n⁸)³·(m⁸+4m⁶n²+14m⁴n⁴
  −4m²n⁶+n⁸)³ / (m⁸n⁸(m−n)⁴(m+n)⁴(m²+n²)⁴·q1²·q2²).
- j(E(LU04)) = 64·(3m⁸−16m⁶n²+10m⁴n⁴−16m²n⁶
  +3n⁸)³ / ((m−n)⁴(m+n)⁴·q1²·q2²).
- j(E(08L4)) = −4·(m⁸−50m⁴n⁴+n⁸)³ / (m⁴n⁴·q1²·q2²).

### 11.2 Genus-2 models (from the quotient recipe)

- A₂: y² = F₀·F_L·F₄ (sextic in t; F₀, F_L, F₄ as in §2.1).
- B(LU04): y² = x·g_LU04(x), g_LU04 factored over Q(m,n)
  (from strand1_b output; the quartic factorisation in t
  is recorded in /tmp/strand1/strand1_b_out.txt).
- B(08L4): y² = X·G_08L4(X) (quintic; G from the τ-transform
  of F₀·F₈·F_L·F₄).
- B(all): y² = g_all(x) (quintic; g_all factored over Q(m,n)
  in /tmp/strand1/strand1_b_out.txt).

### 11.3 Exact Igusa ratios (specialisations)

Absolute invariants I₂⁵/I₁₀ and I₄⁵/I₁₀², exact rationals,
from binary-sextic transvectants (see §2.4 for validation).
Both ratios differ between (7,3) and (11,4) for every class.

- A₂ (7,3): I₂⁵/I₁₀ =
  −14528424948702317530929047902028795417198592/165787815548527445;
  I₄⁵/I₁₀² =
  3801080923127008494578991149771689459589491516419693670142295449949146236983314987931765533835264/268414060394067953603981522638945556640625.
- A₂ (11,4): I₂⁵/I₁₀ =
  −6727630507493762451798997194934586594720561006722940928/74234231412257707068171738845;
  I₄⁵/I₁₀² =
  886241584606138310881798826626903866403587143366284011725546714084778735779956050511672189145420676094086092910948777984/53815635872740516464984416555559617886059011788582831386962890625.
- B(LU04) (7,3): I₂⁵/I₁₀ =
  −2212420685407867434099135965080619649453412335970292858880/396172253794111368721;
  I₄⁵/I₁₀² =
  −677319337368854898221770450764012308105311638123049705371932954882188359078930281406438785974859663367611514619488491299405824/61309552607931949136264633889820319209312890625.
- B(LU04) (11,4): I₂⁵/I₁₀ =
  −29495716060834758824148845931300054207486341456469347077821062102658862080/492678150435062211300934367327521;
  I₄⁵/I₁₀² =
  −31060951644446820365107220447168118910710745618553201789891613565639555631283835811977966749138360610618954975047519154095607481718925611847565224968192/5641523991029449015537285488253263248145684932633104387673383984375.
- B(08L4) (7,3): I₂⁵/I₁₀ =
  −37911619108528938615079813447876242362792309090641892081664/2845460262781869005;
  I₄⁵/I₁₀² =
  −14086664756876906819906568863838268978628126963661726912378104247147337145819842923550999471123809345764584869341563843510272/4704515386928776312188837426939208984375.
- B(08L4) (11,4): I₂⁵/I₁₀ =
  −2014228368081127478775454275078418217182030468907937008326812557598340939776/27647262783416301110859499129609205;
  I₄⁵/I₁₀² =
  −12440393550521184758739569551452053327102090760136829656767502709540067748526461066030113762108542251206718075237864439454625931334247544623732066506994769284483252224/7464561908352305444401836733115564320757563091496426572022812702461181640625.
- B(all) (7,3): I₂⁵/I₁₀ =
  −20361923546746334211099649457143406269394249340067799448159759183642624/1168118716876155277522448466125;
  I₄⁵/I₁₀² =
  −516725455209707007434309559057748831682641935585716621526410617764520973589841173343155415094647704724704927889953584265827472367164123747834893697024/13325208366371048948827542941236793763524427568421535864410400390625.
- B(all) (11,4): I₂⁵/I₁₀ =
  −9503612896454563480816732447529673703449786837483586324695153929883959930767964465467747286016/6477839242593748255262632774021222560828446925125;
  I₄⁵/I₁₀² =
  −385204214998166184178678620807328048441113090176819712038307220826227562336896259556377547452197951274108969424170324964670522865869123705478004673965398151646646722437836877357712605432873222144/409789074735229941991905939357494216975891479237158666980958366396023586165399276833486985901031494140625.

### 11.4 S1 ratios and xchk3 output

S1 sieve: m,n ≤ 400, gcd 1, C = m²+n² prime; top-6 mod-24
classes by size; first 6 per class. Classes and S/matrix
values (identical on both bounds, all 36 rows): (10,1):
(10,1), (130,1), (250,1), (58,25), (82,25), (178,25) →
[3,4,3,4,4,2]; (11,6): (11,6), (59,6), (155,6), (179,6),
(395,6), (83,30) → [2,3,4,3,3,3]; (7,6): (31,6), (55,6),
(79,6), (175,6), (271,6), (319,6) → [2,4,3,3,3,4]; (16,1):
(16,1), (40,1), (160,1), (184,1), (256,1), (280,1) →
[3,4,3,5,4,6]; (6,5): (6,5), (102,5), (126,5), (198,5),
(294,5), (318,5) → [4,4,5,3,3,3]; (7,2): (7,2), (103,2),
(31,26), (55,26), (79,26), (199,26) → [2,3,3,4,2,2].
Convention rows: (703,244) E_08 S = 4, E_LU S = 3;
(3248,2295) E_08 S = 5, E_LU S = 6. Hard rows, matrix dim:
(11165,7548) = 6, (13899,1180) = 3. Random sample (seed
20261204): 60 rows, 1 diff — (1609,334) S = 4, matrix = 2.
Full outputs: /tmp/strand1/strand1_xchk2_out.txt (59 rows),
/tmp/strand1/strand1_xchk3_log.txt (row 60, S1, convention,
hard rows).
