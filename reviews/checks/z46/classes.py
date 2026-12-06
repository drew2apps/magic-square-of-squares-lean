#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Review z46, item 1 (the case split).  Own symbolic check, sympy only, independent of X9's code.

(a) Identities: with s = -i u/v and the Gaussian forms of SECOND_DESCENT.md section 1,
      v L1 = alpha0, v L2 = conj(alpha0), v L3 = conj(alpha8), v L4 = alpha8, v L5 = i conj(gamma4),
      v L6 = -i gamma4, v^2 q+ = -gammaL conj(gammaU), v^2 q- = -conj(gammaL) gammaU,
    as polynomial identities in m, n, u, v (u, v real symbols, so conj acts on i only).
(b) Hence for a quartic Q = product of these factors, v^4 Q(s0) = c * prod(forms or conjugates) with c in
    {+-1, +-i}; its class in K*/K*^2 (K = Q(i)) is c * prod(classes), a function of the five-class tuple
    (delta_j) alone, because conj(beta^2) = conj(beta)^2.  At the degenerate pairs (u,v) = (0,1) (t = 0) and
    (1,0) (t = infinity) the same product equals Q^h(0,1) = Q(0) and Q^h(-i,0) = lc(Q).
(c) Evaluate that function at the two tuples printed by indep_class.txt for (991,263), (719,161), (809,409),
    and check the result against Q(0), lc(Q), and the d X9 uses, as classes in K*/K*^2.
(d) The map s -> -1/s (t -> 1/t) and s -> 1/s (t -> -1/t) between the quartics of the two cases.
(e) The tuple map of t -> 1/t (G1.fullSquares_inv): each form at (v,u) is a unit times a form or the
    conjugate of a form at (u,v), so the tuple at 1/t is a fixed function of the tuple at t; it sends the
    tuple of t = infinity to the tuple of t = 0.
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sympy as sp
from sympy import I

m, n, u, v, s = sp.symbols('m n u v s', real=True)
S = m**2 + n**2; D = m**2 - n**2
a0 = m*v + I*n*u; a8 = n*v + I*m*u; g4 = u + I*v
gL = (m + I*n)*u - I*(m - I*n)*v; gU = (m + I*n)*u + I*(m - I*n)*v
c = sp.conjugate
L = {'1': m - n*s, '2': m + n*s, '3': n + m*s, '4': n - m*s, '5': 1 - s, '6': 1 + s,
     '+': S*s**2 - 2*D*s + S, '-': S*s**2 + 2*D*s + S}
# factor -> (power of v, constant, list of (form-name, conjugated?))
MAP = {'1': (1, 1, [('a0', False)]), '2': (1, 1, [('a0', True)]), '3': (1, 1, [('a8', True)]),
       '4': (1, 1, [('a8', False)]), '5': (1, I, [('g4', True)]), '6': (1, -I, [('g4', False)]),
       '+': (2, -1, [('gL', False), ('gU', True)]), '-': (2, -1, [('gL', True), ('gU', False)])}
FORMS = {'a0': a0, 'a8': a8, 'g4': g4, 'gL': gL, 'gU': gU}


def check_identities():
    s0 = -I*u/v
    for k, (pw, const, fl) in MAP.items():
        lhs = sp.expand(v**pw * L[k].subs(s, s0))
        rhs = const
        for f, cj in fl:
            rhs = rhs * (c(FORMS[f]) if cj else FORMS[f])
        assert sp.expand(lhs - rhs) == 0, k
    # norms (the five conditions of the chain's step 1)
    assert sp.expand(a0*c(a0) - (m**2*v**2 + n**2*u**2)) == 0
    assert sp.expand(a8*c(a8) - (n**2*v**2 + m**2*u**2)) == 0
    assert sp.expand(gL*c(gL) - (S*(u**2 + v**2) - 4*m*n*u*v)) == 0
    assert sp.expand(gU*c(gU) - (S*(u**2 + v**2) + 4*m*n*u*v)) == 0
    print('(a) identities v^k * factor(s0) = const * form: all 8 hold (sympy, symbolic in m, n, u, v)')


