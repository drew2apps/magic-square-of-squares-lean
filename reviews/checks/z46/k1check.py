#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Conductor's request (13:42): are the curve models that K1 certifies (int16_k1, d6dd917, lean_rank/LeanRank/
RankZero223.lean, RankZero719.lean, RankZero991.lean, RankZero991Rows.lean) the ones the routes need?
Numbers are read from the Lean sources by regular expressions (not retyped), then recomputed here from m, n, the
quartic, d and the root r alone (own Taylor shift, Fractions):
 (a) c1..c4 of d*Q(r + h);  (b) the twisted / untwisted model K1 calls Einv / Einf;  (c) K1's shift / scale
 identities to the certified curve (checked as polynomial identities here, and the certified curve isomorphic over
 Q to the chain summand by c4, c6, u);  (d) the certified Legendre / Wc curve equals X9's certified curve;
 (e) the "good" classes of K1's full-2-torsion certificates equal the own 2-Selmer group (descent.full_selmer) and
 the 2-isogeny "good" lists equal own Sel^phi;  (f) C0 of 223:167 is 2-isogenous to K1's Einv (PARI ellisomat).
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import re, json
from fractions import Fraction as Fr
import sympy as sp
import descent as D
from curves import quartic, shift, isomorphic, legendre_form
import cypari2
pari = cypari2.Pari()
L = str(_I16A_ROOT)+'/lean_rank/LeanRank/'

def q(s):
    s = s.strip().replace('(', '').replace(')', '').replace(' ', '')
    if '/' in s:
        a, b = s.split('/'); return Fr(int(a), int(b))
    return Fr(int(s))

def grab(txt, name):
    m_ = re.search(r'def %s : ℚ := ([^\n]+)' % re.escape(name), txt)
    return q(m_.group(1))

def wg(txt, name):
    m_ = re.search(r'def %s : Affine ℚ :=\s*Wg ([\(\)\-0-9]+) ([\(\)\-0-9]+) ([\(\)\-0-9]+)' % re.escape(name), txt)
    return tuple(q(x) for x in m_.groups())

def model(m, n, key, d, r):
    Q = quartic(m, n, key)
    c = shift([d*x for x in Q], Fr(r))
    assert c[0] == 0
    return c[1], c[2], c[3], c[4]

ok = True
out = []
# ---------------- 991:263, case t = 0, Q = L1L2L3L5, d = 263, r = 1
t991 = open(L + 'RankZero991.lean').read()
mine = model(991, 263, '1235', 263, 1)
k1 = tuple(grab(t991, 'c%d' % i) for i in range(1, 5))
c1, c2, c3, c4 = mine
Einv_mine = (-c2, c1*c3, -c1*c1*c4)
Einv_k1 = wg(t991, 'Einv991')
iso = isomorphic((0,) + (Einv_mine[0], 0, Einv_mine[1], Einv_mine[2]), legendre_form(42978642333, -43697445792))
out.append(('991 case 0: c1..c4 = own', k1 == mine, 'Einv991 = own E^(-1)', Einv_k1 == Einv_mine,
            'isomorphic to X9 certified curve', iso))
# certified curve in K1: curve 42978642333 (-43697445792)
assert 'curve 42978642333 (-43697445792)' in t991
# K1's shift: x^3 + A2 x^2 + A4 x + A6 = (x + 63145210128)((x + 63145210128)^2 + a(x + ..) + b), then X/4 scaling
x = sp.symbols('x')
A2, A4, A6 = [sp.Rational(v.numerator, v.denominator) for v in Einv_mine]
x0 = -63145210128; a, b = 2875213836, -30048910296960382603776
lhs = x**3 + A2*x**2 + A4*x + A6; rhs = (x - x0)*((x - x0)**2 + a*(x - x0) + b)
out.append(('991 shift identity', sp.expand(lhs - rhs) == 0,
            'scale: X(X^2 + aX + b) = X(X - 4 e2)(X - 4 e3)', sp.expand(x*(x*x + a*x + b) - x*(x - 4*42978642333)*(x + 4*43697445792)) == 0))
# ---------------- 719:161, case t = 0 (+35, d = 322, r = 1, E^(-1)) and t = inf (+25, d = 322, r = 1, E)
t719 = open(L + 'RankZero719.lean').read()
mine0 = model(719, 161, '+35', 322, 1); k10 = tuple(grab(t719, 'c%d' % i) for i in range(1, 5))
mineI = model(719, 161, '+25', 322, 1); k1I = tuple(grab(t719, 'd%d' % i) for i in range(1, 5))
c1, c2, c3, c4 = mine0; E0 = (-c2, c1*c3, -c1*c1*c4)
d1, d2, d3, d4 = mineI; EI = (d2, d1*d3, d1*d1*d4)
W719 = (0, -179676, 0, 408405464644, 0)
out.append(('719 case 0: c1..c4 = own', k10 == mine0, 'Einv719 = own E^(-1)', wg(t719, 'Einv719') == E0,
            'isomorphic to W719', isomorphic((0, E0[0], 0, E0[1], E0[2]), W719)))
