> Integrator's note (i20, run 20; an AI model, not read by a person): the report of REF20A, the separate hostile review of agent g1f's fixes and note G1B_NOTE.md (G1-B) and of agent g1p's G1P.md (the conditional statement C1 and the 16 curves of genus 1), copied unedited from the conductor's reports folder (`reports/ref20a.md`, Final of 04:44 UTC 2 December 2026; sha256 cc18efcd16d431ef…). Verdict: no error in G1-B, G1-Z, G1-n, the inequalities, the certificate or the scan; G1-B holds given Remark G; C1 holds as a formal implication; one MUST (M-1: a false ramification criterion in g1f's M2 text, no number changes), three SHOULD (S-1 to S-3) and nits. Applied by i20 in `experiments/genus1_bound/` (its `README.md` lists each change); its tier-D statements and its list of what is not safe are `LEDGER.md`'s section "Genus 1 (run 20)". Its own programs (`ref20a/…`: a_check.py, z_numeric.py, m2_monodromy.py, b_*.py, c_*.py) are not in this repository. Paths in it are the conductor's machine.

Written by an AI model (ref20a), not read by a person.

# REF20A report: hostile review of G1F (G1B_NOTE.md, M1/M2 fixes) and G1P (C1, the 16 curves)

Started: Wed Dec  2 02:15:33 UTC 2026

## Log
- 02:15 UTC: read brief_ref20a.md and BRIEF_COMMON20.md; created scratch /home/claude/conductor/ref20a (git init). Not reading reports/g1f.md, reports/g1p.md until own verdicts written.
- 02:21 UTC: read g1f/G1B_NOTE.md, the G1C.md diff g1c -> g1f (section 11, M1/M2 text), g1p/G1P.md, reports/refg1b.md (allowed). Not read: reports/g1f.md, reports/g1p.md. Plan: (1) literature checks (Miyaoka pages, Ciliberto-Roulleau, Stoll-Testa, Auel-Singer, Kepler71, Rome-Yamagishi, VA survey); (2) own code for A; (3) own enumeration + gen_prop attack + transcripts for B; (4) own code for the 16 curves (C).
- First hand finding (to be confirmed by computation): G1F's M2 text says C_Z -> C is ramified *exactly* at branches meeting >= 2 of the 3 cell lines oddly (Pauli monodromy of order 4). REFG1B's criterion was "odd intersection of the C-branch with E_x". These differ for weight-0 branches: an ordinary cusp of Gamma at a triple point P with tangent not a cell line has intersection multiplicities (2,2,2) (weight 0) but local monodromy (abc)^2 = z^2 != 1, so the lift is ramified. Conclusion of M2 (max(2304, B(sigma)); S1 = 1 => d <= 1152) is not affected (the error is in the conservative direction).
- 02:22 UTC: Miyaoka 2008 read through WebFetch (a page-summarising reader; not the printed page, not by a person) of the EMS Press file https://ems.press/content/serial-article-files/41034?nt=1 (two passes). Running headers 404..417 seen. Theorem 1.3 starts p. 404, display of (i) runs onto p. 405, (ii)/(iii) p. 405. Remark G p. 408 ("G. In the subsequent proof, we do not use the irreducibility of C." + reduced reducible C with g(C) - 1 = sum(g(C_i) - 1); no third sentence; remarks A-G only). Conventions p. 408. Section 3 set-up p. 411 fixes alpha in [0,1] cap Q and lists "C an irreducible curve on X"; "connected" occurs once, p. 412 (log resolution: "a disjoint union of s connected trees of P1's"). Prop. 3.2, Lemma 3.3 p. 414; Prop. 3.5 p. 415 (adjunction C^2 + CK - sum m_i(m_i - 1) = 2g - 2 is where g enters); proof of Thm 1.3 pp. 415-416. => G1B_NOTE's page numbers are right except: the proof of Thm 1.3 runs to p. 416, and the reading list omits pp. 409-413 (the 'subsequent proof' Remark G refers to starts after p. 408; the symbol list on p. 411 says "C an irreducible curve").
- 02:23 UTC: prior-art spot checks (WebFetch = page reader; local clone for Kepler71): (1) Stoll-Testa arXiv:1009.0388 (v3 24 Sep 2026, title now "Curves on the surface of cuboids", DOI 10.1090/mcom/4238): sec. 7 "Curves of low degree on S-bar", Question 7.5 and the Bombieri-Lang sentence quoted by G1P confirmed verbatim; G = the 140 curves (48 exceptional, 32 conics, 12 + 48 genus 1). (2) Auel-Singer arXiv:2609.09351v1: Prop. 3.3 (16 smooth elliptic curves ~ y^2 = x^3 - x over Q(i)), Prop. 3.4 (U has infinitely many points with M = 0 over Q(i, sqrt d), d congruent), Remark 3.5 (Z/2 + Z/4 over Q(i), ref [41] = LMFDB; "previously proved by Sallows", ref [8] = Boyer's website) all confirmed. (3) Kepler71 THEOREM_INFINITY_CONSTRAINTS_2026-09-14_FROM_CODEX.md sec. 6 (commit 6e6297e, 14 Sep 2026; clone head d18639c): Proposition (non-density of U(Q) => infinitude only via a curve of geometric genus 0 or 1 with infinitely many points in U; Faltings; Galois-conjugate components) and route (7) confirmed; it also says Bombieri-Lang predicts the non-density. G1P's description is accurate.
- 02:25 UTC: Varilly-Alvarado's survey (NSF PAR 10339137; read via WebFetch): bibliography up to 2019 (cites BTVA arXiv:1912.08908), acknowledges JMM 2020; Rome-Yamagishi cite it as [VA21]. So it predates Rome-Yamagishi (2024), and G1P's table calling Rome-Yamagishi the "earliest close statement found" contradicts its own next row (nit). Repository: MOONSHOT_M3.md sec. 8 lists "the Q(i)-points of the centre-zero curves (M3-10)" as added; the same file (sec. 4, item 2) cites "Auel-Singer, Propositions 3.3-3.5 as read" but not for M3-10 -> G1P's M3-10 correction is right in substance.
- 02:27 UTC: ref20a/a_check.py (own code, exact; 39 checks, ALL PASS, 13 s): arrangement (8 triple, 12 double, per-line counts, progressions, l_i + l_k = 2 l_m), e(V) = 512, K_V^2 = 576, chi(O_V~) = 112, K_Z^2 = 1152, e(Z) = 768, chi(O_Z) = 160, e_orb = 3/2, Z' (896, 1024, 160), chart identity, G1-n spot check (mult = 4m for random h, m = 1..3); the three forms F_V, F_Z, F_Z' derived symbolically from Miyaoka's M(alpha) with the note's table equal the note's forms identically; dM/d(g-1) = 3 alpha(2 - alpha); certificate at d0 = 154 (maxima -2.0915e-5, -4.0409e-5, -1.0453e-3, exact), d-derivatives as in the note; direct check at d = 154 on a 7/40 S1-grid; lattice scan d <= 400: survivors d >= 148 are (148,169), (149,170), (150,171), (151,172), (152,173); D(S1) table identical; d = 153: no quarter-integer survivor. Controls (152,173) survives, (153,174), (154,175) killed; without F_Z or F_Z' survivors at d = 400. Started z_numeric.py (background).
- 02:33 UTC: z_numeric.py (NUMERIC, mpmath 30 digits; evidence): sqrt(F) continued along loops in V around generic points of every component over all 9 cell lines: 0 of 1152 loops change sign (w^2 = F etale over the smooth part); along xi -> -xi at each of the 256 nodes sqrt(F) changes sign at all 256 (ramified: Z smooth, one point over each node). Control F_bad = F*z00/(factor of row -1): 128 loops (centre line) flip and the nodes over that row become unramified, as predicted. Lemma G1-Z confirmed numerically, independently of the note's local argument (which I also re-derived by hand: holds; the meromorphic h when 00 = m_P is harmless).
- 02:33 UTC: B. b_enum.py (own enumerator, own key = (lines through the image, odd set), tag S; 101 odd-point types; D4 on cells): 48 quintic classes, == g1f's v3 (all 48 parity-ok, distinct); v2 (39) subset; v3 - v2 == REFG1B's m9 (9); old key (label, odd lines) merges my 48 to exactly 39 (reproduces the bug); minimal S1 distribution 1:1, 2:8, 3:16, 4:13, 5:10 (= REFG1B); the 9 new: S1min 3,3,3,5,5,5,5,5,5. Quartic: 73 classes with even parity and sum t >= 10, 21 after the N-filters (re-derived: N1 <= 4, N_B <= 1, <= 2 lines per odd pair) == g1f configs_d4_v2.json.
- 02:33 UTC: gen_prop.py read line by line. Derived orders: rule ord(c3) >= min(ord c1, ord c2) for three concurrent cell lines (any one is a combination of the other two) applied to valid lower bounds, then parity rounding (true order has the declared parity; even lines through the image have order >= 2): SOUND (my proof, not sampling). Resulting per-type orders T (1,1,1), T2 (1,1 | 2), T1 (3 | 2,2), D (1,1), D1 (1 | 2), S 1 = my own type rule; gen_prop.setup equals my rule on all 48 classes (b_transcript.py). Quotient by the derived orders is constant x square because derived and true orders have the same parity; SqCond identities vanish on kappa*(quadratic)^2 (checked by hand). A wrong (too high) order would exclude genuine solutions and could turn a non-unit ideal into a unit one; none found. The ">5 => impossible" shortcut (v3 #44, #47) needs f_c != 0, true for a quintic (else the image is a cell line).
- 02:33 UTC: g1f transcript (b_transcript.py, b_diff.py): 9 prop blocks, k = 0..8 once each; config line == REFG1B m9[k]; imgs/ords == my derivation; each block == prop/g1f_pr_k.m byte for byte; verdict "config k: 56 equations; before rank saturation unit; after: unit", no warning. The sent text differs from today's gen_prop.py output only by the later S-point extension (stype/other/nz; nz = c2 c3 c4 without S points): equivalent systems. Mutated-orders control detected. g1c transcript (b_g1c_transcript.py, own parser + my D4 key): all 39 v2 classes have a unit verdict in a degree-5 block containing them; 32, 33, 35, 38 via both cases e1 != 0 and (e1 = 0, e4 != 0) (case split re-derived: E = t(e1 t^3 + ... + e4); Rabinowitsch Ec[5] = e4 and Ec[2] = e1 = 0 checked in the request text); kill test: none of the 9 new classes appears.
- 02:37 UTC: C. c_check.py (own code, SymPy exact + PARI 2.17 via cypari2; 38 checks, ALL PASS, 61 s): Lucas square = the 9 cell forms; on z00 = 0 the six quadrics span exactly G1P's J; all 16 C_eps on V; C0 smooth (Groebner, powers of all variables in the Jacobian ideal); conjugation C_eps -> C_-eps, C_eps cap C_-eps = empty, no real point; C0: Z^2 = s^4 - 6s^2 + 1, I = 48, J = 0, Jacobian x^3 - 1296x ~ x^3 - x over Q (1296 = 6^4), PARI ellfromeqn + ellisisom agree, Q-point (1:0:1:1); y^2 = x^3 + 4x not ~ E over Q, ~ over Q(i) ((1+i)^4 = -4). Rank: PARI ellrank(E) = [0,0], twist by -4 ~ E, L(E,1) = 0.6555 (evidence); control y^2 = x^3 - 25x rank 1. Torsion over Q(i): PARI elltors 8 [4,2]; #E(F_5) = #E(F_13) = 8, #E(F_17) = 16; 2(i, 1-i) = (0,0). The 8 listed points on C0; 16 x 8 incidences = 64 distinct points, each on 2 curves, each with 3 zero coordinates forming a progression, images (0:1:0), (0:0:1), 32 + 32 = the full fibres, <= 3 distinct entries; search over Z[i] box finds exactly 8 points. Q(i, sqrt5): (41 : 12 sqrt5 : 49 : 31) on C0 gives a centre-0 magic square with nine distinct square entries {0, +-720, +-961, +-1681, +-2401} = l_c(0, 1681, 720): Auel-Singer Prop. 3.4 instance confirmed.
- 02:39 UTC: M2 / G1-B0. Re-derived by hand: split case min_alpha M = 1152 - 2304x/(x + 2304) (x = Td, Hodge bound C'^2 <= (C'K)^2/K^2), negative iff x > 2304, alpha* = 3/(x/512 + 9/2); non-split (g - 1 <= sigma x/4 from rho <= S1 T/2 per component), alpha* = 2(3 - 3sigma/4)/(x/128 + 9 - 3sigma/2), negative iff x > B(sigma) for sigma < 4 - 2sqrt2; S1 = 1 => d <= 1152 (9d <= 10377 - 1729.125/d); S1 = 1 cannot split (the component meets some E_x over P by symmetry, C.sum E_x = 128/N > 0, and a smooth branch has weight >= 2). So the corrected G1-B0 (max(2304, B(sigma)); 2304 at S1 = 0; 1152 at S1 = 1) HOLDS. But the stated ramification criterion is WRONG: m2_monodromy.py (numeric continuation of the 16 sheets of Psi over test branches): weight 3 (1,1,1) and weight 2 (1,2,1) ramified, weight 1 (3,2,2) unramified, as claimed; but weight-0 branches: ordinary cusp with tangent not a cell line (2,2,2) RAMIFIED, cusp tangent to a line (2,4,2) RAMIFIED, (4,4,4) unramified. So "ramified exactly at branches meeting >= 2 of the 3 lines oddly" is false; REFG1B's criterion (odd intersection of the C-branch with E_x) is the correct one. Error is in the conservative direction (it only adds split cases): no numerical consequence.
- 02:42 UTC: b_prop_ctrl.py: the PROP system (gen_prop.sympy_system, derived orders) at g1f's control point: positive 0 of 60 equations nonzero; negatives 29 and 12 nonzero (g1f ran this control only for G1C's generator). Weak control: the only derived orders > base there are on the centre form, which is identically 0 at the control point. Soundness of the derived orders rests on my proof above, plus g1f's sampling self-test (209936 local maps; read, not re-run).

## Verdicts (written before reading reports/g1f.md and reports/g1p.md)

Written by an AI model (ref20a), not read by a person. Tier words as in LEDGER.md. "Holds" = I re-derived it and/or
recomputed it with my own code and found no error; nothing here has been read by a person.

### A. g1f/G1B_NOTE.md (G1-B)

| # | claim, with every hypothesis | my check | verdict |
|---|---|---|---|
| A1 | The nine cell lines have 8 triple points (= the 8 progressions, l_i + l_k = 2 l_m) and 12 double points, none quadruple; V has exactly 256 nodes (A1) and is smooth elsewhere; e(V) = 512, K_V = pi*O(3/2) = O_V(3), K^2 = 576, e(V~) = 768, chi(O_V~) = 112, kappa = 2 | a_check.py (exact) + by hand | holds |
| A2 | Lemma G1-Z: the normalisation Z of V in C(V)(sqrt F), F = prod_P (z_iP + i z_kP)/z00^8, is smooth, Z -> V is etale over the smooth locus and branched exactly at the 256 nodes (one point over each); K_Z ample, K_Z^2 = 1152, c2 = 768, chi = 160; Z' = Bl_256 Z -> V~ double cover branched along the E_x, phi*E_x = 2e_x, K_Z' = phi*K_V~ + sum e_x, (896, 1024, 160) | proof re-derived by hand (incl. the case 00 = m_P, where h is meromorphic: harmless); a_check.py (chart identity, invariants, e_orb); z_numeric.py: sqrt F continued numerically around all 9 x 128 line components (no sign change) and along xi -> -xi at all 256 nodes (sign change at all 256); control F_bad fails where predicted | holds |
| A3 | Lemma G1-n: for Gamma not a cell line, D = orbit of C, n_x = D.E_x = 4 mult_P(Gamma) for every node x over P; N1 = 128 S1, N2 = 512 S2; S1 <= 3d, S2 >= S1^2/8; C misses all E_x iff S1 = 0 | by hand (projection formula, D' reduced, Psi near y_x = two independent quartics); spot check a_check.py | holds |
| A4 | The table: D^2 = 256d^2 - N2/2, K.D = 384d, g-1 = 0 on V~; D_Z^2 = 512d^2, K.D_Z = 768d, g-1 = r/2 with 0 <= r <= N1 on Z; D'^2 = 512d^2 - N2, K.D' = 768d + N1, g-1 = r/2 on Z'; dM/d(g-1) = 3alpha(2-alpha) >= 0 | by hand; a_check.py derives F_V, F_Z, F_Z' symbolically from M(alpha) with these entries: identical to the note | holds |
| A5 | Miyaoka Thm 1.3 (i) applies to D, D_Z, D' (reduced, reducible, possibly disconnected) on V~, Z, Z' (smooth projective, kappa = 2), genus = sum of geometric genera minus count, alpha rational | hypotheses checked (no minimality/nefness needed for (i); Section 3 of Miyaoka itself fixes alpha in [0,1] cap Q, p. 411, so rational alpha is exactly what is proved); the extension to reducible C is Remark G, read only through page readers (mine: 2 passes, EMS Press file) | holds with gaps: rests on Remark G as extracted; a person must read pp. 408-416 |
| A6 | Certificate at d0 = 154 (three exact pieces, maxima -2.09e-5, -4.04e-5, -1.05e-3) and monotonicity in d (dG/dd = -9c^2/4d^2, 3c^2(sigma-6)/8d^2, -9c^2/4d^2) | a_check.py exact, own code; direct kill of a 7/40-grid of S1 at d = 154 | holds |
| A7 | Lattice scan: last survivor d = 152 (S1 = 173); survivors 150/171, 151/172, 152/173; none at 153 (not even quarter-integer); D(0..12) = 4,5,6,7,7,8,9,10,11,12,12,13,14 | a_check.py (d <= 400, own code); controls | holds |
| A8 | Page numbers: Thm 1.3 (i) p. 404; Remark G and conventions p. 408; Prop. 3.2, Lemma 3.3 p. 414; Prop. 3.5 and proof of Thm 1.3 p. 415 | page reader: right, except the proof of Thm 1.3 runs onto p. 416 and the display of (i) onto p. 405; the reading list omits pp. 409-413 (Section 2 and the set-up of Section 3, where "C an irreducible curve" appears in the symbol list, p. 411, and the log resolution, p. 412), which Remark G's "subsequent proof" covers | holds with gaps (nit / SHOULD) |
| A9 | Theorem G1-B: every irreducible genus-1 curve on V~ lies over a plane curve of degree d <= 152, d <= D(S1), d <= 4 if it misses all E_x | from A1-A7 | holds given Remark G (tier D: computed + written proof read by no person) |

What REFG1B missed (A): nothing of substance; only the page-range nit (A8) and the notational clash in G1B_NOTE (r = log2 deg(C -> Gamma~) in sec. 0, r = number of branch points in sec. 4).

### B. G1F's M1 and M2 fixes

| # | claim | my check | verdict |
|---|---|---|---|
| B1 | 48 quintic odd-point classes up to D4 (types: any non-empty subset of the lines through a special point, or S; every line odd); v2 (39) is a subset; the 9 others are REFG1B's; minimal S1 of the 9: 3 (x3), 5 (x6) | b_enum.py (own enumerator, own key (lines through image, odd set)); also: old key merges 48 -> 39; quartic list 21 (own N-filters, re-derived) | holds |
| B2 | gen_prop.py's derived orders are necessary (so a unit ideal still excludes the class) | proof: for three concurrent lines any one is a combination of the other two, so ord >= min of the other two applied to lower bounds is a lower bound; parity rounding valid because the true order has the declared parity and even lines through the image have order >= 2; the quotient by the derived orders is then constant x square. Per-type result T (1,1,1), T2 (1,1|2), T1 (3|2,2), D (1,1), D1 (1|2), S 1 equals gen_prop.setup on all 48 classes. Attack: a too-high order would exclude genuine solutions and could fake a unit ideal; none is too high. Positive/negative control of the prop system (weak, see log) | holds |
| B3 | Magma: each of the 9 classes unit in one request (prop encoding), transcript verbatim | b_transcript.py / b_diff.py: config line = m9[k], imgs/ords = my derivation, transcript block = prop/g1f_pr_k.m byte for byte, verdict "before rank saturation unit", no warning, k = 0..8 once each; today's gen_prop.py differs only by the later S extension (equivalent system) | holds |
| B4 | SymPy (REFG1B's hand reductions + Groebner over Q), re-run by g1f: all 9 basis [1] | read rerun_all.txt (all 9 "UNIT"/"[1]"; scripts identical to REFG1B's); not re-run by me (CPU); hand reductions not re-derived by me | holds (reproduction by g1f only; the 9 are independently covered by B3) |
| B5 | G1-Q5: no genus-1 curve over a plane quintic (all 48 classes) | B1 + B3 + my parse of g1c's transcript (b_g1c_transcript.py: all 39 v2 classes have a unit verdict in a degree-5 block containing them; 32, 33, 35, 38 by the two cases e1 != 0, (e1 = 0, e4 != 0), split re-derived; none of the 9 new appears) | holds given Magma (the 39 rest on Magma alone, one generator) |
| B6 | M2: corrected G1-B0: one component, without Remark G: d <= max(2304, B(sigma)) for sigma < 4 - 2sqrt2; d <= 2304 at S1 = 0; d <= 1152 at S1 = 1 | closed forms re-derived (split: x > 2304; non-split: x > B(sigma); S1 = 1: d <= 1152, and S1 = 1 cannot split) | bound holds; **the stated ramification criterion is false** (m2_monodromy.py: weight-0 branches such as an ordinary cusp at P with tangent not a cell line are ramified); conclusion unaffected (error is conservative) -> SHOULD fix the text |

### C. g1p/G1P.md

| # | claim | my check | verdict |
|---|---|---|---|
| C1 | Under BL (non-density of V~(Q), equivalently of V(Q)) and H16, U(Q) is finite; hence finitely many 3x3 magic squares of nine distinct rational squares up to scaling | read every step: dictionary (Lucas form; lambda = mu^2), closure Z over Q, Galois argument for geometric irreducibility, normalisation + Faltings, genus 1 excluded because no C~_eps is Galois-stable (F5), genus 0 by M3-12 (tier C) and the conics' <= 3 distinct entries, nodes have 3 zero entries; BL for V~ vs V equivalence (rho birational, bijective off nodes) | holds (formal; conditional on BL, H16, M3-12 tier C, Faltings tier E) |
| C2 | The 16 C_eps: section z00 = 0 of V = union of 16 smooth genus-1 curves, each defined over Q(i), conj: C_eps -> C_-eps, disjoint, 8 orbits of size 2, no real/rational points; C_eps ~ C0 ~ y^2 = x^3 - x (C0 over Q); E(Q(i)) = Z/2 x Z/4, rank 0; 8 points each; the 128 incidences are the 64 nodes over (0:1:0), (0:0:1), three zero entries, <= 3 distinct entries | c_check.py (own code, SymPy + PARI; 38 checks) | holds |
| C3 | Over Q(i, sqrt d), d congruent, "the analogue is false" | Auel-Singer Prop. 3.4 confirmed; explicit point for d = 5 with nine distinct entries (c_check.py) | holds as "U(Q(i, sqrt d)) is infinite, so the analogue's conclusion fails (the proof breaks at step 5)"; wording nit: an implication with unproved hypotheses is not "false" unless BL over K and H16 hold |
| C4 | "Over Q(i) the analogue holds under the same hypotheses" | needs BL for V~ over Q(i), not over Q | nit |
| C5 | Prior-art table and NOVELTY corrections | 3 spot checks (Kepler71 sec. 6, Stoll-Testa sec. 7, Auel-Singer Rem. 3.5/Prop. 3.4/refs [8], [41]): accurate. VA survey (c. 2020, cited as [VA21]) predates Rome-Yamagishi, so "earliest close statement found" for R-Y is wrong (nit). M3-10 correction right; note MOONSHOT_M3.md sec. 4 item 2 does cite "Auel-Singer, Propositions 3.3-3.5 as read", but sec. 8 lists the Q(i)-points of the centre curves as "added here" | holds with nits |

## Log (continued)
- 02:46 UTC: read reports/g1f.md and reports/g1p.md (after the verdicts above). No contradiction with my verdicts. g1f's report gives the same page list as G1B_NOTE (proof p. 415 only; my reader: pp. 415-416) and does not mention the ramification-criterion error. g1p's report matches G1P.md; its own 2-descent and PARI checks agree with my c_check.py.
- 02:46 UTC: REFG1B pattern A (#1) re-derived by hand: row -1 (A = E - alpha, B = beta): A - B = kappa1 t^3 (orders 3 at 0, 2 at oo exhaust degree 5); A, A + B = t^2 s (a t + b s)^2 shapes; a = 0 or a' = 0 forces a form to vanish identically, so A = kappa2 t^2 (t - q)^2; comparing coefficients q3 = -q, kappa1 = -8 kappa2 q, B = kappa2 t^2 (t^2 + 6qt + q^2), B(1) = B(lam) = 0 gives q^2 + 6q + 1 = 0, lam = q^2: agrees with REFG1B and g1f (the degenerate a = 0 case, not spelled out by REFG1B, is excluded as shown). Remaining Groebner steps not re-run by me.
- 02:46 UTC: plausibility of Remark G (not a proof): for disjoint smooth curves C_i the reducible inequality at alpha = 1 reads 3c2 - K^2 + sum_i [ (C_i^2 + 3C_iK - 6g_i + 6)/2 - 2(C_iK - 3g_i + 3) ] >= 0; for elliptic C_i (C_iK = -C_i^2) this is sum(-C_i^2) <= 3c2 - K^2, Sakai's log-BMY inequality for disjoint elliptic curves (a known theorem); for (-2)-curves it gives n <= (3c2 - K^2)/4 (K3: 18; true bound 16, so consistent). On V~ with C = the 16 centre curves (C~_eps^2 = -12, K.C~ = 12, pairwise disjoint on V~ since (sum C~)^2 = 64 - 2*128 = -192 = 16*(-12)): min_alpha M = 1536 >= 0; with the 256 E_x added: 768 >= 0. No contradiction.
- 02:5x UTC: started b_singular48.py (Singular 4.x from passagemath, gen_prop's systems, my driver, 60 s cap per class, nice 15, 2.5 GB cap) on the 48 v3 classes, to see whether any of g1c's 39 can be confirmed by a program other than Magma. Control (a configuration with a known solution) timed out at 60 s instead of answering PROPER: proper ideals are expensive; so only UNIT verdicts will be informative.

## Ranked findings

### MUST (before anything of G1F goes into the repository)

**M-1 (G1C.md §10.1 correction paragraph and `r17check/single_vs_orbit.py` comment; G1F's M2 fix).** The stated
ramification criterion is false. G1F writes that `C̃_Z → C̃` is ramified *exactly* at the branches of `Γ` meeting at
least two of the three cell lines through `P` oddly (Pauli monodromy of order 4). A branch meeting none of them oddly
can be ramified: an ordinary cusp of `Γ` at `P` whose tangent is not a cell line has intersection numbers `(2, 2, 2)`
and local monodromy `(abc)² = z²`, the deck involution of `Z/V`; its lifts are ramified (`ref20a/m2_monodromy.py`,
numeric continuation of the 16 sheets: (2,2,2) and (2,4,2) ramified, (4,4,4) unramified, (3,2,2) unramified, (1,1,1)
and (1,2,1) ramified). REFG1B's criterion (odd intersection of the branch of `C` with `E_x`) is the correct one. No
number changes: the error only adds split cases, and the bound `max(2304, B(σ))` already allows splits for every
`S1 ≠ 1`; `S1 = 1 ⇒ d ≤ 1152` stands. Exact replacement for G1C.md §10.1, from "Wrong: `C̃_Z → C̃` is ramified
exactly" to "so it lifts ramified and `d ≤ 1152` stands.":

> Wrong: `C̃_Z → C̃` is ramified exactly at the branches of `C` through nodes that meet `E_x` with odd intersection
> number (REFG1B: the deck involution `ξ ↦ −ξ` fixes a branch of `Z` at `y_x` exactly when the branch is an odd
> function of its parameter, i.e. has odd multiplicity, i.e. odd intersection with `e_x`). In terms of `Γ` at the
> triple point `P`: a branch meeting at least two of the three cell lines through `P` with odd intersection (local
> monodromy of order 4 in the Pauli group of order 16) always lifts ramified; a branch meeting exactly one of them
> oddly (e.g. type T1) always lifts unramified; a branch meeting none of them oddly can lift either way (an ordinary
> cusp at `P` whose tangent is not a cell line lifts ramified; a branch of multiplicity 4 with intersection numbers
> `(4, 4, 4)` lifts unramified; `ref20a/m2_monodromy.py`, numeric). So split preimages are possible for `S1 ≥ 2`, and
> the bound there is `max(2304, B(σ))` (the entries `S1 = 2 … 12` become 2304). For `S1 = 1` the only branch through a
> triple point is smooth, hence meets at least two of the three lines transversally, and every component meets some
> `E_x` over that point (by symmetry `C·Σ_x E_x = 128/N > 0`); so it lifts ramified and `d ≤ 1152` stands.

and in `single_vs_orbit.py` replace the comment lines "Wrong: C~_Z -> C~ is ramified exactly at ... may lift
unramified, so a split preimage is possible for S1 >= 2." by "Wrong: C~_Z -> C~ is ramified exactly at the branches of
C through nodes with odd intersection with E_x (REFG1B). Branches of Gamma meeting >= 2 of the three cell lines at P
oddly always lift ramified, those meeting exactly one oddly (e.g. type T1) never, those meeting none oddly either way
(an ordinary cusp with non-cell tangent: ramified). So a split preimage is possible for S1 >= 2."

### SHOULD

**S-1 (G1B_NOTE.md §4 and §7, row 4: what a person must read).** The proof of Theorem 1.3 runs over pp. 415–416, not
p. 415, and Remark G's "subsequent proof" is §§2–3, pp. 408–416; the symbol list that says "C an irreducible curve on X"
(p. 411, with `α ∈ [0, 1] ∩ ℚ`) and the log resolution (p. 412, "a disjoint union of s connected trees of ℙ¹'s", the
only occurrence of "connected") are outside the pages listed. Replace in §7 row 4 "the proof: Proposition 3.2 and Lemma
3.3, p. 414; Proposition 3.5 and the proof of Theorem 1.3, p. 415" by "the whole proof, §§2–3, pp. 408–416 (in
particular the set-up and symbol list of §3, p. 411, where `C` is called irreducible and `α` is rational; the log
resolution, p. 412; Proposition 3.2 and Lemma 3.3, p. 414; Proposition 3.5, p. 415; the proof of Theorem 1.3,
pp. 415–416)"; in §4 replace "(REFG1B's reading: it does not)" by "(REFG1B's reading, and REF20A's page-reader check of
pp. 411–412: it does not)", and in the remark on rational α add "(Miyaoka's §3 itself fixes `α ∈ [0, 1] ∩ ℚ`, p. 411)".

**S-2 (G1P.md §1, Kepler71 row).** The note's §6 does mention Bombieri–Lang: "for a surface of general type [the
non-density] is predicted by the Bombieri–Lang conjecture; here we do not consider it proved" (translated). Replace
"and its hypothesis is non-density of `U(ℚ)`, not Bombieri–Lang" by "its hypothesis is non-density of `U(ℚ)`, which
it says Bombieri–Lang predicts".

**S-3 (G1-Q5, all 48 classes).** g1c's 39 classes still rest on one program (Magma) and one generator. My parse of
g1c's transcript confirms the 39 unit verdicts (and the 32/33/35/38 case split), and the generator is sound as read,
but no second program has confirmed any of the 39 (G1F: Singular did not finish; REF20A: see the Singular log entry).
Keep "Magma externally trusted; the 39 on Magma alone" in every statement of G1-Q5 and G1-S's `d ≥ 6`.

### Nits

- G1B_NOTE.md: `r` means `log₂ deg(C → Γ̃)` in §0 and the number of branch points in §4; rename one (e.g. `ρ` in §4).
- G1B_NOTE.md §4: Remark G's second sentence lost its summation sign in every extraction; say "as extracted (the
  summation sign is lost in the extraction)".
- G1P.md §1, Rome–Yamagishi row: "Earliest close statement found" contradicts the next row: Várilly-Alvarado's survey
  (bibliography to 2019, JMM 2020; cited as [VA21] by Rome–Yamagishi) is earlier. Replace by "With Várilly-Alvarado's
  survey (c. 2020–21), the earliest close statements found".
- G1P.md §0 item 4 and §4.5: "the analogous statement is false" → "the analogue of C1's conclusion is false: `U(ℚ(i,
  √d))` is infinite (Auel–Singer Prop. 3.4); the proof breaks at step 5, since the 16 curves are defined over `ℚ(i)`
  and have positive rank there". And "so the analogue holds over ℚ(i) under the same hypotheses" → "so the analogue
  holds over ℚ(i), assuming Bombieri–Lang for `Ṽ` over ℚ(i) and (H16)".
- G1P.md §1, M3-10 correction: `MOONSHOT_M3.md` §4 item 2 already cites "Auel–Singer, Propositions 3.3–3.5 as read";
  the correction is to §5 (M3-10) and to §8, which lists "the ℚ(i)-points of the centre-zero curves (M3-10)" as added.
- G1P.md §3.6 "three zero entries (the centre and two opposite corner cells)" is in the magic-square layout of the
  Lucas form; in the index grid `(i, j)` of G1B_NOTE these are the cells `(0, −1), (0, 0), (0, 1)` (a progression).
  Say which layout.

## Statements safe for the LEDGER at tier D (AI-only; nobody has read them)

1. **G1-Z.** `F = Π_P (z_{i_P} + √−1 z_{k_P}) / z₀₀⁸` (product over the 8 progressions) has even divisor on the
   smooth locus of `V`, and the normalisation `Z` of `V` in `ℂ(V)(√F)` is a smooth double cover branched exactly at the
   256 nodes; `K_Z² = 1152`, `c₂(Z) = 768`, `χ(O_Z) = 160`, `K_Z` ample. (Written proof, G1B_NOTE §2; invariants exact;
   local behaviour at all 256 nodes and étaleness around all 1152 line components confirmed numerically by REF20A.)
2. **G1-B, given Miyaoka's Remark G** (Publ. RIMS 44 (2008), p. 408, as extracted by page readers; no person has read
   it): every irreducible curve of geometric genus 1 on `Ṽ` lies over a plane curve of degree `d ≤ 152`; `d ≤ D(S1)`
   with `D(0..12) = 4, 5, 6, 7, 7, 8, 9, 10, 11, 12, 12, 13, 14`. (Certificate and scan recomputed by three independent
   programs: g1c, REFG1B, g1f, and REF20A's `a_check.py`.)
3. **G1-B0 (without Remark G), corrected:** one component, `σ = S1/d < 4 − 2√2`: `d ≤ max(2304, B(σ))`; `d ≤ 2304` if
   `S1 = 0`, `d ≤ 1152` if `S1 = 1` — with the ramification wording of M-1.
4. **G1-Q5:** there are exactly 48 odd-point configuration classes up to `D4` for a genus-1 cover of a rational plane
   quintic (two independent enumerations: REFG1B, REF20A; g1f's fixed list agrees); all 48 give the unit ideal in
   Magma (39: g1c's generator; 9: g1f's derived-order encoding, sound); the 9 also by SymPy (REFG1B, re-run by g1f) and 6
   of them by Singular. So no curve of geometric genus 1 on `Ṽ` lies over a plane quintic — Magma externally trusted,
   the 39 on Magma alone.
5. **The 16 centre curves:** `V ∩ {z₀₀ = 0}` is the union of 16 smooth curves of genus 1, each defined over ℚ(i) and
   not over ℚ, forming 8 pairs of complex conjugates; none has a real point; each is isomorphic over ℚ(i) to
   `C0: w² = u² + v², z² = u² − v²`, which is isomorphic over ℚ to `E: y² = x³ − x`; `E(ℚ(i)) ≅ ℤ/2 × ℤ/4` (rank 0:
   rank `E(ℚ) = 0` and the −1 twist is `≅ E`; PARI `ellrank`, g1p's own 2-descent, classical; torsion by reduction and
   PARI). Each curve has exactly 8 ℚ(i)-points; together they are the 64 nodes over `(0:1:0)` and `(0:0:1)`, each with
   three zero entries. Prior art: Auel–Singer Prop. 3.3 and Remark 3.5 (with the LMFDB; Sallows via Boyer's site).
6. **C1 (a formal implication, not a theorem about the problem):** assuming Bombieri–Lang (non-density) for `Ṽ` over ℚ
   and that the 16 centre curves are the only curves of geometric genus 1 on `Ṽ`, and given M3-12 (tier C), there are
   only finitely many 3×3 magic squares of nine distinct rational squares up to scaling. Not new in substance:
   Stoll–Testa §7 (the cuboid analogue, 2010), Kepler71's Codex note §6 (14 September 2026) for this surface.
7. **Over ℚ(i, √d), d congruent,** `U(ℚ(i, √d))` is infinite (Auel–Singer Prop. 3.4); e.g. `d = 5`:
   `(z₁₀, z₀₁, z₁₁, z₁,₋₁) = (41, 12√5, 49, 31)`, `z₋ₐ = i z_a`, `z₀₀ = 0` gives the square of nine distinct squares
   `ℓ_c(0, 1681, 720)`.

## Not safe

- G1-B without "given Miyaoka's Remark G"; any statement that a person has read Miyaoka (2008), or that the page
  numbers come from the printed page.
- G1F's sentence "ramified exactly at the branches … meeting at least two of the three cell lines … with odd
  intersection" (false; M-1).
- "G1-Q5 confirmed by a second program" for g1c's 39 classes; G1-S's `d ≥ 6` without "Magma".
- "C1 is new", "first"; "Rome–Yamagishi is the earliest statement of Lang's prediction for V"; "the analogue over
  ℚ(i, √d) is false" without saying it is the conclusion that fails; "the analogue over ℚ(i) holds under the same
  hypotheses" without Bombieri–Lang over ℚ(i).
- Anything about curves of genus 1 of degree `6 ≤ d ≤ 152` (not classified), or that the 16 are the only ones (H16 is
  open).
- 02:51 UTC: c_map.py: G1P's explicit map (t, Z) -> ((Z + t^2 - 1)/2, t(Z + t^2 - 3)/2) lands on y^2 = x^3 - x and its stated inverse composes to the identity (remainders 0 mod Z^2 - (t^4 - 6t^2 + 1)). Holds.
- 03:29 UTC: b_singular48.py finished (Singular on gen_prop's systems, my driver, 60 s cap per class): UNIT for v3 #4, #8, #16 (= g1c's v2 4, 8, 13: three of g1c's 39 now confirmed by a program other than Magma) and for #9, #15, #20, #22, #24, #28 (= REFG1B's m9 3, 6, 0, 1, 7, 8, as g1f found); #44, #47 impossible by the derived orders; all others TIMEOUT. The control configuration (has a solution) also timed out (proper ideals are expensive), so a TIMEOUT means nothing. v3 -> v2/m9 map by my D4 key: v3map.json (b_v2map.py).
- 03:29 UTC: b_myenc.py: MY OWN encoding (independent of g1c's and g1f's generators): derived orders by my type rule; image conditions without c_k (two lines through P_k vanish + Rabinowitsch on a line not through P_k); scaling fixed by that line's value at p1 = 1; all conditions at 0, oo, 1 are linear with rational coefficients and are solved exactly first (sympy linsolve), leaving e.g. 13 unknowns for v3 #0 instead of 23. Controls at g1f's explicit degenerate solution (forced system): positive 0 of 47 equations nonzero, negatives 26 and 10. Started on all 48 with Singular, 60 s cap (background).
- 04:22 UTC: b_myenc.py finished (my encoding, Singular, 60 s cap): UNIT for v3 #4, #5, #8, #16, #30 (= g1c's v2 4, 5, 8, 13, 21) and #9, #15, #20, #22, #24, #28 (= m9 3, 6, 0, 1, 7, 8); #44, #47 impossible by the derived orders (= v2 35, 38: the centre-line form would vanish to order 7 > 5, so the image would be the centre line; my proof of the order rule makes this a hand argument); all other classes TIMEOUT (uninformative). Union with b_singular48 (prop encoding: v2 4, 8, 13): **7 of g1c's 39 classes are now settled without Magma** (v2 4, 5, 8, 13, 21 by Singular in my own encoding, 3 of them also in g1f's; v2 35, 38 by the order count); the other 32 still rest on Magma alone. Of REFG1B's 9, the same 6 as g1f's Singular run (m9 0, 1, 3, 6, 7, 8) are unit in Singular in both encodings. Trying v3 #1, #2 with a 600 s cap in the background (one process).
- 04:39 UTC: RESUMED after the server restart (~04:40). Magma lease released (none was held; no Magma request was ever sent by ref20a). Long-cap trial: v3 #1 (my encoding) TIMEOUT at 600 s; v3 #2 still running (left to finish, then stop). Longer caps do not obviously help; no further Singular runs.
- 04:44 UTC: v3 #2 also TIMEOUT at 600 s. Singular work stopped.

## Final (04:44 UTC, 2 Dec 2026; written by an AI model, not read by a person)

**Bottom line.** I found no error in G1-B, G1-Z, G1-n, the three inequalities, the certificate or the scan. G1-B holds
*given Miyaoka's Remark G*. G1F's M1 fix holds: 48 classes (my own enumerator gives the same 48), gen_prop's derived
orders are sound (I proved this; I did not rely on sampling), the Magma transcripts match the configurations and all
say unit. G1P's proof of C1 holds as a formal implication, and every computed fact about the 16 curves checks out with
my own code. **One MUST:** G1F's M2 text states a ramification criterion that is false (weight-0 branches such as cusps
can be ramified). No number changes, because the bound max(2304, B(σ)) already allows the extra cases.

**Ranked findings** (details and exact replacement texts are in the section "Ranked findings" above):
- MUST M-1: G1C.md §10.1 and single_vs_orbit.py: "ramified exactly at branches meeting ≥ 2 cell lines oddly" is
  false (m2_monodromy.py). Restore REFG1B's criterion (odd intersection with E_x). The bound is unaffected.
- SHOULD S-1: G1B_NOTE §7 reading list should cover pp. 408–416 (the proof of Thm 1.3 runs onto p. 416; the p. 411
  symbol list calls C irreducible). S-2: G1P's Kepler71 row: that note says Bombieri–Lang predicts the non-density.
  S-3: G1-Q5: 32 of g1c's 39 classes still rest on Magma alone.
- Nits: r used for two things in G1B_NOTE; Remark G's sum sign is lost in extraction; "earliest" for Rome–Yamagishi
  (the VA survey is earlier); the ℚ(i,√d) and ℚ(i) wording; the M3-10 citation detail; layout of "corner cells".

**New computational results from this review** (tier D):
- Lemma G1-Z checked numerically at all 256 nodes (z_numeric.py).
- 7 of g1c's 39 quintic classes settled without Magma:
  - v2 4, 5, 8, 13, 21 come out unit in Singular using my own encoding (b_myenc.py), with controls.
  - v2 35 and 38 are impossible by the derived-order count.
- C1's ℚ(i,√5) example verified explicitly.

**LEDGER-safe statements (tier D) and what is not safe:** see the two sections above.

**Not done:**
- No person has read Miyaoka. I read the pages only through a page reader, twice.
- I did not re-run REFG1B's SymPy scripts. I re-derived pattern A by hand.
- No non-Magma check exists for 32 of g1c's 39 classes. Singular timed out, even at 600 s on two of them.
- No Magma request was used (0 of 3).
- G1-Q4, G1-E and the conics were not re-checked (outside this brief).
- Prior art: I spot-checked only the three required sources plus the VA survey's date.

Files: scratch /home/claude/conductor/ref20a/ (git, scripts with .txt outputs: a_check, z_numeric, b_enum, b_transcript,
b_diff, b_g1c_transcript, b_prop_ctrl, b_singular48, b_myenc(+_long, _test), b_v2map/v3map.json, c_check, c_map,
m2_monodromy).