def gsq_free_rational(z):
    """z a nonzero element of Q(i) (sympy).  Return the squarefree integer d > 0 with z/d in K*^2, or None
    if the class of z is not rational.  Uses: z = a + b i, N = a^2+b^2.  If b = 0: class of a, and -1 is a
    square.  Else z has a rational class iff N is a rational square c^2, and then z = ((c+a) + b i)^2/(2(c+a))
    (if c + a != 0)."""
    z = sp.expand(z); a, b = sp.re(z), sp.im(z)
    def sqf(q):
        q = sp.Rational(q); num = abs(q.p * q.q)
        f = sp.factorint(num); return int(sp.prod([p for p, e in f.items() if e % 2]))
    if b == 0:
        return sqf(a)
    N = a*a + b*b; cN = sp.sqrt(N)
    if not cN.is_Rational: return None
    for cc in (cN, -cN):
        if cc + a != 0:
            w = (cc + a) + I*b
            assert sp.expand(w**2 - 2*(cc + a)*z) == 0
            return sqf(2*(cc + a))
    return None


def same_class_K(z1, z2):
    """z1/z2 a square in Q(i)?"""
    q = sp.expand(sp.radsimp(z1/z2))
    a, b = sp.re(q), sp.im(q); N = a*a + b*b; r = sp.sqrt(N)
    if not r.is_Rational: return False
    for cc in ((a + r)/2, (a - r)/2):
        if cc >= 0 and sp.sqrt(cc).is_Rational:
            x = sp.sqrt(cc)
            if x == 0:
                continue
            y = b/(2*x)
            if sp.expand((x + I*y)**2 - q) == 0: return True
    # b = 0, a < 0 square case
    if b == 0 and a < 0 and sp.sqrt(-a).is_Rational: return True
    return False


def class_function(Qkey, tup):
    """c * prod over factors of the tuple entries (or conjugates): the class of v^4 Q(s0) at a solution with
    the five-class tuple tup = dict form-name -> Gaussian number (a representative of the class)."""
    val = sp.Integer(1)
    for k in Qkey:
        pw, const, fl = MAP[k]
        val *= const
        for f, cj in fl:
            val *= (c(tup[f]) if cj else tup[f])
    return sp.expand(val)


def quartic(Qkey, mm, nn):
    Q = sp.Integer(1)
    for k in Qkey: Q *= L[k]
    return sp.Poly(sp.expand(Q.subs({m: mm, n: nn})), s)


def degenerate_tuples(mm, nn):
    sub = {m: mm, n: nn}
    out = {}
    for name, (uu, vv) in (('t=0', (0, 1)), ('t=inf', (1, 0))):
        out[name] = {f: sp.expand(FORMS[f].subs(sub).subs({u: uu, v: vv})) for f in FORMS}
    return out


# indep_class.txt, the two tuples left (order a0, a8, g4, gL, gU), for the three twice-square ratios
INDEP = {(991, 263): [(991, 263, I, 1 + I, 1 + I), (263*I, 991*I, 1, 1 + I, 1 + I)],
         (719, 161): [(719, 161, I, -1 + I, -1 + I), (161*I, 719*I, 1, -1 + I, -1 + I)],
         (809, 409): None}

ROUTES = {(991, 263): [('t=0', '1235', 263), ('t=inf', '1346', 263), ('t=0', '1236', 263), ('t=inf', '1345', 263),
                       ('t=0', '+35', 526), ('t=inf', '+25', 526)],
          (719, 161): [('t=0', '+35', 322), ('t=inf', '+25', 322), ('t=0', '+45', 322), ('t=inf', '+15', 322)],
          (809, 409): [('t=0', '1345', 809), ('t=inf', '1236', 809)]}


