# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Check of the replacement argument for PROOF.md 6(i): at inert q not dividing 2Ntmn, L is a q-adic unit
# at every local point of D_c (model of PROOF.md section 2), all sign choices.
import sys, random, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cas import *
rng = random.Random(77)
rows = [l.split('\t') for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'fam_s11.tsv')) if not l.startswith('#')][1:]
tot = 0; nonunit = 0; places = 0
for r in rows[:60]:
    R, S = int(r[0]), int(r[1]); m, n = R + S, abs(R - S); N = R*R + S*S; t = R*S
    d = sqf(N); f = math.isqrt(N // d)
    al, ga = -N*t*m*m, N*t*n*n
    th = (0, al, ga); c = (1, d, d)
    for q in [int(p) for p in pari.primes(60)][1:]:
        if (2*N*t*m*n) % q == 0 or pari.kronecker(d, q) != -1: continue
        places += 1
        for _ in range(6):
            X, P = local_point(th, c, q, rng, 40)
            u, v, w, z = P
            L = (v + w - f*N) * (v - w - 2*f*t)
            tot += 1
            if int(pari.valuation(L, q)) != 0: nonunit += 1
print('ratios', min(60, len(rows)), 'inert places', places, 'points', tot, 'L non-unit', nonunit)
