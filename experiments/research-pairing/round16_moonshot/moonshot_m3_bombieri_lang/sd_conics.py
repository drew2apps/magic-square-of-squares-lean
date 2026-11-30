"""Written by an AI model, not read by a person.

Smooth conics of the plane (E : al : be) over which the surface V of magic squares of squares could carry a curve
of genus 1 (section 11 of MOONSHOT_M3.md, M3-16).

By M3-15 the image Gamma of a curve of genus 1 (not over a cell line) meets a cell line only (i) at a special point
of the arrangement (8 triple points, 12 double points) or (ii) with even contact.  For a smooth conic this means:
every cell line is tangent to Gamma, or meets it in two special points (or is tangent to it at a special point).
Such a conic belongs to one of the finite families
  A: tangent to five of the nine lines (the dual conic passes through five of the nine dual points);
  B: through five special points;
  C: through exactly four special points P1..P4, no three collinear, and tangent to every cell line that contains
     at most one of them (at least three lines): a member of the pencil through P1..P4 at which at least three of
     the tangency quadratics vanish.
The script enumerates A, B, C exactly (rational arithmetic), computes for every conic found the parity data of the
nine lines and the genus of the components of its preimage in V (g = 1 + 2^(r-2)(b - 4)), and lists those of
genus <= 1.  In family C only pencil parameters in Q are examined; the number of cases with a common root of three
tangency quadratics that is not rational is printed (they are not decided here).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_conics.py
Standard library only.  A few minutes.
"""
import itertools
import sys
from fractions import Fraction as Fr
from math import isqrt

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = [(Fr(1), Fr(i), Fr(j)) for (i, j) in CELLS]


def cross(x, y):
    return (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0])


def norm(v):
    lead = next(c for c in v if c != 0)
    return tuple(c / lead for c in v)


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1] + x[2] * y[2]


pts = {}
for i1, i2 in itertools.combinations(range(9), 2):
    x = norm(cross(LV[i1], LV[i2]))
    pts.setdefault(x, set()).update({i1, i2})
SPECIAL = sorted(pts)
TRIPLE = {x for x in SPECIAL if len(pts[x]) == 3}
assert len(SPECIAL) == 20 and len(TRIPLE) == 8

MONS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def conic_row(x):
    return [x[i] * x[j] * (1 if i == j else 2) for (i, j) in MONS]


def nullspace(rows, ncols):
    rows = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        pr = next((k for k in range(r, len(rows)) if rows[k][c] != 0), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = 1 / rows[r][c]
        rows[r] = [v * inv for v in rows[r]]
        for k in range(len(rows)):
            if k != r and rows[k][c] != 0:
                f = rows[k][c]
                rows[k] = [a - f * b for a, b in zip(rows[k], rows[r])]
        piv.append(c)
        r += 1
        if r == len(rows):
            break
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [Fr(0)] * ncols
        v[fc] = Fr(1)
        for k, pc in enumerate(piv):
            v[pc] = -rows[k][fc]
        basis.append(v)
    return basis


def mat(v):
    M = [[Fr(0)] * 3 for _ in range(3)]
    for c, (i, j) in zip(v, MONS):
        M[i][j] = c
        M[j][i] = c
    return M


def det(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def adj(M):
    A = [[Fr(0)] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != j]
            c = [k for k in range(3) if k != i]
            A[i][j] = (-1)**(i + j) * (M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]])
    return A


def quad(M, x, y):
    return sum(x[i] * M[i][j] * y[j] for i in range(3) for j in range(3))


def is_square(q):
    if q < 0:
        return False
    n, d = q.numerator, q.denominator
    return isqrt(n)**2 == n and isqrt(d)**2 == d


