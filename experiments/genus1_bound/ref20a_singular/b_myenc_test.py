# Written by an AI model (ref20a), not read by a person. Control + size test of b_myenc.py (no Singular).
import sys, importlib.util, json, os
spec = importlib.util.spec_from_file_location('m', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b_myenc.py'))  # i21
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
import sympy as sp, re
from fractions import Fraction as Fr
base = m.base
ctrl = json.load(open(base + 'magma_g1f/ctrl_config.json'))['configs'][0]
lin, nonlin, rab = m.system(ctrl, force=True)
src = open(base + 'magma_g1f/g1f_ctrl.m').read()
pts = [[Fr(x) for x in mm.split(', ')] for mm in re.findall(r'P := \[Rationals\(\) \| (.*?)\];', src)]
gens = list(m.E) + list(m.A) + list(m.B) + [m.lam, sp.Symbol('c2'), sp.Symbol('c3'), sp.Symbol('c4'), m.yy]
for name, P in zip(('positive', 'negative alpha + t^5', 'negative lam = 2'), pts):
    sub = {g: sp.Rational(x.numerator, x.denominator) for g, x in zip(gens, P)}
    vals = [sp.expand(x.subs(sub)) for x in lin[:-1] + nonlin]
    print('control %-22s: equations %d, nonzero %d' % (name, len(vals), sum(1 for v in vals if v != 0)))
cfgs = json.load(open(base + 'configs_d5all_v3.json'))['configs']
for k in (0, 4):
    s = m.system(cfgs[k]); red = m.reduce_linear(*s)
    eqs, free, sub = red
    print('v3 #%d: %d unknowns %s, %d equations, max total degree %d' % (k, len(free), free, len(eqs), max(sp.Poly(sp.numer(sp.together(x)), *free).total_degree() for x in eqs)))
