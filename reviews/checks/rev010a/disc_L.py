# Written with Claude (an AI model). Reviewer A. Independent check of the max-principle disc constant L (their
# rho_cert.disc: L >= sup over |t - t0| <= rhoD of (|dz1/dt| + |dz2/dt|)/|omega|, lattice omega*Z[i]), using MY maps.
import sys, math, cmath, json
sys.path.insert(0, '.')
from my_ginf import pari
W1 = complex(pari('W1')); W2 = complex(pari('W2'))
print('E_W lattice W2/W1 =', W2/W1)
om = min(abs(W1), abs(W2))
def z(X, V): return complex(pari('ptoz')(pari(f'({X.real!r})+({X.imag!r})*I'), pari(f'({V.real!r})+({V.imag!r})*I')))
def zz(rho, t):
    sq = math.sqrt(rho); v1 = cmath.sqrt(1 - rho*rho*t**4); v2 = cmath.sqrt(1 - rho*rho/t**4)
    return z(sq*t, v1), z(sq/t, v2), v1, v2
def red(d):
    det = (W1.conjugate()*W2).imag
    a = (d.conjugate()*W2).imag/det; b = (W1.conjugate()*d).imag/det
    return (a - round(a))*W1 + (b - round(b))*W2
recs = {}
for l in open('../../../experiments/exceptional_locus/surface_w/degenerate_dm/harden/rho/rho2_results.jsonl'):
    r = json.loads(l)
    if 'discs' in r: recs[(r['rlo'], r['rhi'])] = r['discs']
for (lo, hi), discs in list(recs.items())[:3]:
    for d in discs[:2]:
        t0 = complex(d['t0'].replace('(', '').replace(')', '')); R = d['rho']; Lth = d['L']
        worst = 0
        for rho in (lo, (lo + hi)/2, hi):
            for k in range(40):
                for rr in (R, R/2, 0.0):
                    t = t0 + rr*cmath.exp(2j*math.pi*k/40); h = 1e-6
                    a = zz(rho, t); b = zz(rho, t + h)
                    # match sheets: choose v's of b continuous with a
                    d1 = red(b[0] - a[0]); d2 = red(b[1] - a[1])
                    val = (abs(d1) + abs(d2))/h/om
                    worst = max(worst, val)
        print((lo, hi), 't0', t0, 'rhoD', round(R, 5), 'their L', round(Lth, 5), 'my sup (|dz1|+|dz2|)/|om| ~', round(worst, 5),
              'OK' if worst <= Lth*(1 + 1e-6) else 'VIOLATION', flush=True)
