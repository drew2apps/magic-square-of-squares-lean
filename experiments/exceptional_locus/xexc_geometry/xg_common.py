"""Written by an AI model, not read by a person.

Common code for the X_exc geometry scripts: the twelve branch curves on P^1 x P^1 (coordinates x = m/n, t = u/v),
exact arithmetic in Q(zeta_24) through PARI, the list of points where at least two branch curves meet, and the
adjoint-condition computation of (p_g, q) of the double cover branched on an even subset of the twelve curves.

Conventions.  A point of P^1 is a pair (a, b) of elements of Q(zeta_24), normalised to (a, 1) or (1, 0).
A branch curve is a bihomogeneous form  A*x0*t0 + B*x0*t1 + C*x1*t0 + D*x1*t1  (bidegree (1,1)), or a fibre.
"""
import itertools
import cypari2

pari = cypari2.Pari()
pari.allocatemem(512 * 10**6, silent=True)
PHI = pari('polcyclo(24, z)')
Z = pari('Mod(z, polcyclo(24, z))')
ONE = Z**0
ZERO = Z * 0
I = Z**6                      # i
R2 = Z**3 + Z**(-3)           # sqrt 2
R3 = Z**2 + Z**(-2)           # sqrt 3
assert I * I == -ONE and R2 * R2 == 2 * ONE and R3 * R3 == 3 * ONE

LABELS = ['0+', '0-', '8+', '8-', 'L+', 'L-', 'U+', 'U-', 'x+', 'x-', 't+', 't-']
GRAPHS = LABELS[:8]


def graph_form(lab):
    """(A, B, C, D) of the Gaussian form gamma_j^(+-) at (m, n, u, v) = (x0, x1, t0, t1)."""
    s = I if lab[1] == '+' else -I
    j = lab[0]
    if j == '0':      # m v + s n u
        return (ZERO, ONE, s, ZERO)
    if j == '8':      # n v + s m u
        return (s, ZERO, ZERO, ONE)
    if j == 'L':      # (m+n)(u-v) + s (m-n)(u+v)
        return (ONE + s, -ONE + s, ONE - s, -ONE - s)
    if j == 'U':      # (m-n)(u-v) + s (m+n)(u+v)
        return (ONE + s, -ONE + s, -ONE + s, ONE + s)
    raise ValueError(lab)


def norm_pt(a, b):
    if b == 0:
        assert a != 0
        return (ONE, ZERO)
    return (a / b, ONE)


def special_points():
    """The 26 points of P^1 with non-trivial stabiliser in the octahedral group of the brief."""
    pts = [(ZERO, ONE), (ONE, ZERO), (ONE, ONE), (-ONE, ONE), (I, ONE), (-I, ONE)]
    names = ['0', 'oo', '1', '-1', 'i', '-i']
    for k in (1, 3, 5, 7):
        pts.append((Z**(3 * k), ONE)); names.append('zeta8^%d' % k)
    for a in (1, -1):
        for b in (1, -1):
            pts.append((a * ONE + b * R2, ONE)); names.append('%d%+d*sqrt2' % (a, b))
            pts.append((I * (a * ONE + b * R2), ONE)); names.append('i*(%d%+d*sqrt2)' % (a, b))
    for a in (1, -1):
        for b in (1, -1):
            for c in (1, -1):
                pts.append(((a * ONE + b * I) / (R3 + c * ONE), ONE))
                names.append('(%d%+di)/(sqrt3%+d)' % (a, b, c))
    return pts, names


def graph_value(form, xpt):
    A, B, C, D = form
    x0, x1 = xpt
    # A x0 t0 + B x0 t1 + C x1 t0 + D x1 t1 = 0  ->  t0 (A x0 + C x1) = -(B x0 + D x1) t1
    return norm_pt(-(B * x0 + D * x1), A * x0 + C * x1)


def key(pt):
    return (str(pt[0]), str(pt[1]))