out.append(('719 case inf: d1..d4 = own', k1I == mineI, 'Einf719 = own E (untwisted)', wg(t719, 'Einf719') == EI,
            'isomorphic to W719', isomorphic((0, EI[0], 0, EI[1], EI[2]), W719)))
for (Ev, x0) in ((E0, -24004712312), (EI, 5375185928)):
    A2, A4, A6 = [sp.Rational(v.numerator, v.denominator) for v in Ev]
    a, b = -18629526384, 4390510612945460659264
    out.append(('719 shift identity x0 = %d' % x0, sp.expand(x**3 + A2*x**2 + A4*x + A6 - (x - x0)*((x - x0)**2 + a*(x - x0) + b)) == 0,
                'a, b = 322^2*(-179676), 322^4*408405464644', (a, b) == (322**2*(-179676), 322**4*408405464644)))
# 2-isogeny good lists = own Sel^phi
s1, _ = D.isogeny_selmer(-179676, 408405464644); s2, _ = D.isogeny_selmer(359352, -1601338393600)
gE = [int(v) for v in re.search(r'def cE : ICert where.*?good := \[([^\]]*)\]', t719, re.S).group(1).split(',')]
gF = [int(v) for v in re.search(r'def cF : ICert where.*?good := \[([^\]]*)\]', t719, re.S).group(1).split(',')]
out.append(('719 cE good = own Sel^phi', sorted(gE) == sorted(s1), 'cF good = own Sel^phihat', sorted(gF) == sorted(s2)))
# ---------------- 223:167 (chain curve, L1L3L5L6, d = 37241, r = 223/167, E^(-1))
t223 = open(L + 'RankZero223.lean').read()
mine3 = model(223, 167, '1356', 37241, Fr(223, 167)); k13 = tuple(grab(t223, 'c%d' % i) for i in range(1, 5))
c1, c2, c3, c4 = mine3; E3 = (-c2, c1*c3, -c1*c1*c4)
rec = [json.loads(l) for l in open(str(_I16A_ROOT)+'/scripts/census/second_descent/second_123.jsonl') if json.loads(l)['pair'] == [223, 167]][0]
cl = [c for c in rec['curves'] if c.get('status') == 'closed'][0]
rc = [Fr(v) for v in cl['rank0_curve']]
out.append(('223: c1..c4 = own', k13 == mine3, 'Einv = own E^(-1)', wg(t223, 'Einv') == E3,
            'Einv = rank0_curve of second_123.jsonl', (0, E3[0], 0, E3[1], E3[2]) == tuple(rc), 'record d, curve', (cl['d'], cl['curve'])))
# C0 2-isogenous to Einv; own full descent on C0; K1's good list
C0 = legendre_form(-1063640201, -1885325625)
cls = pari.ellisomat(pari.ellinit([int(v) for v in rc]), 2, 1)
members = [[int(v) for v in pari.ellminimalmodel(pari.ellinit(F))[:5]] for F in cls[0]]
C0m = [int(v) for v in pari.ellminimalmodel(pari.ellinit([int(v) for v in C0]))[:5]]
idx = members.index(C0m) if C0m in members else None
deg = int(cls[1][0][idx]) if idx is not None else None
F = D.full_selmer(0, -1063640201, -1885325625, seed=223)
g223 = re.search(r'def c223 : Cert2 where.*?good := \[([^\]]*)\]', t223, re.S).group(1)
g223 = sorted(tuple(int(z) for z in p_.strip(' ()').split(',')) for p_ in re.findall(r'\([^)]*\)', g223))
out.append(('223: C0 in the 2-isogeny class of Einv', idx is not None, 'isogeny degree from Einv', deg,
            'own dim Sel^2(C0)', F['dim'], 'K1 good = own Sel^2(C0)', g223 == sorted(F['sel'])))
# 991: K1 good = own Sel^2
g991 = re.search(r'good := \[([^\]]*)\]', open(L + 'RankZero991Rows.lean').read()).group(1)
g991 = sorted(tuple(int(z) for z in p_.strip(' ()').split(',')) for p_ in re.findall(r'\([^)]*\)', g991))
F9 = D.full_selmer(0, 42978642333, -43697445792, seed=991)
out.append(('991: K1 good = own Sel^2', g991 == sorted(F9['sel'])))
for o in out: print(o)
flat = [v for o in out for v in o if isinstance(v, bool)]
print('k1check', 'OK' if all(flat) else 'MISMATCH')
