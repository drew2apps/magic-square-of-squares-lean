> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push3_cong.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 00837f104d87e867…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. rev010_B MUST 2 (Theorem T / Corollary F against X8's R3 and XF-8), MUST 3 (what the rank-0 inputs rest on; it replaces "Rank-0 claims not independently re-checked"), SHOULD 7 ("g > 0 squarefree, g ≠ 1") and SHOULD 9 (Najman: Math. J. Okayama Univ. 53 (2011) is arXiv:1005.0558, not 1005.0560) are applied in `LEDGER.md`. `thm1d_verify_out.txt` is a clean rerun by INT010 on the integration tree (8 December 2026, 22 s on one core; stdout only): the research copy held a crashed run (a `PariError` traceback in part (b)) followed by a complete rerun, and the clean rerun gives the same numbers (25,545 `a_p` agreements, 760 of 760 wrong twists separated, 2,670 points non-torsion).

# push3_cong: the congruent-number filter for every class, and W reduced to congruent numbers

Written with Claude (an AI model). Tier D: nothing here has been read by a person. No novelty claimed (prior-art
search at the end). Nothing sent, pushed or committed. Work folder `<workspace>/next/push3/cong/` (every
file labelled). Times UTC, 8 December 2026.

## VERDICT (final, 05:39 UTC; hard stop extended to 07:00 by the coordinator)
1. **H1 holds, in a stronger form than the brief's sketch (Theorem 1(d), proof below, Tier D).** For every squarefree
   d and every Q(i)-point (U : V : y) of D_d: d y^2 = s1^2 U^4 - s2^2 V^4 with UV != 0, phi(U:V:y) =
   (d s1^2 U^2/V^2, d^2 s1^2 y U/V^3) is a point of INFINITE order on E_{dm} (m = s1 s2), so rank E_{core(dm)}(Q) >= 1.
   If n = core(d m) is not congruent, the class e = d occurs at NO sigma != 0 of F_tau: no exceptional torsion points
   (D_d(Q(i)) is then empty for d != 1 and the four points with UV = 0 for d = 1). Bookkeeping n = core(kappa m) for
   every class (even ones included): 25,545 a_p checks, 0 failures; wrong twist separated 760/760; 2,670 actual
   Q(i)-points all non-torsion. Kill test not triggered.
2. **Filter:** 108 of 156 violations killed (lead's count reproduced), 652,328 of the 1,105,475 joint survivors at
   r, p <= 1000. Tunnell confirms all 109 rank-0 claims with n <= 10^7 and proves 48 more n < 10^9 non-congruent that
   ellrank cannot (27,527 more pairs).
3. **New: Theorem T** [rev010_B MUST 2, noted by INT010: not new; X8's step C (R3) read on the f-class, with a stronger hypothesis; see `LEDGER.md`] (the same equations read in the other variable; the f-class analogue of Theorem 1(d)): on
   F_tau the class f = d is impossible at non-degenerate sigma if F_tau^{(d)} and F_tau^{(-d)}, F_tau: y^2 =
   x(x - b^2)(x + a^2), both have rank 0 (torsion condition; for d = 1 the degenerate sigma are the only exceptions).
   F is not isogenous to E_n, E12, E34 or E_P. Kills 6 more violations (42 left of 156) and 84,690 more joint pairs.
   **Final: 344,595 joint survivors (221,829 with both root numbers -1), 42 violation survivors (30 both -1);
   with push2_aprime's (D1) added, 12,608 pairs on 834 fibres.** List: `next/push3/shared/survivors_after_cong.txt`.
4. **Corollary F (fibre closure, Tier D):** the degenerate points have f = 1 and sit on TORSION of F_tau^{(1)}, so if
   every class of K_B(tau) (Proposition L, law B) is killed by Theorem T -- e.g. K_B(tau) = {1} and F_tau^{(+-1)} of
   rank 0 -- then **F_tau has no non-degenerate W-point at all**, degenerate class e0 included, with no Fermat step
   and no Demjanenko-Manin. **Census: 1,889 of the 18,281 primitive fibres with r <= 300 are closed (10.3%, flat in
   r)**, e.g. 4+i, 5+2i, 6+5i, 8+3i, 9+2i. Checked: on closed fibres the relaxed f = 1 curve has only trivial
   Q(i)-points, on open ones it has others. [rev010_B MUST 3, applied by INT010; it replaces "Rank-0 inputs rest on PARI ellrank (not independently re-checked)."] Rank-0 inputs: PARI 2.17.4 `ellrank` upper bound 0, using PARI's Cassels-Tate pairing whenever dim Sel_2 = 4. On 50 random closed fibres an independent full 2-descent, L(E,1) != 0 (conductor < 2e12) or a Q-isogenous curve with 2-Selmer bound 0 certifies both twists on 28; on 22 the input is PARI's pairing alone. On the 23 closed fibres with K_B != {1} every twist F^(+-d), d != 1, has dim Sel_2 >= 4, so those closures rest on the pairing (one, 15 + 2i, is also certified by L-values).
5. **H2:** every W-point gives two congruent numbers n1 = core(g m(tau)), n2 = core(g' m(sigma)) with explicit
   triangles (trace construction, 2,115 checked) plus positive-rank twists F_sigma^{(+-g)}, F_tau^{(+-g')}.
6. **H3 dead as a closing law:** root numbers and 2-Selmer ranks (Monsky = ellrank on all 4,418 n) of the two sides
   are independent (chi^2 9.7 on 16 dof; no fibre bias). The pair-level congruent-number route is a filter, not a
   closing argument; the closing potential is in Corollary F (fibre level, f-side).
7. Prior art: the method is Najman's (arXiv 1005.1528); known magic-square/congruent-number links (Auel-Singer arXiv
   2609.09351, Robertson, mathpages) are different; no novelty claimed.

## 04:08 Start
Read the brief, push2_aprime.md (Theorem 1, R2, R6), push2_joint.md (Step 1), the lead's scratch scripts.

## 04:25 Step 1: Theorem 1(d), statement and proof (Tier D: written by an AI model, not read by a person)

Notation as in the brief: $\tau=r+is$ primitive ($r>s>0$, $r-s$ odd, $\gcd(r,s)=1$), $s_1=r^2-s^2$, $s_2=2rs$,
$m=s_1s_2$, $a=s_1+s_2$, $b=s_1-s_2$; $E_N: Y^2=X^3-N^2X$; for $\sigma\in\mathbb Q(i)^*$,
$Z_1Z_2=s_1^2\sigma^4-s_2^2\bar\sigma^4$.

**Lemma 0 (classes).** If $z=X+iY\in\mathbb Q(i)^*$ has $N(z)=w^2$, $w>0$, then $(w+X+iY)^2=2(w+X)\,z$; so
$z\in 2(w+X)\,\mathbb Q(i)^{*2}$ if $w+X\neq0$, and $z=-w=w\,i^2$ otherwise. The class is unique in
$\mathbb Q^*/\pm\mathbb Q^{*2}$ because $\mathbb Q^*\cap\mathbb Q(i)^{*2}=\pm\mathbb Q^{*2}$. Since $2=-i(1+i)^2$,
the class $2d$ is "$i\cdot d\cdot$square". *(Identity checked numerically: asserted on every point found in `thm1d_verify.py`; it is the formula of the brief.)*

**Lemma 1 (the map).** Let $d\in\mathbb Z$ be squarefree and $D_d:\ d\,y^2=s_1^2U^4-s_2^2V^4$ (weighted projective,
weights $1,1,2$). The map, defined over $\mathbb Q$,
$$\varphi_d(U:V:y)=\Big(\frac{d\,s_1^2U^2}{V^2},\ \frac{d^2s_1^2\,yU}{V^3}\Big)$$
sends $D_d\cap\{V\neq0\}$ to $E_{dm}$. *Proof.* With $x=d s_1^2U^2/V^2$:
$x^3-d^2m^2x=d s_1^2\frac{U^2}{V^2}\cdot d^2s_1^2\frac{s_1^2U^4-s_2^2V^4}{V^4}=\frac{d^3s_1^4U^2}{V^6}\,d\,y^2
=\big(\frac{d^2s_1^2yU}{V^3}\big)^2$. $\square$ ($\varphi_d$ has degree 2: $(U:V:y)$ and $(-U:V:-y)$ have the same
image; $D_d$ is the 2-covering of $E_{dm}$ attached to the class $d$ of $x$ at the 2-torsion point $(0,0)$.)

**Lemma 2 (torsion over $\mathbb Q(i)$).** For squarefree $n\ge1$, $E_n(\mathbb Q(i))_{\rm tors}=E_n[2]=
\{O,(0,0),(\pm n,0)\}$ if $n\ge2$, and $E_1(\mathbb Q(i))_{\rm tors}\cong\mathbb Z/4\times\mathbb Z/2$ with
$x$-coordinates $\{0,\pm1,\pm i\}$. For $N=nk^2$ the isomorphism $E_N\cong E_n$, $(X,Y)\mapsto(X/k^2,Y/k^3)$, gives
torsion $x$-coordinates $\{0,\pm N\}$, plus $\pm iN$ when $n=1$. *Proof.* Odd part: for odd $\ell$,
$E(\mathbb Q(i))[\ell^\infty]=E(\mathbb Q)[\ell^\infty]\oplus E^{(-1)}(\mathbb Q)[\ell^\infty]$ (eigenspaces of complex
conjugation), $E_n^{(-1)}\cong E_n$ by $x\mapsto -x$, and $E_n(\mathbb Q)_{\rm tors}=E_n[2]$ (classical). 2-part: on
$y^2=(x-e_1)(x-e_2)(x-e_3)$ a point $T=(e_1,0)$ is halvable over $K$ iff $e_1-e_2,\ e_1-e_3\in K^{*2}$. For $T=(0,0)$:
$\pm n\in\mathbb Q(i)^{*2}$ iff $n=1$; for $T=(\pm n,0)$: $n$ and $2n$ (up to sign) squares would make $2$ a square in
$\mathbb Q(i)$, false. For $n=1$ the halves of $(0,0)$ are $(\pm i,\cdot)$ ($i^3-i=-2i=(1-i)^2$), and they are not
halvable since $\pm i\notin\mathbb Q(i)^{*2}$. $\square$ *(PARI `elltors` over `nfinit(t^2+1)`: $[4,2]$ for
$n=1,9,36$; $[2,2]$ for $n=2,3,5,6,7,10,13,14,15,21,34,41,50$. Agrees with Najman's classification, arXiv 1005.0560.)* [rev010_B SHOULD 9, INT010: the Q-coefficient list is arXiv:1005.0558 = Math. J. Okayama Univ. 53 (2011) 75-82; 1005.0560 is the complete classification.]

**Lemma 3.** $|m|=2rs(r^2-s^2)$ is neither a square nor twice a square. *Proof.* $A=rs(r^2-s^2)$ is the area of the
Pythagorean triangle $(r^2-s^2,2rs,r^2+s^2)$. $2A=k^2$ makes $2=A/(k/2)^2$ a congruent number; $2A=2k^2$ makes $1$
congruent; both are excluded by Fermat. $\square$

**Lemma 4.** $\operatorname{rank}E_N(\mathbb Q(i))=\operatorname{rank}E_N(\mathbb Q)+\operatorname{rank}
E_N^{(-1)}(\mathbb Q)=2\operatorname{rank}E_n(\mathbb Q)$, $n={\rm core}(|N|)$. (Standard eigenspace decomposition of
$E(\mathbb Q(i))\otimes\mathbb Q$; $E^{(-1)}_N\cong E_N$; $E_N\cong E_n$ over $\mathbb Q$.)

**Theorem 1(d).** Let $d$ be squarefree and $n={\rm core}(|d\,m|)$. If $(U:V:y)\in D_d(\mathbb Q(i))$ with $UV\neq0$,
then $\varphi_d(U:V:y)$ has infinite order, so $\operatorname{rank}E_n(\mathbb Q)\ge1$: **$n$ is a congruent
number.** Consequently, if $\sigma\in\mathbb Q(i)^*$ and $\kappa(Z_1Z_2(\sigma))=d$ (i.e.
$Z_1Z_2=d\gamma^2$, $\gamma\in\mathbb Q(i)^*$), then $n={\rm core}(|d\,m(\tau)|)$ is congruent. If $n$ is not
congruent, the class $d$ occurs at **no** $\sigma\neq0$ at all (degenerate or not, real or not): there is no list of
exceptional torsion points.

*Proof.* $(U:V:y)=(\sigma:\bar\sigma:\gamma)$ is a point of $D_d$ with $UV\neq0$. $x=\varphi_d^*X=d s_1^2(U/V)^2\neq0$.
By Lemma 2 a torsion point has $x\in\{0,\pm dm,\pm i\,dm\}$. $x=\pm dm$ means $(U/V)^2=\pm m/s_1^2$, so $\pm m\in
\mathbb Q(i)^{*2}\cap\mathbb Q=\pm\mathbb Q^{*2}$, i.e. $|m|$ a square; $x=\pm i\,dm$ means $\pm i m$ is a square in
$\mathbb Q(i)$, and as $i=(1+i)^2/2$ this means $|m|/2$... i.e. $2|m|$ is a square, $|m|$ twice a square. Both are
excluded by Lemma 3. So $\varphi_d(U:V:y)$ has infinite order, and Lemma 4 gives the rank. Finally $Z_1Z_2\neq0$:
$s_1^2\sigma^4=s_2^2\bar\sigma^4$ forces $s_1^2=s_2^2$ (take norms), impossible as $ab\neq0$. $\square$

**Remarks.** (1) *Unit/2 bookkeeping:* $n={\rm core}(|\kappa\cdot m|)$ for every class $\kappa$, even classes included
($\kappa=2d$ is the twist by $i$; its curve is $E_{2dm}$, not $E_{dm}$). Over $\mathbb Q(i)$ the classes $d$ and $-d$
coincide and give the same $n$. (2) *Converse direction:* $D_d$ has a $\mathbb Q(i)$-point with $UV\neq0$ iff some
$P\in E_{dm}(\mathbb Q(i))$, $x(P)\neq0$, has $x(P)\in d\,\mathbb Q(i)^{*2}$ (invert $\varphi_d$). So congruence of $n$
is necessary, not sufficient. (3) *Degenerate class:* $d={\rm core}|ab|$ gives $n={\rm core}(s_1s_2(s_1^2-s_2^2))$,
the area of the triangle $(s_1^2-s_2^2,2s_1s_2,s_1^2+s_2^2)$: never killed, consistent with the degenerate points
$\sigma\in\mathbb Q\cup i\mathbb Q\cup(1\pm i)\mathbb Q$, which map to non-torsion points $x=\pm d s_1^2$.
(4) For $d=1$ this is push2_aprime's Theorem 1, now without the torsion count. *The list the brief asked for:*
when ${\rm rank}\,E_n(\mathbb Q)=0$, $D_d(\mathbb Q(i))\subset\{UV=0\}$; $V=0$ needs $d\in\mathbb Q(i)^{*2}$ and
$U=0$ needs $-d\in\mathbb Q(i)^{*2}$, so $D_d(\mathbb Q(i))=\emptyset$ for $d\neq1$ and
$D_1(\mathbb Q(i))=\{(1:0:\pm s_1),(0:1:\pm i s_2)\}$. None is "real" ($|U|=|V|$ fails) and none is degenerate in
the sense $U^4=V^4$. (5) The exact hypothesis is just
"rank $E_n(\mathbb Q)=0$"; nothing about $\sigma$ being real, primitive or non-degenerate is needed.

**Checks (`thm1d_verify.py`, `thm1d_verify_out.txt`).** (a) $\#D_d(\mathbb F_p)=p+1-a_p(E_{{\rm core}(dm)})$ for 40
random $\tau$ ($r<30$), 19 classes $d$ (odd, even, composite), all good $p\equiv1\pmod 4$, $13\le p<400$: **25,545
agree, 0 disagree**; the wrong twist $E_{{\rm core}(2dm)}$ is separated by some $p$ on **760 of 760** $(\tau,d)$.
(b) Every $\mathbb Q(i)$-point of $D_d$ found with $U,V\in\mathbb Z[i]$, $|{\rm coords}|\le7$, 8 fibres: **2,670**
points ($32$ with $U^4=V^4$), all mapped by $\varphi_d$ onto $E_{dm}$ (PARI `ellisoncurve` over $\mathbb Q(i)$), all of
infinite order (`ellorder` = 0), all with ellrank upper bound $>0$ for $E_n$. (c) torsion as in Lemma 2.
Kill test of the brief (a point of $D_d$ off $UV=0$ with proved rank 0, or a bookkeeping error): **not triggered**.

## 04:35 Step 2: the filter (Theorem 1(d)) on the 156 violations and the 1,105,475 joint survivors
`rank_all.py` (PARI 2.17.4 `ellrank`, effort 0, every distinct n: 4,418 values, cache `rank_cache.jsonl`),
`filter_tables.py` -> `filter_tables_out.txt`. n1 = core(g m(tau)), n2 = core(g' m(sigma)); w = root number of E_n
(+ iff n = 1, 2, 3 mod 8); "0" = ellrank upper bound 0 (rank 0 proved, Cassels-Tate on Sel_2 included), "R" = upper
bound > 0. A pair is killed iff some side is "0" (Theorem 1(d) on F_tau with class e = g, on F_sigma with class g').

| set | pairs | killed | survivors | (+0,-R) | (-R,-R) | (+0,+0) | (+0,+R) | (+R,-R) | (+R,+R) |
|---|---|---|---|---|---|---|---|---|---|
| violations r,p <= 1500 | 156 | **108** | 48 | 60 | 36 | 30 | 18 | 10 | 2 |
| violations r,p <= 1000 | 56 | 46 | 10 | 20 | 8 | 14 | 12 | 2 | 0 |
| joint survivors r,p <= 1000 | 1,105,475 | **652,328** | **453,147** | 394,666 | 272,386 | 143,300 | 114,362 | 157,694 | 23,067 |

- The lead's 108 of 156 is reproduced exactly, pattern by pattern. No inconsistency: a degenerate class (g = core|ab|)
  never has a proved rank-0 n (296 pairs per side have a degenerate class; all survive on that side).
- Composition of the 1,105,475 joint survivors: (g, g') = (1, 1) on 1,048,207; exactly one class 1 on 2 x 28,606; both
  non-trivial on 56 (= the 56 violations). So at r, p <= 1000 the joint test is mostly a statement about class 1, and
  Theorem 1(d) acts there as push2_aprime's Theorem 1 (n = core m) on both sides.
- Survivors (453,147; `surv_enum1000.json`, fields tau, sigma, g, g2, n1, n2, w1, w2, rk1/rk2 = [lo, hi, s]):
  (g, g') = (1,1): 427,927; one class 1: 2 x 12,605; both non-trivial: 10. By (root number, upper bound) for the class-1
  ones: (-1 rank<=1, -1 rank<=1) 248,061; (+ bound 2, - bound 1) 145,016; (+2, +2) 21,331; (-1, -3) 10,416;
  (+2, -3) 2,988; (-3, -3) 115.
- **Tunnell as an independent check (`tunnell_check.py`, unconditional direction = Coates-Wiles + Tunnell):** all 109
  rank-0 claims with n <= 10^7 are confirmed non-congruent by Tunnell's count (0 failures). **Tunnell also proves rank
  0 where ellrank cannot** (upper bound 2 from Sha[2] that the Cassels pairing does not see): 24 values of n <= 10^8
  with w = +1, ellrank [0, 2] (`tunnell_extra.py`, `tunnell_extra.json`), e.g. 950105, 1121043, 3956010. These kill
  **16,260 more** joint survivors (none of the 48 violation survivors). So the filter's true strength is larger than
  the ellrank count; Tunnell is too slow beyond n ~ 10^8-10^9 here (most n are 10^9 - 10^15).

## 04:37 New (not in the brief): Theorem T, the SAME equation read in the other variable
The brief uses Z1 Z2 = g gamma^2 only as a curve in sigma (tau fixed), and Z3 Z4 = g' delta^2 only as a curve in tau.
Each equation is also a genus-one curve in the other variable, with a different Jacobian (not isogenous to E_n,
nor to round 2's E12/E34: j-invariants differ and a_p of all twists by +-1, +-2 differ on 4 test fibres, `fcmp.py`).

**Identity (sympy, `transposed_check.py`).** With t = sigma^2 = t1 + i t2, a_sigma = t1 + t2, b_sigma = t1 - t2,
$$Z_1=\tfrac12\big((1-i)\,b_\sigma\,\tau^2+(1+i)\,a_\sigma\,\bar\tau^2\big),\qquad
Z_2=\tfrac12\big((1+i)\,a_\sigma\,\tau^2+(1-i)\,b_\sigma\,\bar\tau^2\big),$$
so $Z_1Z_2=\tfrac12\big(R(\tau^4+\bar\tau^4)+2iS\,\tau^2\bar\tau^2\big)$, $R+iS=\sigma^4$ ($R=a_\sigma b_\sigma$,
$S=2t_1t_2$).

**Theorem T (Tier D, proof sketch checked numerically).** Let $\sigma$ be non-degenerate ($t_1t_2\neq0$), $g$
squarefree, $F_\sigma^{(g)}: y^2=x(x-g\,b_\sigma^2)(x+g\,a_\sigma^2)$. If $\operatorname{rank}F_\sigma^{(g)}(\mathbb Q)
=\operatorname{rank}F_\sigma^{(-g)}(\mathbb Q)=0$ and (for $g\neq1$; [rev010_B SHOULD 7, applied by INT010:] read "for $g>0$ squarefree, $g\neq1$") both have torsion of order 4, resp. (for $g=1$)
$|E'_1(\mathbb Q(i))_{\rm tors}|=8$, then there is no $\tau\in\mathbb Q(i)^*$ (other than $\tau\in\mathbb Q\cup
i\mathbb Q\cup(1\pm i)\mathbb Q$ when $g=1$) with $Z_1Z_2(\tau,\sigma)\in g\,\mathbb Q(i)^{*2}$. By the symmetry
$Z_3Z_4(\tau,\sigma)=Z_1Z_2(\sigma,\tau)$ the same holds for the class $g'=f_\tau$ with $F_\tau^{(\pm g')}$.

*Proof sketch.* (1) $C_g(\sigma): g y^2=\tfrac12(RU^4+2iSU^2V^2+RV^4)$ maps to
$E'_g: Y^2=X(X^2+4igSX+4g^2R^2)$ by $(X,Y)=(2gRU^2/V^2,\ 4g^2RUy/V^3)$ (direct substitution: with $A=2gR$,
$X=Au^2$, $X^2+BX+A^2=A(Au^4+Bu^2+A)$). (2) The roots of $X^2+4igSX+4g^2R^2$ are $2ig\,b_\sigma^2$ and
$-2ig\,a_\sigma^2$ ($R^2+S^2=|\sigma|^8$, $|\sigma|^4\mp S=b_\sigma^2,a_\sigma^2$); $X=2igX'$ and
$(2ig)^3=(2(1-i))^2g^3$ give $E'_g\cong F_\sigma^{(g)}$ over $\mathbb Q(i)$. (3) $\operatorname{rank}E'_g(\mathbb Q(i))
=\operatorname{rank}F^{(g)}(\mathbb Q)+\operatorname{rank}F^{(-g)}(\mathbb Q)$. (4) Torsion: odd part
$=F^{(g)}(\mathbb Q)[\rm odd]\oplus F^{(-g)}(\mathbb Q)[\rm odd]$; halving $(0,0)$ needs $\pm g\in\mathbb Q(i)^{*2}$,
halving $(g b^2,0)$ or $(-g a^2,0)$ needs $g$ and $2g$ (up to sign) squares, impossible; so for $g\neq\pm1$ the torsion is
$E'[2]$. For $g=1$ the four points $\tau\in\{1,i\}\cdot$(real) give $X=\pm2R$, of order 4; if the torsion has order 8
these are all the non-2-torsion torsion points. (5) At $(U,V)=(\tau,\bar\tau)$, $|X|=2|g||R|=2|g||a_\sigma b_\sigma|$,
while the 2-torsion has $|X|\in\{0,2|g|b_\sigma^2,2|g|a_\sigma^2\}$: equality forces $|a_\sigma|=|b_\sigma|$, i.e.
$t_1t_2=0$. So the image of a W-point is non-torsion, and one of $F^{(\pm g)}$ has positive rank. $\square$

**Equivalent fibre-level form (the f-class analogue of Theorem 1(d)).** Renaming $\tau\leftrightarrow\sigma$ and
using $Z_3Z_4(\tau,\sigma)=Z_1Z_2(\sigma,\tau)$: *on the fibre $F_\tau$ ($\tau$ fixed, $\sigma$ varying), the
class $f=\kappa(Z_3Z_4)=d$ occurs at no $\sigma\neq0$ if $F_\tau^{(d)}$ and $F_\tau^{(-d)}$,
$F_\tau: y^2=x(x-b_\tau^2)(x+a_\tau^2)$, have rank 0 and the torsion condition holds; for $d=1$ the exceptions are
exactly the degenerate $\sigma\in\mathbb Q\cup i\mathbb Q\cup(1\pm i)\mathbb Q$, where $f=1$.* So each fibre
carries two uniform filters: the e-class via $E_{{\rm core}(d\,m(\tau))}$ (Theorem 1(d)) and the f-class via
$F_\tau^{(\pm d)}$ (Theorem T). At a W-point: e_tau = g (n1), f_tau = g' ($F_\tau^{(\pm g')}$), e_sigma = g' (n2),
f_sigma = g ($F_\sigma^{(\pm g)}$).

**Checks.** Point counts $\#C_g(\mathbb F_p)=\#F_\sigma^{(g)}(\mathbb F_p)$, 40 random sigma, 8 classes, split
$p<300$: **8,210 agree, 0 disagree** (`transposed_check_out.txt`). Search $U,V\in\mathbb Z[i]$, $|{\rm coords}|\le6$,
6 sigma (`thmT_verify.py`): 796 points of $C_g$, all on $E'_g$; 772 non-torsion, **none** with both twists of proved
rank 0; the 24 torsion points all have $g=1$ and $U/V\in\{\pm1,\pm i\}$ (the trivial points of (4)).

**Effect.** On the 48 violation survivors (r, p <= 1500): Theorem T kills **6** more (3 swap pairs:
(76+51i, 1047+644i), (76+51i, 1281+292i), (1016+775i, 1281+292i) and swaps), leaving **42**
(`surv_viol156_T.json`). On the 1.1M set: see below.

## 04:38 Step 4 (H2): explicit triangles, and the reduction
**From a point of $D_g$ to a triangle.** Let $(\tau,\sigma)$ be a W-point (or any $\sigma\in\mathbb Q(i)^*$ with
$Z_1Z_2=g\gamma^2$), $N_1=g\,m(\tau)=n_1k_1^2$, $w=|\sigma|^2=p^2+q^2$, $\sigma^4=R+iS$ ($S\neq0$ iff $\sigma$
non-degenerate). Then $P=\varphi_g(\sigma:\bar\sigma:\gamma)=(g s_1^2\sigma^2/\bar\sigma^2,\ g^2s_1^2\gamma\sigma/\bar\sigma^3)
\in E_{N_1}(\mathbb Q(i))$ is non-torsion (Theorem 1(d)), and with $\bar P$ its conjugate:
$$x(P+\bar P)=\frac{g^2\,({\rm Im}\,\gamma\sigma^4)^2}{w^2S^2}-\frac{2g\,s_1^2R}{w^2},\qquad
x(P-\bar P)=-\frac{g^2\,({\rm Re}\,\gamma\sigma^4)^2}{w^2S^2}-\frac{2g\,s_1^2R}{w^2},$$
(slopes $\lambda_+=g\,{\rm Im}(\gamma\sigma^4)/(wS)$, $\lambda_-=-ig\,{\rm Re}(\gamma\sigma^4)/(wS)$; sympy-checked).
$R_+=P+\bar P\in E_{N_1}(\mathbb Q)$; $P-\bar P$ has real $x$ and imaginary $y$, so $R_-=(-x(P-\bar P),\ y(P-\bar P)/i)
\in E_{N_1}(\mathbb Q)$. Since $2P=R_++(P-\bar P)$, **at least one of $R_\pm$ has infinite order**; a rational point
$(x_0,y_0)$, $y_0\neq0$, gives the right triangle with legs $|x_0^2-N_1^2|/|y_0|$, $2N_1|x_0|/|y_0|$ and hypotenuse
$(x_0^2+N_1^2)/|y_0|$, area $N_1$; divide the sides by $k_1$ for area $n_1$. At a W-point $\gamma$ itself is explicit:
with $Z_j=X_j+iY_j$, $w_j=\sqrt{N(Z_j)}\in\mathbb Z$ and $(w_1+X_1)(w_2+X_2)=g\,k^2$ (Lemma 0),
$\gamma=(w_1+X_1+iY_1)(w_2+X_2+iY_2)/(2gk)$. So the triangle's sides are rational functions of
$r,s,p,q,w_1,w_2$ (and $k$); they are not polynomials in $r,s,p,q$ alone, since $w_1,w_2$ are the square roots that
define W. The second triangle (area $n_2={\rm core}(g'm(\sigma))$) is the same construction with
$Z_3Z_4(\tau,\sigma)=Z_1Z_2(\sigma,\tau)$, i.e. roles of $\tau,\sigma$ and $(Z_1,Z_2)\to(Z_3,Z_4)$ swapped.
**Check (`h2_triangles.py`, `h2_triangles_out.txt`):** on all 2,115 $\mathbb Q(i)$-points of $D_d$ with
$U,V\in\mathbb Z[i]$, $|{\rm coords}|\le7$, 8 fibres (general $U,V$, using $\overline{\varphi(U,V,y)}=
\varphi(\bar U,\bar V,\bar y)$): $R_+$ non-torsion on 1,694, $R_-$ on 1,555, **neither on 0**; all 2,115 triangles have
rational sides with $A^2+B^2=C^2$ and area exactly $n$. Example: $\tau=2+i$, $(U,V)=(-7,-7+7i)$, $d=73$, $n=219$:
triangle $(55/4,\ 1752/55,\ 7633/220)$.

**The reduction, stated cleanly (Tier D).** A 3x3 magic square of distinct squares of the moonshot form with the
corner law at one edge ratio (`review_closure.md`) gives a W-point $(\tau,\sigma)$ with classes $g=e_\tau=f_\sigma$,
$g'=f_\tau=e_\sigma$, and then ALL of the following hold:
1. $n_1={\rm core}(g\,m(\tau))$ is a congruent number (Theorem 1(d) on $F_\tau$), with the explicit triangle above;
2. $n_2={\rm core}(g'\,m(\sigma))$ is a congruent number (Theorem 1(d) on $F_\sigma$), likewise;
3. $F_\sigma^{(g)}$ or $F_\sigma^{(-g)}$, $F_x: y^2=x(x-b_x^2)(x+a_x^2)$, has positive rank (Theorem T), with an
   explicit point by the same trace construction;
4. $F_\tau^{(g')}$ or $F_\tau^{(-g')}$ has positive rank (Theorem T, swapped).
Items 1-2 carry no information when the class is the degenerate one (g = core|ab_tau|, resp. g' = core|ab_sigma|),
whose n is always congruent; items 3-4 do not have this exemption (for g = 1 the trivial tau are excluded by
hand, see Theorem T). So: **every W-point gives two congruent numbers (trivially so on a side with degenerate class)
plus two positive-rank twists of Frey-type curves $F$.**

## 04:38 Step 3 (H3): is there a law? No structure found
`h3_stats.py` -> `h3_stats_out.txt`; `monsky.py` -> `monsky_out.txt`.
- **2-Selmer data cross-checked:** Monsky's matrix (Heath-Brown's appendix form, computed by hand from Legendre
  symbols) gives dim Sel_2(E_n) - 2 = ellrank's R + s on **all 4,418** n (0 disagreements). So the Selmer ranks used
  below do not depend on PARI's descent code.
- **Root numbers are independent across the two sides** (all 1,105,475 joint pairs): (w1, w2) = (+,+) 280,729
  observed vs 280,556 expected under independence; (+,-) 276,180 vs 276,353; (-,-) 272,386 vs 272,213. Selmer ranks
  (dim Sel_2 - 2, capped at 4) per side: chi^2 = 9.7 on 16 degrees of freedom against independence. No product law
  w(E_n1) w(E_n2) = const, no Selmer-rank relation.
- **No fibre-level bias either:** among the 1,629 fibres tau carrying class 1 in the joint data, w(E_{core m(tau)}) = +1
  on 50.40%; among all 202,861 primitive tau with r <= 1000, 49.99%. Theorem 1 kills 590 of the 821 w = +1 class-1
  fibres (72%).
- **Why no law can come from Proposition L here (explanation, not a theorem).** At r, p <= 1000 the joint survivors are
  95% class-1 pairs ((g, g') = (1, 1)), for which n1 = core m(tau) and n2 = core m(sigma) are invariants of the
  single fibres; the Theorem-1(d) survivor set is then a product (alive fibres) x (alive fibres) restricted to jointly
  passing pairs, and a pair-level correlation would need Proposition L to see the Legendre symbols among the primes of
  m(tau) itself. It does not: its conditions on g, g' are symbols (g/p) at primes p of ab N W of the OTHER fibre
  (K_B), and its conditions on h, h' (supported on ab) are symbols at primes of s1 s2 N W -- these enter the Monsky
  matrix of the degenerate-class curve n = core(ab m), which is always congruent, not that of core(g m).
- The 42 non-class-1 survivors at r, p <= 1500 (after Theorems 1(d) and T; `surv_viol1500_final.json`): root
  numbers (-,-) on 30 (22 of them with both ranks exactly 1, ellrank lower = upper = 1), (+,-) on 10, (+,+) on 2 (the
  swap pair 112+15i / 1478+1447i: rank 2 proved on one side, ellrank [0, 2] on the other). That is the expected
  profile of survivors of a "rank 0" filter, not a structure.
**Verdict on H3: dead as a closing law.** The congruent-number filter is a filter, not a closing argument: after
it, the survivors' root numbers and 2-Selmer ranks look independent of the local (Proposition L) conditions.

## 04:39 Step 5: prior art (web search only; 4 queries; no full-text arXiv search beyond the hits)
Queries: "congruent number" "magic square of squares"; Najman x^4 +- y^4 = iz^2 Gaussian integers torsion Q(i);
magic square of squares congruent number elliptic curve right triangles areas reduction arXiv; quartic a^2x^4 - b^2y^4
twist Gaussian rationals congruent number curve rank over Q(i).
- **Method of Theorem 1(d) is standard:** F. Najman, "The Diophantine equation x^4 +- y^4 = iz^2 in Gaussian
  integers", Amer. Math. Monthly 117 (2010), arXiv 1005.1528 (rank over Q(i) = rank over Q + rank of the -1 twist,
  plus Q(i)-torsion); torsion over Q(i): Najman, arXiv 1005.0560 and Math. J. Okayama Univ. 53 (2011) 75-82 [rev010_B SHOULD 9, INT010: the Okayama paper is arXiv:1005.0558; 1005.0560 is the complete classification] (E_1 has
  Z/2 x Z/4 over Q(i), as in Lemma 2); a x^4 + b y^4 = c z^2 over Z[i]: Izadi-Khoshnam, Bull. Aust. Math. Soc. (2015);
  congruent-number curves over Q(i): B. Savoie, arXiv 2506.17605 (2025); rank criteria via Q(i) and twists:
  arXiv 2611.08029 (2026).
- **Magic squares of squares and congruent numbers (known links, different from ours):** A. Auel - B. Singer,
  "The algebraic geometry of 3-by-3 magic squares of squares", arXiv 2609.09351 (Sept 2026): the M = 0 section splits
  over Q(i) into 16 curves isomorphic to y^2 = x^3 - x, and for congruent d there are infinitely many M = 0 points over
  Q(i, sqrt d) (their Prop. 3.4); they credit Robertson for a different link (a magic square of squares as points in
  arithmetic progression on a congruent-number curve). K. S. Brown (mathpages, "Discordance impedes square magic"): a
  magic square of squares gives four rational right triangles on a common hypotenuse with areas A1 + A2 = A3,
  A1 - A2 = A4. O. M. Cain, arXiv 1908.03236: the problem as quartics with factorisation constraints over an abelian
  extension of Q, and notes the known congruent-number connection.
- **Not found:** the statement "a W-point with classes (g, g') forces core(g m(tau)) and core(g' m(sigma)) congruent",
  or the transposed curves F_x^{(+-g)}. They are routine applications of the standard method to this repository's
  parametrisation; **no novelty is claimed.** Not searched: Fujiwara's theta-congruent numbers in depth (one hit,
  Selder-Spindler arXiv 1408.1522, not relevant to the reduction).

## 04:42 What the next round should do with the survivors
- **Inputs:** `cong/surv_viol1500_final.json` (42 non-class-1 violation pairs after Theorems 1(d) and T, with root
  numbers, ellrank data and the F-curve data), `cong/surv_enum1000_final.json` (joint survivors at r, p <= 1000 after
  Theorem 1(d) + Tunnell + Theorem T; one row per pair: tau, sigma, g, g', n1, n2, w1, w2, ellrank [lo, hi, s] per
  side), caches `rank_cache.jsonl` (E_n for 4,418 n), `transposed_cache.jsonl` (F_x^{(+-g)}: ranks, torsion, root
  numbers), `tunnell_extra.json`, `tunnell_big.jsonl`.
- **Prompt 2 (other Q(i)-quotients):** every quotient of the sigma-model also has a TRANSPOSED reading (the same
  equation as a curve in tau for fixed sigma). For e = kappa(Z1 Z2) this gives Theorem T, which is independent of
  Theorem 1(d) (it killed pairs with both E_n of rank 1). Apply the same transposition to each new quotient (Z_i Z_j
  products): it doubles the number of independent filters at no conceptual cost. Use the identity
  Z1 = ((1-i) b_sigma tau^2 + (1+i) a_sigma conj(tau)^2)/2, Z2 = ((1+i) a_sigma tau^2 + (1-i) b_sigma conj(tau)^2)/2
  (and Z3, Z4 by the swap).
- **Rank-0 certification is the bottleneck, not the theory.** 648 survivor n have w = +1 and ellrank [0, 2] (or more):
  most are probably rank 0 with Sha[2] != 0 (Tunnell proved 24 + those in `tunnell_big.jsonl` of the n <= 10^9 tested). A
  faster Tunnell count (theta-series product, or the Monsky/Tian-Yuan-Zhang style 2-part BSD criteria for E_n) or a
  4-descent would kill a large further share. Pairs with a w = -1 side cannot be killed by any rank-0 method on that
  side (parity); there the transposed curves and prompt 2's quotients are the only tools.
- **Prompt 3 (degenerate class):** Theorem 1(d) is silent on the degenerate class e0 = core|ab| (n0 = core(ab m) is
  the area of (s1^2 - s2^2, 2 s1 s2, s1^2 + s2^2), always congruent), but **Theorem T is not**: for g = e0 the
  transposed curve F_sigma^{(e0)} has no built-in rational point, so Theorem T can exclude the degenerate class of
  F_tau PAIR BY PAIR from the sigma side (a per-sigma statement, not a fibre-level one; 296 joint pairs per side have
  a degenerate class at r, p <= 1000, effect in the final table). Worth testing in prompt 3 before the
  Demjanenko-Manin machinery.
- **Prompt 3 / closure work:** Corollary F already closes the degenerate class on ~10% of fibres (list in
  `cong/fibres_closed_corF.json`); prompt 3's Demjanenko-Manin route is needed only on fibres where F_tau^{(1)} or
  F_tau^{(-1)} has positive rank, and there the f-side curve F_tau^{(1)} (whose degenerate points are TORSION) is a
  better host for a Chabauty/DM or Mordell-Weil-sieve argument than E_{n0} (whose degenerate points are non-torsion):
  with rank F^{(1)} + rank F^{(-1)} = 1, the real points form a rank-1 set and plain elliptic Chabauty over Q(i) may
  apply. Recommended next step: on the rank-sum-1 fibres, Mordell-Weil sieve for "X = 2R (sigma/conj sigma)^2 with
  |X| = 2|R|" (the unit-circle condition) on F_tau^{(+-1)}.
- **Independent rank checks** for the 1,889 closed fibres (second descent implementation or analytic rank where the
  conductor allows) would move Corollary F's census from "PARI says" to "checked twice".
- **Do not** look for a root-number or Selmer law between the two sides: step 3 found none (independent to chi^2
  precision on 1.1M pairs).

## Files (all in `<workspace>/next/push3/cong/`, each labelled "Written with Claude (an AI model)")
- `count_n.py` (distinct n; `rows_key2n.pkl`), `rank_all.py` -> `rank_cache.jsonl`, `rank_all.log` (ellrank of E_n).
- `thm1d_verify.py` -> `thm1d_verify_out.txt` (Theorem 1(d): a_p, torsion over Q(i), explicit map on points).
- `filter_tables.py` -> `filter_tables_out.txt`, `surv_viol156.json`, `surv_enum1000.json` (step 2).
- `tunnell_check.py` -> `tunnell_out.txt`; `tunnell_extra.py` -> `tunnell_extra.json`, `tunnell_extra_out.txt`
  (n <= 10^8); `tunnell_big.py` -> `tunnell_big.jsonl` (10^8 < n < 10^9: 24 of 76 non-congruent).
- `transposed_check.py` -> `transposed_check_out.txt` (Theorem T identities and point counts); `thmT_verify.py` ->
  `thmT_verify_out.txt` (points); `fcmp.py` -> `fcmp_out.txt` (F vs E12/E34); `transposed_filter.py` ->
  `surv_viol156_T.json`; `transposed_filter_viol.py` -> `viol156_T.json` (Theorem T alone on all 156);
  `transposed_keys.py` -> `transposed_cache.jsonl`, `tors1_cache.jsonl`, `transposed_keys_dead.json` (1.1M set).
- `h2_triangles.py` -> `h2_triangles_out.txt` (step 4); `h3_stats.py` -> `h3_stats_out.txt`, `monsky.py` ->
  `monsky_out.txt` (step 3); `surv_stats.py`; `final_filter.py` -> `final_filter_out.txt`,
  `surv_enum1000_final.json`, `surv_viol1500_final.json` (final survivor lists).
- `fcmp2.py` -> `fcmp2_out.txt` (F vs E_P); `fclass1_check.py` -> `fclass1_check_out.txt`; `corF_check.py` ->
  `corF_check_out.txt` (Corollary F check); `fibre_close.py` -> `fibre_close_0/1.jsonl`; `fibre_close_summary.py` ->
  `fibre_close_summary.txt`, `fibres_closed_corF.json` (1,889 closed fibres, r <= 300); `write_shared.py` ->
  `next/push3/shared/survivors_after_cong.txt`.

## 04:55 Final filter table (Theorem 1(d) + Tunnell + Theorem T), `final_filter.py` -> `final_filter_out.txt`
| set | pairs | after Thm 1(d) | + Tunnell (n < 10^9) | + Theorem T | survivors | both root numbers -1 |
|---|---|---|---|---|---|---|
| violations r,p <= 1500 | 156 | 48 | 48 | 42 | **42** | 30 |
| joint survivors r,p <= 1000 | 1,105,475 | 453,147 | -27,527 | -84,690 (union with Tunnell: -108,552) | **344,595** | 221,829 |
- Theorem T alone on all 156 violations kills 12 (6 overlap with Theorem 1(d)); union 114 of 156.
- Tunnell: 24 n <= 10^8 and 24 of the 76 survivor n in (10^8, 10^9) with ellrank [0, 2] are proved non-congruent
  (`tunnell_extra.json`, `tunnell_big.jsonl`).
- Theorem T keys (fibre, class) on the 1.1M set: 2,977 keys, 295 dead (277 of the 2,610 class-1 keys, 18 of 367
  others); every class-1 key with both twists of rank 0 had Q(i)-torsion of order 8 (277/277).
- Degenerate-class pairs (g = core|ab| on a side): 376 among the Theorem-1(d) survivors; Theorem T kills 68 of them,
  12 on the degenerate side itself (the class Theorem 1(d) can never touch).
- Survivors by (w, ellrank upper bound): (-1, -1) 211,468; (+2, -1) 106,398; (+2, +2) 13,716; (-1, -3) 10,232;
  (+2, -3) 2,584; (-3, -3) 129; others 68. Composition: (g, g') = (1, 1) 323,563; one class 1: 2 x 10,511; neither: 10.
- **Combined with push2_aprime's (D1)** (round 2, Tier D, a class-1 side with a prime 5 mod 8 to an odd power in
  x^2 - y^2): D1 alone kills 437,184 of the 453,147 Theorem-1(d) survivors (the joint enumeration did not use it);
  all uniform filters together leave **12,608 pairs on 834 fibres**, 7,349 of them with both root numbers -1.

## 05:01 Shared file (coordinator's request, written outside the work folder on the coordinator's instruction)
`<workspace>/next/push3/shared/survivors_after_cong.txt` (23 MB, labelled, `write_shared.py`): one row per
surviving pair, both orientations: set (J1000 / V1500), tau, sigma, g, g', n1, w1, ellrank(E_n1), n2, w2,
ellrank(E_n2), both_odd flag, D1 flag. Rows: J1000 344,595 (both root numbers odd: 221,829; also excluded by (D1):
331,987; left after (D1): 12,608, both odd 7,349), V1500 42 (both odd 30; (D1) kills none, they have no class 1).

## 05:02 Corollary F (fibre closure; Tier D; this is the strongest consequence found)
**Asymmetry between e and f.** The degenerate points of F_tau (sigma real or in (1 +- i)Q) have (e, f) = (core|ab|, 1).
On the e-side they map to NON-torsion points of E_{n0} (Theorem 1(d), Remark 3), so no rank argument can remove e0.
On the f-side they map to the four TORSION points X = +-2R of E'_1 ~ F_tau^{(1)} (Theorem T, step (4)). So when
F_tau^{(1)} and F_tau^{(-1)} have rank 0, the f-class 1 is impossible at every non-degenerate sigma.
**Corollary F.** Let tau be primitive. Suppose every class d in K_B(tau) (Proposition L's law B: f_tau in K_B(tau)
at every non-degenerate W-point) satisfies: rank F_tau^{(d)}(Q) = rank F_tau^{(-d)}(Q) = 0, with torsion of order 4
each if d != 1 and |F_tau^{(1)}(Q(i))_tors| = 8 if d = 1. Then **F_tau contains no non-degenerate W-point.** In
particular this holds when K_B(tau) = {1} (about 92% of fibres by the bad primes alone, push_lawAB) and
F_tau^{(+-1)} both have rank 0 (43 of the 331 fibres with r <= 40; 277 of 2,610 class-1 keys in the joint data).
*Proof.* Proposition L gives f_tau in K_B(tau); Theorem T (fibre form) excludes every element of K_B(tau) at
non-degenerate sigma. $\square$ (Inputs: Proposition L (hand proof, Tier D, not read by a person), Theorem T (this
report), PARI rank upper bounds and torsion.)
This removes the degenerate class (e0, 1) on those fibres without any Fermat step or Demjanenko-Manin argument: it
is exactly what prompt 3 is after, on the subset of fibres where the f-side curves have rank 0. Census of closed
fibres (r <= 100, both parts of `fibre_close.py`): in progress.
Sanity (`fclass1_check.py`): on the 331 fibres r <= 40, no non-degenerate sigma with p <= 200 has f = 1 at all (also
on the fibres with positive rank), so the search does not discriminate; the meaningful checks are the 8,210 point
counts and the 796 Q(i)-points of Theorem T (none with both twists of rank 0 except the trivial torsion ones).

## 05:05 Corollary F: census r <= 100, and a discriminating check
`fibre_close.py` (K_B(tau) from push_lawAB's `crit_2_150_nolaw5.json`, i.e. bad-prime lemmas only; every element of
K_B tested with Theorem T) -> `fibre_close_*.jsonl`, `fibre_close_summary.py` -> `fibre_close_summary.txt`,
`fibres_closed_corF.json`.
| r range | fibres | closed by Corollary F | K_B = {1}: fibres / closed | K_B != {1}: fibres / closed |
|---|---|---|---|---|
| 2-50 | 518 | 56 (10.8%) | 482 / 55 | 36 / 1 |
| 51-100 | 1,522 | 149 (9.8%) | 1,395 / 147 | 127 / 2 |
| total r <= 100 | 2,040 | **205 (10.0%)** | | |
First closed fibres: 4+i, 5+2i, 6+5i, 8+3i, 9+2i, 11+2i, 12+i, 14+i, 15+2i, 17+2i, 17+4i, 17+10i, 19+2i, 20+i, ...
On each of these 205 fibres F_tau has **no non-degenerate W-point** (given Proposition L and PARI's rank bounds and
torsion; Tier D).
**Discriminating check (`corF_check.py`):** Q(i)-points (U, V independent in Z[i], |coords| <= 8) of the relaxed
f = 1 curve y^2 = (R(U^4 + V^4) + 2iS U^2 V^2)/2, R + iS = tau^4: on 25 closed fibres, 100 points, **all trivial**
(U/V in {+-1, +-i}); on 25 open fibres with K_B = {1}, 100 trivial and **22 non-trivial** points (on 2 fibres). So
the rank-0 input does what it should, and the relaxed curve is not empty for a trivial reason.
Census r <= 300 (crit_151_300_nolaw5.json added) running.

## 05:38 Corollary F: census complete for r <= 300 (`fibre_close_summary.txt`, `fibres_closed_corF.json`)
| r range | fibres | closed | % | K_B = {1}: fibres / closed | K_B != {1}: fibres / closed |
|---|---|---|---|---|---|
| 2-50 | 518 | 56 | 10.8 | 482 / 55 | 36 / 1 |
| 51-100 | 1,522 | 149 | 9.8 | 1,395 / 147 | 127 / 2 |
| 101-150 | 2,542 | 262 | 10.3 | 2,364 / 259 | 178 / 3 |
| 151-200 | 3,574 | 384 | 10.7 | 3,293 / 381 | 281 / 3 |
| 201-250 | 4,551 | 490 | 10.8 | 4,193 / 484 | 358 / 6 |
| 251-300 | 5,574 | 548 | 9.8 | 5,139 / 540 | 435 / 8 |
| **total** | **18,281** | **1,889** | **10.3** | 16,866 / 1,846 | 1,415 / 23 |
The proportion is flat in r (no decay), as expected if it is governed by the rank-0 frequency of the twist pair
F_tau^{(+-1)}. Inputs per closed fibre: K_B(tau) from push_lawAB (bad-prime lemmas only), PARI ellrank upper bounds 0
for F_tau^{(+-d)}, d in K_B(tau), and torsion (elltors over Q, and over nfinit(t^2+1) for d = 1). Rank-0 claims not
independently re-checked (Tunnell is not available for these non-CM curves); a sample re-run with a second method
(e.g. Magma's TwoDescent, or analytic rank via `ellanalyticrank` on small conductors) is the obvious next check.
