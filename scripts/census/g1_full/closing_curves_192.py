#!/usr/bin/env python3
"""Written by an AI model (h18, run 18), not read by a person.

The closing curve of every census closure that rests on computations only (192 of the 425; the partition of
scripts/tools/census_table.py, which is check_counts.py's): one row per (pair, closing curve) in closing_curves_192.tsv,
with the Weierstrass coefficients [a1, a2, a3, a4, a6], the run pair (the pair, or its partner (m+n):(m-n), halved
when both are even), the map from the census pair to the curve, and the method.  Every model is rebuilt here from
(m, n) by the repository's own programs:

  rank 0, PARI ellrank (60 pairs)  global.py: curves(m, n) and torsion_w's model [0, c2, 0, c1 c3, c0 c3^2] of
                                   y^2 = P(w), w = t^2; which of the twelve curves close is global.analyse (PARI
                                   ellrank, with ellisomat when the curve itself has the bound [0, 2]); --write only;
  rank 0, L(E,1) != 0 (18)         census_lvalue_exact.py: CLOSURES and model(poly(m, n, name));
  Demjanenko-Manin, three curves   dm.py (E04: [0, 2S^2, 0, 4S^2 m^2 n^2, 0]), dm2.py (D1: [0, c1, 0, c0 c2, c0^2 c3]),
  (94)                             the formulas read from those two files' source text; E0L: the minimal model
                                   recorded in dm_evidence.txt (Sage), checked here to be the Jacobian of
                                   y^2 = F0(t) GL(t) (c4, c6 against -27 I, -27 J of the quartic, up to u^4, u^6);
  Demjanenko-Manin, F0 F8 GL (18)  sigma_exact.py: model(m, n, +-2) of the run pair, curves of sigma_evidence.txt;
  four points (2)                  dm4_log.jsonl: the model E_T of dm4.py, checked as for E0L.

usage (from the repository root):
  python3 -I -B scripts/census/g1_full/closing_curves_192.py --write   regenerate the .tsv (needs cypari2 for the 60 rows)
  python3 -I -B scripts/census/g1_full/closing_curves_192.py           check the .tsv (pure Python, no PARI): every model
        rebuilt and compared, the rows are exactly the 192 computation-only pairs, the rank-0 curve names are among
        global.py's twelve; exit 1 on any difference.
"""
import ast
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools'))   # census_table (scripts/tools/ since 0.9.0)
TSV = os.path.join(HERE, 'closing_curves_192.tsv')


def die(msg):
    sys.exit('closing_curves_192: ' + msg)


def global_py():
    """global.py's pure-Python functions, compiled from its source (its module code imports cypari2)"""
    tree = ast.parse(open(os.path.join(HERE, 'global.py')).read())
    ns = {'Fr': Fr, 'math': math, 'json': json, 'sys': sys}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in ('pmul', 'issq_int', 'issq', 'sqrt_fr', 'curves', 'classify_t'):
            exec(compile(ast.Module([node], []), 'global.py', 'exec'), ns)
    return ns


def global_model(G, m, n, name):
    P = G['curves'](m, n)[name]
    if len(P) == 5:
        assert P[0] == 0
        c = [P[4], P[3], P[2], P[1]]
        mp = 'w = t^2, y^2 = %s(w); w = 1/u, v = y u^2, X = %d u' % (name, c[3])
    else:
        c = P
        mp = 'w = t^2, y^2 = %s(w); X = %d w, Y = %d y' % (name, c[3], c[3])
    c0, c1, c2, c3 = c
    return [0, c2, 0, c1 * c3, c0 * c3 * c3], mp


def formula(script, pattern):
    """the list expression of `EllipticCurve(QQ, [...])` in a script's source text"""
    src = open(os.path.join(HERE, script)).read()
    mt = re.search(r'EllipticCurve\(QQ, (\[[^\]]*\])\)', src[src.index(pattern):])
    return mt.group(1)


def e04_d1(kind, m, n):
    S = m * m + n * n
    if kind == 'E04':
        expr = formula('dm.py', 'def dm(')
        env = dict(S=S, m=m, n=n)
    else:
        src = open(os.path.join(HERE, 'dm2.py')).read()
        defs = re.search(r'S = m\*m \+ n\*n; D2 = \(m\*m - n\*n\)\*\*2\n\s+(c3 = .*)\n', src).group(1)
        env = dict(S=S, m=m, n=n, D2=(m * m - n * n) ** 2)
        for part in defs.split(';'):
            k, v = part.split('=', 1)
            env[k.strip()] = eval(v, {'__builtins__': {}}, env)
        expr = formula('dm2.py', 'def dm2(')
    a = eval(expr, {'__builtins__': {}}, env)
    assert len(a) == 5 and a[0] == 0 and a[2] == 0
    return [int(x) for x in a]


