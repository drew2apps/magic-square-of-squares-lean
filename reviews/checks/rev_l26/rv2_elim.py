# Written with Claude (an AI model) for this project: program of the separate AI review REV_L26, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_L26 check 2/3: own F's (from rv1_F.json), comparison with the certificates, the identities
# X^a Y^b g = A F1 + B F2 as polynomial identities over Z, own eliminants (resultants), own inequalities.
import json, sys
import sympy as sp
X, Y = sp.symbols('X Y')
mine = json.load(open(sys.argv[1])); certs = json.load(open(sys.argv[2]))

def normpoly(F):
    mx = min(t[0] for t in F); my = min(t[1] for t in F)
    return sp.expand(sum(c * X**(ex - mx) * Y**(ey - my) for ex, ey, c in F))
def frompairs(L):
    return sp.expand(sum(c * X**ex * Y**ey for ex, ey, c in L))
def myF(orb, row, rel):
    for t in mine[orb]['rows']:
        if t['row'] == row and t['rel'] == rel: return normpoly(t['F']), t['level']

report = []
def do_rel(orb, R):
    j = R['row_bounded']; var = X if R['variable'] == 'X' else Y; other = Y if var == X else X
    F1, e1 = myF(orb, j, 'E1'); F2, e2 = myF(orb, j, 'E2')
    cF1 = frompairs(R['F1']); cF2 = frompairs(R['F2'])
    same = (sp.expand(F1 - cF1) == 0, sp.expand(F2 - cF2) == 0)
    g = sp.expand(sum(c * var**k for k, c in enumerate(reversed(R['g_coeffs_descending']))))
    idn = R['identity']
    A = frompairs(idn['A']); B = frompairs(idn['B'])
    integral = all(isinstance(t[2], int) for t in idn['A'] + idn['B']) and idn['D'] == 1 and idn['a'] >= 0 and idn['b'] >= 0 \
        and all(t[0] >= 0 and t[1] >= 0 for t in idn['A'] + idn['B'])
    lhs = X**idn['a'] * Y**idn['b'] * g
    ident_mine = sp.expand(lhs - (A * F1 + B * F2)) == 0
    # own eliminant: resultant w.r.t. the other variable, stripped of the variable power and content
    res = sp.Poly(sp.resultant(F1, F2, other), var)
    if res.is_zero:
        div = 'resultant 0'
    else:
        r = sp.Poly(sp.factor_list(res.as_expr())[1] and res.as_expr(), var)
        q, rem = sp.div(sp.Poly(res.as_expr(), var, domain='QQ'), sp.Poly(g, var, domain='QQ'))
        div = rem.is_zero
    # also: Groebner elimination ideal over Q with saturation by X*Y (own computation)
    T = sp.Symbol('T')
    G = sp.groebner([F1, F2, 1 - T * X * Y], T, other, var, order='lex')
    elim = [p for p in G.exprs if p.free_symbols <= {var}]
    gen = sp.Poly(elim[0], var) if elim else None
    gen_eq = None
    if gen is not None:
        gq = sp.Poly(g, var, domain='QQ'); hq = sp.Poly(gen.as_expr(), var, domain='QQ')
        gen_eq = sp.simplify(gq.monic().as_expr() - hq.monic().as_expr()) == 0
    level = e1 if e1 == e2 else min(e1, e2)
    coeffs = R['g_coeffs_descending']
    d = len(coeffs) - 1; S = sum(abs(c) for c in coeffs)
    out = dict(orbit=orb, row=j, var=str(var), myF_equal_cert=same, levels=(e1, e2), level_used=level, cert_level=R['level'],
               g=str(g), identity_integral=integral, identity_holds_with_my_F=ident_mine, g_divides_resultant=div,
               groebner_generator=str(gen.as_expr()) if gen is not None else None, g_equals_generator=gen_eq,
               d=d, S=S, g0=coeffs[-1], gd=coeffs[0], factors=str(sp.factor_list(g)))
    return out

for c in certs:
    orb = c['orbit']
    keys = ['relation_1', 'relation_2'] if c['type'] == 'cycle' else ['relation_A', 'relation_B']
    rr = [do_rel(orb, c[k]) for k in keys]
    report.append(dict(orbit=orb, type=c['type'], rels=rr))
    for r in rr:
        print(orb, c['type'], 'row', r['row'], r['var'], 'F=cert', r['myF_equal_cert'], 'lev', r['levels'], '->', r['level_used'], '(cert', r['cert_level'], ')',
              'g=', r['g'], 'int', r['identity_integral'], 'id', r['identity_holds_with_my_F'], 'g|res', r['g_divides_resultant'],
              'gb', r['groebner_generator'], 'eq', r['g_equals_generator'], flush=True)
json.dump(report, open(sys.argv[3], 'w'), indent=0)
