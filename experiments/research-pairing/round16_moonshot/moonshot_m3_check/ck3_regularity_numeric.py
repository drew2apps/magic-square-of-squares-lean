"""Written by an AI model, not read by a person.

CK3-3: numerical test (second, independent line) of the regularity of omega_4 on the minimal resolution of V.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_check/ck3_regularity_numeric.py
mpmath, 60 digits, fixed seed.  No local coordinates, no valuations: the tensor is evaluated on tangent vectors of
V in P^8 (resp. of the strict transform of V in the blow-up of the ambient affine space at a node) that have
length 1 in the ambient Euclidean metric, at points tending to the special loci; a regular tensor stays bounded,
a pole of order q along a curve gives growth like dist^(-q) (dist = distance to the curve in the ambient metric).

Points of V: P = (E, al, be) in C^3, x_c = +-sqrt(l_c(P)).  Tangent vectors of the cone over V at x: the vectors
v(dP) = (l_c(dP)/(2 x_c))_c  (kernel of the Jacobian of the six quadrics).  Affine chart: y = x/x_c*, c* the
coordinate of largest modulus.  Near a node n (three coordinates y_1, y_m, y_2 -> 0): blow-up chart
phi(y) = (y_k, (y_j - n_j)/y_k for j != k), y_k the largest of the three; unit vectors for the metric of that chart.
For each locus and each eps the script takes the maximum of |tensor(v)| over 12 random unit tangent vectors at
each of 6 random points, and fits the slope of log(max) against log(eps) over eps = 10^-2 .. 10^-6.
Reported: the slope rounded to the nearest integer (0 = bounded and not tending to 0, positive = tends to 0,
negative = unbounded), per tensor and per locus.  The unit vectors are spread over the whole tangent plane
(Gram-Schmidt on the images of two random directions, then random unit combinations).
Tensors: omega_4; omega_3 (expected: slope -1 at the nodes over the two triple points on E = 0, al = +-be, 0
elsewhere); controls omega_4/(1 - a) and db^4/D (must show poles).
"""
import random
import sys

sys.dont_write_bytecode = True
import mpmath as mp

mp.mp.dps = 60
rnd = random.Random(20261130)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
GRID_LINES = ([[(i, -1), (i, 0), (i, 1)] for i in (-1, 0, 1)] +
              [[(-1, j), (0, j), (1, j)] for j in (-1, 0, 1)] +
              [[(-1, -1), (0, 0), (1, 1)], [(-1, 1), (0, 0), (1, -1)]])
CORNERS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def lc(c, P):
    return P[0] + c[0] * P[1] + c[1] * P[2]


def rc():
    return mp.mpc(rnd.uniform(-1, 1), rnd.uniform(-1, 1))


def tensors(P, dP, x):
    """values of the four tensors on the tangent vector given by dP at the point x over P"""
    E, A, B = P
    dE, dA, dB = dP
    w0, w1, w2 = A * dB - B * dA, B * dE - E * dB, E * dA - A * dE
    N4 = (E**2 * w0**4 - A**2 * w1**4 - B**2 * w2**4 - 3 * (A**2 + B**2) * w1**2 * w2**2
          - 4 * A * B * w1 * w2 * (w1**2 + w2**2) + 3 * E**2 * w1**2 * w2**2)
    N3 = E * w0**3 + A * w1**3 + B * w2**3
    P8 = mp.mpf(1)
    for c in CELLS:
        if c != (0, 0):
            P8 *= x[c]**2
    P4 = mp.mpf(1)
    for c in CORNERS:
        P4 *= x[c]
    om4 = N4 / (E**2 * P8)
    om3 = N3 * P4 / (E * P8)
    ctl1 = om4 * E / lc((-1, 0), P)
    ctl2 = E**2 * w1**4 / (E**2 * P8)
    return [om4, om3, ctl1, ctl2]


def point_over(P):
    x = {}
    for c in CELLS:
        x[c] = mp.sqrt(lc(c, P)) * rnd.choice([1, -1])
    return x


def affine_tangent(P, x, dP, cstar):
    v = {c: lc(c, dP) / (2 * x[c]) for c in CELLS}
    return [(v[c] * x[cstar] - x[c] * v[cstar]) / x[cstar]**2 for c in CELLS if c != cstar]


def norm(vec):
    return mp.sqrt(sum(abs(t)**2 for t in vec))


def inner(u, v):
    return sum(u[i] * mp.conj(v[i]) for i in range(len(u)))


