"""Written by an AI model, not read by a person.

Checks for LAW_B_AND_FAMILY.md, Theorem A (local shape laws) and Theorem F (family), on the repository's data.

 A. Theorem A on the 6,904 residual tuples at the 937 ratios (explore4/out_*.jsonl; residual = passes the repository's
    exact local test at the bad primes).  For a tuple (d0,d8,dL,dU) and an odd prime p:
      (a1) v_p(mn) odd and v_p(d0 d8) odd        =>  p = +-1 (mod 8)
      (a2) v_p(m^2-n^2) odd and v_p(dL dU) odd   =>  p = +-1 (mod 8)
      (b1) p | m^2-n^2  =>  d0 d8 is +- a square in Q_p
      (b2) p | mn       =>  dL dU is +- a square in Q_p
    and the three shape corollaries.  Shapes: delta08 = sqf(mn d0 d8), deltaLU = sqf((m^2-n^2) dL dU).
 B. Theorem F: hypotheses  F08 = [H2, radical of Theta on S'(E_08) is {+-1}, some odd p = +-3 (mod 8) has v_p(mn) odd],
    FLU = [H2, radical on S'(E_LU) is {+-1}, some odd p = +-3 (mod 8) has v_p(m^2-n^2) odd]; H2: 4 | mn or m = +-n (mod 8).
    Counted on: the 937 (with the tables' kill flags as the check of the conclusion), the 9,736 class-keeping ratios
    m <= 15000 (explore4/g2_*_all.txt), a random sample m <= 5000, all degenerate ratios m <= 3000 (must give 0), and a
    every coprime non-degenerate ratio m <= 2000 that passes both tier-A tests, and a
    live run of the repository's pipeline (explore4/pipeline.py, executed with its three folder names replaced) on the
    first K family ratios of the 937 that pass both tier-A tests.
    Tier-A tests as in reviews/checks/z16/z16_ghost.py: the 484 residue classes; a prime = 5 (mod 8) to an odd power in m^2+n^2.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/family_theorem/shapes_family.py [K]"""
