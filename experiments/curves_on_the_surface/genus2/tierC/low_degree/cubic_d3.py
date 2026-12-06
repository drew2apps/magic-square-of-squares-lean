#!/usr/bin/env python3
"""
cubic_d3.py -- PROOF.md, Proposition 4.3 (rational cubics), steps (iv)-(v): exact checks of the algebra.

Written by an AI model (Claude, session w3), not read by a person.  Exact rational arithmetic (fractions) only;
it uses no code of the repository.

Part 1 (the reduction to three cases).  The configuration forced in step (iii) consists of a progression P0 and a
partition of the nine cells into three pairwise disjoint progressions, each meeting P0 in one cell.  The program
lists all such pairs (P0, partition) and their orbits under D4 (the symmetries (i, j) -> (+-i, +-j), (j, i) of the
3x3 grid): there are 3 orbits, represented by P0 = {j = 0} (case A), P0 = {j = 1} (case B), P0 = {i = j}
(case C), the partition being the three rows {i = const}.

Part 2 (the algebra).  In each case, coordinates (X, Y, Z) of P^2 are chosen with X = Y = 0 the triple point T of
P0 and Z = 0 the line beta = 0 that carries the triple points T_i of the rows: case A: X = E, Y = alpha, Z = beta;
case B: X = E + beta, Y = alpha, Z = beta; case C: X = E, Y = alpha + beta, Z = beta.  The program checks that
T = (0:0:1), that T_i = (-i : 1 : 0), and computes, for the parametrisation (X : Y : Z) = (sQ : tQ : -K) with
Q = a s^2 + b s t + c t^2, K = k s (s - t)(s + t), the form l_c o f for every cell c, checks that l_c o f is
divisible by (s + i t) for the six cells c = (i, j) off P0, and computes the discriminant D_c of the quadratic
quotient.  Then it finds, by exact linear algebra over Q, forms g_c of degree 2 in (a, b, c, k) with
sum_c g_c D_c = k^4, and verifies the identity by expansion.  Hence every common zero of the six D_c has k = 0.

Usage: python3 cubic_d3.py
"""
import itertools
from fractions import Fraction

# ---------------- grid ----------------
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
ROWS = [frozenset((i, j) for j in (-1, 0, 1)) for i in (-1, 0, 1)]
COLS = [frozenset((i, j) for i in (-1, 0, 1)) for j in (-1, 0, 1)]
DIAG = [frozenset((t, t) for t in (-1, 0, 1)), frozenset((t, -t) for t in (-1, 0, 1))]
PROGS = ROWS + COLS + DIAG
D4 = []
for sw in (False, True):
    for si in (1, -1):
        for sj in (1, -1):
            D4.append(lambda c, sw=sw, si=si, sj=sj: ((si * c[1], sj * c[0]) if sw else (si * c[0], sj * c[1])))


def part1():
    pairs = []
    for P0 in PROGS:
        for part in itertools.combinations(PROGS, 3):
            if len(frozenset().union(*part)) != 9:
                continue
            if all(len(P0 & Pk) == 1 for Pk in part):
                pairs.append((P0, frozenset(part)))
    orbits = []
    seen = set()
    for x in pairs:
        if x in seen:
            continue
        orb = set()
        for g in D4:
            orb.add((frozenset(g(c) for c in x[0]), frozenset(frozenset(g(c) for c in Pk) for Pk in x[1])))
        seen |= orb
        orbits.append(orb)
    reps = {"A": (COLS[1], frozenset(ROWS)), "B": (COLS[2], frozenset(ROWS)), "C": (DIAG[0], frozenset(ROWS))}
    rep_orbit = {name: [n for n, orb in enumerate(orbits) if r in orb] for name, r in reps.items()}
    ok = (len(orbits) == 3 and sorted(sum(rep_orbit.values(), [])) == [0, 1, 2])
    print("Part 1: pairs (P0, partition into three progressions each meeting P0 once): %d; D4-orbits: %d;"
          " cases A, B, C lie in orbits %s: %s" % (len(pairs), len(orbits), rep_orbit, ok))
    return ok


# ---------------- polynomials in (s, t, a, b, c, k) ----------------
NV = 6
S, T, A, B, C, K = range(NV)