def unit_combinations(image_of, nvec=12):
    """image_of(dP) = the tangent vector (in the metric used) of the direction dP, linear in dP.  Returns nvec
    random directions dP whose images are unit vectors spread over the whole (complex 2-dimensional) tangent
    plane: Gram-Schmidt on the images of two random dP, then random unit combinations."""
    d1, d2 = [rc(), rc(), rc()], [rc(), rc(), rc()]
    e1, e2 = image_of(d1), image_of(d2)
    n1 = mp.sqrt(inner(e1, e1).real)
    d1 = [t / n1 for t in d1]
    e1 = [t / n1 for t in e1]
    pr = inner(e2, e1)
    d2 = [d2[i] - pr * d1[i] for i in range(3)]
    e2 = [e2[i] - pr * e1[i] for i in range(len(e2))]
    n2 = mp.sqrt(inner(e2, e2).real)
    d2 = [t / n2 for t in d2]
    out = []
    for _ in range(nvec):
        c1, c2 = rc(), rc()
        nn = mp.sqrt(abs(c1)**2 + abs(c2)**2)
        c1, c2 = c1 / nn, c2 / nn
        out.append([c1 * d1[i] + c2 * d2[i] for i in range(3)])
    return out


def sup_at_node(p, P, g):
    """as sup_at, on the blow-up at the node over the triple point p (cells g); P close to p"""
    # choose signs, and the node with the same signs
    x = {}
    signs = {c: rnd.choice([1, -1]) for c in CELLS}
    for c in CELLS:
        x[c] = mp.sqrt(lc(c, P)) * signs[c]
    xn = {}
    for c in CELLS:
        if c in g:
            xn[c] = mp.mpf(0)
        else:
            # continuity of the branch of the square root: P is close to p
            r = mp.sqrt(lc(c, p))
            if abs(r - x[c]) > abs(r + x[c]):
                r = -r
            xn[c] = r
    cstar = max(CELLS, key=lambda c: abs(xn[c]))
    others = [c for c in CELLS if c != cstar]
    y = {c: x[c] / x[cstar] for c in CELLS}
    n = {c: xn[c] / xn[cstar] for c in CELLS}
    k = max(g, key=lambda c: abs(y[c]))
    ik = others.index(k)
    def image_of(dP):
        dy = affine_tangent(P, x, dP, cstar)
        img = [dy[ik]]
        for idx, c in enumerate(others):
            if c == k:
                continue
            img.append((dy[idx] * y[k] - (y[c] - n[c]) * dy[ik]) / y[k]**2)
        return img
    best = [mp.mpf(0)] * 4
    for dP in unit_combinations(image_of):
        vals = tensors(P, dP, x)
        for i in range(4):
            best[i] = max(best[i], abs(vals[i]))
    return best


def sup_plain(P):
    x = point_over(P)
    cstar = max(CELLS, key=lambda c: abs(x[c]))
    best = [mp.mpf(0)] * 4
    for dP in unit_combinations(lambda dP: affine_tangent(P, x, dP, cstar)):
        vals = tensors(P, dP, x)
        for i in range(4):
            best[i] = max(best[i], abs(vals[i]))
    return best


def kernel_point(cells):
    """a point of the plane on all the given cell lines (1 line: random point of it; 2 or 3: the point)"""
    if len(cells) == 1:
        c = cells[0]
        # random point with E + i al + j be = 0
        while True:
            al, be = rc(), rc()
            E = -(c[0] * al + c[1] * be)
            P = [E, al, be]
            if min(abs(lc(d, P)) for d in CELLS if d != c) > 0.15:
                return P
    c1, c2 = cells[0], cells[-1]
    a1, a2 = (1, c1[0], c1[1]), (1, c2[0], c2[1])
    P = [a1[1] * a2[2] - a1[2] * a2[1], a1[2] * a2[0] - a1[0] * a2[2], a1[0] * a2[1] - a1[1] * a2[0]]
    return [mp.mpc(t) for t in P]


def slope(eps_list, vals):
    xs = [mp.log(e) for e in eps_list]
    ys = [mp.log(v) if v > 0 else mp.mpf(-200) for v in vals]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return float(sum((xs[i] - mx) * (ys[i] - my) for i in range(n)) / sum((xs[i] - mx)**2 for i in range(n)))


EPS = [mp.mpf(10)**(-k) for k in range(2, 7)]
NAMES = ['omega_4', 'omega_3', 'control omega_4/(1-a)', 'control db^4/D']
NPTS = 6
ok = True


def run(kind, make_points):
    """make_points(eps) -> list of sup vectors; returns slopes per tensor"""
    table = []
    for eps in EPS:
        sups = [mp.mpf(0)] * 4
        for _ in range(NPTS):
            s = make_points(eps)
            sups = [max(sups[i], s[i]) for i in range(4)]
        table.append(sups)
    return [slope(EPS, [row[i] for row in table]) for i in range(4)], table


