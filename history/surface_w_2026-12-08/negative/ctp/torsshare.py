# Written with Claude (an AI model). Tier D. How often is a TORSION class of the genus-one quotient a residual class?
# A: g_A = core|ab| (the class e = 1 of x = +-1) lies in the span of lawcrit's basis bA;  B: g_B = core(2 s1 s2)
# (class of x = +-1 on E34) lies in the span of bB. Reads push/lawAB/crit_*_nolaw5.json (r <= 1000). Every such
# class is case (i) (realised by a torsion point of E12 resp. E34, which does not lift to F_tau).
import sys, json, glob
sys.path.insert(0, '.'); sys.dont_write_bytecode = True
from ctplib import pari

def coreset(n):
    out = set()
    if abs(n) > 1:
        f = pari.factor(abs(n))
        for p, e in zip(f[0], f[1]):
            if int(e) % 2: out ^= {int(p)}
    return frozenset(out)

def inspan(target, basis):
    # gaussian elimination over F2 on prime sets
    piv = {}
    for b in basis:
        v = frozenset(b)
        while v:
            m = max(v)
            if m in piv: v = v ^ piv[m]
            else: piv[m] = v; break
    t = target
    while t:
        m = max(t)
        if m not in piv: return False
        t = t ^ piv[m]
    return True

files = sorted(glob.glob('../../fibre_laws/crit_*_nolaw5.json'))
tot = {}
for fn in files:
    if fn.endswith('crit_2_150_nolaw5.json') or True:
        C = json.load(open(fn))
    for key, c in C.items():
        r, s = map(int, key.split(','))
        R = (r - 1) // 100
        t = tot.setdefault(R, [0, 0, 0, 0, 0])
        t[0] += 1
        if c['kA']:
            t[1] += 1
            a, b = c['s1'] + c['s2'], c['s1'] - c['s2']
            if inspan(coreset(a * b), c['bA']): t[2] += 1
        if c['kB']:
            t[3] += 1
            if inspan(coreset(2 * c['s1'] * c['s2']), c['bB']): t[4] += 1
seen = set()
print('r range | fibres | A-kernel != 0 | torsion class e=1 residual | B-kernel != 0 | torsion class core(2s1s2) residual')
for R in sorted(tot):
    t = tot[R]
    print(f'{100*R+1}-{100*R+100} | {t[0]} | {t[1]} | {t[2]} ({100*t[2]/max(1,t[1]):.1f}% of A-fibres) | {t[3]} | {t[4]}')