def var(n):
    e = [0] * NV
    e[n] = 1
    return {tuple(e): Fraction(1)}


def const(x):
    return {(0,) * NV: Fraction(x)} if x else {}


def add(*ps):
    r = {}
    for p in ps:
        for m, x in p.items():
            r[m] = r.get(m, 0) + x
    return {m: x for m, x in r.items() if x != 0}


def scal(x, p):
    return {m: Fraction(x) * y for m, y in p.items() if x * y != 0}


def mul(p, q):
    r = {}
    for m1, x in p.items():
        for m2, y in q.items():
            m = tuple(u + v for u, v in zip(m1, m2))
            r[m] = r.get(m, 0) + x * y
    return {m: x for m, x in r.items() if x != 0}


def divide_by_linear(p, i):
    """exact division of p (homogeneous in s, t) by (s + i t); returns (quotient, remainder-is-zero)."""
    # group by the (a, b, c, k)-part
    groups = {}
    for m, x in p.items():
        groups.setdefault(m[2:], {})[m[:2]] = x
    quo = {}
    ok = True
    for rest, poly in groups.items():
        deg = max(e0 + e1 for (e0, e1) in poly)
        coeffs = [poly.get((deg - n, n), Fraction(0)) for n in range(deg + 1)]   # coefficient of s^(deg-n) t^n
        # (s + i t) * sum q_n s^(deg-1-n) t^n
        q = []
        rem = coeffs[:]
        for n in range(deg):
            qn = rem[n]
            q.append(qn)
            rem[n] -= qn
            rem[n + 1] -= i * qn
        if any(x != 0 for x in rem):
            ok = False
        for n, x in enumerate(q):
            if x != 0:
                quo[(deg - 1 - n, n) + rest] = x
    return quo, ok


def coeff_st(p, es, et):
    """the coefficient (a polynomial in a, b, c, k) of s^es t^et."""
    return {(0, 0) + m[2:]: x for m, x in p.items() if m[0] == es and m[1] == et}


# ---------------- the cases ----------------
def inv3(M):
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    adj = [[e * i - f * h, c * h - b * i, b * f - c * e],
           [f * g - d * i, a * i - c * g, c * d - a * f],
           [d * h - e * g, b * g - a * h, a * e - b * d]]
    return [[Fraction(x, det) for x in row] for row in adj]


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def proportional(u, v):
    return all(u[x] * v[y] == u[y] * v[x] for x in range(3) for y in range(3))