def all_points():
    """Dictionary key -> (xpt, tpt, set of labels through the point), over every point lying on >= 1 curve
    with x special, and every point of a t-fibre met by a graph or an x-fibre.  Also checks completeness."""
    sp, names = special_points()
    pts = {}

    def add(xp, tp, lab):
        k = (key(xp), key(tp))
        if k not in pts:
            pts[k] = [xp, tp, set()]
        pts[k][2].add(lab)

    forms = {g: graph_form(g) for g in GRAPHS}
    ipt = {'+': (I, ONE), '-': (-I, ONE)}
    for xp in sp:
        for g in GRAPHS:
            add(xp, graph_value(forms[g], xp), g)
    # fibres: mark membership on the points already found, and add the four crossing points of the fibres
    for sx in '+-':
        for st in '+-':
            add(ipt[sx], ipt[st], 'x' + sx)
            add(ipt[sx], ipt[st], 't' + st)
    for k, (xp, tp, labs) in pts.items():
        for s in '+-':
            if key(xp) == key(ipt[s]):
                labs.add('x' + s)
            if key(tp) == key(ipt[s]):
                labs.add('t' + s)
    pts = {k: v for k, v in pts.items() if len(v[2]) >= 2}
    # completeness: two distinct graphs meet in exactly 2 points; a graph meets a fibre in exactly 1 point;
    # an x-fibre meets a t-fibre in exactly one point.
    for a, b in itertools.combinations(LABELS, 2):
        cnt = sum(1 for v in pts.values() if a in v[2] and b in v[2])
        if a in GRAPHS and b in GRAPHS:
            want = 2
        elif a[0] == b[0]:
            want = 0
        else:
            want = 1
        assert cnt == want, (a, b, cnt, want)
    return pts


def field_of(pt):
    """Degree over Q and minimal polynomial (as a string) of the coordinate of a point of P^1."""
    if pt[1] == 0:
        return 'oo'
    return str(pari.minpoly(pt[0], 'T'))


# ---------------------------------------------------------------------------------------------------------
# adjoint conditions

def bidegree(T):
    a = sum(1 for l in T if l in GRAPHS or l[0] == 'x')
    b = sum(1 for l in T if l in GRAPHS or l[0] == 't')
    return a, b


def local(pt):
    """(value of the local coordinate, True if the chart is the one at infinity)."""
    if pt[1] == 0:
        return ZERO, True
    return pt[0], False


def taylor_row(pt, deg, order):
    """Rows: for alpha < order, the vector over monomials j = 0..deg of the alpha-th Taylor coefficient."""
    val, inf = local(pt)
    rows = []
    for al in range(order):
        row = []
        for j in range(deg + 1):
            e = deg - j if inf else j
            if e < al:
                row.append(ZERO)
            else:
                c = pari.binomial(e, al)
                row.append(c * (val**(e - al) if e - al > 0 else ONE))
        rows.append(row)
    return rows


def double_cover_invariants(T, pts):
    """T: a set of labels of even bidegree (2a, 2b).  Returns (a, b, chi, pg, q, list of (k_p >= 4 points))
    for the smooth minimal resolution of the double cover of P^1 x P^1 branched on the sum of the curves in T.
    All singular points of the branch curve are ordinary (pairwise transversal smooth branches), so the canonical
    resolution blows up each point of multiplicity k once (and, for k odd, k more points of multiplicity 2, which
    impose nothing): the adjoint condition is vanishing to order floor(k/2) - 1."""
    a2, b2 = bidegree(T)
    assert a2 % 2 == 0 and b2 % 2 == 0
    a, b = a2 // 2, b2 // 2
    conds = []
    ncond = 0
    for k, (xp, tp, labs) in pts.items():
        kp = len(labs & T)
        m = kp // 2
        if m >= 2:
            conds.append((xp, tp, m - 1))
            ncond += m * (m - 1) // 2
    chi = (a - 1) * (b - 1) + 1 - ncond
    if a < 2 or b < 2:
        pg = 0
    else:
        dx, dt = a - 2, b - 2
        rows = []
        for xp, tp, order in conds:
            tx = taylor_row(xp, dx, order)
            tt = taylor_row(tp, dt, order)
            for al in range(order):
                for be in range(order - al):
                    rows.append([tx[al][j] * tt[be][k2] for j in range(dx + 1) for k2 in range(dt + 1)])
        nmon = (dx + 1) * (dt + 1)
        if rows:
            M = pari.matrix(len(rows), nmon, [e for r in rows for e in r])
            rk = int(pari.matrank(M))
        else:
            rk = 0
        pg = nmon - rk
    q = pg + 1 - chi
    return a, b, chi, pg, q, len(conds)


def kind(a, b, chi, pg, q):
    return 'chi=%d pg=%d q=%d' % (chi, pg, q)