print("slope of log(max |tensor| on unit tangent vectors) against log(eps), eps = 1e-2 .. 1e-6, rounded;"
      " 0 = bounded, -q = pole of order q in the ambient distance")
# (a) general points of the nine ramification curves: l_c(P) = eps^2 (so x_c ~ eps)
res_a = {}
for c in CELLS:
    def mk(eps, c=c):
        P0 = kernel_point([c])
        dirn = [rc(), rc(), rc()]
        sc = eps**2 / lc(c, dirn)
        return sup_plain([P0[i] + sc * dirn[i] for i in range(3)])
    sl, _ = run('a', mk)
    res_a[c] = [int(round(v)) for v in sl]
print("(a) near general points of the ramification curves x_c = 0 (x_c ~ eps):")
for i, nm in enumerate(NAMES):
    print("    %-24s %s" % (nm, {str(c): res_a[c][i] for c in CELLS}))
ok &= all(res_a[c][0] == 0 and res_a[c][1] == 0 for c in CELLS)
ok &= (res_a[(-1, 0)][2] < 0) and any(res_a[c][3] < 0 for c in CELLS)

# (b) the points over the 12 double points: both x ~ eps
dbl = [(c1, c2) for i, c1 in enumerate(CELLS) for c2 in CELLS[i + 1:]
       if not any(c1 in g and c2 in g for g in GRID_LINES)]
res_b = []
for (c1, c2) in dbl:
    def mk(eps, c1=c1, c2=c2):
        P0 = kernel_point([c1, c2])
        dirn = [rc(), rc(), rc()]
        return sup_plain([P0[i] + eps**2 * dirn[i] for i in range(3)])
    sl, _ = run('b', mk)
    res_b.append([int(round(v)) for v in sl])
print("(b) near the points over the 12 double points (both coordinates ~ eps): slopes for the 12 points")
for i, nm in enumerate(NAMES):
    print("    %-24s %s" % (nm, [r[i] for r in res_b]))
ok &= all(r[0] == 0 and r[1] >= 0 for r in res_b)

# (c) the nodes, on the blow-up: general points of the exceptional curve, and points where a ramification curve
#     crosses it
res_c, res_c2 = [], []
for g in GRID_LINES:
    p = kernel_point(g)
    def mk(eps, g=g, p=p):
        dirn = [rc(), rc(), rc()]
        P = [p[i] + eps**2 * dirn[i] for i in range(3)]
        return sup_at_node(p, P, g)
    sl, _ = run('c', mk)
    res_c.append([int(round(v)) for v in sl])
    def mk2(eps, g=g, p=p):
        # direction on the first cell line of the triple, then a perturbation of relative size eps^2:
        # Z_1/Z_m ~ eps: tends to the point of the exceptional curve where the curve x_c1 = 0 crosses it
        c1 = g[0]
        while True:
            dirn = [rc(), rc(), rc()]
            if abs(lc(g[2], dirn)) > 0.2:
                break
        # project dirn to l_c1 = 0 along a fixed vector
        fix = [rc(), rc(), rc()]
        tt = lc(c1, dirn) / lc(c1, fix)
        d0 = [dirn[i] - tt * fix[i] for i in range(3)]
        P = [p[i] + eps**2 * d0[i] + eps**4 * fix[i] for i in range(3)]
        return sup_at_node(p, P, g)
    sl2, _ = run('c2', mk2)
    res_c2.append([int(round(v)) for v in sl2])
print("(c) on the blow-up at the nodes, near general points of the exceptional curves (order of the eight triple "
      "points: rows i = -1, 0, 1; columns j = -1, 0, 1; the two diagonals):")
for i, nm in enumerate(NAMES):
    print("    %-24s %s" % (nm, [r[i] for r in res_c]))
print("(c') the same, tending to a point where a ramification curve crosses the exceptional curve:")
for i, nm in enumerate(NAMES):
    print("    %-24s %s" % (nm, [r[i] for r in res_c2]))
ok &= all(r[0] == 0 for r in res_c) and all(r[0] == 0 for r in res_c2)
ok &= ([r[1] for r in res_c] == [0, 1, 0, 0, 1, 0, -1, -1])   # the exact orders found by ck2
ok &= any(r[2] < 0 for r in res_c) and any(r[3] < 0 for r in res_c)
print("omega_4 bounded in all %d + %d + %d + %d families of approach: %s"
      % (9, 12, 8, 8, all(res_a[c][0] == 0 for c in CELLS) and all(r[0] == 0 for r in res_b + res_c + res_c2)))
print("# matches" if ok else "# DIFFERS")
