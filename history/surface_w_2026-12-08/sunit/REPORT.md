> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `moon_sunit.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 e5504c62f1c63860…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# Moonshot "sunit": finiteness for a fixed set of centre primes via unit equations

Written with Claude (an AI model), 8 December 2026 (UTC), in a timebox ending 01:30 UTC. Tier: a written proof read
by no person. Nothing sent or pushed. Work folder: `<workspace>/next/moonshot/sunit/`.
Nothing under `<workspace>/int32` was edited.

Sections: 1 verdict, 2 exact system, 3 theorem and proof (LaTeX), 4 checks, 5 prior art, 6 assessment, 7 files.

## 1. Verdict

**The claim is true, and the proof below is complete given one quoted theorem (Evertse–Schlickewei–Schmidt 2002,
Theorem 1.1, or Amoroso–Viada 2009, Theorem 6.2). But it is not new: it is this project's own Theorem S** (released
in 0.8.0; `int32/experiments/centre_primes/sunit_theorem/SUNIT_THEOREM.md`, derived 27 November 2026, commit
`016bd8f` of 28 November 2026; reviewed by z22, which found it holds given ESS (tier C); `docs/NOVELTY.md` row NSQ-08;
`LEDGER.md` row "Theorem S"). Theorem S is even slightly stronger than the claim: it needs only the seven squares
`c, c ± a, c ± b, c ± (a + b)` (three lines through the centre), i.e. only the first relation (R1) below.
Outside this repository no statement of the theorem was found (review z35's search, and five web searches here); the
circle-group / S-unit equation itself is in the AI-written archive github.com/uwe-schwarz/magic-squares-of-squares
(`hourglass-sunit.md` §3, 20 August 2026, with no finiteness theorem), and Kepler71's notes prove a cell-based variant.
As a theorem it is a **direct corollary of the S-unit-equation theorem** once the circle-group parametrisation is
written down (z35: "a routine use of ESS"). It should not be claimed as new.

What this run adds to Theorem S (small, presentation-level):
1. the exact signs for the nine-square case: two relations (R1), (R2), with the Lucas labelling fixed;
2. a shorter proof of the subsum lemma (every term of the six-term equation has imaginary part `Im U_j` of its own
   index), covering every case;
3. a scale-free form of the hypothesis: no primitivity is needed, because 2 and the primes `≡ 3 (mod 4)` cancel in
   `u_j`; and in the primitive scaling the primes `≡ 1 (mod 4)` of `e` are **exactly** the primes at which some `U_j`
   is not a unit (proved below), so the condition is a property of the square, not of a scaling;
4. the **better constant from Amoroso–Viada**, Theorem 6.2, read here in the authors' manuscript (z22 had named it but
   not read it): at most `2·40^{2500(3r+6)}` instead of `2·exp(30^{15}(3r+1))`;
5. exact checks, including the counts of solutions of the six-term equation in `Γ_S` for small `S` (they stop growing
   when the exponent box grows, which is what finiteness predicts).

## 2. The exact system

Lucas form, centre `E = e²` (rows):

    z1² = E − b      z2² = E + a + b    z3² = E − a
    z4² = E − a + b  z5² = E            z6² = E + a − b
    z7² = E + a      z8² = E − a − b    z9² = E + b

(magic for all `E, a, b`; checked symbolically). Opposite pairs `(z1,z9), (z3,z7), (z2,z8), (z4,z6)` have offsets
`b, a, −(a+b), a − b` (second entry minus `E`). For a pair `(z, z′)` with `z² + z′² = 2E` put `α = z + i z′`; then
`z ≡ z′ (mod 2)` for integers, `α = (1+i)ω`, `N(ω) = e²`, `u = ω/e`, and

    U := u² = α²/(2iE) = ( z z′ + i (z′² − z²)/2 ) / E,   |U| = 1,   Im U = (z′² − z²)/(2E) = offset/E.

So `Im U1 = b/E`, `Im U3 = a/E`, `Im U2 = −(a+b)/E`, `Im U4 = (a−b)/E`, and the magic conditions are

    (R1)  Im U1 + Im U3 + Im U2 = 0,        (R2)  Im U3 − Im U1 − Im U4 = 0,

i.e. `Im U1 + Im U3 = −Im U2` and `Im U1 − Im U3 = −Im U4`, as the brief guessed. Since `Ū = U⁻¹` and
`U − U⁻¹ = 2i·Im U`, (R1) is the six-term equation

    (T)   U1 − U1⁻¹ + U3 − U3⁻¹ + U2 − U2⁻¹ = 0,

and (R2) is `U3 − U3⁻¹ − U1 + U1⁻¹ − U4 + U4⁻¹ = 0`. Conversely `E(1 ± Im U)` are the two entries of the pair, and
`1 ± Im U` are both rational squares exactly when `U` is a square in the circle group `C = {z ∈ ℚ(i): N(z) = 1}`
(`U = (c+is)²` gives `1 ± Im U = (c ± s)²`). Sign conventions: changing the sign of a root changes `Re U` only;
swapping the roles of `z, z′` replaces `U` by `Ū`. Neither matters below.

## 3. Theorem and proof (LaTeX-ready)

```latex
\subsection{Centres supported on a fixed set of primes}

