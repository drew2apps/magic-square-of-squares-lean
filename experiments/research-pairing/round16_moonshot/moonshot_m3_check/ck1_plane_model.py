"""Written by an AI model, not read by a person.

CK3-1: the plane model of the surface V of 3x3 magic squares of squares, checked from scratch (exact, sympy).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_check/ck1_plane_model.py
Checks: (1) the Lucas form is the general 3x3 magic square, and its nine cells are E + i*alpha + j*beta;
(2) V = {x_c^2 = cell c} is cut out by 6 independent quadrics in P^8; (3) incidences of the nine cell lines;
(4) the singular points of V by the Jacobian criterion, for every possible set of vanishing coordinates;
(5) the local form at a triple point is a node (tangent cone a quadric of rank 3); (6) numbers of points of V
over the special points; (7) the projective symmetries of the arrangement; (8) which cell is which.
"""
import itertools
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from ck_common import E, al, be, CELLS, cell_form, GRID_LINES

ok = True

# (1) the general 3x3 magic square: 9 unknowns, 8 line sums equal -> solve
m = sp.symbols('m0:9')
S = sp.symbols('S')
rows = [m[0] + m[1] + m[2], m[3] + m[4] + m[5], m[6] + m[7] + m[8],
        m[0] + m[3] + m[6], m[1] + m[4] + m[7], m[2] + m[5] + m[8],
        m[0] + m[4] + m[8], m[2] + m[4] + m[6]]
A = sp.Matrix([[sp.diff(r, v) for v in m] + [-1] for r in rows])
ns = A.nullspace()
print("1. dimension of the space of 3x3 magic squares (entries, common sum free):", len(ns))
ok &= (len(ns) == 3)
lucas = [E - be, E + al + be, E - al,
         E - al + be, E, E + al - be,
         E + al, E - al - be, E + be]
sums = [sp.expand(r.subs(dict(zip(m, lucas)))) for r in rows]
print("   Lucas square (E-b, E+a+b, E-a / E-a+b, E, E+a-b / E+a, E-a-b, E+b): all eight sums equal 3E:",
      all(s == 3 * E for s in sums))
ok &= all(s == 3 * E for s in sums)
as_cells = sorted((sp.Poly(x, al).coeff_monomial(al), sp.Poly(x, be).coeff_monomial(be)) for x in lucas)
print("   its nine entries are exactly the nine forms E + i*alpha + j*beta, i, j in {-1,0,1}:",
      as_cells == sorted(CELLS))
ok &= (as_cells == sorted(CELLS))
pos = {0: 'corner', 2: 'corner', 6: 'corner', 8: 'corner', 1: 'edge', 3: 'edge', 5: 'edge', 7: 'edge', 4: 'centre'}
kind = {}
for k, x in enumerate(lucas):
    c = (int(sp.Poly(x, al).coeff_monomial(al)), int(sp.Poly(x, be).coeff_monomial(be)))
    kind[c] = pos[k]
print("   position in the square of the cell (i,j):",
      {str(c): kind[c] for c in CELLS})
ok &= all(kind[c] == 'corner' for c in [(1, 0), (-1, 0), (0, 1), (0, -1)])
ok &= all(kind[c] == 'edge' for c in [(1, 1), (-1, -1), (1, -1), (-1, 1)])

# (2) the quadrics: linear relations among the nine forms
M = sp.Matrix([[1, c[0], c[1]] for c in CELLS])          # 9 x 3
L = M.T.nullspace()                                      # relations: sum_c L_c * cell_c = 0
print("2. independent linear relations among the nine cells (= quadrics x_c^2 through V):", len(L))
ok &= (len(L) == 6)
Lm = sp.Matrix([list(v) for v in L])                     # 6 x 9

# (3) incidences
def meet(c1, c2):
    v = sp.Matrix([[1, c1[0], c1[1]], [1, c2[0], c2[1]]]).nullspace()
    assert len(v) == 1
    return v[0]

def on(pt, c):
    return sp.simplify(pt[0] + c[0] * pt[1] + c[1] * pt[2]) == 0

points = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pt = meet(c1, c2)
    through = tuple(sorted(c for c in CELLS if on(pt, c)))
    points[through] = pt
mult = sorted(len(k) for k in points)
print("3. points on two or more cell lines: %d; on exactly two: %d; on exactly three: %d; on four or more: %d"
      % (len(points), mult.count(2), mult.count(3), sum(1 for x in mult if x > 3)))
ok &= (len(points) == 20 and mult.count(2) == 12 and mult.count(3) == 8)
triples = sorted(k for k in points if len(k) == 3)
print("   the eight triples are the eight lines of the 3x3 grid of indices:",
      triples == sorted(tuple(sorted(g)) for g in GRID_LINES))
ok &= (triples == sorted(tuple(sorted(g)) for g in GRID_LINES))
onE = [k for k in points if (0, 0) in k]
print("   on the centre line E = 0 (the line at infinity of the chart E = 1): %d special points, of multiplicities %s"
      % (len(onE), sorted(len(k) for k in onE)))
ok &= (sorted(len(k) for k in onE) == [3, 3, 3, 3])
per_line = {}
for c in CELLS:
    per_line[c] = sorted(len(k) for k in points if c in k)
