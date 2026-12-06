"""Written by an AI model (z23), not read by a person.
Theorem E (my Cand) on (a) the 937 ratios of explore4/out_*.jsonl (stored residual tuples, data): Theorem E must hold
on no side, and every stored tuple must have delta08 in Cand(m,n), deltaLU = sqf((m^2-n^2) dL dU) in Cand(partner);
(b) the nine open census ratios: Cand on both sides, the degenerate points' deltas, and (my S'/Theta) the radical."""
import sys, json, collections, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z
import z23_g as G
RP = Z.REPO + '/experiments/local_laws_and_pairings/explore4/'
c = collections.Counter(); bad = []
for f in ('out_997.jsonl', 'out_15000_0.jsonl', 'out_15000_1.jsonl'):
    for l in open(RP + f):
        if not l.startswith('{'): continue
        r = json.loads(l); m, n = r['m'], r['n']
        c['ratios'] += 1; c['H2'] += Z.h2(m, n)
        K, KP = Z.cand(m, n), Z.cand(*Z.partner(m, n))
        c['E on a side (must be 0)'] += (not K) or (not KP)
        for t, k in r['tuples']:
            d0, d8, dL, dU = t; c['tuples'] += 1
            ok = Z.sqf(m*n*d0*d8) in K and Z.sqf((m*m-n*n)*dL*dU) in KP
            c['tuples with both deltas in Cand'] += ok
            if not ok: bad.append((m, n, t))
print('(a)', dict(c), 'failures', bad[:5])
OPEN = [(195,28), (223,167), (440,279), (609,200), (627,364), (719,161), (809,409), (861,620), (991,263)]
print('(b) open census ratios:')
for m, n in OPEN:
    C = m*m + n*n; sq = math.isqrt(C)**2 == C
    pts = [(1, 1), (1, -1)] if sq else [(0, 1), (1, 0)]
    degs = []
    for u, v in pts:
        t = Z.tuple_of_point(m, n, u, v)
        M, N = Z.partner(m, n); U, V = u+v, u-v; g = math.gcd(U, V)
        tp = Z.tuple_of_point(M, N, U//g, V//g)
        degs.append((Z.delta08(m, n, t), Z.delta08(M, N, tp)))
    s1, s2 = G.side(m, n), G.side(*Z.partner(m, n))
    print('  (%d,%d) %s: Cand=%s radical cand=%s | partner %s: Cand=%s radical cand=%s | degenerate (delta08, deltaLU): %s'
          % (m, n, 'square' if sq else 'twice-square', s1[1], s1[2], Z.partner(m, n), s2[1], s2[2], sorted(set(degs))))
print('# matches' if not bad and c['E on a side (must be 0)'] == 0 else '# DIFFERS')
