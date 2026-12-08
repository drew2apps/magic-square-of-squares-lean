> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push2_joint.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 72c8e6512b77c0db…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# Push 2, prompt 1: the two-fibration joint descent (Conjecture J)

Written with Claude (an AI model). Tier D: nothing here has been read by a person. No novelty claimed. Nothing sent,
pushed or committed. Work folder: `<workspace>/next/push2/joint/`. Times UTC, appended as work proceeds.

## VERDICT (provisional, 03:00; see the end for the final one)
**J is refuted (computer-found counterexample, every prime certified).** Smallest (by max(r, p)): tau = 10 + 7i,
sigma = 468 + 379i (and the swapped pair): g = core G1 = 89, g' = core G2 = 17, neither fibre in T'. The pair passes
c1 and c2 (all 30 Legendre symbols = +1, listed below). No violation for r, p <= 400; 2 for r, p <= 500, 56 for
r, p <= 1000 (ordered pairs). In every violation both fibres have B NOT forced by the bad primes (g' in K_B(tau), g in
K_B(sigma), both non-trivial), which is the only way J can fail.

## 02:50 Start
Read the brief, push_lawAB.md (all), review_closure.md (findings 1-7), IDEAS.md, lawcrit.py, scratch/joint.py,
joint_cfg.py.

## 02:55 Step 1: the joint test re-derived; normalisation
- Roles (from the gcd form and the swap): at a W-point with normalised tau, sigma,
  e_tau = core G1 = f_sigma =: g, f_tau = core G2 = e_sigma =: g', and e_tau / core|ab_tau| = core(|ab_tau|/G1) =: h,
  e_sigma / core|ab_sigma| = core(|ab_sigma|/G2) =: h'. Proposition L then says: h in K_A(tau), g' in K_B(tau),
  h' in K_A(sigma), g in K_B(sigma), where K_A(x) = {classes supported on primes of ab(x) with (c/p) = 1 at the primes
  p = 1 mod 4 of s1 s2 N W(x)} and K_B(x) = {classes supported on primes +-1 mod 8 of s1 s2(x) with (c/p) = 1 at the
  primes p = 1 mod 4 of ab N W(x)}. So **pass <=> h in K_A(tau), g in K_B(sigma), g' in K_B(tau), h' in K_A(sigma)**
  (c1 = first two, c2 = last two). This is exactly what scratch/joint.py tests (its okB support check is automatic:
  g | ab_tau, whose primes are +-1 mod 8 since a^2 + b^2 = 2N^2). The test is swap-symmetric: G1(sigma, tau) =
  G2(tau, sigma), so c1(sigma, tau) = c2(tau, sigma).
- Conditions at p = 2 and p = 3 mod 4 are automatic (h, g, g', h' are products of primes +-1 mod 8, so = +-1 mod 8;
  at p = 3 mod 4 a unit is +- a square), so only p = 1 mod 4 appears.
- Normalisation (necessity of the test for every non-degenerate W-point). The data of a fibre (|ab|, |s1 s2|, N, W,
  the forms) depend only on the primitive projective point (s1 : s2) up to (s1, s2) -> (+-s1, +-s2), (+-s2, +-s1):
  i tau, conj tau, (1+i) tau, i conj(tau) (r <-> s) act this way, and scaling (s1, s2) by 2 (the (1+i) case) multiplies
  every N(Zj) by 4. Under s2 -> -s2 (a <-> b): Z1 <-> Z2, Z3 -> conj Z3, Z4 -> conj Z4. Under (s1, s2) -> (s2, s1)
  (b -> -b, tau^2 -> i conj tau^2): Z1 -> conj Z1, Z2 -> -conj Z2, Z3 -> i conj Z4, Z4 -> i conj Z3. Point maps:
  x -> 1/x: Z1 -> i conj Z2, Z2 -> i conj Z1, Z3 -> conj Z3, Z4 -> -conj Z4; x -> -x: Z1 -> conj Z1, Z2 -> conj Z2,
  Z3 <-> Z4. In every case Z1 Z2 and Z3 Z4 go to +-(conj of) themselves, and kappa(+-conj z) = kappa(z) in
  Q*/(+-Q*^2), so e = kappa(Z1 Z2) and f = kappa(Z3 Z4) are invariant, and
  so are gcd(|ab|, |t1 t2|), gcd(|s1 s2|, |t1^2 - t2^2|). A W-point with sigma = (1+i) sigma' has (t1 : t2) =
  (-t2' : t1') with sigma' normalised: same gcds. Hence the test applied to the normalised pair is necessary for every
  non-degenerate W-point, given Proposition L for normalised tau (r > s > 0, r - s odd, gcd 1; non-special excludes
  s = 0 and r = s).
