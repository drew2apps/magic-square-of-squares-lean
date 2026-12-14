# Written with Claude (an AI model), R092: one-paragraph headers of the released surface W programs (release 0.9.2).
# Release 0.9.2 (R092): kept as run, except that the machine paths are now arguments (sys.argv); a record, see README.md.
import sys
SW = sys.argv[1].rstrip('/') + '/experiments/exceptional_locus/surface_w/'   # the repository
R1 = 'The surface W and its fibres'; R2 = 'Theorem 1(d) and 1(d)^k'; R3 = 'The corner law, the twisted surfaces W_k and Lemma P'
R4 = 'Theorem 108 and Theorem 108-rho'; R5 = 'Negative results'; R6 = 'Searches and censuses of W'
H = {
 'check_surface_w.py': ('the checks C1-C4 of the surface W (identities, point counts, the twist census at k = 5233, the certified archimedean sup at tau = 2 + i), each with a selftest that plants a fault', 'every row; C1, C2 in CI quick, C3, C4 in research.yml job surface-w', 'the repository root'),
 'check_review_texts_applied.py': ('that the replacement texts of the four reviews occur verbatim where their claims now live', 'every row (the reviews\' wording)', 'the repository root'),
 'reduction/check_reduction.py': ('random tests of the reduction: for edges (1+i)a\', (1+i)b\' with N(a\') = N(b\'), both edge ratios obey the corner law exactly when a\', b\' are Gaussian squares up to units (first test: any a\', b\'; second test, until 0.9.2 the program check2.py: with N(a\') a square)', R1, 'this folder'),
 'reduction/verify.py': ('rebuilds each hit of search_W.py as a 3x3 array of integers, checks it is a magic square of squares and classifies it (all degenerate)', R1, 'this folder'),
 'fibres/fibres2.py': ('for each tau with 0 < s < r <= 13 the five forms of the fibre F_tau, the ten elliptic quotients, their ranks (PARI ellrank) and, on a rank-0 quotient, its rational points with a torsion certificate (fibres.json)', R1, 'this folder'),
 'fibres/ranks1.py': ('the ranks of the genus-1 quotients of a fibre F_tau', R1, 'this folder'),
 'fibres/jinv.py': ('the j-invariants and torsion of the fibre quotients as functions of lambda', R1, 'this folder'),
 'congruent/thm1d_verify.py': ('numerical checks of Theorem 1(d): point counts #D_d(F_p) = p + 1 - a_p(E_core(dm)), the wrong twist separated, points of D_d mapped to non-torsion points of E_dm (thm1d_verify_out.txt)', R2, 'this folder'),
 'corner_law/twist_sel.py': ('the fake 2-Selmer set of the fibres of the twisted surface W_k (the twist census: python3 -I -B twist_sel.py k R0 R G out.jsonl; run_census.sh runs four k)', R3, 'this folder'),
 'corner_law/sel_review.py': ('the local images and the Selmer-set bookkeeping used by twist_sel.py (a copy, unchanged, of a research reviewer\'s sel.py)', R3, 'this folder'),
 'corner_law/control_k1.py': ('control: with k = 1 the twisted descent gives back W\'s degenerate tuples (control_k1_out.txt)', R3, 'this folder'),
 'corner_law/inadmissible_check.py': ('control: an inadmissible k is killed locally on every fibre at the primes Lean names (inadmissible_check_out.txt)', R3, 'this folder'),
 'corner_law/plant_twist.py': ('control: planted points of W_k are found by the class bookkeeping and the global pruning (plant_twist_out.txt)', R3, 'this folder'),
 'corner_law/lemmaP.py': ('Lemma P against the killing primes: the four degenerate (t1:t2) and the primes at which a fibre can lack a local point', R3, 'this folder'),
 'corner_law/run_census.sh': ('runs the twist census of twist_sel.py for four k up to a given r (hours)', R3, 'this folder'),
 'degenerate_dm/certify/cert.py': ('ball-arithmetic (python-flint arb/acb) enclosures of the archimedean term g_oo on a fibre: charts, centred forms, boxes', R4, 'this folder'),
 'degenerate_dm/certify/fibre.py': ('the fibre data (curve, maps, degenerate points) that cert.py and driver.py evaluate', R4, 'this folder'),
 'degenerate_dm/certify/driver.py': ('the certified sup of |g_oo| on one rank-1 fibre (python3 -I -B driver.py r s margin), with the test C0* < (5/2) h(G)', R4, 'this folder'),
 'degenerate_dm/certify/rho.py': ('the fibre in the variable rho = s2/s1, for certification on rho-intervals', R4, 'this folder'),
 'degenerate_dm/certify/rho_cert.py': ('certified sup |g_oo| uniformly for rho in an interval (Theorem 108-rho\'s archimedean input)', R4, 'this folder'),
 'degenerate_dm/certify/rho_fixed.py': ('the rho-family at a fixed rho, with a selftest against driver.py', R4, 'this folder'),
 'degenerate_dm/certify/batch.py': ('runs driver.py on the 108 rank-1 fibres with r <= 40 (batch_results.jsonl; about 22 minutes on 2 cores)', R4, 'this folder'),
 'degenerate_dm/certify/combine.py': ('combines the certified sups (batch_results.jsonl) with h(G) into certified_table_m1.0.md', R4, 'this folder'),
 'degenerate_dm/certify/containment_test.py': ('self-test of the centred-form enclosures in every chart: point values at random points lie in the enclosure', R4, 'this folder'),
 'degenerate_dm/heights/ginf.py': ('the archimedean local term g_inf on a fibre, sampled (the C0* estimate of heights.md)', R4, 'this folder'),
 'degenerate_dm/heights/step1_copy.py': ('the models D -> E_W -> S and the images of the 8 degenerate points, used by ginf.py', R4, 'this folder'),
 'degenerate_dm/harden/alg_checks.py': ('exact algebraic checks (sympy) behind NONARCH_PROOFS.md, Propositions NA-1..3 (alg_checks.log)', R4, 'this folder'),
 'degenerate_dm/harden/rho/adapt.py': ('adaptive certification of rho-intervals (upwards) for Theorem 108-rho (adapt_*.jsonl)', R4, 'this folder'),
 'degenerate_dm/harden/rho/adapt_down.py': ('adaptive certification of rho-intervals (downwards) for Theorem 108-rho', R4, 'this folder'),
 'degenerate_dm/harden/rho/aggregate.py': ('merges the certified rho-intervals into the covered interval [0.06, 0.891125] (aggregate.log)', R4, 'this folder'),
 'degenerate_dm/harden/rho/rho2.py': ('the second rho-interval run (rho2_results.jsonl), with a selftest', R4, 'this folder'),
 'degenerate_dm/allclass/box_known.py': ('the all-class Demjanenko-Manin box on rank-1 fibres (box_known.jsonl; reviews/checks/rev010a/allclass_U.py reads it for the 467 classes)', R4, 'this folder'),
 'degenerate_dm/rank2/run_fibre.py': ('the thin set of Gaussian approximations on one rank-2 fibre (the rank-2 census)', R6, 'this folder'),
 'degenerate_dm/rank2/run_class.py': ('the same for one survivor class', R6, 'this folder'),
 'degenerate_dm/rank2/r2core.py': ('the rank-2 identity 4(Psi1 + i Psi_i) = conj(mu) gamma^T M gamma and the curve arithmetic', R6, 'this folder'),
 'degenerate_dm/rank2/r2ctx.py': ('the context of a rank-2 fibre (generators, heights, the matrix M)', R6, 'this folder'),
 'degenerate_dm/rank2/cert.py': ('the certificates of the rank-2 enumeration', R6, 'this folder'),
 'degenerate_dm/rank2/enum2.py': ('the enumeration of the thin set to a bound on |gamma2|', R6, 'this folder'),
 'degenerate_dm/rank2/step1_struct.py': ('the structure of a rank-2 fibre (models and degenerate points)', R6, 'this folder'),
 'degenerate_dm/rank2/make_table.py': ('builds rank2_table.md from the certified batch outputs', R6, 'this folder'),
 'degenerate_dm/rank2/batch.sh': ('runs run_fibre.py on the 49 rank-2 fibres', R6, 'this folder'),
 'degenerate_dm/rank2/batch_class.sh': ('runs run_class.py on the 147 survivor classes', R6, 'this folder'),
 'search/search_W.py': ('search of W with exact int64 arithmetic (R*P <= 127^2); with 40 40 the control: 131,200 hits, all degenerate', R6, 'this folder'),
 'search/search_W2.py': ('the same search to 127 127', R6, 'this folder'),
 'search/search_W3.py': ('the search of the box r, p <= 300: a sieve modulo 8 primes, survivors checked exactly (run_300.txt, found_300_300.json)', R6, 'this folder'),
 'search/search_W3ctl.py': ('the control of search_W3.py\'s sieve on a small box', R6, 'this folder'),
 'search/census/exact1.py': ('an independent exact W-check of a candidate (tau, sigma)', R6, 'this folder'),
 'search/census/jenum_x2.py': ('Census A to max(r, p) <= 1600: the joint enumeration with Proposition L, the normalisation and the gcd form (inputs not committed: docs/OUTPUTS.md)', R6, 'this folder'),
 'search/census/mwdrive.py': ('Censuses B and C: runs the Mordell-Weil lattice search on a list of fibre classes (mw_results.jsonl)', R6, 'this folder'),
 'search/census/mwsearch.py': ('the Mordell-Weil lattice search on one fibre class', R6, 'this folder'),
 'search/census/wp.py': ('the Weierstrass p-function of the square lattice, used by mwsearch.py', R6, 'this folder'),
 'search/census/summarize.py': ('summary of mw_results.jsonl per tag', R6, 'this folder'),
 'search/census/final_write.py': ('the final totals of the censuses (final_totals.json, summary_final.txt)', R6, 'this folder'),
 'search/joint/fibdata.py': ('the normalised fibre data of the joint test (read by jtest.py, jenum.py)', R6 + '; ' + R5 + ' (Conjecture J)', 'this folder'),
 'search/joint/jtest.py': ('the joint test of a pair (T, S) of fibres: the bad-prime symbols of Proposition L at both fibres', R5 + ' (Conjecture J); ' + R6, 'this folder'),
 'search/joint/jenum.py': ('the joint enumeration of fibre pairs (Census A\'s first part)', R6, 'this folder'),
 'search/joint/cex.py': ('the full prime data of a joint-test survivor (tau, sigma), recomputed: the pair (10+7i, 468+379i) that refutes Conjecture J', R5 + ' (Conjecture J)', 'this folder'),
}
import os
for p, (what, row, where) in H.items():
    t = open(SW + p, encoding='utf-8').read()
    hdr = (f"# Release 0.9.2 (R092): {what}. Supports the LEDGER row \"{row}\" (section \"The surface W\", tier D); "
           f"README: experiments/exceptional_locus/surface_w/README.md. Run from {where}.\n")
    # wrap the header at 118 columns
    words = hdr.rstrip('\n')[2:].split(' '); lines = []; cur = '#'
    for w in words:
        if len(cur) + 1 + len(w) > 118: lines.append(cur); cur = '#'
        cur += ' ' + w
    lines.append(cur); block = '\n'.join(lines) + '\n'
    L = t.split('\n', 1)
    if p == 'corner_law/sel_review.py':
        t = '# Written with Claude (an AI model) (the research of 7-8 December 2026).\n' + block + t
    elif L[0].startswith('#!'):
        if 'Written with Claude' not in t.split('\n')[1]:
            t = L[0] + '\n# Written with Claude (an AI model) (the research of 7-8 December 2026).\n' + block + L[1]
        else:
            a = t.split('\n', 2); t = a[0] + '\n' + a[1] + '\n' + block + a[2]
    else:
        assert 'Written with Claude' in L[0], p
        t = L[0] + '\n' + block + L[1]
    open(SW + p, 'w', encoding='utf-8').write(t)
missing = [os.path.relpath(os.path.join(d, f), SW) for d, _, fs in os.walk(SW) for f in fs if f.endswith(('.py', '.sh'))]
print('no header:', [m for m in missing if m not in H and m != 'lib/swlib.py'])