import sys, os, json, math, random, collections, types
from pathlib import Path
HERE = Path(__file__).resolve().parent
RP = HERE.parent; REPO = RP.parent.parent
sys.path.insert(0, str(RP / 'note2'))
from sympy import factorint
from isogeny_part import Sprime, Theta
from closed_formula import triple, sqf as sqfs
def sqf(x): return math.prod(q for q, e in factorint(abs(x)).items() if e % 2)
def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def pm_square(x, p):
    v = vp(x, p)
    if v % 2: return False
    return p % 4 == 3 or pow((x // p**v) % p, (p - 1)//2, p) == 1
CL = collections.defaultdict(set)
for l in open(REPO / 'scripts' / 'census' / 'g1_full' / 'modp_classes.txt'):
    p, r = map(int, l.split()); CL[p].add(r)
def in484(m, n): return any(n % p and (m * pow(n, -1, p)) % p in CL[p] for p in CL)
def bad5(m, n): return any(q % 8 == 5 and e % 2 for q, e in factorint(m*m + n*n).items())
def tierA(m, n): return in484(m, n) or bad5(m, n)
def H2(m, n): return (m*n) % 4 == 0 or (m - n) % 8 == 0 or (m + n) % 8 == 0
def radical(A, C):
    SP = Sprime(A, C); B = []; span = {1}
    for b in sorted(SP, key=abs):
        if b in span: continue
        B.append(b); span |= {sqfs(b*s) for s in span}
    return SP, {x for x in SP if all(Theta(A, C, x, y) == 1 for y in B)}
def oddexp3(x): return any(q > 2 and e % 2 and q % 8 in (3, 5) for q, e in factorint(x).items())
_cache = {}
def hyp(m, n):
    """(F08, FLU, S'(E_08) = {+-1}, S'(E_LU) = {+-1})"""
    if (m, n) not in _cache:
        if not H2(m, n): _cache[(m, n)] = (False, False, False, False)
        else:
            S8, R8 = radical(*triple(m, n, '08')); SL, RL = radical(*triple(m, n, 'LU'))
            _cache[(m, n)] = (R8 == {1, -1} and oddexp3(m*n), RL == {1, -1} and oddexp3(m*m - n*n), S8 == {1, -1}, SL == {1, -1})
    return _cache[(m, n)]
ok = True
rows = []
for f in ('out_997.jsonl', 'out_15000_0.jsonl', 'out_15000_1.jsonl'):
    rows += [json.loads(l) for l in open(RP / 'explore4' / f) if l.startswith('{')]
# ---------------- A
c = collections.Counter(); sh = collections.defaultdict(set)
for r in rows:
    m, n = r['m'], r['n']; X, Y = m*n, m*m - n*n
    pX = [p for p in factorint(X) if p > 2]; pY = [p for p in factorint(Y) if p > 2]
    for t, k in r['tuples']:
        c['tuples'] += 1; d08, dLU = t[0]*t[1], t[2]*t[3]
        for p in pX:
            if vp(X, p) % 2 and vp(d08, p) % 2: c['a1 cases'] += 1; c['a1 holds'] += p % 8 in (1, 7)
            c['b2 cases'] += 1; c['b2 holds'] += pm_square(dLU, p)
        for p in pY:
            if vp(Y, p) % 2 and vp(dLU, p) % 2: c['a2 cases'] += 1; c['a2 holds'] += p % 8 in (1, 7)
            c['b1 cases'] += 1; c['b1 holds'] += pm_square(d08, p)
        a, b = sqf(X*d08), sqf(Y*dLU)
        if (a, b) == (sqf(2*X), 1): sh['S1'].add((m, n))
        if (a, b) == (1, sqf(2*Y)): sh['S2'].add((m, n))
        if (a, b) == (1, 1): sh['11'].add((m, n))
print('A. %d residual tuples at %d ratios' % (c['tuples'], len(rows)))
for z in ('a1', 'a2', 'b1', 'b2'):
    print('   (%s): holds in %d of %d (tuple, prime) cases' % (z, c[z + ' holds'], c[z + ' cases'])); ok &= c[z + ' holds'] == c[z + ' cases']
def good(x): return all(q == 2 or q % 8 in (1, 7) or (q % 8 == 3 and e % 2 == 0) for q, e in factorint(x).items())
def good11(x): return all(q == 2 or q % 8 in (1, 7) or e % 2 == 0 for q, e in factorint(x).items())
s1 = sum(good(m*m - n*n) and (m + n) % 2 == 1 for m, n in sh['S1']); s2 = sum(good(m*n) and (m*n) % 2 == 1 for m, n in sh['S2'])
s11 = sum(good11(m*n*(m*m - n*n)) for m, n in sh['11'])
print('   shape S1 = (sqf(2mn), 1) at %d ratios; opposite parity and every odd prime of m^2-n^2 is +-1 mod 8, or 3 mod 8 to an even power: %d' % (len(sh['S1']), s1))
print('   shape S2 = (1, sqf(2(m^2-n^2))) at %d ratios; both odd and the same for mn: %d' % (len(sh['S2']), s2))
print('   shape (1,1) at %d ratios %s; every odd prime of odd exponent in mn(m^2-n^2) is +-1 mod 8: %d' % (len(sh['11']), sorted(sh['11']), s11))
ok &= s1 == len(sh['S1']) and s2 == len(sh['S2']) and s11 == len(sh['11'])
# ---------------- B
def report(name, pairs):
    k = collections.Counter()
    for m, n in pairs:
        f8, fl, t8, tl = hyp(m, n); k['ratios'] += 1; k['H2'] += H2(m, n); k['F08'] += f8; k['FLU'] += fl; k['F08 or FLU'] += f8 or fl
        k['F08 with S\' = {+-1}'] += f8 and t8; k['FLU with S\' = {+-1}'] += fl and tl
        if f8 or fl: k['F08 or FLU, not excluded by the two tier-A tests'] += not tierA(m, n)
        k['not excluded by the two tier-A tests'] += not tierA(m, n)
    print('B. %s: %s' % (name, dict(k))); return k
k937 = report('the 937 ratios with residual tuples (m <= 15000)', [(r['m'], r['n']) for r in rows])
v = collections.Counter(); fam = []
for r in rows:
    m, n = r['m'], r['n']; f8, fl, _, _ = hyp(m, n)
    if not (f8 or fl): continue
    fam.append((m, n))
    for t, k in r['tuples']:
        v['tuples at family ratios'] += 1
        if f8: v['F08: tuples'] += 1; v['F08: delta08 != 1'] += sqf(m*n*t[0]*t[1]) != 1; v['F08: killed on E_08 (table)'] += k['08'] == 1
        if fl: v['FLU: tuples'] += 1; v['FLU: deltaLU != 1'] += sqf((m*m - n*n)*t[2]*t[3]) != 1; v['FLU: killed on E_LU (table)'] += k['LU'] == 1
        v['killed on E_08 or E_LU (table)'] += (f8 and k['08'] == 1) or (fl and k['LU'] == 1)
print('   conclusion against EXPLORATION_4\'s tables: %s' % dict(v))
ok &= v['F08: tuples'] == v['F08: delta08 != 1'] == v['F08: killed on E_08 (table)'] and v['FLU: tuples'] == v['FLU: deltaLU != 1'] == v['FLU: killed on E_LU (table)']
keep = []
for f in ('g2_997_all.txt', 'g2_15000_all.txt'):
    for l in open(RP / 'explore4' / f):
        if l.strip() and l[0].isdigit(): keep.append(tuple(map(int, l.split()[0].split(','))))
report('the %d class-keeping four-form ratios m <= 15000 (g2_*_all.txt)' % len(set(keep)), sorted(set(keep)))
rng = random.Random(77); smp = set()
while len(smp) < 3000:
    m = rng.randrange(2, 5001); n = rng.randrange(1, m)
    C = m*m + n*n
    if math.gcd(m, n) == 1 and math.isqrt(C)**2 != C and math.isqrt(2*C)**2 != 2*C: smp.add((m, n))
report('3000 distinct random coprime non-degenerate ratios m <= 5000 (seed 77)', sorted(smp))
deg = set()
for a in range(1, 80):
    for b in range(1, a):
        if math.gcd(a, b) == 1 and (a - b) % 2:
            x, y = a*a - b*b, 2*a*b; deg.add((max(x, y), min(x, y)))             # m^2+n^2 a square
            s, d = abs(x + y), abs(x - y)                                        # m^2+n^2 twice a square
            if d > 0: deg.add((max(s, d), min(s, d)))
deg = sorted(q for q in deg if q[0] <= 3000 and math.gcd(*q) == 1)
kd = report('%d degenerate ratios m <= 3000 (Theorem F must give no hit)' % len(deg), deg)
ok &= kd['F08 or FLU'] == 0 and all(math.isqrt(m*m + n*n)**2 == m*m + n*n or math.isqrt(2*(m*m + n*n))**2 == 2*(m*m + n*n) for m, n in deg)
# every coprime ratio m <= 2000 that passes both tier-A tests
TAB = {p: [[bool(b) and (a * pow(b, -1, p)) % p in CL[p] for b in range(p)] for a in range(p)] for p in CL}
PR = sorted(CL)
passA = []
for m in range(2, 2001):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or any(TAB[p][m % p][n % p] for p in PR): continue
        C = m*m + n*n
        if math.isqrt(C)**2 == C or math.isqrt(2*C)**2 == 2*C or bad5(m, n): continue
        passA.append((m, n))
report('all %d coprime non-degenerate ratios m <= 2000 that pass both tier-A tests' % len(passA), passA)
# ---------------- live run of the repository's pipeline
K = int(sys.argv[1]) if len(sys.argv) > 1 else 10
src = (RP / 'explore4' / 'pipeline.py').read_text()
g1 = str(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g1'); e4 = str(RP / 'explore4')
src = src.replace("os.environ['MSS_REPO']='/tmp/rn/repo'", "os.environ['MSS_REPO']=%r" % str(REPO))
src = src.replace("sys.path.insert(0,'/tmp/rn/repo/experiments/roadmap-g/g1'); sys.path.insert(0,'/tmp/mix')", "sys.path.insert(0,%r); sys.path.insert(0,%r)" % (g1, e4))
assert "'/tmp/rn" not in src and "'/tmp/mix" not in src
# conductor, run 13 (review z19): while pipeline's text runs, explore4's cassels.py and sel.py put /tmp/t10 and /tmp/mix
# at the front of sys.path; refuse to run if such a folder exists
assert not any(os.path.exists(_p) for _p in ('/tmp/t10', '/tmp/mix', '/tmp/rn')), 'a folder named by explore4 exists'
KEEP = list(sys.path)
PL = types.ModuleType('pipeline_copy'); exec(compile(src, 'pipeline_copy', 'exec'), PL.__dict__)
sys.path[:] = [p for p in sys.path if p in KEEP or p in (g1, e4) or p.startswith(str(REPO))]
tab = {(r['m'], r['n']): r for r in rows}
todo = [q for q in sorted(fam) if not tierA(*q)][:K]; lv = collections.Counter()
for m, n in todo:
    T, known = PL.residual(m, n); A, B, C = m*m - n*n, 2*m*n, m*m + n*n
    EA = PL.Curve((0, A*A, C*C)); EB = PL.Curve((0, B*B, C*C)); f8, fl, _, _ = hyp(m, n)
    lv['ratios'] += 1; lv['same residual set as the table'] += sorted(map(tuple, T)) == sorted(tuple(t) for t, k in tab[(m, n)]['tuples'])
    for t in T:
        k8 = EA.killed((1, m*n*t[0]*t[1])); kl = EB.killed((2*C, 2*t[2]*t[3]))
        lv['tuples'] += 1; lv['killed on the curve(s) named by Theorem F'] += (f8 and k8 is True) or (fl and kl is True)
        lv['in Sel^2 on both curves'] += k8 != 'outside' and kl != 'outside'
print('   live pipeline on the first %d family ratios of the 937 that pass both tier-A tests %s: %s' % (len(todo), todo, dict(lv)))
ok &= lv['ratios'] == lv['same residual set as the table'] and lv['tuples'] == lv['killed on the curve(s) named by Theorem F']
print('# matches' if ok else '# DIFFERS')