- Checks: own brute force (`joint/brute.py`, independent of joint.py except for the definition): r, p <= 64:
  717,409 pairs, 12,098 pass one side, 82 pass both (74 / 4 / 4); r, p <= 100: 4,161,600 pairs, 57,227 one side,
  335 both (311 / 12 / 12): identical to IDEAS.md. Fibre data: own PARI factorisations (every prime certified with
  isprime) agree with push_lawAB's crit_*_nolaw5.json on all 18,281 fibres r <= 300 and on 400 random fibres with
  300 < r <= 1000 (`joint/verify_fib.py`, 0 mismatches); the json is used for 300 < r <= 1000.

## 03:00 Step 2: all passing pairs with r, p <= 1000 (202,861 fibres per side, 4.1e10 ordered pairs)
Complete candidate generation (`joint/jenum.py`): g = g' = 1 needs tau, sigma in T'; g != 1 needs g in K_B(sigma)\{1}
and core|ab_tau| * g in K_A(tau) (hash on the non-zero elements of K_B); symmetric for g = 1, g' != 1. Every
candidate is re-checked with the definition (`joint/jtest.py`). Agrees with the brute force at r, p <= 100 (same 335
pairs). Run time 80 s.

| r, p <= | fibres | T' | survivors | g=g'=1 | g!=1, g'=1 | g=1, g'!=1 | **g!=1, g'!=1 (J fails)** |
|---|---|---|---|---|---|---|---|
| 100 | 2,040 | 25 | 335 | 311 | 12 | 12 | 0 |
| 150 | | | 1,975 | 1,831 | 72 | 72 | 0 |
| 200 | | | 5,140 | 4,820 | 160 | 160 | 0 |
| 300 | 18,281 | 214 | 19,830 | 18,364 | 733 | 733 | 0 |
| 400 | | | 49,910 | 46,486 | 1,712 | 1,712 | 0 |
| 500 | | | 103,049 | 96,817 | 3,115 | 3,115 | **2** |
| 600 | | | 182,017 | 171,913 | 5,045 | 5,045 | **14** |
| 700 | | | 314,697 | 298,049 | 8,312 | 8,312 | **24** |
| 850 | | | 652,263 | 618,103 | 17,064 | 17,064 | **32** |
| 1000 | 202,861 | 1,629 | 1,105,475 | 1,048,207 | 28,606 | 28,606 | **56** |

(survivor list: `joint/enum_1000.json`.)

**Smallest counterexample** (`joint/cex.py 10 7 468 379`, all primes certified by isprime):
- tau = 10 + 7i: s1 = 51, s2 = 140, |ab| = 16999 = 89 * 191, s1 s2 = 2^2 3 5 7 17, N = 149, W = 13 * 1657 * 443953 *
  19241437. cA = {5, 13, 17, 149, 1657, 443953, 19241437}, cB = {13, 89, 149, 1657, 443953, 19241437}, uB = {7, 17};
  K_A = {1, 191}, K_B = {1, 17}; not in T'.
- sigma = 468 + 379i: s1 = 75383, s2 = 354744, |ab| = 17 * 463 * 929 * 16433, s1 s2 = 2^3 3^2 7 11^2 13 89 379,
  N = 5 * 72533, W = 1692337 * 31458061 * 345617857460917 * 14019464367620449; K_A = {1, 463*929*16433},
  K_B = {1, 89}; not in T'.
