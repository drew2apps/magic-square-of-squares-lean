# Written with Claude (an AI model). Tier D. Step 3 pattern search: for each DECIDED non-torsion residual class
# (case i or ii), compute F2 symbol features and report how well each single feature (and each XOR of two) predicts
# the case. Features (bit = 1 means the symbol is -1):
#  rootno: root number of the genus-one quotient is -1 (odd rank under the parity conjecture)
#  sha:    ellrank's s > 0 on E (2-part of the Cassels pairing non-trivial)
#  q4N, q4W, q4S: product over primes p = 1 mod 4 of N, of W, of s1 s2 (p not dividing d) of the quartic symbol (d/p)_4
#          (defined only where (d/p) = 1; primes with (d/p) = -1 are skipped and counted in 'leg*')
#  legS:   product over p = 1 mod 4 | s1 s2 of (d/p);  legN, legW likewise (for B these are conditions, A: N, W, s1s2)
#  q2:     product over q | d, q = 1 mod 8 of (2/q)_4;  jac: Jacobi symbol (core(A)/d / d) for A; (core(s1s2)/d / d) for B
#  red:    product over q | d of ((A/d)'s core / q)_4-type: ((m/q)) with m = core|A|/d (A) or core(s1 s2)/d (B), Legendre
# Usage: symbols.py cls2.json
import sys, json, itertools
sys.path.insert(0, '.'); sys.dont_write_bytecode = True
from ctplib import params, curve, pari, primes_of

def q4(d, p):
    if pow(d % p, (p - 1)//2, p) != 1: return None
    return 0 if pow(d % p, (p - 1)//4, p) == 1 else 1

def leg(d, p): return 0 if pow(d % p, (p - 1)//2, p) == 1 else 1

def core(n):
    c = 1
    for p, e in zip(*pari.factor(abs(n))[:2]) if abs(n) > 1 else []:
        if int(e) % 2: c *= int(p)
    return c

def feats(r, s, which, d, v):
    P = params(r, s); E = curve(P, which)
    F = {}
    F['rootno'] = 1 if int(pari.ellrootno(E)) == -1 else 0
    F['sha'] = 1 if v['s'] > 0 else 0
    PN = [p for p in primes_of(P['N']) if p % 4 == 1]
    PW = [p for p in primes_of(P['W']) if p % 4 == 1]
    PS = [p for p in primes_of(P['s1'] * P['s2']) if p % 4 == 1]
    for nm, L in (('N', PN), ('W', PW), ('S', PS)):
        x = 0; y = 0
        for p in L:
            if d % p == 0: continue
            q = q4(d, p)
            if q is None: y ^= 1
            else: x ^= q
        F['q4' + nm] = x; F['leg' + nm] = y
    x = 0
    for q in primes_of(d):
        if q % 8 == 1: x ^= q4(2, q)
    F['q2'] = x
    m = core(P['A']) // d if which == 'A' else core(P['s1'] * P['s2']) // d if core(P['s1'] * P['s2']) % d == 0 else core(P['s1'] * P['s2'] * d)
    F['jac'] = 0 if int(pari.kronecker(m, d)) == 1 else 1
    x = 0
    for q in primes_of(d):
        x ^= leg(m, q) if m % q else 0
    F['red'] = x
    return F

if __name__ == '__main__':
    cls = json.load(open(sys.argv[1]))
    rows = []
    for key, ent in cls.items():
        r, s = map(int, key.split(','))
        for which, v in ent.items():
            for x in v['res']:
                if x['case'] not in ('i', 'ii'): continue
                F = feats(r, s, which, x['d'], v)
                rows.append((key, which, x['d'], 1 if x['case'] == 'i' else 0, F))
    print('decided non-torsion classes:', len(rows), ' case (i):', sum(r[3] for r in rows))
    names = list(rows[0][4])
    best = []
    for k in (1, 2):
        for combo in itertools.combinations(names, k):
            for which in 'AB':
                R = [r for r in rows if r[1] == which]
                if not R: continue
                pred = [sum(r[4][n] for n in combo) % 2 for r in R]
                agree = sum(p == r[3] for p, r in zip(pred, R))
                best.append((max(agree, len(R) - agree) / len(R), which, combo, agree, len(R)))
    best.sort(reverse=True)
    for b in best[:15]: print('%.3f' % b[0], b[1:])
    # where are the case (i) rows
    for r_ in rows:
        if r_[3]: print('case i:', r_[:3], r_[4])
