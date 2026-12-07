# Written with Claude (an AI model): a program of the separate AI review REV-P, 6 December 2026 (UTC), of Theorem P of the
# forced-class research (round r31); copied by INT31 (release 0.9.1) unchanged below these two lines. Not checked by a person.
"""REV-P (AI-written review code, Claude): third-program check of the sign laws that feed Theorems P, P', P''.
Uses REV-B's own Cassels-pairing code (cas.py, written before REV-B read any wall program) on tier-A classes taken
from REV-P's own count (fast_1e8.txt). For each class (r, s):
  odd member  m = r+s, n = |r-s|: E' = Eprime(m, n), c = (1, d, d), s0  = (d, 1, d)      [Theorem B / B']
  OP member   R = max, S = min:   E' = Eprime(R, S), c = (1, 2d, 2d), s0' = (2d, 1, 2d)   [Theorem OP]
Prints: group, r, s, N, predicted signs, els(s0), <c,s0>, els(s0'), <c,s0'>.
Usage: python3 -I -B laws_check.py <revb_dir> <classes_file> <out> <seed> <n_minus_groups> <n_other_groups>"""
import sys, math, random, time
sys.path.insert(0, sys.argv[1])
from cas import pairing, els, Eprime, sqf, pari
rows = [list(map(int, l.split())) for l in open(sys.argv[2])]
out = open(sys.argv[3], 'w'); rng = random.Random(int(sys.argv[4]))
def grp(x):
    r, s, N, sq, inF, nS, allp, allm, hp, s8, gauss = x
    if sq: return None
    lam = -1 if s8 == 4 else 1
    if nS == 0: return 'F-' if lam == -1 else 'F+'
    if allp: return "B'-" if lam * (-1 if hp else 1) == -1 else "B'+"
    if allm: return 'OP-' if hp else 'OP+'
    return 'mixed'
want = {'F-': int(sys.argv[5]), 'F+': int(sys.argv[6]), "B'-": int(sys.argv[5]), "B'+": int(sys.argv[6]), 'OP-': int(sys.argv[5]), 'OP+': int(sys.argv[6]), 'mixed': int(sys.argv[6])}
rows.sort(key=lambda x: x[2]); rng.shuffle(rows)
sel = []
for x in rows:
    g = grp(x)
    if g and want.get(g, 0) > 0:
        want[g] -= 1; sel.append((g, x))
out.write('group\tr\ts\tN\todd: els(s0)\t<c,s0>\tlocal-consistent\tOP: els(s0p)\t<c,s0p>\tlocal-consistent\tseconds\n'); out.flush()
for g, x in sel:
    r, s, N = x[0], x[1], x[2]
    t0 = time.time()
    d = sqf(N)
    m, n = r + s, abs(r - s); R, S = max(r, s), min(r, s)
    th1 = Eprime(m, n); c1 = (1, d, d); s0 = (d, 1, d)
    th2 = Eprime(R, S); c2 = (1, 2 * d, 2 * d); s0p = (2 * d, 1, 2 * d)
    e1 = els(th1, s0, rng)[0]; q1 = pairing(th1, c1, s0, rng) if e1 else (None, None); p1 = q1[0]; k1 = q1[1]['consistent'] if isinstance(q1[1], dict) else q1[1]
    e2 = els(th2, s0p, rng)[0]; q2 = pairing(th2, c2, s0p, rng) if e2 else (None, None); p2 = q2[0]; k2 = q2[1]['consistent'] if isinstance(q2[1], dict) else q2[1]
    out.write('%s\t%d\t%d\t%d\t%s\t%s\t%s\t%s\t%s\t%s\t%.1f\n' % (g, r, s, N, e1, p1, k1, e2, p2, k2, time.time() - t0)); out.flush()