- G1 = gcd(|ab_tau|, |s1 s2_sigma|) = 89, G2 = gcd(|s1 s2_tau|, |ab_sigma|) = 17: g = 89, h = 191, g' = 17,
  h' = 463 * 929 * 16433 = 7068276991. Every symbol is +1: (191/p) for p in cA(tau); (89/p) for p in cB(sigma) =
  {5, 17, 929, 16433, 72533, 1692337, 31458061, 345617857460917, 14019464367620449}; (17/p) for p in cB(tau);
  (7068276991/p) for p in cA(sigma) = {5, 13, 89, 72533, ...}.
So on F_tau the residual class (e/e0, f) = (191, 17) (the only non-trivial element of K_A x K_B with f != 1 there)
and on F_sigma the class (463*929*16433, 89) are coupled through the gcds exactly as a W-point would require.
Kill test: J is dead. N(tau) = 149 and N(sigma) = 5 * 72533 contain primes 5 mod 8, so the weaker statement
"J for pairs where neither N(tau) nor N(sigma) is built from primes 1 mod 8 only" is dead too.

### The 56 violations (28 unordered pairs, 35 distinct fibres), r, p <= 1000
(`joint/violprops.py` -> `joint/violprops.txt`, with N, where 5 divides, |K_A|, |K_B|, T' for each side.)
Unordered pairs {tau, sigma} with (g, g') for the first-named as tau:
(10,7)-(468,379) (89, 17); (25,8)-(552,91) (161, 17); (25,8)-(871,368) (161, 17); (36,35)-(967,936) (31, 497);
(75,38)-(983,944) (41, 113); (76,51)-(552,91) (161, 17); (76,51)-(871,368) (161, 17); (182,75)-(638,439) (199, 7);
(204,5)-(869,258) (161, 3383); (417,26)-(910,589) (217, 391); (439,110)-(533,2) (41, 329); (468,379)-(646,331)
(17, 89); (468,379)-(825,314) (17, 89); (469,158)-(584,389) (73, 79); (474,67)-(584,389) (7, 79); (512,493)-(552,91)
(161, 17); (512,493)-(871,368) (161, 17); (533,2)-(866,705) (329, 41); (552,91)-(748,733) (17, 161); (552,91)-(789,340)
(17, 161); (552,91)-(983,68) (17, 161); (569,522)-(611,434) (7, 569); (572,133)-(622,191) (191, 7); (619,242)-(774,115)
(23, 41); (625,208)-(638,439) (87361, 7); (748,733)-(871,368) (161, 17); (789,340)-(871,368) (161, 17);
(871,368)-(983,68) (17, 161).
Two of the fibres involved are in T' ((584,389), (625,208)) but the pair is still case (c) (g, g' both != 1).
Growth: 0 (r, p <= 400), 2 (500), 14 (600), 24 (700), 32 (850), 56 (1000) ordered pairs; all survivors grow about
like R^3.4 between 500 and 1000, case (c) faster. So the violations are not a small-height accident that thins out.

## 03:05 Do good primes or other local conditions remove the violations?
- **Good primes (per fibre, push_lawAB's goodimg.py, read-only):** all 56 violations are killed on BOTH fibres by a
  good prime in {17, 29, 37} (`joint/goodjoint.py ... viol`). A random sample of 1,500 of the 1,105,475 survivors:
  all killed by good primes < 600 (`joint/goodjoint_sample1500.txt`). This is forced: push_lawAB's extra_*.json
  show that on every fibre with r <= 1000 the good primes leave only the degenerate pair class (30,770 fibres with
  extra classes, all present, 0 with a surviving class; checked here), and a passing pair whose two fibres both carry
  only the degenerate class needs h = g = 1, i.e. |ab_tau| a square, impossible. So **with good primes no pair with
  r, p <= 1000 survives** -- which adds nothing beyond push_lawAB's per-fibre theorem and NOTE.md's search
  (review_closure finding 2). Good primes act through tau mod p; they give no uniform statement.
- **Theorem C's law at 5** (side check only, not used anywhere): adding (x/5) = 1 on the B-side when 5 || s1 s2,
  20 of the 56 ordered violations survive. Not a rescue.
- **Cross conditions at the primes of the partner's N** (a W-point has (t1 t2 / p), (t1^2 - t2^2 / p) != -1 for
  p | N(tau), from N(Z3) = t1 t2 tau''^4, N(Z1) = 2 iota s1^2 (t1^2 - t2^2) mod p and (2 iota / p) = 1; symmetric
  at p | N(sigma)): 4 of 56 violations survive ((512,493)-(552,91), (552,91)-(789,340) and swaps), and 3.7% / 5.0% of
  random case-(a,b) survivors (`joint/crossN.py`). Not structural: it cuts all configurations alike.
- **Full local solvability of the pair** (N(Z1..Z4) squares in Q_p for p = 2 and every bad prime of tau and sigma,
  `joint/locw.py`): kills all 56 (mostly at p = 5) but also 3,000 of 3,000 random survivors, so it carries no
  information about J (it is close to "the pair is on W").
- Before the coupling (Prop. L applied to each fibre separately, closing step [A'(tau) & B(sigma)] or [B(tau) &
  A'(sigma)]) the unsettled pairs with r, p <= 1000 are those with (tau in T' or sigma in T_B) and (sigma in T' or tau
  in T_B), T_B := {K_B != 1}: 420,864,722 pairs (1.02% of 4.1e10; |T'| = 1,629, |T_B| = 16,111, |T' & T_B| = 428).
  The coupling through G1, G2 cuts this to 1,105,475 (factor ~380), but not to types (a), (b) only.

## 03:10 Shape and size of T'
T' = {tau : every prime of N(tau) is 1 mod 8, and (r s (r^2 - s^2) / p) = 1 for every prime p of W(tau)} (the
conditions at p | s1 s2 are automatic: ab = s1^2 or -s2^2 mod p; at p | N, (ab/p) = (2/p); at p | W, (ab/p) =
(r s (r^2 - s^2)/p), push_lawAB 02:20). Checked against the definition on all 202,861 fibres r <= 1000: 0 mismatches
(`joint/tprime.py`). Counts: |T'| = 1,629 of 202,861 (0.80%); 39,283 fibres have every prime of N = 1 mod 8, of which
4.1% pass the W-condition. By hundreds of r: 1.23, 1.36, 1.05, 0.89, 0.83, 0.72, 0.79, 0.80, 0.76, 0.68 %: slowly
decreasing, consistent with density zero (the N-condition alone is a Landau-type condition, ~ (log)^(-1/2)), not
proved here.
The weaker observation of IDEAS.md ("every passing pair has tau or sigma in T'") also fails: 50 of the 56 ordered
case-(c) pairs have neither fibre in T' (smallest again 10+7i, 468+379i); every other survivor has one in T'.

## 03:15 Step 3: hand analysis (J cannot be proved: it is false); what is true
All statements below: hand proofs by an AI model, not read by a person (Tier D); numerical checks as stated.

**What the joint test is, abstractly.** Passing = four memberships h in K_A(tau), g in K_B(sigma), g' in K_B(tau),
h' in K_A(sigma), with g h = core|ab_tau| and g' h' = core|ab_sigma| (classes). If g = 1 the first is tau in T'; if
g' = 1 the last is sigma in T'. So J <=> "no passing pair has g != 1 and g' != 1" (the part "g = 1 and tau in T'" is
automatic), and a violation needs g in K_B(sigma)\{1} AND g' in K_B(tau)\{1}: both fibres outside the 92% where B is
forced by the bad primes. Nothing in Proposition L links K_B(tau) to K_B(sigma) beyond the gcds, and the
counterexample shows the remaining Legendre conditions are simultaneously satisfiable.

**What reciprocity adds (the only global relation among the conditions).** Products of the conditions over the primes
of N and of W are Jacobi symbols: for q | ab, (q/N) = 1 iff q = +-1 mod 16 and (q/W) = 1; for q = +-1 mod 8 dividing
s1 s2, (q/N) = (q/W) = 1 (push_lawAB 02:30; re-checked here on 4,000 random fibres: 15,075 / (subset of 25,381) /
40,456 cases, 0 failures, `joint/parity.py`). So the B-side products are automatic and the A-side products give one
parity condition: **for every passing pair, the number of primes of h (and of h') that are +-7 mod 16 is even**
(checked on the 56 violations + 20,000 random survivors, 0 failures). Beyond that parity the conditions are
independent Legendre symbols at distinct primes (N, W, s1 s2, ab of both fibres), so a reciprocity proof of J was not
possible; the case analysis requested in the brief ends in the counterexample of 03:00. The "precise extra condition"
is the definition of case (c) itself; no simpler sufficient condition was found that holds at W-points: N with a
prime 5 mod 8 (fails, 10+7i), the law at 5 (20/56 survive), cross conditions at the partner's N (4/56 survive).
Exact, but useless for the problem: J holds for every pair in which K_B(tau) = 1 or K_B(sigma) = 1.

**LaTeX-ready text.**
```latex
\paragraph{Setting.} $\mathcal T$ is the set of $\tau=r+is$ with $r>s>0$, $\gcd(r,s)=1$, $r\not\equiv s\pmod 2$.
For $\tau\in\mathcal T$: $\tau^2=s_1+is_2$, $a=s_1+s_2$, $b=s_1-s_2$, $N=r^2+s^2$, $W=s_1^8+14s_1^4s_2^4+s_2^8$,
$c_0(\tau)=\operatorname{core}|ab|$. Classes are elements of $\mathbb Q^\times/\pm\mathbb Q^{\times2}$, written as
squarefree positive integers. Put
\[K_A(\tau)=\{c\mid ab:\ (\tfrac cp)=1\ \text{for all primes } p\mid s_1s_2NW,\ p\equiv1\ (4)\},\]
\[K_B(\tau)=\{c\mid s_1s_2:\ q\mid c\Rightarrow q\equiv\pm1\ (8),\ (\tfrac cp)=1\ \text{for all primes } p\mid abNW,\
p\equiv1\ (4)\},\]
$T'=\{\tau: c_0(\tau)\in K_A(\tau)\}$ and $T_B=\{\tau: K_B(\tau)\neq\{1\}\}$. For a rational point of $F_\tau$ let
$e=\kappa(Z_1Z_2)$, $f=\kappa(Z_3Z_4)$.

\begin{lemma}[joint trichotomy]
Assume Proposition L. Let $(\tau,\sigma)$ be a rational point of $W$ with $\tau,\sigma$ non-special, both
normalised into $\mathcal T$ by units, conjugation and the factor $1+i$. Put $g=e_\tau$ and $g'=f_\tau$. Then
$g=f_\sigma$, $g'=e_\sigma$, and
\[g\,c_0(\tau)\in K_A(\tau),\qquad g\in K_B(\sigma),\qquad g'\in K_B(\tau),\qquad g'\,c_0(\sigma)\in K_A(\sigma).\]
Hence exactly one of the following holds: (a) $g=1$ and $\tau\in T'$; (b) $g\neq1$, $g'=1$ and $\sigma\in T'$;
(c) $g\in K_B(\sigma)\setminus\{1\}$ and $g'\in K_B(\tau)\setminus\{1\}$, so $\tau,\sigma\in T_B$.
With $(t_1,t_2)$ and $(s_1,s_2)$ primitive, $g=\operatorname{core}\gcd(s_1^2-s_2^2,t_1t_2)$ and
$g'=\operatorname{core}\gcd(s_1s_2,t_1^2-t_2^2)$ (gcd form; used only to compute $g,g'$).
\end{lemma}
\begin{proof}
The swap $\tau\leftrightarrow\sigma$ preserves $W$ and sends $Z_1,Z_2,Z_3,Z_4$ of $\tau$ at $(t_1:t_2)$ to
$Z_3,Z_4,Z_1,Z_2$ of $\sigma$ at $(s_1:s_2)$; so $(s_1:s_2)\in F_\sigma(\mathbb Q)$ and $e_\tau=f_\sigma$,
$f_\tau=e_\sigma$. The normalising symmetries ($s_2\mapsto-s_2$, $(s_1,s_2)\mapsto(s_2,s_1)$, $t\mapsto-t$,
$t\mapsto1/t$, scaling) send $Z_1Z_2$ and $Z_3Z_4$ to $\pm$ themselves or $\pm$ their conjugates, and
$\kappa(\pm\bar z)=\kappa(z)$, so the classes are unchanged. Proposition L at $(t_1:t_2)\in F_\tau(\mathbb Q)$ gives
$e_\tau/c_0(\tau)\in K_A(\tau)$ and $f_\tau\in K_B(\tau)$; at $(s_1:s_2)\in F_\sigma(\mathbb Q)$ it gives
$e_\sigma/c_0(\sigma)\in K_A(\sigma)$ and $f_\sigma\in K_B(\sigma)$. (The conditions at $2$ and at $p\equiv3\ (4)$
hold automatically, the classes being products of primes $\equiv\pm1\ (8)$.) If $g=1$ the first membership reads
$c_0(\tau)\in K_A(\tau)$, i.e.\ $\tau\in T'$; likewise for $g'$.
\end{proof}

\begin{theorem}[reduction, conditional]
Assume the corner law (at one edge ratio) and Proposition L. Suppose
(H1) for every $\tau\in T'$ no rational point of $F_\tau$ has $e=1$; and
(H2) no rational point of $W$ is of type (c) of the Lemma; (H2) holds in particular if every rational point of
$F_\tau$ has $f=1$ for every $\tau\in T_B$.
Then every $3\times3$ magic square of squares is degenerate.
\end{theorem}
\begin{proof}
By the corner law a non-degenerate square gives a rational point $(\tau,\sigma)$ of $W$ with $\tau,\sigma$
non-special. Type (a) contradicts (H1) at $\tau$, type (b) at $\sigma$, type (c) contradicts (H2).
\end{proof}

\begin{remark}
Conversely, if $W$ has only degenerate points then (H1) and (H2) hold (a degenerate point has $e=c_0\neq1$, $f=1$),
so the theorem is an equivalence; its content is the localisation of a hypothetical point to the types (a)-(c),
which is visible in the bad-prime data of the two fibres. Conjecture J asserted that type (c) is excluded by these
data alone, which would have removed (H2). It is false:
\end{remark}

\begin{proposition}[computer-assisted]
For $\tau=10+7i$, $\sigma=468+379i$ one has $\gcd(s_1^2-s_2^2,t_1t_2)=89$, $\gcd(s_1s_2,t_1^2-t_2^2)=17$, and
$191\in K_A(\tau)$, $89\in K_B(\sigma)$, $17\in K_B(\tau)$, $463\cdot929\cdot16433\in K_A(\sigma)$: the local
conditions of type (c) are satisfied with $g=89$, $g'=17$. Among the ordered pairs with $r,p\le1000$, exactly 56
satisfy them; none with $r,p\le400$.
\end{proposition}

\begin{lemma}[reciprocity]
If $c\,c_0(\tau)\in K_A(\tau)$ then the number of prime factors of $c\,c_0(\tau)$ that are $\equiv\pm7\pmod{16}$
is even. (Product of the conditions at the primes of $N$; $(q/N)=1$ iff $q\equiv\pm1\ (16)$ for $q\mid ab$.)
This is the only relation that Jacobi reciprocity imposes among the conditions defining $K_A$, $K_B$ through $N$
and $W$.
\end{lemma}
```
(Status: the trichotomy and the reduction are formal consequences of Proposition L and the swap; the "only relation"
sentence is an observation about the products at N and W, not a theorem about all hidden relations.)

## 03:20 Step 4: prior art (quick search; no novelty claimed)
Searched (web, 5 queries, 8 December 2026): "magic square of squares Gaussian integers fibration elliptic curves
2-descent rational points surface"; arXiv "magic square of squares" "x^4 - y^4 = z^2" Fermat descent two fibrations;
"2-descent class squarefree part of gcd ... both fibrations symmetric surface"; "descent on a surface with two genus one
fibrations swapped by an involution, Selmer classes of both fibres coupled"; "magic square of squares" congruent
numbers right triangles Fermat x^4-y^4 Robertson Bremner descent. Found:
- O. M. Cain, arXiv:1908.03236 (Gaussian-integer factorisation of the 3x3 problem; already cited in review_closure).
- A. Auel, B. Singer, "The algebraic geometry of 3-by-3 magic squares of squares", arXiv:2609.09351 (Sept 2026):
  geometry of the surface (six quadrics in P^8, automorphisms, Picard lattice, del Pezzo / K3 / Enriques projections;
  the M = 0 section splits over Q(i) into 16 curves isomorphic to y^2 = x^3 - x, with a remark connecting to
  Robertson's congruent-number formulation). The abstract does not mention fibre-wise 2-descent or a Fermat closing
  step; the full text was not read here.
- The descent-fibration method of Swinnerton-Dyer, Colliot-Thelene-Skorobogatov-Swinnerton-Dyer, Skorobogatov-
  Swinnerton-Dyer (2-descent on the fibres of a genus-one pencil, used to PROVE existence of points), Harpaz (second
  descent): the closest general framework (Selmer data of fibres varying with the base point), but nothing found on
  two fibrations exchanged by an involution with the classes coupled through gcds, used to exclude points.
- The gcd / squarefree-part description of 2-descent classes is the standard one (class of x - r_i = squarefree part
  of v^2 (x - r_i)), e.g. arXiv:2604.09328 section 6 (Euler bricks).
Nothing found that states Conjecture J or the trichotomy; given that J is false, this matters little.

## 03:25 The smallest violations, with and without Theorem C's law at 5
- The smallest violation (10+7i, 468+379i) IS removed by the law at 5 (side check, not used): 5 || s1 s2(10+7i) = 2^2 3 5 7 17
  and (g'/5) = (17/5) = -1. The 20 violations that survive the law at 5 start at max(r, p) = 533 / 552:
- **(25+8i, 552+91i)** (`joint/cex.py 25 8 552 91`): tau: s1 = 561, s2 = 400, |ab| = 7 * 23 * 31^2 (core 161), s1 s2 =
  2^4 3 5^2 11 17 (25 | s1 s2, so no law at 5), N = 13 * 53, W = 163729 * 1800529 * 155921243041; K_A = {1}, K_B = {1, 17}.
  sigma: s1 = 296423, s2 = 100464, |ab| = 17 * 11527 * 396887, s1 s2 = 2^4 3 7 13 23 461 643, N = 5 * 62597 (5 | N:
  no law at 5), W = 4963915677729099790273 * 14228254793138749310977; K_A = {1, 11527*396887}, K_B = {1, 7*23}.
  G1 = 161, G2 = 17: g = 161 = core|ab_tau| (so h = 1: law A(tau) itself holds at this configuration), g' = 17,
  h' = 11527 * 396887. All 23 symbols +1. Good primes: 29 kills it on both fibres.
- **(439+110i, 533+2i)**: N(tau) = 204821, N(sigma) = 284093 (both prime), G1 = 41, G2 = 7 * 47; also passes the law
  at 5. Good prime 17 kills it on both fibres.
So J is dead even with the law at 5 added, and even with N(tau), N(sigma) prime.