def analyse(M):
    """parity data of the nine lines on the smooth conic x^T M x = 0.  Returns (b, r, genus, n_tangent,
    n_simple_odd) where n_simple_odd counts odd points that are not special points."""
    vecs = []
    ntang = 0
    nsimple = 0
    for k, l in enumerate(LV):
        # two points spanning the line
        cand = [cross(l, e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        cand = [c for c in cand if any(v != 0 for v in c)]
        u1, u2 = cand[0], next(c for c in cand[1:] if any(v != 0 for v in cross(cand[0], c)))
        A, B, C = quad(M, u1, u1), quad(M, u1, u2), quad(M, u2, u2)
        disc = B * B - A * C
        if disc == 0:
            ntang += 1
            vecs.append(set())
            continue
        if is_square(disc):
            s = Fr(isqrt(disc.numerator), isqrt(disc.denominator))
            out = set()
            for sg in (1, -1):
                # A t^2 + 2 B t + C = 0 for the point t u1 + u2 (or u1 if A = 0)
                if A != 0:
                    t = (-B + sg * s) / A
                    x = norm(tuple(t * a + b for a, b in zip(u1, u2)))
                else:
                    x = norm(u1) if sg == 1 else norm(tuple(-C / (2 * B) * a + b for a, b in zip(u1, u2)))
                out.add(x)
                if x not in pts:
                    nsimple += 1
            vecs.append(out)
        else:
            vecs.append({('irr', k, 1), ('irr', k, -1)})
            nsimple += 2
    labels = sorted({q for v in vecs for q in v}, key=str)
    bits = []
    for v in vecs:
        w = 0
        for q in v:
            w |= 1 << labels.index(q)
        bits.append(w)
    gens = [w ^ bits[0] for w in bits[1:]]
    basis = []
    for w in gens:
        for bb in basis:
            w = min(w, w ^ bb)
        if w:
            basis.append(w)
    allb = 0
    for w in basis:
        allb |= w
    nb, r = bin(allb).count('1'), len(basis)
    g = 1 + Fr(2**r * (nb - 4), 4)
    return nb, r, g, ntang, nsimple


found = {}


def record(M, fam):
    d = det(M)
    if d == 0:
        return
    key = norm(tuple(M[i][j] for (i, j) in MONS))
    if key in found:
        found[key][1].add(fam)
        return
    found[key] = [analyse(M), {fam}]


out = []
# ---- family A -----------------------------------------------------------------------------------------------------
nA = 0
for S in itertools.combinations(range(9), 5):
    ns = nullspace([conic_row(LV[k]) for k in S], 6)
    if len(ns) != 1:
        continue
    N = mat(ns[0])
    if det(N) == 0:
        continue
    record(adj(N), 'A')
    nA += 1
out.append('family A: five-subsets of the lines with a unique smooth dual conic: %d' % nA)
# ---- family B -----------------------------------------------------------------------------------------------------
nB = 0
for S in itertools.combinations(SPECIAL, 5):
    ns = nullspace([conic_row(x) for x in S], 6)
    if len(ns) != 1:
        continue
    M = mat(ns[0])
    if det(M) == 0:
        continue
    record(M, 'B')
    nB += 1
out.append('family B: five-subsets of the special points with a unique smooth conic: %d' % nB)
# ---- family C -----------------------------------------------------------------------------------------------------
nC = nCirr = 0


def polymul_gcd_roots(quads):
    """common rational roots (as Fractions, or 'oo') of the polynomials q(lam) = c0 + c1 lam + c2 lam^2 that are
    not identically zero; also whether a non-rational common root exists."""
    quads = [q for q in quads if any(c != 0 for c in q)]

    def gcd(p, q):
        p, q = list(p), list(q)
        while any(c != 0 for c in q):
            while p and p[-1] == 0:
                p.pop()
            while q and q[-1] == 0:
                q.pop()
            if not q:
                break
            if len(p) < len(q):
                p, q = q, p
                continue
            f = p[-1] / q[-1]
            sh = len(p) - len(q)
            p = [a - f * (q[k - sh] if k >= sh else 0) for k, a in enumerate(p)]
        while p and p[-1] == 0:
            p.pop()
        return p
    g = list(quads[0])
    for q in quads[1:]:
        g = gcd(g, q)
        if len(g) <= 1:
            return [], False
    if len(g) == 2:
        return [-g[0] / g[1]], False
    c0, c1, c2 = g
    disc = c1 * c1 - 4 * c0 * c2
    if is_square(disc):
        s = Fr(isqrt(disc.numerator), isqrt(disc.denominator))
        return sorted({(-c1 + s) / (2 * c2), (-c1 - s) / (2 * c2)}), False
    return [], True


for S in itertools.combinations(SPECIAL, 4):
    if any(dot(cross(S[i], S[j]), S[k]) == 0 for i, j, k in itertools.combinations(range(4), 3)):
        continue
    ns = nullspace([conic_row(x) for x in S], 6)
    if len(ns) != 2:
        continue
    M1, M2 = mat(ns[0]), mat(ns[1])
    need = [k for k, l in enumerate(LV) if sum(1 for x in S if dot(l, x) == 0) <= 1]
    if len(need) < 3:
        continue
    quads = []
    for k in need:
        l = LV[k]
        vals = []
        for lam in (0, 1, -1):
            Mm = [[M1[i][j] + lam * M2[i][j] for j in range(3)] for i in range(3)]
            vals.append(quad(adj(Mm), l, l))
        c0 = vals[0]
        c2 = (vals[1] + vals[2]) / 2 - c0
        c1 = (vals[1] - vals[2]) / 2
        quads.append([c0, c1, c2])
    if all(all(c == 0 for c in q) for q in quads):
        continue
    # the member lam = oo (M2): all leading coefficients vanish
    roots, irr = polymul_gcd_roots(quads)
    if all(q[2] == 0 for q in quads):
        record(M2, 'C')
        nC += 1
    for lam in roots:
        Mm = [[M1[i][j] + lam * M2[i][j] for j in range(3)] for i in range(3)]
        record(Mm, 'C')
        nC += 1
    if irr:
        nCirr += 1
out.append('family C: members found with rational parameter: %d; quadruples with a non-rational common root (not '
           'decided): %d' % (nC, nCirr))
# ---- summary --------------------------------------------------------------------------------------------------
out.append('distinct smooth conics examined: %d' % len(found))
hist = {}
low = []
for key, (data, fams) in found.items():
    nb, r, g, ntang, nsimple = data
    hist[g] = hist.get(g, 0) + 1
    if g <= 1:
        low.append((key, data, sorted(fams)))
out.append('genus of the components of the preimage: %s' % {str(k): v for k, v in sorted(hist.items())})
out.append('conics with components of genus <= 1: %d' % len(low))
for key, data, fams in low:
    out.append('   conic (coefficients of E^2, 2E.al, 2E.be, al^2, 2al.be, be^2 up to scale) %s: b, r, genus, tangent '
               'lines, odd simple points = %s; families %s' % ([str(c) for c in key], [str(c) for c in data], fams))
# the two conics of M3-12 must be in family A
gpm = [key for key, (data, fams) in found.items() if data[3] == 6]
out.append('conics tangent to exactly six of the nine lines: %d (the conics 4(a^2 -+ ab + b^2) = 3 of M3-12 are '
           'among them: %s)' % (len(gpm), all(norm((Fr(-3), Fr(0), Fr(0), Fr(4), Fr(-2 * sg), Fr(4))) in found for sg in (1, -1))))
print('\n'.join(out))
print('# matches' if not low and nCirr == 0 else '# DIFFERS')
