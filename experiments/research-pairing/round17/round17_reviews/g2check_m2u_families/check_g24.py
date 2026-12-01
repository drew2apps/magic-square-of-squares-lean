"""Written by an AI model, not read by a person.

check_g24.py (reviewer g2check): G2-4 (the finite part of the height of the section) re-tested with own code.
The archimedean local height is computed from the series of Cremona-Prickett-Siksek 2006, eq. (10) (not from the
sigma function as in G2_heights.py):  2 lambda~_inf(P) = log max(1,|x|) - Psi_inf(P) - (1/6) log|Delta|  on the
reduced minimal model; hhat from PARI's ellheight.  Claim (G2-4):
   sq:  hhat(G)   = 2 lambda~_inf(G)   + log|m^2-n^2| - (1/3) log(|m| n k) + (2/3) log 2
   tw:  hhat(G_d) = 2 lambda~_inf(G_d) + log|m^2-n^2| - (1/3) log|mn| + (2/3) log k + log 2
Curves: every 9th pair with r <= 80 and 40 pairs of extreme shape up to r = 300, both types.
Run: python3 -I check_g24.py  (needs cypari2).  Last line # matches / # DIFFERS.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log
from check_common import *
pari.default('realprecision', 60)
_psi = pari('''(E,x0)->{my(b2=E.b2,b4=E.b4,b6=E.b6,b8=E.b8,x=x0,s=0.,f,g,ph);
  for(i=0,45, f=4*x^3+b2*x^2+2*b4*x+b6; g=x^4-b4*x^2-2*b6*x-b8;
    ph=max(abs(f),abs(g))/max(1,abs(x))^4; s-=log(ph)/4^(i+1);
    if(abs(f)<1e-50*max(1,abs(g)), break); x=g/f); s}''')
prs = [(r, s) for r in range(2, 81) for s in range(1, r) if is_pair(r, s)][::9]
prs += [(r, s) for r in range(100, 301, 20) for s in (1, 3, r - 1, r - 3) if is_pair(r, s)]
ok = True
for typ in ('sq', 'tw'):
    worst = 0.0; n = 0
    for (r, s) in prs:
        d = setup(r, s, typ); m, nn, k = d['m'], d['n'], d['k']
        E, Em, (Gm,), ch = minimal(d['ainv'], [d['Gp']])
        hh = float(pari.ellheight(Em, Gm))
        x = Gm[0]
        lam2 = float(pari.log(pari.max(1, pari.abs(x * pari('1.'))))) - float(_psi(Em, x * pari('1.'))) - float(pari.log(pari.abs(Em.disc()) * pari('1.'))) / 6
        if typ == 'sq':
            fin = log(abs(m * m - nn * nn)) - log(abs(m) * nn * k) / 3 + 2 * log(2) / 3
        else:
            fin = log(abs(m * m - nn * nn)) - log(abs(m * nn)) / 3 + 2 * log(k) / 3 + log(2)
        worst = max(worst, abs(hh - lam2 - fin)); n += 1
    print('%s: %d curves; largest |hhat - (2 lambda_inf + finite part of G2-4)| = %.2e' % (typ, n, worst))
    if worst > 1e-9: ok = False
print('# matches' if ok else '# DIFFERS')
