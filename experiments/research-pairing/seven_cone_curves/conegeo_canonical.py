"""Written by an AI model, not read by a person.

Holomorphic differentials of the cone curves C_Lambda and of their visible quotients, and a certificate that the
quotients are not hyperelliptic (statement 7H-G-7 of CONE_CURVES.md).

For a curve F = sum eta_j (chi_{w_j} - chi_{-w_j}) = 0 that is non-degenerate with respect to its Newton polygon P,
the holomorphic differentials are omega_w = chi_w * omega_0 for the interior lattice points w of P
(omega_0 = the residue of dX dY / (X Y F)).  The involution iota sends omega_w to -omega_{-w}; the translation
sigma0 (when it exists) multiplies omega_w by -chi_w(sigma0).  So, with 'odd' meaning chi_w(sigma0) = -1:
    C/iota            : h_w = chi_w - chi_{-w},  w != 0 up to sign                                (g - 1)/2 forms
    C/sigma0          : chi_w, w odd
    C/(iota sigma0)   : chi_w - chi_{-w} (w odd), chi_w + chi_{-w} (w even, including w = 0)      (g + 1)/2 forms
    C/<iota, sigma0>  : chi_w - chi_{-w}, w odd up to sign
For each of these spaces V (dimension gamma = genus of the quotient) the script computes, in exact arithmetic,
    rho = dim of the image of Sym^2 V in the functions on the curve
        = rank(products, F * chi_u for u in U) - |U|,
where U = {u : u + P inside the convex hull of the monomials of the products} (a multiple F*h lying in the span
of the products has Newton polygon P + N(h) inside that hull).  By Max Noether's theorem rho = 3 gamma - 3 for a
non-hyperelliptic curve of genus gamma >= 3 and rho = 2 gamma - 1 for a hyperelliptic one; so rho > 2 gamma - 1
certifies 'not hyperelliptic' (and rho = 3 gamma - 3 is a cross-check of the genus gamma).

Uses PARI (matrank over Q).  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_curves/conegeo_canonical.py
Last line '# matches' if rho = 3 gamma - 3 in every case computed.  Cases with more than MAXPROD products are
skipped (said in the output).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conegeo_lib as L   # noqa: E402
import cypari2            # noqa: E402

print("Written by an AI model, not read by a person.")
pari = cypari2.Pari()
pari.allocatemem(3 * 10**9)
MAXPROD = 1300
ok = True


def interior_points(hull):
    xs = [p[0] for p in hull]
    ys = [p[1] for p in hull]
    n = len(hull)
    out = []
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            if all(L.det((hull[(i + 1) % n][0] - hull[i][0], hull[(i + 1) % n][1] - hull[i][1]), (x - hull[i][0], y - hull[i][1])) > 0 for i in range(n)):
                out.append((x, y))
    return out


def inside(hull, pt):
    n = len(hull)
    if n == 1:
        return pt == hull[0]
    if n == 2:
        a, b = hull
        return L.det((b[0] - a[0], b[1] - a[1]), (pt[0] - a[0], pt[1] - a[1])) == 0 and min(a[0], b[0]) <= pt[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= pt[1] <= max(a[1], b[1])
    return all(L.det((hull[(i + 1) % n][0] - hull[i][0], hull[(i + 1) % n][1] - hull[i][1]), (pt[0] - hull[i][0], pt[1] - hull[i][1])) >= 0 for i in range(n))


def mul(p, q):
    out = {}
    for k1, c1 in p.items():
        for k2, c2 in q.items():
            k = (k1[0] + k2[0], k1[1] + k2[1])
            out[k] = out.get(k, 0) + c1 * c2
    return {k: v for k, v in out.items() if v}


def noether_rank(forms, F, Phull):
    """rho for the space spanned by the Laurent polynomials 'forms' (dictionaries), curve F, polygon vertices Phull."""
    prods = []
    for i in range(len(forms)):
        for j in range(i, len(forms)):
            prods.append(mul(forms[i], forms[j]))
    monos = sorted({k for p in prods for k in p})
    hullS = L.convex_hull(monos)
    xs = [p[0] for p in hullS]
    ys = [p[1] for p in hullS]
    U = []
    for x in range(min(xs) - 1, max(xs) + 2):
        for y in range(min(ys) - 1, max(ys) + 2):
            if all(inside(hullS, (x + v[0], y + v[1])) for v in Phull):
                U.append((x, y))
    mult = [{(u[0] + k[0], u[1] + k[1]): c for k, c in F.items()} for u in U]
    monos = sorted(set(monos) | {k for p in mult for k in p})
    idx = {k: i for i, k in enumerate(monos)}
    rows = []
    for p in prods + mult:
        row = [0] * len(monos)
        for k, c in p.items():
            row[idx[k]] = c
        rows.append(row)
    M = pari.matrix(len(rows), len(monos), [x for row in rows for x in row])
    return int(pari.matrank(M)) - len(U), len(prods), len(U)


cases = L.cone_cases()
classes = {}
for k, l, vs, sh, op in cases:
    if L.family(vs) != "other":
        continue
    for eps in op:
        g, m, eta, perm, flips, glob = L.invariant(vs, eps)
        ws = L.canonical_triple(m)
        orbit = set()
        for st in (1, -1):
            for sr in (1, -1):
                e2 = tuple(e * (st if a % 2 else 1) * (sr if b % 2 else 1) for (a, b), e in zip(ws, eta))
                if e2[2] < 0:
                    e2 = tuple(-e for e in e2)
                orbit.add(e2)
        classes.setdefault((m, min(orbit)), set()).add(eta)

print("class | quotient: genus gamma, rho, 3 gamma - 3, 2 gamma - 1, verdict (products, |U|)")
ndone = nskip = 0
for (m, rep), etas in sorted(classes.items()):
    eta = sorted(etas)[0]
    ws = L.canonical_triple(m)
    hull, area2, Bd, I, edges = L.polygon_data(ws)
    inter = interior_points(hull)
    F = {}
    for (a, b), e in zip(ws, eta):
        F[(a, b)] = F.get((a, b), 0) + e
        F[(-a, -b)] = F.get((-a, -b), 0) - e
    sig = None
    for sx in (1, -1):
        for sy in (1, -1):
            if all(sx**(a % 2) * sy**(b % 2) == -1 for a, b in ws):
                sig = (sx, sy)
    half = [w for w in inter if w > (0, 0)]
    spaces = {"C": [{w: 1} for w in inter],
              "C/iota": [{w: 1, (-w[0], -w[1]): -1} for w in half]}
    if sig is not None:
        odd = lambda w: sig[0]**(w[0] % 2) * sig[1]**(w[1] % 2) == -1
        spaces["C/sigma0"] = [{w: 1} for w in inter if odd(w)]
        spaces["C/iota.sigma0"] = [{w: 1, (-w[0], -w[1]): -1} for w in half if odd(w)] + [{w: 1, (-w[0], -w[1]): 1} for w in half if not odd(w)] + [{(0, 0): 1}]
        spaces["C/<iota,sigma0>"] = [{w: 1, (-w[0], -w[1]): -1} for w in half if odd(w)]
    out = []
    for name, forms in spaces.items():
        gam = len(forms)
        nprod = gam * (gam + 1) // 2
        if nprod > MAXPROD:
            out.append("%s: gamma=%d skipped (%d products)" % (name, gam, nprod))
            nskip += 1
            continue
        rho, npr, nU = noether_rank(forms, F, hull)
        verdict = "not hyperelliptic" if rho > 2 * gam - 1 else "HYPERELLIPTIC OR ERROR"
        if rho != 3 * gam - 3:
            ok = False
        ndone += 1
        out.append("%s: gamma=%d rho=%d (3gamma-3=%d, 2gamma-1=%d) %s (%d, %d)" % (name, gam, rho, 3 * gam - 3, 2 * gam - 1, verdict, npr, nU))
    print("m=%s eta=%s g=%d | %s" % (m, eta, I, " | ".join(out)))
print("cases computed: %d (all with rho = 3 gamma - 3: %s); skipped for size: %d" % (ndone, ok, nskip))
print("# matches" if ok else "# DIFFERS")
