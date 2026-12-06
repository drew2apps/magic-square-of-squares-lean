# Written by an AI model (i21, run 21, release 0.8.4), not read by a person.
# A positive and two negative controls of REF20A's whole Singular pipeline (b_myenc.py: its encoding, the exact
# linear pre-solve, the Singular script and the verdict parsing), which REF20A's own runs lack: its Singular control
# (b_singular48.py, a configuration with a known solution) timed out, so no run showed that the pipeline can answer
# anything but UNIT.
# g1f's control configuration (lowdeg/magma_g1f/ctrl_config.json) has an explicit rational point (lowdeg/magma_g1f/
# g1f_ctrl.m, the first point P), at which b_myenc.py's linear and non-linear equations vanish (its own control). Here:
# the point, negated (the forms are homogeneous of degree 1 in the coefficients, so this keeps every vanishing
# condition and turns the scaling value -1 into 1), with yy = 1/(lam (lam - 1) nz1 nz2 nz3), solves the whole system,
# including the scaling and the Rabinowitsch equation (checked exactly below). The script substitutes that point for
# every unknown left after the linear pre-solve except lam and yy, and asks Singular whether the ideal is the unit ideal:
#   positive control 1: the point itself, lam and yy left free              -> must be PROPER (a solution exists);
#   positive control 2: the point itself, lam = -1 fixed, one coefficient and yy free -> must be PROPER;
#   negative control 1: one substituted coefficient changed by 1, lam and yy free -> must be UNIT;
#   negative control 2: g1f's third point ("negative lam = 2": the same coefficients, lam = 2), lam fixed, one
#                       coefficient and yy free -> must be UNIT (with lam free it is PROPER: lam = -1 solves).
# usage (from the repository root): python3 -I experiments/curves_on_the_surface/genus1_bound/ref20a_singular/i21_singular_control.py [CAP]
import importlib.util, json, os, re, sys
from fractions import Fraction as Fr
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('b_myenc', os.path.join(HERE, 'b_myenc.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cap = int(sys.argv[1]) if len(sys.argv) > 1 else 120
ctrl = json.load(open(m.base + 'magma_g1f/ctrl_config.json'))['configs'][0]
lin, nonlin, rab = m.system(ctrl, force=True)
src = open(m.base + 'magma_g1f/g1f_ctrl.m').read()
pts = [[Fr(x) for x in s.split(', ')] for s in re.findall(r'P := \[Rationals\(\) \| (.*?)\];', src)]
gens = list(m.E) + list(m.A) + list(m.B) + [m.lam, sp.Symbol('c2'), sp.Symbol('c3'), sp.Symbol('c4'), m.yy]
red = m.reduce_linear(lin, nonlin, rab)
assert red is not None
eqs, free, sub_lin = red


def point(P, negate=True):
    """the coefficient values of g1f's point P (negated), lam, and yy from the Rabinowitsch equation"""
    s = {g: sp.Rational(x.numerator, x.denominator) for g, x in zip(gens, P) if g in m.COEF or g == m.lam}
    if negate:
        s = {g: (-v if g in m.COEF else v) for g, v in s.items()}
    r = sp.expand(rab.subs({g: v for g, v in s.items()}))          # yy * c - 1
    c = sp.expand(r.coeff(m.yy))
    s[m.yy] = 1 / c if c != 0 else sp.Integer(0)
    return s


def full_check(s):
    """number of the equations of b_myenc.py (linear, scaling, non-linear, Rabinowitsch) that do not vanish at s"""
    return sum(1 for x in lin + nonlin + [rab] if sp.expand(x.subs(s)) != 0)


def verdict(s, tag, keep):
    part = {g: v for g, v in s.items() if g in free and g not in keep}
    e2 = [sp.expand(x.subs(part)) for x in eqs]
    e2 = [x for x in e2 if x != 0]
    fr2 = sorted(set().union(*[x.free_symbols for x in e2]) if e2 else set(), key=str)
    if not fr2:
        return 'no unknown left (equations %d)' % len(e2), 0.0, []
    path = os.path.join(m.OUT, 'i21_ctrl_%s.sing' % tag)
    return m.run_sing(m.singular_script(e2, fr2), path, cap) + (fr2,)


print('Written by an AI model (i21), not read by a person. Output of i21_singular_control.py, cap %d s.' % cap)
print('control configuration: %d unknowns after the linear pre-solve: %s' % (len(free), ' '.join(map(str, free))))
pos = point(pts[0])
print('positive point: equations of b_myenc.py not vanishing: %d of %d (must be 0)'
      % (full_check(pos), len(lin) + len(nonlin) + 1))
bad1 = dict(pos)
g0 = next(g for g in free if g in m.COEF)
bad1[g0] = bad1[g0] + 1
bad2 = point(pts[2])
ok = full_check(pos) == 0
for tag, what, s, keep, want in (('positive1', 'g1f point 1', pos, {m.lam, m.yy}, 'PROPER'),
                                 ('positive2', 'g1f point 1, lam fixed', pos, {g0, m.yy}, 'PROPER'),
                                 ('negative1', 'coefficient %s + 1' % g0, bad1, {m.lam, m.yy}, 'UNIT'),
                                 ('negative2', 'g1f point 3, lam = 2 fixed', bad2, {g0, m.yy}, 'UNIT')):
    v, t, fr2 = verdict(s, tag, keep)
    ok &= v == want
    print('%-10s (%s): %s (%.1f s) [expect %s]; Singular unknowns %s' % (tag, what, v, t, want, ' '.join(map(str, fr2))))
print('controls:', 'all as expected' if ok else 'FAILED')
