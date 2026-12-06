"""Written by an AI model, not read by a person.

check_cs2.py (reviewer g2check).
Part 1: a numerical test of (CS2) that does not go through rational points.  On the reduced minimal model of
   E_a at 292 curves (every 9th pair with r <= 80, both types) and at 400 real points each (x on a geometric
   grid on both real components), Psi_inf(P) = - sum_{i>=0} 4^-(i+1) log Phi(2^i P), with
   Phi(P) = max(|f(x)|, |g(x)|)/max(1, |x|)^4, f = 4x^3 + b2 x^2 + 2 b4 x + b6, g = x^4 - b4 x^2 - 2 b6 x - b8
   (Cremona-Prickett-Siksek 2006, eq. (10), as reported by the fetch tool), 40 terms, 60-digit PARI reals.
   (CS2) asserts Psi_inf <= Binf = log+|j|/4 + log+|b2/12| + log 2* + 1.946.  Printed: the largest Psi_inf - Binf
   and the largest Psi_inf.
Part 2: the two inequalities behind G2-9 on the same curves and on the 1,500 pairs of the shapes of check_K.py:
   log e3 - Binf >= log(|d| |m| n) - 5.93 (sq),  >= log(|d| |mn|) - 6.62 (tw);  e3 >= |d| k^2/6 - 5/12.
Run: python3 -I check_cs2.py  (needs cypari2; about 2 minutes).  Last line # matches / # DIFFERS.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log
from check_common import *

pari.default('realprecision', 60)
_psi = pari('''(E,x0)->{my(b2=E.b2,b4=E.b4,b6=E.b6,b8=E.b8,x=x0,s=0.,f,g,ph);
  for(i=0,39,
    f=4*x^3+b2*x^2+2*b4*x+b6; g=x^4-b4*x^2-2*b6*x-b8;
    ph=max(abs(f),abs(g))/max(1,abs(x))^4;
    s-=log(ph)/4^(i+1);
    if(abs(f)<1e-50*max(1,abs(g)), break);
    x=g/f);
  s}''')


def core(n):
    return int(pari.core(abs(n)))


def main():
    ok = True
    prs = [(r, s) for r in range(2, 81) for s in range(1, r) if is_pair(r, s)][::9]
    worst = -9e9; biggest = -9e9; npts = 0; ncurves = 0
    for (r, s) in prs:
        for typ in ('sq', 'tw'):
            d = setup(r, s, typ)
            E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            B = Binf(Em)
            rts = pari('(E)->polrootsreal(4*x^3+E.b2*x^2+2*E.b4*x+E.b6)')(Em)
            e1, e2, e3 = [pari(rts[i]) for i in range(3)]
            xs = []
            for i in range(200):
                xs.append(e3 + (abs(e3) + 1) * pari(10) ** ((i - 60) / 10.0))          # identity component
                xs.append(e1 + (e2 - e1) * (i + 0.5) / 200)                                 # the egg
            ncurves += 1
            for x in xs:
                v = float(_psi(Em, x)); npts += 1
                worst = max(worst, v - B); biggest = max(biggest, v)
                if v > B: ok = False
    print('part 1: curves %d, real points %d; largest Psi_inf = %.4f; largest Psi_inf - Binf = %.4f (must be <= 0)'
          % (ncurves, npts, biggest, worst))
    # part 2
    import random
    L = set(prs)
    for r in range(41, 301):
        for s in (1, 2, r - 1, r - 3):
            if is_pair(r, s): L.add((r, s))
    rnd = random.Random(17)
    while len(L) < 1500:
        r = rnd.randint(41, 300); s = rnd.randint(1, r - 1)
        if is_pair(r, s): L.add((r, s))
    sl = {'sq': 9e9, 'tw': 9e9}; se = 9e9; n2 = 0
    for (r, s) in sorted(L):
        for typ, cst in (('sq', 5.93), ('tw', 6.62)):
            d = setup(r, s, typ)
            E, Em, (sg,), ch = minimal(d['ainv'], [d['sig']])
            lb = lam_of(Em)
            dd = core(d['m'] ** 2 - d['n'] ** 2)
            n2 += 1
            se = min(se, lb['e3'] - (dd * d['k'] ** 2 / 6 - 5 / 12))
            if lb['e3'] <= 0: continue
            v = (log(lb['e3']) - lb['Binf']) - (log(dd * abs(d['m'] * d['n'])) - cst)
            sl[typ] = min(sl[typ], v)
    print('part 2: curves %d; least slack of log e3 - Binf >= log(|d||mn|) - 5.93 (sq): %.3f; - 6.62 (tw): %.3f; '
          'least e3 - (|d|k^2/6 - 5/12): %.3f' % (n2, sl['sq'], sl['tw'], se))
    if sl['sq'] < 0 or sl['tw'] < 0 or se < 0: ok = False
    print('# matches' if ok else '# DIFFERS')


main()