Throughout, a \emph{seven-square configuration} is a triple $(E,a,b)\in\mathbb{Q}^3$ with $E>0$ and
$ab(a+b)\neq 0$ such that $E$, $E\pm a$, $E\pm b$, $E\pm(a+b)$ are squares of rational numbers; two triples are
identified if they differ by a factor $\lambda^2$, $\lambda\in\mathbb{Q}^\times$ (scaling).  Every $3\times 3$ magic
square of nine distinct rational squares is, in Lucas form
\[
\begin{pmatrix} E-b & E+a+b & E-a\\ E-a+b & E & E+a-b\\ E+a & E-a-b & E+b\end{pmatrix},
\]
determined by such a triple (distinctness gives $a,b,a+b\neq0$).  The \emph{primitive scaling} is the one in which
the seven square roots are integers without a common prime factor; write $e=\sqrt{E}$ there.

Let $C=\{z\in\mathbb{Q}(i)^\times : z\bar z=1\}$.  For a finite set $S$ of primes let
$\Gamma_S\subset C$ be the subgroup of $S$-units of $\mathbb{Q}(i)$ of norm $1$, and let $r=r(S)$ be the number
of primes $p\equiv 1\pmod 4$ in $S$.  For such $p$ fix a Gaussian prime $\pi_p\mid p$.

\begin{lemma}\label{lem:gamma}
$\Gamma_S=\mu_4\times\langle \pi_p/\bar\pi_p : p\in S,\ p\equiv 1 \ (4)\rangle$, and the second factor is free of
rank $r$.
\end{lemma}
\begin{proof}
Write $u=\varepsilon(1+i)^c\prod_q q^{d_q}\prod_p \pi_p^{m_p}\bar\pi_p^{n_p}$ with $\varepsilon\in\mu_4$, $q$ over
primes $\equiv 3\ (4)$ and $p$ over primes $\equiv 1\ (4)$.  Then
$1=u\bar u=2^c\prod_q q^{2d_q}\prod_p p^{m_p+n_p}$ forces $c=d_q=0$ and $n_p=-m_p$, so
$u=\varepsilon\prod_p(\pi_p/\bar\pi_p)^{m_p}$, with $m_p=0$ for $p\notin S$ if $u$ is an $S$-unit.  The
exponents $m_p$ are determined by $u$ (unique factorisation, $\pi_p$ and $\bar\pi_p$ not associate), so the
generators are independent.
\end{proof}

