"""Written by an AI model, not read by a person.

Live verification of Theorems E and G of PAIRING_CONJECTURE.md (part C) with the repository's own code:
the residual four-form tuples (reviews/checks/z16/z16_five.residual(five=False): exact local test at the bad
primes) and the pairing engine (explore4/pipeline.py's Curve, executed with its three folder names replaced).

 Theorem E on a side (E_08 of the ratio, or E_08 of the partner = E_LU of the ratio)  =>  the residual set must be empty.
 Theorem G on a side  =>  every residual tuple must be killed on that curve by the engine.
 In all cases every residual tuple must have delta08 among the candidates of the ratio and deltaLU among those of the
 partner (the local laws of Theorem E).

Populations: (1) every coprime non-degenerate ratio m <= M1 (default 5000) that passes both tier-A tests;
(2) every coprime non-degenerate ratio with H2 and m <= M2 (default 150), whatever tier A says;
(3) the Dirichlet family (p, 4), p prime = +-3 (mod 8), p = +-1 (mod 5), p <= M3 (default 3000) (Corollary E1);
(4) the family G1 with n = 4: p prime = +-3 (mod 8), every prime of p^2+16 is 1 (mod 8), p <= M3;
(5) the ratios of EXPLORATION_4's tables (explore4/out_*.jsonl, 937 ratios with residual tuples) that pass both tier-A
    tests and have G on a side: here the residual sets are not empty, so this is the test of Theorem G with the engine.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/pairing_conjecture/family_verify.py [M1 M2 M3]"""
import sys, os, math, types, collections, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import famlib as F
REPO = F.REPO; RP = F.RP
sys.path.insert(0, str(REPO / 'reviews' / 'checks' / 'z16'))
import z16_five as Z
src = (RP / 'explore4' / 'pipeline.py').read_text()
g1 = str(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g1'); e4 = str(RP / 'explore4')
src = src.replace("os.environ['MSS_REPO']='/tmp/rn/repo'", "os.environ['MSS_REPO']=%r" % str(REPO))
src = src.replace("sys.path.insert(0,'/tmp/rn/repo/experiments/roadmap-g/g1'); sys.path.insert(0,'/tmp/mix')", "sys.path.insert(0,%r); sys.path.insert(0,%r)" % (g1, e4))
src = src.replace("P.allocatemem(2*10**9)", "P.allocatemem(2*10**9, silent=True)")
assert "'/tmp/rn" not in src and "'/tmp/mix" not in src
# conductor, run 13 (review z19): while pipeline's text runs, explore4's cassels.py and sel.py put /tmp/t10 and /tmp/mix
# at the front of sys.path; refuse to run if such a folder exists
assert not any(os.path.exists(_p) for _p in ('/tmp/t10', '/tmp/mix', '/tmp/rn')), 'a folder named by explore4 exists'
PL = types.ModuleType('pipeline_copy'); exec(compile(src, 'pipeline_copy', 'exec'), PL.__dict__)
M1, M2, M3 = (int(x) for x in sys.argv[1:4]) if len(sys.argv) > 3 else (5000, 150, 3000)
ok = True
def check(name, pairs):
    global ok
    c = collections.Counter(); t0 = time.time()
    for m, n in pairs:
        s08 = F.crit_side(m, n); sLU = F.crit_side(*F.partner(m, n))
        T = Z.residual(m, n, five=False)
        c['ratios'] += 1; c['residual tuples'] += len(T); c['ratios with a residual tuple'] += bool(T)
        E = 'E' in (s08[0], sLU[0]); G = 'G' in (s08[0], sLU[0])
        c['E on a side'] += E; c['G on a side, not E'] += G and not E
        if E: c['E: residual set empty'] += not T
        A, C = m*m - n*n, m*m + n*n
        bad = 0
        for t in T:
            bad += F.sqf(m*n*t[0]*t[1]) not in s08[1] or F.sqf(A*t[2]*t[3]) not in sLU[1]
        c['tuples outside the candidate sets'] += bad
        if G and not E and T:
            EA = PL.Curve((0, A*A, C*C)) if s08[0] == 'G' else None
            EB = PL.Curve((0, 4*m*m*n*n, C*C)) if sLU[0] == 'G' else None
            for t in T:
                k8 = EA is not None and EA.killed((1, m*n*t[0]*t[1])) is True
                kl = EB is not None and EB.killed((2*C, 2*t[2]*t[3])) is True
                c['G: tuples'] += 1; c['G: killed on the named curve(s)'] += (EA is None or k8) and (EB is None or kl)
    print('%s: %s' % (name, dict(sorted(c.items()))))
    ok &= c['E on a side'] == c['E: residual set empty'] and c['G: tuples'] == c['G: killed on the named curve(s)'] and c['tuples outside the candidate sets'] == 0
    return c, time.time() - t0
PR = sorted(F.CL)
TAB = {p: [[bool(b) and (a * pow(b, -1, p)) % p in F.CL[p] for b in range(p)] for a in range(p)] for p in PR}
passA = []
for m in range(2, M1 + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or any(TAB[p][m % p][n % p] for p in PR): continue
        if F.degenerate(m, n) or F.bad5(m, n): continue
        passA.append((m, n))
c1, t1 = check('(1) the %d ratios m <= %d passing both tier-A tests' % (len(passA), M1), passA)
small = [(m, n) for m in range(2, M2 + 1) for n in range(1, m) if math.gcd(m, n) == 1 and F.H2(m, n) and not F.degenerate(m, n)]
c2, t2 = check('(2) the %d non-degenerate ratios with H2, m <= %d' % (len(small), M2), small)
pr = [p for p in range(5, M3 + 1) if F.P.isprime(p) and p % 8 in (3, 5)]
f3 = [(p, 4) for p in pr if p % 5 in (1, 4)]
assert all('E1' in F.explicit(m, n) for m, n in f3)
c3, t3 = check('(3) the %d ratios (p, 4), p prime = +-3 (8), p = +-1 (5), p <= %d' % (len(f3), M3), f3)
ok &= c3['E on a side'] == len(f3)
f4 = [(p, 4) for p in pr if all(q % 8 == 1 for q in F.fact(p*p + 16))]
assert all('G1' in F.explicit(m, n) for m, n in f4)
c4, t4 = check('(4) the %d ratios (p, 4), p prime = +-3 (8), all primes of p^2+16 = 1 (8), p <= %d' % (len(f4), M3), f4)
ok &= c4['E on a side'] + c4['G on a side, not E'] == len(f4)
import json
rows = []
for f in ('out_997.jsonl', 'out_15000_0.jsonl', 'out_15000_1.jsonl'):
    rows += [json.loads(l) for l in open(RP / 'explore4' / f) if l.startswith('{')]
f5 = [(r['m'], r['n']) for r in rows if not F.tierA(r['m'], r['n']) and 'G' in F.crit(r['m'], r['n'])]
c5, t5 = check('(5) the %d ratios of the 937 that pass both tier-A tests and have G on a side' % len(f5), f5)
ok &= c5['G: tuples'] > 0 and c5['ratios with a residual tuple'] == len(f5)
print('# matches' if ok else '# DIFFERS')
print('times (s): %.0f %.0f %.0f %.0f %.0f' % (t1, t2, t3, t4, t5), file=sys.stderr)
