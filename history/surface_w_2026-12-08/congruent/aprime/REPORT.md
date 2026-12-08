> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push2_aprime.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 729ccf5e0a493235…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. This report calls them Theorems 1 and 2; in this release they are Theorems A′-1, A′-2 (surface W).

# push2_aprime: A' (exclude e = 1 on F_tau, tau in T')

Written with Claude (an AI model). Tier D: no person has read this. No novelty claimed (prior-art search below).
Nothing sent, pushed or committed. Work folder `<workspace>/next/push2/aprime/` (every file labelled).
Times UTC, 8 December 2026.

## VERDICT
**A' is NOT proved on all of T', but it is reduced, by elementary uniform conditions, to a sparse residue, and it is
proved fibre by fibre on 490 of the 491 fibres of T' with r <= 500 using only the e = 1 curve S2 (no C3, C4). The one
open fibre with S2 alone is tau = 55+52i (closed with C3 + C4 at p = 101). H2 is dead as a uniform route; H1 is dead
as stated, but its first step (a 2-cover descent of S2 in sigma-coordinates, item 4) is the main new tool: it yields
the elementary necessary conditions (D1), (D2) below, which alone kill 183 of the 214 fibres of T' (r <= 300).**
1. **Correction to the brief.** The congruent-number piece of the e = 1 curve is E_m, m = s1 s2 = 2rs(r^2 - s^2)
   (twice the area of the triangle (s1, s2, N)), not E_n with n = 2 s1 s2: Jac of gamma^2 = s1^2 X^4 - s2^2 Y^4 is
   y^2 = x^3 + 4 s1^2 s2^2 x, which over Q(i) is isomorphic to E_{s1 s2} (ratio -4 = (1+i)^4) and only a quadratic
   twist (by i) of E_{2 s1 s2}. Checked by a_p on three fibres. Since m is twice a congruent number, m itself is often
   NOT congruent (rank E_m = 0 on 34.5% of all fibres r <= 80, on 70 of the 214 fibres of T' with r <= 300).
2. **Theorem 1 (uniform, short proof, below).** If E_m(Q) has rank 0 (m = 2rs(r^2-s^2) not congruent), then
   s1^2 sigma^4 - s2^2 conj(sigma)^4 = gamma^2 has NO solution with sigma in Q(i)*: e = 1 never occurs, not even on
   {Wt = square}; no use of C1, ..., C4. This covers (180,143), the one fibre of push_lawAB that needed B(tau) + p = 97.
3. **Theorem 2 (uniform, same method):** if E_P: y^2 = x(x - s1^2)(x + s2^2) and its twist by -1 both have rank 0,
   then e = 1 occurs at no non-degenerate rational point of {C2, Wt squares} (so of S2, of F_tau). 11 of 214 fibres.
4. **Descent lemma (uniform, from the gcd form):** at a rational point of S2 written as t = sigma^2 with sigma = p + iq
   primitive, Z1(sigma) = s1 sigma^2 + s2 conj(sigma)^2 and Z2(sigma) = s1 sigma^2 - s2 conj(sigma)^2 are EACH squares
   in Q(i). So S2(Q) = D(Q), D = {sigma : Z1, Z2 in Q(i)^2}, a genus-17 étale double cover of S2 (the one twist
   that can carry rational points). **Corollary (uniform, elementary):** if e = 1 at a non-degenerate rational point
   of F_tau (even of S2), then (D1) (s2/p) = 1 for every prime p = 1 mod 4 with v_p(s1) odd, and (D2) (s1/p) = 1 for
   every prime p = 1 mod 4 with v_p(s2) odd. Since s2 = 2rs = +-2r^2 mod p for p | r -+ s, and s1 = -s^2 or r^2 mod p
   for p | r, s, (D2) is automatic and (D1) says: **every prime p = 5 (mod 8) divides r^2 - s^2 to an even power.**
   Together with Proposition L of push_lawAB (every prime of N = r^2 + s^2 is 1 mod 8 on T') this is a clean
   necessary condition for e = 1. (Proof: reduce Z1 = s1 sigma^2 + s2 conj(sigma)^2 modulo a prime pi | p of Z[i];
   sigma primitive; the valuations leave the class of s2.) These conditions are NOT among push_lawAB's pair conditions
   (they concern the single classes kappa(Z1), kappa(Z2), which the pair (e, f) forgets; at p | s1 the pair condition
   for e = 1 is automatic). They are presumably implicit in the repository's five-class Selmer computations
   (`fibre_selmer.py` keeps the individual classes); what is new here is the explicit uniform statement. On T' with r <= 300 they kill
   183 of 214 fibres (equivalence with the 5 mod 8 form checked on all 214); a p-adic test of D at the other bad primes
   p = 1 mod 4 kills 4 more (`step17_Dbad.py`). Over all tau with r <= 100, r^2 - s^2 has a prime 5 mod 8 to an odd
   power on 1,161 of 2,040 fibres.
5. **What the uniform statements leave.** Proposition L (T'), (D1), Theorem 1 and Theorem 2 are all elementary to
   check; together they exclude e = 1 on every primitive tau with r <= 300 except **17 fibres** (of 18,281):
   52,5 55,52 65,48 88,65 89,80 104,29 104,95 136,65 179,104 195,56 195,148 195,172 216,65 260,197 261,260 271,260
   284,195; for 301 <= r <= 500, T' + (D1) + Theorem 1 leave 37 of 32,484 (Theorem 2 not applied there). The residual
   fibres need per-fibre local computations (next item); nothing uniform was found for them.
6. **Per fibre (computer-assisted), T' with r <= 500 (214 + 277 = 491 fibres):** S2(Q) is empty on **490 of 491**.
   r <= 300: Theorem 1 (70), Theorem 2 (11), rank-0 E12 (31), S2(F_p) empty at a good p <= 400 (101), D(F_p) empty
   at a good p < 1200 (201; e.g. (48,13): p = 29), (D1)/(D2) (183), D(Q_p) empty at another bad prime (4) (overlaps):
   213 of 214. 301 <= r <= 500 (T' from push_lawAB's crit_301_500_nolaw5.json): Theorem 1 (96), D at good primes
   (257), and (D1)/(D2) or D(Q_p) empty at a bad prime for the remaining 13: 277 of 277 (`step15_extend500.py`,
   `step17b_Dbad_list.py`). Open with S2 alone: **tau = 55+52i** (s1 = 3*107, s2 = 2^3*5*11*13, N = 17*337): D is
   locally soluble at every good prime and at the bad primes 5, 13, 17, 73, 337 (p = 2, p = 3 mod 4 and three large
   bad primes not tested); E_m and E_ab have rank 1 (Demjanenko-Manin applies, not run). With C3 + C4 it is closed at
   p = 101. So A' holds on all 491 fibres of T' with r <= 500 (r <= 300 already known from push_lawAB with the full
   fibre).
   Y_tau = S1 alone is locally soluble at every good prime on all 214 (`step11_Ylocal.py`), so Y_tau(Q) = empty is
   proved only where Theorem 1 applies (70 of 214), although no point of Y_tau was found on any tau.
7. **Kill tests.** No non-degenerate rational point on any of S0..S4 (sigma height <= 1000, 67 tau in T'; also all 331
   tau with r <= 40 at height 400): S1 = Y_tau = {(*)} itself has no point at all on every tau tested, so the smallest
   sub-system with only degenerate points is S1 (and S0t = {(t1:t2): Z1 Z2 in Q(i)^2}, genus 1, has non-torsion points,
   e.g. tau = 4+i, t = (124, 165)). **H1 dead as stated:** the Fermat-style descent of (*) alone lands on
   D0: y^2 = s1^2 U^4 - s2^2 V^4, which has non-trivial solutions whenever m is congruent; first one in T': tau = 20+7i,
   351^2*109^4 - 280^2*117^4 = (4681*351)^2. With C1, C2 (and Wt) the first descent step is item 4; it gives
   the uniform conditions (D1)/(D2) but no contradiction in general: the resulting curve D is locally soluble at every
   prime tested on (55,52), and 17 fibres with r <= 300 escape all uniform conditions found (item 5). **H2 dead as a uniform route:** on tau = 48+13i and 153+88i every one of the nine elliptic factors of
   Jac(S2) has positive rank (lower bounds from PARI ellrank) and no factor of multiplicity 2 has rank <= 1, so neither
   rank-0 quotients, Chabauty on a quotient, nor Demjanenko-Manin applies (both ARE closed by the descent of item 4, at
   p = 29 and p = 37). H3 not attempted (time; see R8).
8. Context (from the parallel agent's report, not checked here): conjecture J is refuted (tau = 10+7i,
   sigma = 468+379i), so A' on T' would not by itself finish the problem.

## Results

### R1. The e = 1 curve: genera and Jacobian splitting (Proposition 1)
Notation as in the brief; x = t1/t2, u = x^2, m = s1 s2. Over Qbar, in t-coordinates the linear forms Z1, conj Z1,
Z2, conj Z2 (one root each) and Wt (two roots) give six branch points.
| curve | definition | cover of P^1_t | genus | Jacobian over Q up to isogeny |
|---|---|---|---|---|
| S0t | Z1 Z2 in Q(i)^2 (t-coords, no Wt) | (Z/2)^2, 4 branch pts | 1 | E12 (unramified double cover of E12 = the e-Kummer cover) |
| S1 = Y_tau (= S0 in sigma-coords) | (*) and Wt square | (Z/2)^3 | 5 | E_m^2 x E12 x E_A^2 |
| X12 | C1, C2, Wt squares | (Z/2)^3 | 5 | E_ab^2 x E12 x E_A^2 |
| S2 | X12 and e = 1 | (Z/2)^4, 6 branch pts | 9 | E_ab^2 x E12 x E_A^2 x E_m^2 x E_P x E_P^- |
| F_tau | five forms | (Z/2)^5, 10 branch pts | 49 | (repository) |
with E_ab: y^2 = x(x+a^2)(x+b^2) [quotients y^2 = C1 Wt, y^2 = C2 Wt]; E12: y^2 = x(x+a^4)(x+b^4) [y^2 = C1 C2];
E_A ~ E_B: y^2 = g(u), y^2 = u g(u), g = (a^2 u + b^2)(b^2 u + a^2)(u + 1) [the KMS genus-2 curve y^2 = C1 C2 Wt,
whose Jacobian is isogenous to E_A^2: a_p equal on 5 fibres]; E_m^2 = Res_{Q(i)/Q} Jac(D), D: y^2 = s1^2 U^4 - s2^2 V^4;
E_P: y^2 = x(x - s1^2)(x + s2^2), E_P^- its twist by -1, = Res_{Q(i)/Q} of E': y^2 = Z1 conj(Z2) Wt, which under
x = iu is y^2 = (bu - a)(au + b)(u^2 - 1), a curve over Q. S2 -> X12 is unramified of degree 2 (the e = 1 twist);
the new part is E_m^2 x E_P x E_P^-. Multiplicities: E_ab 2, E_A 2, E_m 2, E12 1, E_P 1, E_P^- 1 (E_P, E_P^- are twists,
not isogenous). Checks: `step2_tprime_ranks.py` (model_check: a_p of the Jacobians of y^2 = C1 Wt, C2 Wt, C1 C2 and of
the u-model of E' against E_ab, E_ab, E12, E_P/E_P^-, all tau in T' with r <= 60: all true), 03:02 snippet (Jac D ~
E_{s1 s2}, not E_{2 s1 s2}), `step6_isog.py` (isogeny relations on 5 fibres: only E_A ~ E_B and E_P, E_P^- twists).
Torsion: E^+(Q(i)) = Z/2 x Z/2 (all 214), E'(Q(i)) = Z/4 x Z/4 (checked where used).

### R2. Theorem 1 (A' when 2*area is not congruent)
Statement and proof in LaTeX below. Proof in words: (sigma, conj sigma, gamma) is a Q(i)-point of the genus-one curve
D: y^2 = s1^2 U^4 - s2^2 V^4 with UV != 0; D has the four Q(i)-points (1:0:+-s1), (0:1:+-i s2), so D(Q(i)) is in
bijection with E^+(Q(i)), E^+ : y^2 = x^3 + 4m^2 x; rank E^+(Q(i)) = rank E^+(Q) + rank (E^+)^{(-1)}(Q) = 2 rank E_m(Q)
(E^+ is 2-isogenous to E_m over Q and (E^+)^{(-1)} = E^+); the torsion is E[2] because halving a 2-torsion point needs
+-m or 2im to be a square in Q(i), i.e. +-m a rational square, i.e. rs(r^2 - s^2) = 2 k^2, impossible (2 is not a
congruent number). So if rank E_m(Q) = 0, D(Q(i)) consists of the four listed points, all with UV = 0.
Data (`step4_Em.py`): rank E_m = 0 on 70 of the 214 fibres of T' (r <= 300; 3 undecided), on 453 of 1,314 fibres of all
tau with r <= 80 (`step8_Em_freq.py`). So Theorem 1 is not uniform on T', and T' is not special for it (its conditions
concern N and W, which do not divide the conductor of E_m).

### R3. Per-fibre table (T' to r <= 300) -- first pass (03:20); final counts in the VERDICT, item 6
Full table (214 rows: primes of N, ranks of the seven distinct factors, certificate, local primes for S3/S4/S34):
`aprime/table_Tprime_300.md`. Summary (certificates overlap):
| certificate (each proves S2(Q) empty; Cm even Y_tau(Q) empty) | fibres |
|---|---|
| Cm: rank E_m = 0 (Theorem 1) | 70 |
| C12: rank E12 = 0 and the 8 rational points of y^2 = C1 C2 all have x in {0, oo, +-1} | 31 |
| CP = Theorem 2: rank E_P = rank E_P^- = 0 (the 16 Q(i)-points of C' have x in iQ or x = +-1) | 11 (step5 found (20,7); the 10 others by Theorem 2, `step12_thm2.py`; new among them: (148,117)) |
| CL: S2 has no F_p-point at a good prime p = 1 mod 4 (p in {29, 37, ...}, all <= 400) | 101 |
| at least one | **153** |
| none (S2 locally soluble at every good prime < 1200) | **61** |
(The step5 run missed CP on (148,117) only because its point search used height <= 10^4 and the roots a/b, -b/a of
C' have larger height there; Theorem 2 makes the search unnecessary.) For the 61 (62 minus (148,117)): Demjanenko-Manin applies on 51 (a multiplicity-2 factor E_ab, E_m or E_A of rank <= 1: S2(Q) effectively
finite, not computed); on 11 it does not; on 2 of these ((48,13), (153,88)) every factor has proved positive rank.
Local obstruction with C3/C4 (`step7_local34.py`, good p < 1200): S2 + C3 + C4 fails at a good prime on all 62 (max
421); S2 + C3 alone and S2 + C4 alone on 25 (always the same prime, e.g. 53). The 62 fibres ((148,117) is now
certified by Theorem 2):
48,13 52,5 55,52 65,48 76,39 80,37 88,65 89,80 103,52 104,49 108,95 116,51 119,24 124,111 132,37 136,65 140,127 148,117
153,88 156,59 159,16 160,87 160,121 167,80 169,116 173,160 176,65 176,71 180,37 185,36 185,88 188,7 189,136 195,148
203,148 204,91 208,35 209,156 220,39 220,183 227,208 233,40 243,160 245,236 248,207 256,165 256,169 260,73 260,113
260,201 261,260 268,65 269,264 271,260 276,29 276,185 276,205 284,195 288,115 292,33 296,39 299,36.

### R3b. The 2-cover descent of S2 in sigma-coordinates (03:30)
Lemma (uses the gcd form of push_lawAB 02:10, hand proof there, Tier D). For z = x + iy in Z[i] with x^2 + y^2 a
square, kappa(z) = core(g) * 2^{[x/g even]}, g = gcd(x, y). For t primitive with C1, C2 squares: g(Z1) =
gcd(a t1, b t2) = gcd(a,t2) gcd(b,t1), g(Z2) = gcd(b,t2) gcd(a,t1) (gcd(a,b) = gcd(t1,t2) = 1); e = 1 makes the
product of these four pairwise coprime gcds a square, so each is a square; a, b odd, so kappa(Z1) = kappa(Z2) =
2^{[t1 even]}. With t = sigma^2: if p, q have opposite parity t is primitive with t1 odd; if both are odd, t = 2t' with
t'1 = 0 mod 4, and kappa(Z_j(sigma)) = 2 * 2 = 1. Hence Z1(sigma), Z2(sigma) in Q(i)^2 at every point of S2(Q).
(The same statement in t-coordinates is meaningless: Z_j(t) has odd degree in t; a first attempt that tested it in
t-coordinates (`step13_cover_descent.py`) was wrong and is marked INVALID; its output was not used.)
Local test (`step13b_cover_descent_sigma.py`): at a good p = 1 mod 4, D has an F_p-point iff some sigma in P^1(F_p)
makes the four components Z1p, Z1m, Z2p, Z2m (quadratic forms in sigma) squares (at a simple zero of one, the other
three). The same code with the pair characters of S2 reproduces the step5 t-model result on all 214 fibres (same first
prime or none on 214 of 214). Result: D(F_p) empty at a good p < 1200 on 201 of 214 fibres (first prime: 29 on 90,
37 on 55, 53 on 13, 61 on 29, 101 on 5, 109 on 3, 157 on 3, 173 on 2, 197 on 1); with the other certificates of R3,
208 of 214 (open then: 55,52 89,80 160,87 220,183 248,207 269,264); adding (D1)/(D2) and the bad-prime test of D
(03:35) leaves only (55,52) (VERDICT, item 6).

### R4. Points found on S0..S4
| system | tau tested | search | non-degenerate points |
|---|---|---|---|
| S0t (t-coords, Z1 Z2 in Q(i)^2), genus 1 | 67 in T' (r <= 150); 331 all tau r <= 40 | coprime |t| <= 600 / 200 | only t1 = +-t2 on T'; tau = 4+i: t = (124, +-165), (165, -124) (Wt not a square) |
| S1 = Y_tau = S0 (sigma-coords), genus 5 | same | 0 <= q <= p <= 1000 / 400 | **none** (no point at all) |
| X12 = {C1, C2, Wt}, genus 5 | same | same | none (only sigma = 1, 1+i) |
| S2, S3, S4 | same | same | none |
(`step3_search.py`, outputs `step3_search_H1000.jsonl`, `step3_search_all_r40.jsonl`.) The search does not
discriminate S1..S4: X12 itself has no non-degenerate point at this height.

### R5. LaTeX-ready statements
```latex
\paragraph{Setting.} $\tau=r+is$, $\gcd(r,s)=1$, $r\not\equiv s\ (2)$, $\tau^2=s_1+is_2$, $s_1s_2(s_1^2-s_2^2)\ne0$,
$a=s_1+s_2$, $b=s_1-s_2$, $m=s_1s_2=2rs(r^2-s^2)$, $E_m:\ y^2=x^3-m^2x$. For $\sigma=p+iq\in\mathbb Q(i)^\times$ put
$Z_1Z_2=s_1^2\sigma^4-s_2^2\bar\sigma^4$; the class $e=1$ at the point $\sigma^2=t_1+it_2$ of $F_\tau$ means
$Z_1Z_2\in\mathbb Q(i)^{\times2}$.

\begin{theorem}\label{thm:Aprime-noncongruent}
If $E_m(\mathbb Q)$ has rank $0$ (equivalently, $2rs(r^2-s^2)$ is not a congruent number), then the equation
$s_1^2\sigma^4-s_2^2\bar\sigma^4=\gamma^2$ has no solution with $\sigma\in\mathbb Q(i)^\times$, $\gamma\in\mathbb Q(i)$.
In particular the class $e=1$ occurs at no rational point of $F_\tau$ with $t_1t_2\neq0$ (nor at any point with
$t_1t_2=0$, where $e=|ab|$ is not a square by Fermat).
\end{theorem}
\begin{proof}
Let $D:\ y^2=s_1^2U^4-s_2^2V^4$ (a smooth genus-one curve over $\mathbb Q$ in weighted projective space). A solution
gives the point $(U:V:y)=(\sigma:\bar\sigma:\gamma)\in D(\mathbb Q(i))$ with $UV\ne0$. $D$ has the rational point
$(1:0:s_1)$, so $D\cong E^+:=\operatorname{Jac}(D):\ y^2=x^3+4m^2x$ over $\mathbb Q$. The curve $E^+$ is
$2$-isogenous over $\mathbb Q$ to $y^2=x^3-16m^2x\cong E_m$, and its quadratic twist by $-1$ is isomorphic to itself,
so $\operatorname{rank}E^+(\mathbb Q(i))=\operatorname{rank}E^+(\mathbb Q)+\operatorname{rank}E^{+,(-1)}(\mathbb Q)
=2\operatorname{rank}E_m(\mathbb Q)=0$. Over $\mathbb Q(i)$, $E^+[2]=\{O,(0,0),(\pm2im,0)\}$. A $2$-torsion point
$(e_1,0)$ is in $2E^+(\mathbb Q(i))$ iff $e_1-e_2$ and $e_1-e_3$ are squares; this requires $\pm m$ or $\pm2im$ to be
a square in $\mathbb Q(i)$, hence $\pm m$ or $\pm 2m$ to be a rational square ($2i=(1+i)^2$), i.e. the triangle
$(r^2-s^2,2rs,r^2+s^2)$ to have area $rs(r^2-s^2)$ equal to $2k^2$ or $k^2$, which is impossible since $1$ and $2$ are
not congruent numbers. Points of odd order would give odd torsion on $E^+(\mathbb Q)$ or on its twist by $-1$,
and $y^2=x^3+Dx$ has none. Hence $|D(\mathbb Q(i))|=|E^+(\mathbb Q(i))|=4$, and $D(\mathbb Q(i))=
\{(1:0:\pm s_1),(0:1:\pm is_2)\}$, all with $UV=0$: a contradiction.
\end{proof}

\begin{theorem}\label{thm:Aprime-EP}
Let $E_P:\ y^2=x(x-s_1^2)(x+s_2^2)$ and $E_P^{(-1)}:\ y^2=x(x+s_1^2)(x-s_2^2)$. If both have rank $0$ over
$\mathbb Q$, then there is no $(t_1:t_2)\in\mathbb P^1(\mathbb Q)$ with $t_1t_2\neq0$ such that $C_2$ and $W_t$ are
squares and $Z_1Z_2\in\mathbb Q(i)^{\times2}$; in particular $e=1$ occurs at no non-degenerate rational point of $F_\tau$.
\end{theorem}
\begin{proof}
At such a point $Z_1\bar Z_2=Z_1Z_2\cdot\bar Z_2^{\,2}/C_2\in\mathbb Q(i)^{\times2}$, so $x=t_1/t_2$ gives a
$\mathbb Q(i)$-point of $C':\ y^2=(Z_1\bar Z_2W_t)(x,1)=\big(ab(x^2+1)-4is_1s_2x\big)(x^2+1)$. With $x=iu$,
$C'\cong C'_0\otimes\mathbb Q(i)$, $C'_0:\ y^2=q(u)=(bu-a)(au+b)(u^2-1)$ over $\mathbb Q$; $C'_0$ has the rational
point $u=1$, and sending $u=1$ to infinity gives $C'_0\cong E_P^{(-1)}$ (by hand: after scaling the cubic has roots
$-s_1s_2,\ bs_1,\ -as_2$, i.e. $x(x-s_1^2)(x+s_2^2)$ up to the twist by $-1$; confirmed by $a_p$).
Hence $\operatorname{rank}C'(\mathbb Q(i))=\operatorname{rank}E_P(\mathbb Q)+\operatorname{rank}E_P^{(-1)}(\mathbb Q)=0$.
The sixteen points $u\in\{\pm1,a/b,-b/a\}$ ($y=0$), $u\in\{-r/s,\,s/r\}$ ($y=\pm(r^2-s^2)(r^2+s^2)/s^2$, resp.
$/r^2$), $u\in\{\tfrac{r+s}{r-s},-\tfrac{r-s}{r+s}\}$ ($y=\pm 4irs(r^2+s^2)/(r\mp s)^2$) and $u=\mp i$ ($x=\pm1$,
$y=\pm2\bar\tau^2$, $\pm2\tau^2$) lie on $C'$ and are distinct; since $C'(\mathbb Q(i))$ is a torsion group containing
$\mathbb Z/2\times\mathbb Z/2$ and of order $\ge16$, Najman's list of torsion groups over $\mathbb Q(i)$ (Mazur's groups
and $\mathbb Z/4\times\mathbb Z/4$) gives order exactly $16$. Every one of the sixteen has $x=iu\in i\mathbb Q$ or
$x=\pm1$; $x\in i\mathbb Q$ is not a rational point with $t_1t_2\ne0$, and $x=\pm1$ gives $W_t=2t_1^2$, not a square.
\end{proof}

\begin{lemma}[descent]\label{lem:descent}
Let $\sigma=p+iq$ with $\gcd(p,q)=1$, $t_1+it_2=\sigma^2$, and suppose $C_1,C_2$ are squares and $e=1$ at $(t_1:t_2)$.
Then $Z_1(\sigma)=s_1\sigma^2+s_2\bar\sigma^2$ and $Z_2(\sigma)=s_1\sigma^2-s_2\bar\sigma^2$ are squares in
$\mathbb Q(i)$. Consequently the $e=1$ points of $F_\tau$ are rational points of the curve
$D_\tau=\{\sigma:\ Z_1(\sigma),Z_2(\sigma)\in\mathbb Q(i)^{\times2}\}$ (genus $17$), and $e=1$ is excluded on $F_\tau$
as soon as $D_\tau(\mathbb Q_p)=\emptyset$ for one prime $p$.
\end{lemma}
\begin{proof}[Proof sketch] For $z=x+iy\in\mathbb Z[i]$ of square norm, $z/\gcd(x,y)$ is a unit times a Gaussian
square, so $\kappa(z)=\mathrm{core}(g)\cdot2^{[x/g\ \mathrm{even}]}$. For primitive $t$ one has
$\gcd(at_1,bt_2)=\gcd(a,t_2)\gcd(b,t_1)$ and $\gcd(bt_1,at_2)=\gcd(b,t_2)\gcd(a,t_1)$; $e=\kappa(Z_1)\kappa(Z_2)=1$
forces their product, hence (pairwise coprimality) each of the four gcds, to be a square, and then
$\kappa(Z_1)=\kappa(Z_2)=2^{[t_1\ \mathrm{even}]}$. If $p\not\equiv q\pmod 2$, $t=\sigma^2$ is primitive with $t_1$ odd;
otherwise $t=2t'$ with $t'$ primitive and $t'_1$ even, and $\kappa(Z_j(\sigma))=2\cdot2\equiv1$.
\end{proof}

\begin{corollary}[bad-prime conditions for $e=1$]\label{cor:D1D2}
If $e=1$ at a rational point of $F_\tau$ with $t_1t_2\ne0$ (more generally at a rational point of $S_2$), then
\begin{itemize}
\item[(D1)] $\left(\frac{s_2}{p}\right)=1$ for every prime $p\equiv1\pmod 4$ with $v_p(s_1)$ odd, and
\item[(D2)] $\left(\frac{s_1}{p}\right)=1$ for every prime $p\equiv1\pmod 4$ with $v_p(s_2)$ odd.
\end{itemize}
\end{corollary}
\begin{proof}
By Lemma~\ref{lem:descent}, $Z_1=s_1\sigma^2+s_2\bar\sigma^2=A^2$ with $A\in\mathbb Z[i]$ and $\sigma$ primitive.
Let $p=\pi\bar\pi$, $k=v_p(s_1)$ odd; $\pi$ does not divide both $\sigma$ and $\bar\sigma$, and $\pi\nmid s_2$. If
$\pi\nmid\bar\sigma$ then $Z_1\equiv s_2\bar\sigma^2\not\equiv0\pmod\pi$, so $s_2$ is a square modulo $\pi$, i.e.
modulo $p$. If $j=v_\pi(\bar\sigma)\ge1$, then $v_\pi(s_1\sigma^2)=k$ is odd, so $2j<k$ (otherwise $v_\pi(Z_1)=k$
is odd), and $Z_1/\pi^{2j}\equiv s_2(\bar\sigma/\pi^j)^2\pmod\pi$ again forces $(s_2/p)=1$. (D2) is the same with
the roles of $s_1\sigma^2$ and $s_2\bar\sigma^2$ exchanged.
\end{proof}
\emph{Reformulation.} If $p\mid r\mp s$ then $s_2=2rs\equiv\pm2r^2$, so $(s_2/p)=(2/p)$ (as $p\equiv1$ (4)); if
$p\mid r$ (resp. $s$) then $s_1\equiv-s^2$ (resp. $r^2$), so (D2) always holds. Hence (D1)--(D2) say exactly:
\emph{every prime $p\equiv5\pmod 8$ divides $r^2-s^2$ to an even power.}
(Data: on $T'$ with $r\le300$ this fails, so $e=1$ is excluded, on $183$ of the $214$ fibres; e.g.
$\tau=9+4i$: $r^2-s^2=65=5\cdot13$.)

\begin{theorem}[summary of the uniform criteria]\label{thm:Aprime-summary}
Let $\tau=r+is$ be primitive, $0<s<r$, $r\not\equiv s\ (2)$. The class $e=1$ occurs at no non-degenerate rational
point of $F_\tau$ (that is, $A'(\tau)$ holds) as soon as one of the following holds:
(i) some prime of $N=r^2+s^2$ is $\not\equiv1\pmod 8$;
(ii) $\big(rs(r^2-s^2)/p\big)=-1$ for some prime $p\equiv1\pmod4$ dividing $W=s_1^8+14s_1^4s_2^4+s_2^8$;
(iii) some prime $p\equiv5\pmod 8$ divides $r^2-s^2$ to an odd power;
(iv) $2rs(r^2-s^2)$ is not a congruent number;
(v) $y^2=x(x-s_1^2)(x+s_2^2)$ and $y^2=x(x+s_1^2)(x-s_2^2)$ both have rank $0$.
\end{theorem}
\begin{proof}
(i), (ii): Proposition~L of the pair report (for $p\mid N$, $(ab/p)=(2/p)$; for $p\mid W$, $(ab/p)=(rs(r^2-s^2)/p)$).
(iii): Corollary~\ref{cor:D1D2}. (iv): Theorem~\ref{thm:Aprime-noncongruent}. (v): Theorem~\ref{thm:Aprime-EP}.
\end{proof}
(Data: among the $18{,}281$ primitive $\tau$ with $r\le300$ exactly $17$ satisfy none of (i)--(v); each of these $17$
is settled by a local computation on $D_\tau$ (Lemma~\ref{lem:descent}) except $\tau=55+52i$, which needs $C_3,C_4$.
No condition of this list, nor any finite combination found, covers every $\tau$.)

\begin{proposition}[the $e=1$ curve]
Let $S_2/\mathbb Q$ be the curve $\{(t_1:t_2): C_1,C_2,W_t\in\mathbb Q^{\times2},\ Z_1Z_2\in\mathbb Q(i)^{\times2}\}$
(smooth model). Then $S_2$ has genus $9$, $S_2\to X_{12}=\{C_1,C_2,W_t\in\square\}$ is étale of degree $2$, and
$\operatorname{Jac}(S_2)\sim E_{ab}^2\times E_{12}\times E_A^2\times E_m^2\times E_P\times E_P^{(-1)}$ with
$E_{ab}: y^2=x(x+a^2)(x+b^2)$, $E_{12}: y^2=x(x+a^4)(x+b^4)$, $E_A: y^2=(a^2u+b^2)(b^2u+a^2)(u+1)$,
$E_P: y^2=x(x-s_1^2)(x+s_2^2)$. Every rational point of $F_\tau$ with $e=1$ lies on $S_2$.
\end{proposition}
(Status: genus and splitting derived by hand from the $(\mathbb Z/2)^4$ structure; each factor identified by $a_p$
comparisons, not by an explicit isogeny; $E_A\sim E_B$ by $a_p$ on 5 fibres only.)

\begin{theorem}[computer-assisted, per fibre]
For each of the $491$ fibres $\tau$ of $T'$ with $r\le500$, $e=1$ occurs at no non-degenerate rational point of $F_\tau$.
For $490$ of them already $S_2(\mathbb Q)=\emptyset$ (by Theorem~\ref{thm:Aprime-noncongruent}, a rank-$0$ elliptic
quotient, Theorem~\ref{thm:Aprime-EP}, $S_2(\mathbb F_p)=\emptyset$ for a good $p\le400$, or
$D_\tau(\mathbb F_p)=\emptyset$ for a good $p<1200$ via Lemma~\ref{lem:descent}, Corollary~\ref{cor:D1D2}, or
$D_\tau(\mathbb Q_p)=\emptyset$ at a bad prime $p\equiv1\ (4)$); for the remaining one, $\tau=55+52i$, $S_2\cup\{C_3\}\cup\{C_4\}$ has no
$\mathbb F_p$-point at $p=101$.
\end{theorem}
(Proof: `step5_certs.py`, `step7_local34.py`, `step13b_cover_descent_sigma.py`, `step15_extend500.py`,
`step16_badprimes.py`, `step17_Dbad.py`, `step17b_Dbad_list.py`; ranks by PARI `ellrank`, torsion by `elltors`, points by
`hyperellratpoints`; local test validated against push_lawAB's independent `goodimg.py` on 625 (tau, p): 0
violations.)

### R6. Prior art (searched 03:20; web search only, no arXiv full-text search beyond the hits)
Queries: "quartic equation x^4 - y^4 = z^2 Gaussian integers Q(i) Hilbert Aigner", "a x^4 + b y^4 = z^2 over Q(i)
elliptic curve rank restriction of scalars". Relevant hits: Hilbert (Zahlbericht, Thm 169: x^4 + y^4 = z^2 trivial in
Z[i]); Najman, "The Diophantine equation x^4 +- y^4 = iz^2 in Gaussian integers" (Amer. Math. Monthly 117 (2010),
arXiv 1005.1528), which proves such results exactly by the method of Theorem 1 (rank of E over Q(i) = rank E(Q) +
rank of the -1 twist, plus torsion); "Some quartic Diophantine equations in the Gaussian integers" (Bull. Aust. Math.
Soc., 2015) on a x^4 + b y^4 = c z^2 over Z[i]; an INTEGERS paper (e16) on x^4 - p y^4 = z^2 over Z[i]; Aigner/Faddeev/
Mordell on x^4 + y^4 = z^4 over quadratic fields. So the method of Theorem 1 is standard; its application to
s1^2 X^4 - s2^2 Y^4 = Z^2 and the identification m = 2*area are routine. No novelty is claimed.

### R7. Checked / not checked
Checked: identities of (*) and the Z1 conj(Z2) formula (sympy); the factor identifications by a_p; E^+(Q(i)) torsion
order 4 on all 214 fibres; certificate point counts equal to torsion orders (C12); the 16 points of Theorem 2 (sympy,
symbolic r, s); the local test of S2 against independent code (625 cases, 0 violations) and on the degenerate twist
(0 failures); the sigma-model of S2 against the t-model (214 of 214); the kappa formula of the descent lemma on 26 actual
points; (D1) <=> the 5 mod 8 form on 214 fibres; the mechanism of (D1) on the genus-one curve {Z1(sigma) in Q(i)^2}
(whose points the proof of (D1) also excludes): no point on any of the 49 fibres with r < 23 where (D1) fails, points
(degenerate or not) on 20 others (`step22_D1_sanity.py`); the p-adic code against the hand analysis at p | s1 on two fibres; the
D-point for (20,7) exactly.
Rank-0 inputs of Theorem 1: Tunnell's theorem (unconditional direction) proves m non-congruent on all 24 Theorem-1
fibres of T' (r <= 300) whose squarefree kernel is <= 3e6 (`step21_tunnell.py`), independently of PARI.
Not checked: no person has read anything; the other 46 rank-0 claims of Theorem 1 and those of Theorem 2 rest on PARI
2-descent upper bounds; Najman's classification of torsion over Q(i) (used in
Theorem 2) is cited from memory and should be verified; E_A ~ E_B only by a_p on 5 fibres; the gcd form (push_lawAB,
hand proof) is used but not re-proved here beyond the kappa lemma; the p-adic disc search at bad primes is
depth-limited (a 'NO POINTS' verdict is only issued when every disc is decided, but the code is unreviewed); p = 2 and
p = 3 mod 4 bad primes and bad primes > 20000 were not tested for D; Demjanenko-Manin and Chabauty were not run;
T' for 301 <= r <= 500 taken from push_lawAB's json without re-certifying primes; H3 not attempted.

### R8. H3 and what would come next
H3 (W-coupling) was not attempted. The most promising continuation is a second descent on D: at a point of D,
A^2 + B^2 = 2 s1 sigma^2 and A^2 - B^2 = 2 s2 conj(sigma)^2 with A^2 = Z1, B^2 = Z2 (Gaussian Pythagorean
factorizations), whose classes A + iB, A + B give the next 2-coverings and further Legendre/quartic-symbol conditions,
exactly as (D1) came out of the first step; it would be aimed at the 17 (resp. 37) residual fibres and at the single
fibre (55,52). Also: (D1) and Proposition L together say that on the e = 1 locus every prime of r^2 + s^2 is 1 mod 8
and every prime 5 mod 8 of r^2 - s^2 has even exponent; whether a reciprocity argument with the W-primes adds more was
not examined. A first try of the second descent (`step20_second_descent.py`: the class nu = N(A + iB) in Q*/Q*^2,
A^2 = Z1, B^2 = Z2, which lies in the group generated by 2 and the primes 1 mod 4 of s1 s2) on (55,52): the classes
nu = 5, 10, 65, 130 (p = 113) and 13, 26 (p = 193) are locally impossible, nu = 1, 2 survive every good prime < 2000;
so (55,52) stays open.

### R9. Files (all in `<workspace>/next/push2/aprime/`; .py/.txt/.md labelled; .json/.jsonl outputs are
labelled through the script that wrote them)
step1_identities.py, step1b_gcdform.py (+txt): checks. step2_tprime_ranks.py (+json, txt): T' to 300, ranks.
step3_search.py (+ step3_search_H1000.jsonl, step3_search_all_r40.jsonl): point search S0t, S1, X12, S2, S3, S4.
step4_Em.py (+ step4_Em_T300.json/txt): Theorem 1 data. step5_certs.py, step5b_validate_local.py (+ step5_certs_*.json,
txt): certificates. step6_isog.py: isogenies. step7_local34.py (+txt): S3, S4, S34 local. step8_Em_freq.py.
step9_D_points.py: H1 kill example. step10_table.py -> table_Tprime_300.md. step11_Ylocal.py (+txt). step12_thm2.py.
step13_cover_descent.py (INVALID, kept for the record) and step13_INVALID_output.txt. step13b_cover_descent_sigma.py
(+ step13b_hard.txt, step13b_all.txt): the descent D. step14_kappa_sigma.py. step15_extend500.py (+txt).
step16_badprimes.py, step17_Dbad.py (+json, txt), step17b_Dbad_list.py (+ step17b_301_500_open.txt): (D1)/(D2) and
bad primes. step18_D2adic.py. step19_55_52.py. step20_second_descent.py (+txt). step21_tunnell.py (+txt). step22_D1_sanity.py (+txt).

## Log
- 02:50 UTC start; HARD_STOP 05:00 UTC.
- 02:55 step 1 (`aprime/step1_identities.py`): sympy: Z1 = s1 sigma^2 + s2 conj(sigma)^2, Z2 = s1 sigma^2 - s2
  conj(sigma)^2, Z1 Z2 = s1^2 sigma^4 - s2^2 conj(sigma)^4 = ab Re sigma^4 + i N^2 Im sigma^4, Z1 conj(Z2) = ab Wt -
  4 i s1 s2 t1 t2, a^2 b^2 + 4 s1^2 s2^2 = N^4, N^2 +- 2 s1 s2 = a^2, b^2: all true. 20 random kappa tests and 20
  random (tau, sigma) numeric checks: 0 failures. (The gcd form needs points of {C1, C2}; it is checked on the points
  found in step 3.)
- 03:00 T' to r <= 300: **214 of 18,281 fibres** (matches push_lawAB). List with prime data in
  `aprime/step2_tprime_ranks.json` / `.txt` (every prime of N, W certified by pari.isprime).
- 03:00 **Decomposition of the e = 1 curve** (derived by hand, checked by a_p comparison in
  `step2_tprime_ranks.py` (model_check, r <= 60) and in the 03:02 snippet). Over Qbar, in t-coordinates, S2 = {C1, C2,
  Wt squares, Z1 Z2 in Q(i)^2} is the (Z/2)^4-cover of P^1_t generated by C1 = Z1 conj(Z1), C2 = Z2 conj(Z2), Z1 Z2,
  Wt, branched at the 6 points Z1 = 0, conj Z1 = 0, Z2 = 0, conj Z2 = 0, Wt = 0: **genus 9**, an unramified double
  cover of X12 = {C1, C2, Wt squares} (genus 5) -- the e = 1 twist. Its Jacobian over Q is isogenous to
  E_ab^2 x E12 x E_A x E_B x E_m^2 x E_P x E_P^-, where (x = t1/t2, u = x^2, m = s1 s2)
    E_ab : y^2 = x(x + a^2)(x + b^2)    [Jacobian of y^2 = C1 Wt and of y^2 = C2 Wt]
    E12  : y^2 = x(x + a^4)(x + b^4)    [y^2 = C1 C2]
    E_A, E_B : y^2 = g(u), y^2 = u g(u), g = (a^2 u + b^2)(b^2 u + a^2)(u + 1)   [the KMS genus-2 curve y^2 = C1 C2 Wt]
    E_m^2 : Res_{Q(i)/Q} of D: y^2 = s1^2 U^4 - s2^2 V^4 (U = sigma, V = conj sigma independent), Jac D = x^3 + 4m^2 x,
            2-isogenous over Q to E_m: y^2 = x^3 - m^2 x, m = s1 s2, and isomorphic to it over Q(i) (ratio -4 = (1+i)^4)
    E_P, E_P^- : y^2 = x(x - s1^2)(x + s2^2) and its twist by -1: Res of E': y^2 = Z1 conj(Z2) Wt, which over Q(i)
            becomes (x = i u) y^2 = (b u - a)(a u + b)(u^2 - 1), a curve over Q in the class of E_P or E_P^-.
  Y_tau = S1 = {sigma : (*)} (genus 5) has Jacobian E_m^2 x E12 x E_A x E_B (so the brief's "Res(E_n), n = 2 s1 s2"
  should read E_m^2, m = s1 s2: Jac D = x^3 + 4 s1^2 s2^2 x is the twist by i of E_{2 s1 s2}, and over Q(i) the twist
  by i is not trivial for j = 1728; a_p check on (9,4), (20,7), (32,13): Jac D ~ E_{s1 s2}, not ~ E_{2 s1 s2}).
- 03:02 **Theorem 1 (A' when 2*area is not congruent).** Let m = s1 s2. If E_m(Q) has rank 0, then
  s1^2 sigma^4 - s2^2 conj(sigma)^4 = gamma^2 has no solution with sigma in Q(i)*, gamma in Q(i). Proof: (sigma, conj
  sigma, gamma) is a Q(i)-point (U:V:y) of D: y^2 = s1^2 U^4 - s2^2 V^4 with UV != 0. D has the Q(i)-points (1:0:+-s1),
  (0:1:+-i s2), so D = E^+ := Jac D = (y^2 = x^3 + 4m^2 x) over Q(i), and rank E^+(Q(i)) = rank E^+(Q) + rank of its
  twist by -1 = 2 rank E^+(Q) = 2 rank E_m(Q) = 0. E^+(Q(i))_tors = Z/2 x Z/2 (PARI elltors over Q(i): order 4 on every
  tau tested; by hand: a 4-torsion point would need +-m or 2i m a square in Q(i), i.e. m = +-square, impossible as 2 is
  not congruent). So D(Q(i)) has exactly 4 points, the four listed, all with UV = 0. QED. (Uses no condition C1..C4.)
  `step4_Em.py`: on T' with r <= 300, rank E_m = 0 on about 1/3 of the fibres (see table), so Theorem 1 is not uniform
  on T'.
- 03:04 Point search (`step3_search.py`, sigma = p + iq, 0 <= q <= p <= 1000, all 67 tau in T' with r <= 150; and
  S0t = {(t1:t2): Z1 Z2 in Q(i)^2}, |t| <= 600): on every tau, X12 has only the degenerate points sigma = 1, 1+i;
  S1 = Y_tau: no points; S2, S3, S4: no points; S0t (genus 1, no Wt): only t1 = +-t2 (the torsion points). So no
  sub-system tested has a non-degenerate point; the search does not discriminate between S1 and S4 at this height.
- 03:25 `step11_Ylocal.py`: Y_tau (genus 5) has F_p-points at every good prime on all 214 fibres of T' (r <= 300); so
  Y_tau(Q) = empty is proved only by Theorem 1 (70 fibres). `step1b_gcdform.py`: only 2 points of {C1, C2} (no Wt) with
  |t| <= 600, r < 26; gcd form agrees on both (push_lawAB checked it on its own points).
- 03:27 `step12_thm2.py` (sympy): the 16 Q(i)-points of C' (listed in Theorem 2) are points for symbolic r, s; Theorem 2
  applies on 11 fibres of T' (r <= 300): 20,7 143,60 148,117 164,135 177,52 195,92 221,24 235,12 260,217 260,243
  275,156; new certificate only for (148,117). The earlier CP failure on (148,117) was a height bound in the search.
- 03:28 First descent attempt in t-coordinates (`step13_cover_descent.py`): WRONG (non-invariant local test),
  marked INVALID in the file; output renamed `step13_INVALID_output.txt`; nothing from it is used.
- 03:30 Correct descent in sigma-coordinates (`step13b_cover_descent_sigma.py`, outputs `step13b_hard.txt`,
  `step13b_all.txt`): D(F_p) empty at a good p < 1200 on 201 of 214 fibres; 55 of the 61 fibres left by step5 are
  closed; S2 sigma-model agrees with the t-model of step5 on 214 of 214. Open: 55,52 89,80 160,87 220,183 248,207
  269,264.
- 03:35 **(D1)/(D2)** (`step17_Dbad.py`): the descent lemma forces (s2/p) = 1 at p = 1 mod 4 with v_p(s1) odd and
  (s1/p) = 1 at p = 1 mod 4 with v_p(s2) odd (hand proof, R5). On T' (r <= 300) these kill 183 of 214; the p-adic test
  of D at the other bad primes p = 1 mod 4 <= 20000 (`step16_badprimes.py`, recursive disc search, depth 3-6;
  agrees with the hand analysis on (9,4) at 5, 13 and (48,13) at 5, 13) kills 4 more. With all certificates: 213 of
  214, open (55,52). `step14_kappa_sigma.py`: the kappa formula of the descent lemma on 26 actual points of
  {C1 square} in sigma-coordinates: 0 failures.
- 03:36 r = 301..500: T' = 277 fibres (from push_lawAB's crit json); Theorem 1 on 96, D at good primes on 257, both 264;
  the 13 others all fail (D1) or the p-adic test at a bad prime (`step17b_301_500_open.txt`). So 490 of 491 fibres of
  T' with r <= 500 are closed with S2 alone.
- 03:40 (D2) is automatic and (D1) <=> "no prime 5 mod 8 divides r^2 - s^2 to an odd power" (hand, and checked on the
  214 fibres: same verdict on 214 of 214). `step18_D2adic.py`: D is 2-adically soluble on (55,52), (52,5), (65,48),
  (9,4), (48,13), (20,7) (no condition at 2). `step19_55_52.py`: on (55,52) E_A has rank 2 (points found), so no
  rank-0 quotient there; (55,52) stays open with S2 alone.
- 03:41 `step20_second_descent.py`: norm-class second descent on (55,52) leaves nu in {1, 2} (locally soluble at every
  good p < 2000); consistent on (52,5) (all classes die at p = 37 with D). `step21_tunnell.py`: Tunnell proves
  non-congruence of m on 24 of 24 Theorem-1 fibres with squarefree kernel <= 3e6.
- 03:42 `step22_D1_sanity.py`: the curve {sigma : Z1(sigma) in Q(i)^2} has no point (|p|, |q| <= 150) on the 49 fibres
  r < 23 where (D1) fails, and has points on 20 fibres where it holds: consistent with the proof of (D1).
- 03:44 Final verdict written at the top. Stopped here (well before HARD_STOP).