def c46(a):
    a1, a2, a3, a4, a6 = a
    b2 = a1 * a1 + 4 * a2; b4 = a1 * a3 + 2 * a4; b6 = a3 * a3 + 4 * a6
    return b2 * b2 - 24 * b4, -b2 ** 3 + 36 * b2 * b4 - 216 * b6


def isomorphic(a, b):
    """Q-isomorphic (c4' = u^4 c4, c6' = u^6 c6, u in Q*), for c4 c6 != 0"""
    (c4, c6), (d4, d6) = c46(a), c46(b)
    if not (c4 and c6 and d4 and d6):
        return (c4, c6) == (d4, d6)
    s = Fr(d6 * c4, c6 * d4)
    if s <= 0:
        return False
    r = (math.isqrt(s.numerator), math.isqrt(s.denominator))
    return r[0] ** 2 == s.numerator and r[1] ** 2 == s.denominator and d4 == s * s * c4 and d6 == s ** 3 * c6


def quartic_jacobian(m, n):
    """y^2 = F0(t) GL(t) = (n^2 t^2 + m^2)(2S t^2 - 8mn t + 2S); its Jacobian y^2 = x^3 - 27 I x - 27 J"""
    S = m * m + n * n
    p = [m * m, 0, n * n]; q = [2 * S, -8 * m * n, 2 * S]
    f = [0] * 5
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            f[i + j] += x * y
    e, d, c, b, a = f                                   # a t^4 + b t^3 + c t^2 + d t + e
    I = 12 * a * e - 3 * b * d + c * c
    J = 72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * e * b * b - 2 * c ** 3
    return [0, 0, 0, -27 * I, -27 * J]


def rank0_write():
    """the closing curves of the 60 by global.analyse (PARI), with the direct ellrank of each closing curve"""
    import cypari2
    pari = cypari2.Pari()
    G = __import__('global')
    return G, pari