\begin{lemma}\label{lem:U}
Let $z,z'\in\mathbb{Z}$ and $e\ge1$ with $z^2+z'^2=2e^2$.  Put $\alpha=z+iz'$ and
\[
U=\frac{\alpha^2}{2ie^2}=\frac{zz'}{e^2}+i\,\frac{z'^2-z^2}{2e^2}.
\]
Then $U=u^2$ with $u=\omega/e$, $\omega=\alpha/(1+i)\in\mathbb{Z}[i]$, $N(\omega)=e^2$, and $u\in\Gamma_S$ for every
$S$ containing the primes $p\equiv1\ (4)$ that divide $e$.  In particular $|U|=1$, $U^{-1}=\bar U$ and
$U-U^{-1}=2i\operatorname{Im}U=i(z'^2-z^2)/e^2$.
\end{lemma}
\begin{proof}
$z\equiv z'\pmod 2$, so $\omega=\tfrac12\big((z+z')+i(z'-z)\big)\in\mathbb{Z}[i]$, $N(\omega)=N(\alpha)/2=e^2$,
$(1+i)^2=2i$ gives $U=\omega^2/e^2$, and $N(u)=1$.  A prime ideal at which $u$ has non-zero valuation divides
$\omega$ or $e$, hence lies over a prime dividing $e$; by the computation in Lemma~\ref{lem:gamma}, $N(u)=1$
excludes $(1+i)$ and the inert primes.  So $u$ is an $S$-unit of norm $1$.
\end{proof}

Apply Lemma~\ref{lem:U} to the three opposite pairs $(z_1,z_9)$, $(z_3,z_7)$, $(z_2,z_8)$ with
$z_1^2=E-b$, $z_9^2=E+b$, $z_3^2=E-a$, $z_7^2=E+a$, $z_2^2=E+a+b$, $z_8^2=E-a-b$ (any choice of signs of the
roots), and call the results $U_1,U_3,U_2$.  Then
\[
\operatorname{Im}U_1=\frac bE,\qquad \operatorname{Im}U_3=\frac aE,\qquad \operatorname{Im}U_2=-\frac{a+b}E,
\]
so
\begin{equation}\label{eq:T}
U_1-U_1^{-1}+U_3-U_3^{-1}+U_2-U_2^{-1}=0 .
\end{equation}
(For a nine-square magic square the fourth pair gives in the same way $\operatorname{Im}U_4=(a-b)/E$ and
$\operatorname{Im}U_3-\operatorname{Im}U_1-\operatorname{Im}U_4=0$; it is not needed.)

\begin{lemma}\label{lem:subsum}
Let $U_1,U_2,U_3\in C$ satisfy \eqref{eq:T}.  The left-hand side of \eqref{eq:T} has a non-empty proper
vanishing subsum if and only if $\operatorname{Im}U_j=0$ for some $j$.
\end{lemma}
\begin{proof}
The six terms are $t_j^+=U_j$ and $t_j^-=-U_j^{-1}=-\bar U_j$; each has absolute value $1$ and
$\operatorname{Im}t_j^\pm=\operatorname{Im}U_j$.  If $\operatorname{Im}U_j=0$ then $t_j^++t_j^-=0$.
Conversely let $I$ be a non-empty proper set of terms with vanishing sum.  Its complement also has vanishing sum,
so we may assume $|I|\le 3$.  $|I|=1$ is impossible.  If $|I|=3$, $t+t'+t''=0$, put $x=t'/t\in\mathbb{Q}(i)$:
$|x|=1$ and $|1+x|=1$ give $\operatorname{Re}x=-\tfrac12$, $(\operatorname{Im}x)^2=\tfrac34$, impossible in
$\mathbb{Q}$.  If $|I|=2$, $t+t'=0$ gives $\operatorname{Im}t+\operatorname{Im}t'=0$: either both terms belong to
the same index $j$, and $\operatorname{Im}U_j=0$; or to indices $j\neq k$, and then
$\operatorname{Im}U_j+\operatorname{Im}U_k=0$, so by \eqref{eq:T} the third index $l$ has
$\operatorname{Im}U_l=0$.
\end{proof}

For a configuration, $\operatorname{Im}U_j\in\{b/E,\,a/E,\,-(a+b)/E\}$, so \eqref{eq:T} is non-degenerate exactly
when $ab(a+b)\neq0$; for a magic square, a vanishing subsum means that three entries, $E-x,E,E+x$ with $x=0$, coincide.

For $n\ge1$ and $\rho\ge0$ let $A(n,\rho)$ be an upper bound, depending only on $n$ and $\rho$, for the number of
non-degenerate solutions $x\in G$ of $a_1x_1+\dots+a_nx_n=1$, for every field $K$ of characteristic $0$, every
$a\in(K^\times)^n$ and every subgroup $G\subset(K^\times)^n$ of rank $\rho$ (non-degenerate: no non-empty subsum
of the left-hand side vanishes).  By Evertse--Schlickewei--Schmidt \cite[Thm.~1.1]{ESS} one may take
$A(n,\rho)=\exp\big((6n)^{3n}(\rho+1)\big)$, and by Amoroso--Viada \cite[Thm.~6.2]{AV}
$A(n,\rho)=(8n)^{4n^4(n+\rho+1)}$; both are increasing in $\rho$.

\begin{theorem}\label{thm:S}
Let $S$ be a finite set of primes with $r$ primes $\equiv1\pmod4$.  The number of seven-square configurations,
up to scaling, whose primitive centre root has all its prime factors $\equiv1\pmod 4$ in $S$ is at most
\[
2A(5,3r)\ \le\ 2\cdot 40^{2500(3r+6)} .
\]
In particular at most $2\cdot40^{2500(3r+6)}$ $3\times3$ magic squares of nine distinct rational squares, up to
scaling, have a primitive centre $e^2$ whose prime factors $\equiv1\pmod4$ all lie in $S$.
\end{theorem}
\begin{proof}
By Lemma~\ref{lem:U} (in the primitive scaling), $U_1,U_3,U_2\in\Gamma_S$.  Let
$\Phi:\Gamma_S^3\to(\mathbb{Q}(i)^\times)^5$,
$\Phi(U_1,U_3,U_2)=(U_1U_2,\ U_2U_1^{-1},\ U_3U_2,\ U_2U_3^{-1},\ U_2^2)$, a homomorphism; its image $G$ depends
only on $S$ and has rank at most $3r$ (Lemma~\ref{lem:gamma}).  Multiplying \eqref{eq:T} by $U_2$ gives
\begin{equation}\label{eq:E}
X_1-X_2+X_3-X_4+X_5=1,\qquad X=\Phi(U_1,U_3,U_2)\in G .
\end{equation}
A vanishing non-empty subsum of the left side of \eqref{eq:E} is $U_2$ times a vanishing subsum of \eqref{eq:T}
that omits the term $-U_2^{-1}$, hence proper; by Lemma~\ref{lem:subsum} and $ab(a+b)\ne0$ there is none.  So $X$
is one of at most $A(5,3r)$ non-degenerate solutions.  If $\Phi(U)=1$ then $U_2^2=1$, so $U_2=\pm1$, and then
$U_1=U_3=U_2$; hence $\Phi$ is two-to-one.  Finally $(a/E,b/E)=(\operatorname{Im}U_3,\operatorname{Im}U_1)$
determines the configuration up to scaling.  For a magic square of nine distinct squares, the array is determined
by $(E,a,b)$ and $ab(a+b)\neq0$.  With \cite{AV}, $A(5,3r)=40^{2500(3r+6)}$.
\end{proof}

\begin{remark}
(1) The hypothesis is a property of the square, not of a scaling: in the primitive scaling the primes
$p\equiv1\ (4)$ dividing $e$ are exactly those at which some $U_j$ is not a unit.  Indeed, if $p^k\,\|\,e$ ($k\ge1$)
and $v_{\pi_p}(\omega_j)=k$ for the three pairs, then also $v_{\bar\pi_p}(\omega_j)=k$, so $p^k\mid\omega_j$,
$p$ divides all six roots $z_j$ and $e$, against primitivity.  No hypothesis on $2$ or on primes $\equiv3\ (4)$ is
needed (they cancel in $u_j$).
(2) The bound depends on $r$ only.  For $r\le1$ the true number is $0$ (Lemma R1; Voronsbekher), and for nine
squares also for $r=2$ (Theorem T2 / \texttt{NineTwoPrimes}); so for nine squares the theorem has content from $r=3$.
(3) The subspace theorem makes the result ineffective: it bounds the number of solutions, not their height, so it
gives no search bound.
\end{remark}

% [ESS] J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, Linear equations in variables which lie in a
%       multiplicative group, Ann. of Math. (2) 155 (2002), no. 3, 807--836; arXiv:math/0409604.
% [AV]  F. Amoroso, E. Viada, Small points on subvarieties of a torus, Duke Math. J. 150 (2009), no. 3, 407--442,
%       doi:10.1215/00127094-2009-056 (Theorem 6.2).
```

Notes on the quoted theorems. ESS, Theorem 1.1: read in the arXiv abstract page and the authors' PDF as returned by
a search tool: `K` algebraically closed of characteristic 0, `Γ ⊂ (K*)^n` of finite rank `r`, non-degenerate
solutions of `a_1x_1 + … + a_nx_n = 1` at most `exp((6n)^{3n}(r + 1))` (Ann. of Math. 155 (2002) 807–836,
[arXiv:math/0409604](https://arxiv.org/abs/math/0409604), [Annals page](https://annals.math.princeton.edu/2002/155-3/p04)).
Amoroso–Viada, Theorem 6.2: read in the authors' manuscript at
[iris.unito.it](https://iris.unito.it/retrieve/92f49bf5-bb0c-4d6e-a1b5-1022e0f59195/Duke5.pdf) through a summarising
fetch tool: "at most `A(n, r) = (8n)^{4n^4(n+r+1)}` non-degenerate solutions", `K` algebraically closed of
characteristic 0; the same statement is quoted as Lemma 2.1 of [arXiv:2610.07227](https://arxiv.org/pdf/2610.07227)
and in §3.1 of [arXiv:2502.07100](https://arxiv.org/pdf/2502.07100). The page numbers 407–442 are from memory; the
DOI 10.1215/00127094-2009-056 is from the manuscript. Neither paper was read in full by a person here.

## 4. Checks (exact; `sunit_checks.py` → `sunit_checks.txt`, 15 s; `r2_scan.py` → `r2_scan.txt`, under a minute)

1. *Symbolic* (sympy): `|U|² = 1` on `z² + z′² = 2E`; `α²/(2iE) = zz′/E + i(z′² − z²)/(2E)`; for the Lucas grid
   `Im U1, Im U3, Im U2, Im U4 = b/E, a/E, −(a+b)/E, (a−b)/E`, (R1) and (R2) hold identically, and the grid is magic.
2. *Random exact checks.* 400 random `e` (one to three primes `≡ 1 (mod 4)` with exponents 0–3, times 2, 3, 7, 11 to
   exponents ≤ 2, so non-primitive scalings included) and random `ω` of norm `e²`: in every case `U = u²`,
   `N(U) = 1`, `Im U = (z′² − z²)/(2E)`, and PARI's `idealfactor` puts `u` only at split primes dividing `e`
   (0 failures; this is Lemma 2, "2 and the primes `≡ 3 (mod 4)` cancel"). 2,000 random rational Lucas forms: magic,
   (R1), (R2) and the four signs, 0 failures.
3. *Subsum lemma on all small solutions over the whole circle group* (no S, no squares): the 444 rational points of
   `C` of height ≤ 16 give 5,300 solutions of (R1); all have a vanishing proper subsum and all have some `Im U_j = 0`;
   no vanishing 3-term subsum. (This range has no non-degenerate solution, so it tests only one direction; item 6 tests
   the other.)
4. *Parker square* `29² 1² 47² / 41² 37² 1² / 23² 41² 29²`: not magic (anti-diagonal 4,107, other lines 3,051; S/3 =
   1,017 ≠ centre 1,369), six distinct entries; only the pair `(z3, z7)` satisfies `z² + z′² = 2·37²` (pair sums 1,682,
   2,738, 1,682, 1,682). So the map to the circle group is defined for one pair only and there is no relation (R1)/(R2):
   it fails, as it must. *Bremner's seven-square magic square* (`373² 289² 565² / 360721 425² 23² / 205² 527² 222121`):
   magic, `S = 3·centre`, seven squares; exactly the pairs `(z3, z7)` and `(z2, z8)` are both squares, so two of the
   three circle points needed by (T) exist (on the rational circle), (R1), (R2) hold for the offsets, and the
   configuration is not a seven-square configuration in the sense of the theorem (it has two, not three, square
   lines through the centre). *Degenerate square* `E = 25, a = 24, b = 0` (entries 1, 25, 49): `U1 = 1`, vanishing
   subsums `{U1, −U1⁻¹}`, `{U3, −U2⁻¹}`, `{−U3⁻¹, U2}` and their complements, as Lemma 3 predicts.
5. *The W control points of `NOTE.md`* (`hits_40_40.json`, 3,000 of the 131,200 sampled): all rebuild as magic squares
   of squares; for all 3,000 the lemma's verdict (vanishing proper subsum) agrees with "fewer than nine distinct
   entries" (0 mismatches; all are degenerate, as known).
6. *The six-term equation inside `Γ_S`* (exponents of `π_p/π̄_p` in a box `|k| ≤ K`, all units):
   - `S = {5, 13}`, `K = 6, 10` (and `r2_scan.py` to `K = 12`): **no** solution with all `Im U_j ≠ 0`; likewise
     `{13, 17}`, `{5, 29}`, `{13, 29}`, `{17, 37}` to `K = 12`.
   - `S = {5, 17}` and `{5, 41}`: 2 sets `{x, y, z}` of imaginary parts with `x + y + z = 0` (`r2_scan.py` prints 6:
     it counts each set once per choice of the third element), the same for `K = 6` and `K = 12`.
   - `S = {5, 13, 17}`: 288 ordered non-degenerate solutions `(U1, U3, U2)` for `K = 2` and for `K = 3`; 6 sets of
     imaginary parts (printed as 18) for `K = 2` and `K = 4`; each set gives `3!·2³ = 48` ordered solutions
     (each imaginary part is that of `U` and of `−Ū`), and `6·48 = 288`. Each of the 288 was checked to have no vanishing proper
     subsum (the other direction of the lemma).
   - None of these solutions has `U1, U3, U2` all squares in `Γ_S`, i.e. none is a seven-square configuration.
   The counts do not grow with the box, as finiteness predicts (an illustration, not a proof). Note that the equation
   without the square condition does have non-degenerate solutions already for some `r = 2` sets, so no "no solution
   for `r = 2`" statement holds for (T) alone; the squares are essential.

## 5. Prior art

**In this repository (decisive).** Theorem S, `int32/experiments/centre_primes/sunit_theorem/SUNIT_THEOREM.md`
(derived 27 November 2026; commit `016bd8f`, 28 November 2026; released in 0.8.0), states and proves exactly this:
for `r` primes `≡ 1 (mod 4)` in `S`, at most `2·exp(30^15(3r + 1))` seven-square configurations up to scaling have
primitive centre root composed of primes of `S`; same six-term equation (written with `y = g²/(2e²)`,
`Re y = x/e²`, which is `i·U` here), same three-case subsum argument, same map to `(ℚ(i)*)^5` and ESS Theorem 1.1.
Review z22 (`int32/reviews/review_z22.md`; conductor's note in `NOTES.md`) found it holds given ESS, closed two gaps
of presentation (the prime 2; the fixed group `G = φ(Γ³)`), and pointed to Amoroso–Viada for a better constant
without reading it. Recorded in `docs/NOVELTY.md` (NSQ-08: "not found in the sources searched … a routine use of
ESS") and `LEDGER.md`. `history/docs/PRIOR_ART_2026-12.md` (e) says: "Finiteness for S-unit centre or cells is known
(Kepler71; PRIOR_ART.md §5)", and `BEYOND_THE_WALL.md` route 8 (Corvaja–Zannier, Levin, subspace theorem) is about
integral points and is blocked for rational points; Theorem S is the one place where the subspace theorem gives
something, because fixing `S` turns rational points into S-integral ones.

**Outside.** Not found as a theorem:
- github.com/uwe-schwarz/magic-squares-of-squares, `research/prime-support/hourglass-sunit.md` §3 (AI-generated,
  unrefereed; 20 August 2026 by its git log, as read by review z35): the paired Gaussian S-unit equation of a
  seven-square configuration, used for support lemmas, with no finiteness theorem.
- Kepler71's notes (AI-written, unrefereed; cited in `PRIOR_ART_2026-12.md` and `SUNIT_THEOREM.md`): finiteness when
  one cell, or an opposite pair, is an S-unit relative to the centre (a two-term unit equation), a different
  hypothesis.
- aconsciousfractal/Babanskyy (v1.2.0, 3 October 2026; per `reviews/checks/z44/PRIOR_ART_TABLE.md`): S-unit
  catalogues for supports of a transversal difference, not this statement.
- Five web searches here (magic square of squares with S-unit / subspace / unit equation / finitely many for a fixed
  set of primes; arXiv 2026): only the classical sources ([MathPages kmath417](https://www.mathpages.com/home/kmath417.htm),
  [Cain, arXiv:1908.03236](https://arxiv.org/abs/1908.03236), [Auel–Singer, arXiv:2609.09351](https://arxiv.org/pdf/2609.09351),
  [Rome–Yamagishi](https://arxiv.org/pdf/2406.09364)) and the unit-equation literature itself. No statement of
  finiteness for a fixed set of centre primes.

**Assessment.** Known in this project (tier C as reviewed); externally apparently unpublished, but a direct corollary
of ESS (2002) / Amoroso–Viada (2009) once the circle-group form (Lemma 2; the Gaussian-integer description of the
pairs is classical, e.g. MathPages kmath417) is written down. Any write-up should present it as "a routine consequence of the theorem of Evertse–Schlickewei–Schmidt", not as
a new result.

## 6. Can it be pushed? (honest assessment)

Not much. *Constant:* Amoroso–Viada lowers `exp(1.4·10^{22}(3r+1))` to `40^{2500(3r+6)} ≈ exp(9,222(3r+6))`, still
astronomically far from the truth (presumably 0) and still ineffective (no height bound, so no search it could
complete). *Uniformity:* the bound already depends only on `r`, not on the primes or exponents; it cannot be made
uniform in `r` by this method, since general unit equations have `exp(c(r/log r)^{1/2})` solutions
(Erdős–Stewart–Tijdeman), and the union over all `S` is the whole problem. *Counting squares with centre ≤ X:*
summing the bound over the sets `S` with product ≤ X gives about `X·(log X)^{40^{7500}}`, worse in every practical
range than the trivial `X^{1+ε}` (three representations of `2e²` per centre); nothing gained. *The second relation*
(R2) gives the nine-square version but does not reduce the number of terms or the rank `3r`. *On the surface W*
(`NOTE.md`): the edges become `U2 = ±TΣ`, `U4 = ±TΣ⁻¹` with `T = (τ/τ̄)²`, `Σ = (σ/σ̄)²`, and the corner equation
`2 Im U1 = −(Im U2 + Im U4) = −(±Im(TΣ) ± Im(TΣ⁻¹))` (up to sign `sin A cos B` or `cos A sin B`) is again a six-term equation in `⟨U1, T, Σ⟩`, of rank `≤ 3r`
(`≤ 2r` if `τ` and `σ` have disjoint prime supports): the same theorem with at best a slightly smaller constant; it
does not touch the open part of W, which is its rational points with unbounded `S`. What could have value, and was
not attempted: an *effective* treatment for `r = 3` by reducing (T) plus the square conditions to two-term unit
equations (Baker's method), in the spirit of Kepler71's cell-based variant; or an exact enumeration of the finitely
many non-degenerate solutions of (T) in `Γ_S` for small `S` (item 6 suggests they are few: 2 or 0 sets of imaginary parts
for the two-prime sets tried, 6 for `{5, 13, 17}`), with a proof of completeness. Neither is in reach of this timebox, and
neither would reach the rational points of the problem, where `S` is not fixed.

## 7. Files

- `<workspace>/next/moonshot/sunit/sunit_checks.py`, `sunit_checks.txt` (items 1–6 of §4;
  `python3 -I sunit_checks.py ../hits_40_40.json`, about 15 s)
- `<workspace>/next/moonshot/sunit/r2_scan.py`, `r2_scan.txt` (item 6, integer version;
  `python3 -I r2_scan.py K p1 p2 [p3]`)
- this report, `<workspace>/reports/moon_sunit.md`
