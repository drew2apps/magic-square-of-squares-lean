import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
import sys, time; sys.path.insert(0, str(_I16A_HERE))
sys.dont_write_bytecode = True
from z49_descent import *
print("# Written by an AI model (z49), not read by a person.")
which = sys.argv[1] if len(sys.argv) > 1 else 'controls'
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
t0 = time.time()
if which == 'controls':
    # elliptic curves (odd degree 3) with known Mordell-Weil ranks (Cremona labels; rank from LMFDB, quoted from memory,
    # cross-checked here with PARI ellrank where possible)
    for lab, f in [('37a (y^2 = x^3-16x+16)', 'x^3-16*x+16'), ('11a3 scaled? y^2=x^3-432x+8208', 'x^3-432*x+8208'),
                   ('389a-type y^2=x^3-7x+10', 'x^3-7*x+10'), ('y^2=x^3+17 (rank 2)', 'x^3+17'),
                   ('y^2 = x^3 - 2 (rank 1)', 'x^3-2'), ('y^2=x^3+1 (rank 0)', 'x^3+1'),
                   ('571a: y^2 = x^3 - 929*x - 10647 ?', 'x^3-929*x-10647')]:
        try:
            res = descent(pari(f), lab, seed=seed, verbose=True)
            E = pari.ellinit([0, 0, 0, pari.polcoef(pari(f), 1), pari.polcoef(pari(f), 0)])
            er = pari.ellrank(E)
            print("    PARI ellrank [r, R, s, pts]: r =", er[0], "R =", er[1], "s =", er[2], "; dim Sel - dim J[2] =", res['dimSel'] - (len(res['comps']) - 1))
        except Exception as e:
            print(lab, "ERROR", repr(e))
elif which in ('54', '65'):
    x = pari('x')
    if which == '54':
        Dt = pari('x^10 + x^9 - 10*x^8 - 9*x^7 + 35*x^6 + 27*x^5 - 50*x^4 - 30*x^3 + 25*x^2 + 10*x + 1')
    else:
        Dt = pari('x^12 + x^11 - 12*x^10 - 11*x^9 + 54*x^8 + 44*x^7 - 112*x^6 - 77*x^5 + 105*x^4 + 55*x^3 - 36*x^2 - 10*x + 5')
    f = (x + 2) * Dt
    res = descent(f, 'K,m = ' + which + ': y^2 = (x+2) Dt(x)', seed=seed, verbose=True)
    # global classes: T = (-2,0) - oo, P = (2,6) - oo, (6,5): D2 = (x^2+x-1, x+2) - 2 oo
    comps = res['comps']
    def sel_coords_global(elts):
        """express a global element (one per component) in the L(S,2) basis if possible (via bnfissunit)"""
        vec = 0; pos = 0
        for i, c in enumerate(comps):
            ng = len(c.gens)
            e = elts[i]
            if c.deg == 1:
                pos += ng; continue
            # bnfissunit-style: use bnfsunit/bnfissunit
            Sid = [pr for l in res['S'] for pr in c.prs[l]]
            su = pari.bnfsunit(c.bnf, Sid)
            # divide e by a square so that it becomes an S-unit (valuations outside S must be even)
            fa = pari.idealfactor(c.nf, e)
            Sl = set(res['S'])
            bid = pari(1)
            for r in range(int(pari.matsize(fa)[0])):
                prr = fa[0][r]; ex_ = int(fa[1][r])
                if int(prr[0]) in Sl: continue
                assert ex_ % 2 == 0, "odd valuation outside S: not in L(S,2)"
                bid = pari.idealmul(c.nf, bid, pari.idealpow(c.nf, prr, ex_ // 2))
            if bid != 1:
                ip = pari.bnfisprincipal(c.bnf, bid)
                assert all(int(t) == 0 for t in ip[0])
                gam = pari.nfbasistoalg(c.nf, ip[1])
                e = pari.lift(pari.Mod(e, c.h) / pari.Mod(pari.lift(gam), c.h) ** 2)
            ex = pari.bnfissunit(c.bnf, su, e)
            assert len(ex) > 0
            # ex: [exponents on S-units..., exponents on fund units..., torsion]? PARI: vector of exponents on (S-units, then
            # fundamental units, then torsion unit) -- reorder to our gens order [torsion, fu, su]
            nsu = len(su[0]); nfu = len(c.bnf.bnf_get_fu())
            exs = [int(t) for t in ex]
            # PARI 2.17 bnfissunit returns [fundamental units..., torsion, S-units]? determine by reconstruction
            gens_order = None
            for order in ('fu_tu_su', 'su_fu_tu', 'tu_fu_su'):
                if order == 'fu_tu_su':
                    efu = exs[:nfu]; etu = exs[nfu]; esu = exs[nfu + 1:]
                elif order == 'su_fu_tu':
                    esu = exs[:nsu]; efu = exs[nsu:nsu + nfu]; etu = exs[-1]
                else:
                    etu = exs[0]; efu = exs[1:1 + nfu]; esu = exs[1 + nfu:]
                if len(esu) != nsu: continue
                tu = c.bnf.bnf_get_tu(); fu = c.bnf.bnf_get_fu()
                prod = pari.Mod(1, c.h)
                prod *= pari.Mod(pari.lift(tu[1]), c.h) ** etu
                for k in range(nfu): prod *= pari.Mod(pari.lift(fu[k]), c.h) ** efu[k]
                for k in range(nsu): prod *= pari.Mod(pari.lift(su[0][k]), c.h) ** esu[k]
                if prod == pari.Mod(e, c.h):
                    gens_order = order; break
            assert gens_order is not None, "could not decode bnfissunit"
            bitsv = ([etu % 2] if int(c.bnf.bnf_get_tu()[0]) % 2 == 0 else []) + [t % 2 for t in efu] + [t % 2 for t in esu]
            for k, b in enumerate(bitsv):
                if b: vec |= 1 << (pos + k)
            pos += ng
        return vec
    def in_span(vec, ker):
        basis = []
        for k in ker: add_to_basis(k, basis)
        return reduce_vec(vec, basis) == 0
    c0 = comps[0] if comps[0].deg > 1 else comps[1]
    iL = comps.index(c0)
    def L_part(u):  # (-1)^deg u * u(alpha)
        return res['delta_u'](u)[iL]
    T_L = pari('-2') - pari('y')            # x0 - alpha at x0 = -2 (the Q-component is fixed by the norm)
    P_L = pari('2') - pari('y')
    elts_T = [pari(1)] * len(comps); elts_T[iL] = T_L
    elts_P = [pari(1)] * len(comps); elts_P[iL] = P_L
    tests = [('T = (-2,0) - oo', elts_T), ('P = (2,6) - oo', elts_P)]
    if which == '65':
        u2 = pari('x^2 + x - 1')
        elts_D = [pari(1)] * len(comps); elts_D[iL] = L_part(u2)
        tests.append(('D2 = (x^2+x-1, x+2) - 2oo', elts_D))
    vecs = []
    for name, el in tests:
        v = sel_coords_global(el)
        vecs.append(v)
        print("   global class", name, ": delta in computed Sel:", in_span(v, res['ker']))
    print("   F2-rank of delta(known classes):", bits_rank(vecs), " (dim Sel =", res['dimSel'], ")")
print("time %.1f s" % (time.time() - t0))
print("# end")