def main():
    check_identities()
    import re
    txt = open(str(_I16A_ROOT)+'/scripts/census/second_descent/indep_class.txt').read()
    for (mm, nn), routes in ROUTES.items():
        Ssum = mm*mm + nn*nn
        assert Ssum % 2 == 0 and sp.sqrt(Ssum//2).is_Integer
        degs = degenerate_tuples(mm, nn)
        # the indep_class.txt tuples, read from the file (not typed): block "ratio m,n"
        blk = txt.split('ratio %d,%d' % (mm, nn))[1].split('ratio ')[0]
        print('\n(%d,%d) S = 2*%d^2; indep_class.txt block found: %s' % (mm, nn, sp.sqrt(Ssum//2), bool(blk)))
        lines = [l.strip() for l in blk.splitlines() if l.strip().startswith('(') and 'quartic' in l]
        print('   indep_class.txt tuples left:', [l.split(')')[0] + ')' for l in lines])
        # the degenerate tuples computed here, as classes, must equal the indep_class ones
        if INDEP[(mm, nn)]:
            for nm, tup in zip(('t=0', 't=inf'), INDEP[(mm, nn)]):
                for f, rep in zip(('a0', 'a8', 'g4', 'gL', 'gU'), tup):
                    assert same_class_K(degs[nm][f], rep), (mm, nn, nm, f)
            print('   degenerate tuples computed here = the two tuples of indep_class.txt (classes in K*/K*^2)')
        for case, key, dX9 in routes:
            P = quartic(key, mm, nn)
            q0 = P.eval(0); lc = P.LC()
            for cs in ('t=0', 't=inf'):
                val = class_function(key, degs[cs])
                ref = q0 if cs == 't=0' else lc
                assert same_class_K(val, ref), (key, cs)
            dval = q0 if case == 't=0' else lc
            dd = gsq_free_rational(dval)
            ok = same_class_K(dX9, dval)
            other = gsq_free_rational(lc if case == 't=0' else q0)
            print('   Q=%-5s case %-5s: class = %s (Q(0) = %s, lc = %s); X9 d = %d: %s;  class in the other case: %s'
                  % (key, case, dd, sp.factorint(abs(q0)), sp.factorint(abs(lc)), dX9, 'agrees' if ok else 'DIFFERS', other))
            assert ok
    # (d) the maps between the case quartics
    print('\n(d) maps between the two cases:')
    for key in ('1235', '1236', '+35', '+45'):
        Q = sp.Integer(1)
        for k in key: Q *= L[k]
        for nm, sub in (('s->-1/s', -1/s), ('s->1/s', 1/s)):
            img = sp.factor(sp.expand(Q.subs(s, sub) * s**4))
            # identify as +- product of factors
            found = None
            from itertools import combinations
            keys = ['1', '2', '3', '4', '5', '6']
            cands = [''.join(c) for c in combinations(keys, 4)] + [q + ''.join(c) for q in '+-' for c in combinations(keys, 2)]
            for cand in cands:
                R = sp.Integer(1)
                for k in cand: R *= L[k]
                for sg in (1, -1):
                    if sp.expand(img - sg*R) == 0: found = ('%+d*' % sg) + cand
            print('   %s(%s) * s^4 = %s' % (key, nm, found))
    # (e) tuple map of t -> 1/t
    sub = {u: v, v: u}
    rel = {}
    for f in FORMS:
        Fs = sp.expand(FORMS[f].subs(sub, simultaneous=True))
        hit = None
        for g in FORMS:
            for cj in (False, True):
                base = c(FORMS[g]) if cj else FORMS[g]
                for un in (1, -1, I, -I):
                    if sp.expand(Fs - un*base) == 0: hit = (un, g, cj)
        rel[f] = hit
        assert hit is not None, f
    print('\n(e) forms at (v,u) = unit * form at (u,v) (conj if True):', rel)
    for mm, nn in ((991, 263), (719, 161), (809, 409)):
        degs = degenerate_tuples(mm, nn)
        img = {f: rel[f][0] * (c(degs['t=inf'][rel[f][1]]) if rel[f][2] else degs['t=inf'][rel[f][1]]) for f in FORMS}
        assert all(same_class_K(img[f], degs['t=0'][f]) for f in FORMS)
        img2 = {f: rel[f][0] * (c(degs['t=0'][rel[f][1]]) if rel[f][2] else degs['t=0'][rel[f][1]]) for f in FORMS}
        assert all(same_class_K(img2[f], degs['t=inf'][f]) for f in FORMS)
    print('    the tuple map sends the tuple of t = inf to that of t = 0 and back, at (991,263), (719,161), (809,409)')
    print('\nclasses OK')


if __name__ == '__main__':
    main()
