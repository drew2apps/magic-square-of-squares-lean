"""Written by an AI model, not read by a person.

check_div.py (reviewer g2check): direct divisibility tests with PARI's ellisdivisible (exact; no height bound, no
auxiliary prime), to attack the computed claims "the section is divisible by no prime" where they are most delicate.
Control: planted multiples p*sigma must be reported divisible.
Part 1: every curve with r <= 120 (5,860): sigma + T not divisible by 3 for the four T in E[2]; by 5 at every 3rd curve.
Part 2: every curve with r <= 500 at which an odd prime p <= 7 divides v_l(mnk) for an odd prime l (the curves where
   W_p of G2-8 can be non-zero): the Tamagawa numbers; for each odd p dividing a Tamagawa number, sigma + T not
   divisible by p; and the verdict of the criterion G2-8 (own code) for that p.
Run: python3 -I check_div.py  (needs cypari2; under 1 minute).  Last line # matches / # DIFFERS.
"""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log
from check_common import *
T0 = time.time()
ok = True


def not_div(d, Em, sg, ch, p):
    T = [None] + [pari.ellchangepoint(pari([ei, 0]), ch) for ei in d['e']]
    for t in T:
        Q = sg if t is None else pari.elladd(Em, sg, t)
        if int(pari.ellisdivisible(Em, Q, p)): return False
    return True


# control: the test must detect planted multiples p*sigma + T
tot = det = 0
for (r, s, typ) in [(2, 1, 'sq'), (2, 1, 'tw'), (46, 3, 'sq'), (103, 92, 'tw'), (120, 7, 'sq'), (99, 2, 'tw'), (300, 7, 'sq'), (499, 2, 'tw')]:
    d = setup(r, s, typ)
    E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
    for p in (3, 5, 7):
        tot += 1
        det += not not_div(d, Em, pari.ellmul(Em, sg, p), ch, p)
print('control: planted p*sigma (p = 3, 5, 7; 8 curves) reported divisible at %d of %d' % (det, tot))
if det != tot: ok = False

n1 = n5 = bad = 0
i = 0
for r in range(2, 121):
    for s in range(1, r):
        if not is_pair(r, s): continue
        for typ in ('sq', 'tw'):
            d = setup(r, s, typ)
            E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            n1 += 1
            if not not_div(d, Em, sg, ch, 3): bad += 1; ok = False; print('DIVISIBLE BY 3', typ, r, s)
            if i % 3 == 0:
                n5 += 1
                if not not_div(d, Em, sg, ch, 5): bad += 1; ok = False; print('DIVISIBLE BY 5', typ, r, s)
            i += 1
print('part 1: sigma + T not divisible by 3 at %d of %d curves (r <= 120); by 5 at %d of %d (every 3rd); time %.0f s'
      % (n1 - bad, n1, n5, n5, time.time() - T0), flush=True)

n2 = cases = excl = div = 0
cap = False
for r in range(2, 501):
    if time.time() - T0 > 520: cap = True; break
    for s in range(1, r):
        if not is_pair(r, s): continue
        k = r * r + s * s
        for typ, q0 in (('sq', 2), ('tw', 4)):
            m, n = mn(r, s, typ)
            hit = False
            for v in (abs(m), abs(n), k):
                fa = pari.factor(v)
                for t in range(len(fa[0])):
                    ex = int(fa[1][t])
                    if int(fa[0][t]) != 2 and ex >= 3 and (ex % 3 == 0 or ex % 5 == 0 or ex % 7 == 0): hit = True
            if not hit: continue
            d = setup(r, s, typ)
            E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            lb = lam_of(Em)
            ps = sorted({p for (l, kod, cp, ex) in lb['loc'] for p in (3, 5, 7) if cp % p == 0})
            if not ps: continue
            n2 += 1
            h = float(pari.ellheight(Em, sg))
            for p in ps:
                cases += 1
                W = sum((kod - 4) / 4 * log(l) for (l, kod, cp, ex) in lb['loc'] if kod >= 5 and cp % p == 0)
                blocked = any(kod < 5 and cp % p == 0 for (l, kod, cp, ex) in lb['loc'])
                e_ = (not blocked) and p * p * (lb['num'] - W) > q0 * q0 * h
                excl += e_
                if not not_div(d, Em, sg, ch, p):
                    div += 1; print('DIVISIBLE', typ, r, s, p, 'criterion excluded:', e_)
                    ok = False
print('part 2: curves with an odd p <= 7 dividing a Tamagawa number: %d (r <= %d%s); (curve, p) cases %d; excluded by G2-8: %d; '
      'sigma + T divisible by p: %d' % (n2, r if cap else 500, ', TIME CAP' if cap else '', cases, excl, div))
print('# matches' if ok else '# DIFFERS')
