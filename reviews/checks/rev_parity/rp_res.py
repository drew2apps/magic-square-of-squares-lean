# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D (sympy factorisation, PARI resultants; exact).
# Recompute c4, c6, Delta of all ten curves from the closed forms, factor them over Z[r, s], and compute the homogeneous
# resultant of EVERY pair of irreducible factors occurring in c4*c6*Delta of any of the five families. Report primes > 3.
import sympy as sp, pickle, cypari2, itertools
pari = cypari2.Pari(); pari.allocatemem(10**9)
r, s = sp.symbols('r s')
m = pickle.load(open('../../../experiments/exceptional_locus/surface_w/parity/inputs/models46.pkl', 'rb'))
q = pickle.load(open('../../../experiments/exceptional_locus/surface_w/parity/r45_qforms.pkl', 'rb'))
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s
cur = {'M4a': (m['M4a'][0]*(a*b)**2, m['M4a'][1]*(a*b)**3), 'M6': (m['M6'][0]*(2*a*b)**2, m['M6'][1]*(2*a*b)**3)}
cur.update(q)
facs = {}; inv = {}
for k, (A, B) in cur.items():
    A = sp.expand(A); B = sp.expand(B)
    c4 = -48*A; c6 = -864*B; D = sp.expand(-16*(4*A**3 + 27*B**2))
    F = {}
    for nm, e in (('c4', c4), ('c6', c6), ('D', D)):
        c, fl = sp.factor_list(e)
        F[nm] = (sp.factorint(abs(int(c))), int(sp.sign(c)), [(sp.expand(f), mult) for f, mult in fl])
        for f, mult in fl:
            f = sp.expand(f)
            if sp.Poly(f, r, s).total_degree() > 0:
                key = sp.srepr(f)
                facs.setdefault(key, f)
    inv[k] = F
    print(k, {nm: (F[nm][0], F[nm][1], [(sp.Poly(f, r, s).total_degree(), mult) for f, mult in F[nm][2]]) for nm in F}, flush=True)
# normalise factor list up to sign
uniq = []
for f in facs.values():
    if any(sp.expand(f - g) == 0 or sp.expand(f + g) == 0 for g in uniq): continue
    uniq.append(f)
print('distinct irreducible factors:', len(uniq), [sp.Poly(f, r, s).total_degree() for f in uniq])
x = pari('x')
def hres(f, g):
    # homogeneous resultant, invariant (up to sign) under the unimodular substitution r -> r + c s
    for c in range(0, 10):
        F = sp.Poly(sp.expand(f.subs(r, r + c*s)), r, s); G = sp.Poly(sp.expand(g.subs(r, r + c*s)), r, s)
        df, dg = F.total_degree(), G.total_degree()
        if F.coeff_monomial(r**df) != 0 and G.coeff_monomial(r**dg) != 0: break
    pf = pari(str(sp.expand(F.as_expr().subs({r: sp.Symbol('x'), s: 1}))).replace('**', '^'))
    pg = pari(str(sp.expand(G.as_expr().subs({r: sp.Symbol('x'), s: 1}))).replace('**', '^'))
    return int(pari.polresultant(pf, pg))
bad = []
for f, g in itertools.combinations(uniq, 2):
    R = hres(f, g)
    ps = [int(p) for p in pari.factor(abs(R))[0]] if R != 0 else ['ZERO']
    if R == 0 or any(p > 3 for p in ps): bad.append((str(sp.factor(f))[:40], str(sp.factor(g))[:40], ps))
print('pairs of distinct irreducible factors with a resultant prime > 3:', bad)
# irreducibility / no rational root of every factor (so Delta != 0 for every primitive tau with rs(r^2-s^2) != 0)
for f in uniq:
    fl = sp.factor_list(f)[1]
    if len(fl) != 1 or fl[0][1] != 1: print('NOT irreducible', f)
pickle.dump({'inv': inv, 'uniq': uniq}, open('rp_res.pkl', 'wb'))
