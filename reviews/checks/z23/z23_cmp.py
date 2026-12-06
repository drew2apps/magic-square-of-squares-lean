"""Written by an AI model (z23), not read by a person.

Per-ratio comparison of my Cand / S' / radical / E,G verdicts (z23lib, z23_g) with the bundle's famlib.py:
(1) the 3,566 tier-A passers m <= 5000 (passers_5000.txt written by z23_g.py);
(2) every coprime H2 ratio m <= MC (Cand lists, both sides; non-degenerate and degenerate).
usage: python3 -I z23_cmp.py MC"""
import sys, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z
sys.path.insert(1, Z.REPO + '/experiments/local_laws_and_pairings/pairing_conjecture')
import z23_g as G
import famlib as F

MC = int(sys.argv[1]) if len(sys.argv) > 1 else 300
c = collections.Counter(); diffs = []
for l in open(Z.HERE + '/passers_5000.txt'):
    m, n, a, b = l.split(); m, n = int(m), int(n)
    mine = (None if a == 'None' else a, None if b == 'None' else b)
    theirs = F.crit(m, n)
    c['passers compared'] += 1
    c['passers: verdict pair equal'] += mine == tuple(theirs)
    if mine != tuple(theirs):
        diffs.append((m, n, mine, theirs))
    for (x, y) in ((m, n), Z.partner(m, n)):
        s1 = G.side(x, y); s2 = F.crit_side(x, y)
        c['sides: Cand equal'] += sorted(s1[1]) == sorted(s2[1])
        c['sides: radical candidates equal'] += sorted(s1[2]) == sorted(s2[2])
        c['sides compared'] += 1
        if s1[1]:
            A, B, C = G.triple08(x, y)
            c["sides with Cand non-empty: S' equal"] += set(G.sprime(A, B, C)) == set(F.sprime_basis(x, y)[2])
            c["sides with Cand non-empty"] += 1
for m in range(2, MC + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or not Z.h2(m, n):
            continue
        c['H2 ratios m <= %d' % MC] += 1
        for (x, y) in ((m, n), Z.partner(m, n)):
            eq = Z.cand(x, y) == sorted(F.candidates(x, y))
            c['  Cand equal (both sides)'] += eq
            if not eq:
                diffs.append(('cand', x, y, Z.cand(x, y), F.candidates(x, y)))
for k, v in sorted(c.items()):
    print('%s: %d' % (k, v))
print('differences:', diffs[:10], len(diffs))
print('# matches' if not diffs else '# DIFFERS')
