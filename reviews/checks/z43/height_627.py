"""Written by an AI model (z43), not read by a person.
The same CPS-dominance check as height_z43.py (5) for the curve of Theorem A (627,364), Lemma 1 / S5 of
scripts/census/second_descent/exact_last_pair.py: E1 = [0, 1, 0, a4, a6] (EM1 there, stated minimal), G = G_STATED.
Usage: python3 -I height_627.py"""
import math, sys
sys.path.insert(0, '.')
from fractions import Fraction as Fr
from height_z43 import pari, ln, lnplus, hnaive, kod_name, alpha_cps
a4 = 15223208213202973031750280786182975
a6 = 372517508636065850025943055293341065999858640587423
E = pari.ellinit([0, 1, 0, a4, a6])
D = int(E[11]); c4 = int(E[9]); b2 = int(E[5]); j = Fr(c4 ** 3, D)
common = ln(abs(D)) / 6 + lnplus(j) / 6 + lnplus(Fr(b2, 12)) + (math.log(2) if b2 else 0)
B = common + hnaive(j) / 12 + 1.946; U = common + 2.14
gr = pari.ellglobalred(E); print('change to minimal model', gr[1], '(u = 1 means already minimal)')
fa = pari.factor(abs(D)); fin = 0.0; rows = []
for i in range(len(fa[0])):
    p = int(fa[0][i]); f, kod, uvp, cp = pari.elllocalred(E, p)
    al = alpha_cps(kod, cp); fin += float(al) * math.log(p)
    rows.append(f'{p}:{kod_name(kod)},c={cp},a={al}')
arch = lnplus(Fr(1, abs(D))) / 6 + lnplus(j) / 4 + lnplus(Fr(b2, 12)) + (math.log(2) if b2 else 0) + 1.946
Bp = arch + fin
G = [83214074135015341, 47069367709023802879687500]
assert int(pari.ellisoncurve(E, G)) == 1
hh = float(pari.ellheight(E, G))
print('(627,364) Theorem A curve: ' + ' '.join(rows))
print(f'  repo-form B = {B:.6f} (exact_last_pair.txt S5: 57.298), U = {U:.6f} (44.123)')
print(f'  CPS-only B\' = arch {arch:.6f} + finite {fin:.6f} = {Bp:.6f}; B\' <= B: {Bp <= B}')
print(f'  PARI ellheight(G) = {hh:.6f}; enclosure [20.002899, 20.009091]: inside {20.002899 <= hh <= 20.009091}')