def rows_of(root, write):
    import census_table as ct
    # 0.9.1 (INT34): ct.load also returns the QF78 batches (since 0.9.1); not used here: the 60 census pairs they cover
    # stay in closing_curves_192.tsv, which lists the 192 closures that were on computations only in release 0.9.0
    D, census, S, method, dm_line, fp_line, nondeg, cc, rows, n16, n17, n17c, _qrows = ct.load(root)
    lval = ct.lvalue_pairs(root)
    ev, magma, verbatim, eclib_none = ct.dm_programs(root)
    import census_lvalue_exact as CLE
    import sigma_exact as SE
    G = global_py()
    lv_curve = dict(((m, n), name) for (m, n), name in CLE.CLOSURES)
    dm_ev = {}
    for line in open(os.path.join(HERE, 'dm_evidence.txt')):
        if line.startswith('#') or not line.strip():
            continue
        r = line.split()
        dm_ev[tuple(map(int, r[0].split(',')))] = r
    sig_curves = {}
    for line in open(os.path.join(HERE, 'sigma_evidence.txt')):
        if line.startswith('#') or not line.strip():
            continue
        r = line.split()
        sig_curves.setdefault(tuple(map(int, r[0].split(','))), []).append(r[1])
    dm4 = {tuple(json.loads(l)['pair']): json.loads(l) for l in open(os.path.join(HERE, 'dm4_log.jsonl')) if l.strip()}
    old = {}
    if not write:
        for l in open(TSV):
            if l.startswith('#') or l.startswith('row\t'):
                continue
            f = l.rstrip('\n').split('\t')
            old.setdefault((int(f[1]), int(f[2])), []).append(f)
    out = []
    pari = Gpy = None
    if write:
        Gpy, pari = rank0_write()
    for p in sorted(census):
        k = method[p]
        lean = (p in nondeg) or (p in cc) or (p in rows) or k == 'lean9'
        if lean:
            continue
        m, n = p
        if k == 'rank0' and p not in lval:
            if write:
                closing = [x['curve'] for x in Gpy.analyse(m, n) if x['closes']]
            else:
                closing = [f[5] for f in old[p]]
            for name in closing:
                if name not in G['curves'](m, n):
                    die('%s: %s is not one of global.py\'s twelve curves' % (p, name))
                a, mp = global_model(G, m, n, name)
                if write:
                    E = pari.ellinit(a)
                    hi = int(pari.ellrank(E)[1])
                    how = 'rank 0: PARI ellrank [0, 0] on this curve' if hi == 0 else \
                          'rank 0: PARI ellrank [0, %d] on this curve, [0, 0] on an isogenous curve (ellisomat)' % hi
                else:
                    how = [f for f in old[p] if f[5] == name][0][8]
                out.append([m, n, 'rank 0 (ellrank)', '%d,%d' % p, name, a, mp, how])
        elif k == 'rank0':
            name = lv_curve[p]
            a = list(CLE.model(CLE.poly(m, n, name)))
            a2, mp = global_model(G, m, n, name)
            if a2 != a:
                die('%s: census_lvalue_exact.model and global.py differ' % (p,))
            out.append([m, n, 'rank 0 (L-value)', '%d,%d' % p, name, a, mp,
                        'rank 0: L(E,1) != 0 (census_lvalue_exact.py; modularity, Kolyvagin)'])
        elif k == 'dm_three_curves':
            e = ev[p]; kind = e['curve']; run = e['run']
            if kind in ('E04', 'D1'):
                a = e04_d1(kind, *run)
                mp = ('x = 2 S n^2 t^2 (dm.py), S = m^2 + n^2, of the run pair' if kind == 'E04' else
                      'z = t + 1/t, x = c0/z, c0 = -16 S m n (m^2 - n^2)^2 (dm2.py), of the run pair')
            else:
                mod = re.search(r'model=\[([-0-9,]+)\]', ' '.join(dm_ev[p]))
                if not mod:
                    die('%s: no E0L model in dm_evidence.txt' % (p,))
                a = [int(x) for x in mod.group(1).split(',')]
                if not isomorphic(a, quartic_jacobian(*run)):
                    die('%s: the E0L model is not the Jacobian of y^2 = F0 GL' % (p,))
                mp = 'y^2 = F0(t) GL(t) of the run pair, origin t = m/n (dm3.py); Sage\'s minimal model'
            out.append([m, n, 'Demjanenko-Manin, three curves', '%d,%d' % run, kind, a, mp,
                        'rank 1, generator G of dm_evidence.txt; Demjanenko-Manin (dm.py, dm2.py, dm3.py)'])
        elif k == 'sigma18':
            run = p if p in sig_curves else ct.partner(*p)
            if run not in sig_curves:
                die('%s: no curve of F0 F8 GL' % (p,))
            for cv in sig_curves[run]:
                M = SE.model(run[0], run[1], 2 if cv == 'E+' else -2)
                a = [0, M['a2'], 0, M['a4'], M['a6']]
                mp = ('f = F0 F8 GL of the run pair, z = t + 1/t, q(z) = (z %s 2) g(z), X = A/(z - z0), A = %d '
                      '(sigma_exact.model)' % ('+' if cv == 'E+' else '-', M['A']))
                out.append([m, n, 'Demjanenko-Manin, F0 F8 GL', '%d,%d' % run, cv, a, mp,
                            'rank 1, generator G of sigma_evidence.txt; Demjanenko-Manin (dm_sigma.py, sigma_exact.py)'])
        elif k == 'four_point':
            run, kind, rk = fp_line[p]
            r = dm4[p]
            a = [int(x) for x in r['model']]
            if not isomorphic(a, quartic_jacobian(*run)):
                die('%s: the four-point model is not the Jacobian of y^2 = F0 GL' % (p,))
            out.append([m, n, 'four points', '%d,%d' % run, 'E0L', a,
                        'y^2 = F0(t) GL(t) of the run pair, origin t = m/n, the 2-torsion point at x = 0 (dm4.py, E_T)',
                        'rank %d, generators G_T of dm4_log.jsonl; four points (dm4.py)' % rk])
        else:
            die('%s: not a computation-only method' % (p,))
    pairs = {(r[0], r[1]) for r in out}
    if len(pairs) != 192:
        die('not 192 pairs: %d' % len(pairs))
    return out


HEAD = ['# Written by an AI model (h18, run 18), not read by a person. Generated by scripts/census/g1_full/closing_curves_192.py',
        '# (--write); checked by the same script without arguments (pure Python). One row per closing curve of the 192 census',
        '# closures that rest on computations only. Model: [a1, a2, a3, a4, a6] of y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6.',
        '# run = the pair on which the curve is built (the census pair or its partner (m+n):(m-n), halved when both are even).']
COLS = ['row', 'm', 'n', 'method', 'run', 'curve', 'model', 'map', 'how']


def render(rows):
    L = list(HEAD) + ['\t'.join(COLS)]
    for i, (m, n, meth, run, name, a, mp, how) in enumerate(rows, 1):
        L.append('\t'.join([str(i), str(m), str(n), meth, run, name, json.dumps(a).replace(' ', ''), mp, how]))
    return '\n'.join(L) + '\n'


def main(argv):
    write = '--write' in argv
    rows = rows_of(ROOT, write)
    text = render(rows)
    if write:
        open(TSV, 'w').write(text)
        print('closing_curves_192: wrote %d rows, %d pairs' % (len(rows), len({(r[0], r[1]) for r in rows})))
        return
    old = open(TSV).read()
    if old != text:
        a, b = old.split('\n'), text.split('\n')
        bad = [i for i in range(max(len(a), len(b))) if (a[i] if i < len(a) else None) != (b[i] if i < len(b) else None)]
        die('the .tsv differs from the rebuilt rows at line %d' % (bad[0] + 1))
    print('closing_curves_192: OK (%d rows, 192 pairs, every model rebuilt from (m, n))' % len(rows))


if __name__ == '__main__':
    main(sys.argv[1:])