CASES = {
    # (X, Y, Z) = M (E, alpha, beta)
    "A": (COLS[1], [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
    "B": (COLS[2], [[1, 0, 1], [0, 1, 0], [0, 0, 1]]),
    "C": (DIAG[0], [[1, 0, 0], [0, 1, 1], [0, 0, 1]]),
}


def solve_cofactors(Ds, target):
    """find forms g_c (homogeneous of degree 2 in a, b, c, k) with sum g_c D_c = target, exactly over Q."""
    monos2 = [m for m in itertools.product(range(3), repeat=4) if sum(m) == 2]
    unknowns = [(n, m) for n in range(len(Ds)) for m in monos2]
    eqs = {}
    for col, (n, m) in enumerate(unknowns):
        prod = mul({(0, 0) + m: Fraction(1)}, Ds[n])
        for mono, x in prod.items():
            eqs.setdefault(mono, {})[col] = x
    for mono in target:
        eqs.setdefault(mono, {})
    rows = []
    for mono, row in eqs.items():
        rows.append([row.get(col, Fraction(0)) for col in range(len(unknowns))] + [target.get(mono, Fraction(0))])
    # Gaussian elimination
    ncol = len(unknowns)
    piv_cols = []
    r = 0
    for col in range(ncol):
        piv = next((x for x in range(r, len(rows)) if rows[x][col] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][col]
        rows[r] = [x / pv for x in rows[r]]
        for x in range(len(rows)):
            if x != r and rows[x][col] != 0:
                fct = rows[x][col]
                rows[x] = [y - fct * z for y, z in zip(rows[x], rows[r])]
        piv_cols.append(col)
        r += 1
    if any(all(v == 0 for v in row[:-1]) and row[-1] != 0 for row in rows):
        return None
    sol = [Fraction(0)] * ncol
    for idx, col in enumerate(piv_cols):
        sol[col] = rows[idx][-1]
    gs = []
    for n in range(len(Ds)):
        g = {}
        for col, (nn, m) in enumerate(unknowns):
            if nn == n and sol[col] != 0:
                g[(0, 0) + m] = sol[col]
        gs.append(g)
    return gs


def fmt(p, names=("s", "t", "a", "b", "c", "k")):
    if not p:
        return "0"
    out = []
    for m, x in sorted(p.items(), reverse=True):
        mon = "*".join(names[v] + ("^%d" % e if e > 1 else "") for v, e in enumerate(m) if e)
        out.append("%s%s" % (x, ("*" + mon) if mon else ""))
    return " + ".join(out)


def part2():
    s, t, a, b, c, k = (var(n) for n in range(NV))
    Q = add(mul(a, mul(s, s)), mul(b, mul(s, t)), mul(c, mul(t, t)))
    Kf = mul(k, mul(s, mul(add(s, scal(-1, t)), add(s, t))))
    XYZ = (mul(s, Q), mul(t, Q), scal(-1, Kf))
    allok = True
    for name, (P0, M) in CASES.items():
        Minv = inv3(M)
        # l_c in X, Y, Z: l_c . (E, alpha, beta) = l_c . Minv . (X, Y, Z)
        def lxyz(cell):
            lv = (1, cell[0], cell[1])
            return [sum(lv[x] * Minv[x][y] for x in range(3)) for y in range(3)]
        # T = common point of the lines of P0, T_i of row i; in (E, alpha, beta), then mapped by M
        cells0 = sorted(P0)
        Tpt = cross((1,) + cells0[0], (1,) + cells0[1])
        Txyz = [sum(M[x][y] * Tpt[y] for y in range(3)) for x in range(3)]
        okT = proportional(Txyz, (0, 0, 1))
        okTi = True
        for i in (-1, 0, 1):
            Ti = cross((1, i, -1), (1, i, 1))
            Tixyz = [sum(M[x][y] * Ti[y] for y in range(3)) for x in range(3)]
            okTi &= proportional(Tixyz, (-i, 1, 0))
        # P0 must meet every row once
        Ds = []
        lines = []
        okdiv = True
        for cell in CELLS:
            lc = lxyz(cell)
            form = add(*[scal(lc[y], XYZ[y]) for y in range(3)])
            if cell in P0:
                # l_c o f = (s + i t) Q exactly
                expect = mul(add(s, scal(cell[0], t)), Q)
                okdiv &= (add(form, scal(-1, expect)) == {})
                continue
            quo, okd = divide_by_linear(form, cell[0])
            okdiv &= okd
            A2, B2, C2 = coeff_st(quo, 2, 0), coeff_st(quo, 1, 1), coeff_st(quo, 0, 2)
            D = add(mul(B2, B2), scal(-4, mul(A2, C2)))
            Ds.append(D)
            lines.append("    cell %-8s l_c o f = (s %+d t) * [%s];  D_c = %s" %
                         (str(cell), cell[0], fmt(quo), fmt(D)))
        target = {(0, 0, 0, 0, 0, 4): Fraction(1)}
        gs = solve_cofactors(Ds, target)
        okcert = gs is not None
        if okcert:
            total = add(*[mul(g, D) for g, D in zip(gs, Ds)])
            okcert = (total == target)
        ok = okT and okTi and okdiv and okcert
        allok &= ok
        print("Case %s: P0 = %s, (X, Y, Z) = M (E, alpha, beta), M = %s" % (name, sorted(P0), M))
        print("  T = (0:0:1): %s;  T_i = (-i:1:0) for i = -1, 0, 1: %s;  l_c o f = (s + i t) Q on P0 and "
              "divisible by (s + i t) off P0: %s" % (okT, okTi, okdiv))
        for ln in lines:
            print(ln)
        print("  certificate k^4 = sum g_c D_c found and verified by expansion: %s" % okcert)
        if gs:
            for n, g in enumerate(gs):
                print("    g_%d = %s" % (n + 1, fmt(g)))
    return allok


if __name__ == "__main__":
    print("Written by an AI model (Claude, w3), not read by a person. cubic_d3.py")
    o1 = part1()
    o2 = part2()
    print("CHECK", "PASS" if o1 and o2 else "FAIL")
