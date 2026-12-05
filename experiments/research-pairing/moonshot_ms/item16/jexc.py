# Written by an AI model (ms), not read by a person.
# Round 10, item 2: exceptional parameters of the generic decomposition (Lemma F), part computable exactly:
# rational r = m/n at which two of the 16 genus-1 atom classes become N-isogenous over Q-bar, N in Ns
# (Phi_N(j_X(r), j_Y(r)) = 0; N = 1 means equal j).  Each rational root is then tested for an actual Q-isogeny
# (PARI ellisomat on the specialised curves).  Atoms as in atoms.py, with m = r, n = 1 symbolic.
# usage: python3 jexc.py [N1,N2,...]
import sys, itertools, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(3 * 10**9)
Ns = [int(v) for v in (sys.argv[1] if len(sys.argv) > 1 else "1,2").split(",")]
x, t, s, r = pari('x'), pari('t'), pari('s'), pari('r')

def forms(m, n):
    S = m * m + n * n
    return {'0': m**2 + n**2 * t**2, '8': n**2 + m**2 * t**2,
            'L': (m + n)**2 * (t - 1)**2 + (m - n)**2 * (t + 1)**2,
            'U': (m - n)**2 * (t - 1)**2 + (m + n)**2 * (t + 1)**2, '4': 2 * S * (t**2 + 1)}

def even_split(f, var):
    g = pari.substpol(f, var**2, x); assert pari.subst(g, x, var**2) == f; return g
def mobius_even(f, d):
    ft = pari.simplify(pari.subst(f, t, (1 + s) / (1 - s)) * (1 - s)**d)
    assert pari.subst(ft, s, -s) == ft; return ft

def genus1_atoms(m, n):
    F = forms(m, n)
    out = {}
    for a, b in [('0', 'L'), ('0', '4'), ('L', '4'), ('0', '8'), ('L', 'U')]:
        out['E_' + a + b] = pari.subst(F[a] * F[b], t, x)
    g = even_split(F['0'] * F['8'] * F['4'], t); out["E'(084)"] = g
    g = even_split(F['L'] * F['U'] * F['4'], t); out["E''(LU4)"] = g
    g = even_split(F['0'] * F['L'] * F['U'], t); out['E1(0LU)'] = g; out['E2(0LU)'] = x * g
    ft = mobius_even(F['0'] * F['8'] * F['L'], 6); g = even_split(pari.subst(ft, s, t), t)
    out['Et1(08L)'] = g; out['Et2(08L)'] = x * g
    g = even_split(F['0'] * F['8'] * F['L'] * F['U'], t); out['E(08LU)'] = g
    k = mobius_even(pari.subst(x * g, x, t), 6); kk = even_split(pari.subst(k, s, t), t)
    out['Ea(08LU)'] = kk; out['Eb(08LU)'] = x * kk
    g = even_split(F['0'] * F['L'] * F['U'] * F['4'], t); out['E(0LU4)'] = g
    ft = mobius_even(F['0'] * F['8'] * F['L'] * F['4'], 8); g = even_split(pari.subst(ft, s, t), t)
    out['E(08L4)'] = g
    return out
def jinv(h):
    c = [pari.polcoef(h, k, 'x') for k in (4, 3, 2, 1, 0)]
    a, b, cc, d, e = c
    I = 12 * a * e - 3 * b * d + cc**2
    J = 72 * a * cc * e + 9 * b * cc * d - 27 * a * d**2 - 27 * e * b**2 - 2 * cc**3
    return 1728 * 4 * I**3 / (4 * I**3 - J**2)

def ell_of(h):
    """Weierstrass model of the Jacobian of y^2 = h(x) (deg 3 or 4, rational coefficients)."""
    return pari.ellinit(pari.ellfromeqn(pari('y')**2 - h))

atoms = genus1_atoms(r, pari(1))
js = {k: jinv(h) for k, h in atoms.items()}
names = list(atoms)
ident = [(a, b) for a, b in itertools.combinations(names, 2) if js[a] == js[b]]
print("pairs with identical j(r):", ident, flush=True)
for N in Ns:
    PhiN = pari.polmodular(N) if N > 1 else None
    t0 = time.time(); found = []
    for a, b in itertools.combinations(names, 2):
        if N == 1:
            num = pari.numerator(js[a] - js[b])
        else:
            num = pari.numerator(pari.substvec(PhiN, [x, pari('y')], [js[a], js[b]]))
        if num == 0:
            found.append((a, b, 'IDENTICALLY')); continue
        for rt in pari.nfroots(None, num):
            q = pari(rt); mm, nn = int(pari.numerator(q)), int(pari.denominator(q))
            # singular fibre?
            W = mm**8 + 14 * mm**4 * nn**4 + nn**8
            if mm * nn * (mm**4 - nn**4) * W == 0: continue
            at = genus1_atoms(pari(mm), pari(nn))
            EA, EB = ell_of(at[a]), ell_of(at[b])
            cls = pari.ellisomat(pari.ellminimalmodel(EA), 0, 1)[0]
            iso = any(pari.ellisisom(pari.ellinit(c), pari.ellminimalmodel(EB)) != 0 for c in cls)
            found.append((a, b, (mm, nn), 'Q-isogenous' if iso else 'not Q-isogenous (twist)'))
    print("N = %d (%.1f s):" % (N, time.time() - t0), flush=True)
    for f in found: print("   ", f, flush=True)

# CM by an order of Q(i) (D = -4, -16) makes E_08 and E_LU = E_08^(-1) Q-isogenous: rational r with j_08(r) in those values.
for D in (-4, -16):
    j0 = pari.polcoef(pari.polclass(D), 0) * -1
    num = pari.numerator(js['E_08'] - j0)
    print("E_08 with j = %s (D = %d): rational r =" % (j0, D), pari.nfroots(None, num), flush=True)