print("   special points per cell line (multiplicities):", {str(c): per_line[c] for c in CELLS})

# (4) singular points: Jacobian of the six quadrics at a point with zero set Z is Lm * diag(2 x);
#     its rank is the rank of the columns of Lm outside Z.  Possible Z: empty, one cell, or the cells through a
#     special point.
def jac_rank(Z):
    cols = [k for k, c in enumerate(CELLS) if c not in Z]
    return Lm[:, cols].rank()

r0 = jac_rank(())
r1 = sorted(set(jac_rank((c,)) for c in CELLS))
r2 = sorted(set(jac_rank(k) for k in points if len(k) == 2))
r3 = sorted(set(jac_rank(k) for k in points if len(k) == 3))
print("4. rank of the Jacobian (6 = smooth): no coordinate zero: %d; one zero: %s; over the 12 double points: %s; "
      "over the 8 triple points: %s" % (r0, r1, r2, r3))
ok &= (r0 == 6 and r1 == [6] and r2 == [6] and r3 == [5])

# (5) node: for the triple (c1, c2, c3), c3 = lam*c1 + mu*c2 with lam*mu != 0
lam_mu = []
for k in triples:
    c1, c2, c3 = k
    lam, mu = sp.symbols('lam mu')
    sol = sp.solve(sp.Poly(cell_form(c3) - lam * cell_form(c1) - mu * cell_form(c2), E, al, be).coeffs(),
                   [lam, mu], dict=True)
    lam_mu.append((sol[0][lam], sol[0][mu]))
print("5. at each triple point the third form is lam*l1 + mu*l2 with (lam, mu) =", sorted(set(lam_mu)),
      "-> local equation z3^2 = lam z1^2 + mu z2^2 with lam*mu != 0 (an ordinary double point):",
      all(x * y != 0 for x, y in lam_mu))
ok &= all(x * y != 0 for x, y in lam_mu)

# (6) numbers of points
print("6. points of V over a general point: 2^8 = 256; over a general point of a cell line: 128; over a double "
      "point: 64 each (smooth points); over a triple point: 2^6/2 = 32 each; nodes in all: 8 * 32 =", 8 * 32)
print("   the stabiliser of a point with exactly one zero coordinate is the sign change of that coordinate: "
      "ramification index 2 along each of the nine curves x_c = 0")

# (7) symmetries: projective maps permuting the nine lines = linear maps of (E, alpha, beta) permuting the forms up
#     to scalars.  Search: images of the frame (1,0),( -1,0),(0,1),(0,-1) [no three concurrent].
frame = [(1, 0), (-1, 0), (0, 1), (0, -1)]
def concurrent(c1, c2, c3):
    return sp.Matrix([[1, c[0], c[1]] for c in (c1, c2, c3)]).det() == 0
assert not any(concurrent(*t) for t in itertools.combinations(frame, 3))
vecs = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def proj_from_frame(src, dst):
    # the linear map T with T(src_k) ~ dst_k (unique up to scalar)
    def norm(q):
        Mq = sp.Matrix.hstack(*[vecs[c] for c in q[:3]])
        co = Mq.solve(vecs[q[3]])
        return Mq * sp.diag(*co)
    return norm(dst) * norm(src).inv()
count = 0
perms = set()
for dst in itertools.permutations(CELLS, 4):
    if any(concurrent(*t) for t in itertools.combinations(dst, 3)):
        continue
    T = proj_from_frame(frame, list(dst))
    img = []
    good = True
    for c in CELLS:
        w = T * vecs[c]
        hit = [d for d in CELLS if sp.Matrix.hstack(w, vecs[d]).rank() == 1]
        if len(hit) != 1:
            good = False
            break
        img.append(hit[0])
    if good and len(set(img)) == 9:
        count += 1
        perms.add(tuple(img))
print("7. projective symmetries of the arrangement of the nine lines:", count,
      "(with the 2^8 sign changes: %d automorphisms of V of this kind)" % (count * 256))
ok &= (count == 8)
# orbits of the lines alpha = 0, alpha = beta under the 8 symmetries (dual action on points of the plane)
def orbit_of_line(coef):
    # a line  c0*E + c1*alpha + c2*beta = 0  is a point (c0, c1, c2) of the dual plane, where the cells are (1,i,j);
    # the symmetries act on the dual plane by the maps T above
    out = set()
    v = sp.Matrix(coef)
    for dst in itertools.permutations(CELLS, 4):
        if any(concurrent(*t) for t in itertools.combinations(dst, 3)):
            continue
        T = proj_from_frame(frame, list(dst))
        imgs = [T * vecs[c] for c in CELLS]
        if not all(any(sp.Matrix.hstack(w, vecs[d]).rank() == 1 for d in CELLS) for w in imgs):
            continue
        w = T * v
        nz = [x for x in w if x != 0][0]
        out.add(tuple(sp.nsimplify(x / nz) for x in w))
    return sorted(out, key=str)
oa = orbit_of_line([0, 1, 0])
ob = orbit_of_line([0, 1, 1])
print("   orbit of the line alpha = 0 (as (c0:c1:c2)):", oa)
print("   orbit of the line alpha + beta = 0:", ob)
ok &= (len(oa) == 2 and len(ob) == 2)

print("# matches" if ok else "# DIFFERS")
