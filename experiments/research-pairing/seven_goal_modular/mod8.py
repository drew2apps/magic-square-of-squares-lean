"""Written by an AI model, not read by a person.

Statement 7G-M-1 (the residue of U modulo 8) and its consequences for the residual side supports.

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_modular/mod8.py
Exact integer arithmetic only (sympy is used for one gcd of polynomials per family). Deterministic.

Parts
 1. gamma^4 = 1 (mod 8) for every Gaussian integer gamma of odd norm (all 32 classes modulo 8).
 2. For every side family (K, AL, e1, e3), K <= 16, and every class X modulo 8 of odd norm:
        U(X) = e1 X^{4K} + Xbar^{4K} + e3 X^{2(K+AL)} Xbar^{2(K-AL)}  =  1 + e1 + e3  (mod 8).
 3. The same on actual Gaussian primes (a redundant sanity test).
 4. Modulo 16, families e1 = e3 = +1, AL = K - 1: which classes of (X, Y, L) allow U = 3 Y^{4L}.
 5. The residual lists: which open side sign patterns have (e1, e3) = (+1, -1) and gcd(P, P*) = 1
    (these are the patterns removed by Corollary 7G-M-1a); written to closed_mod8.txt (printed).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hourglass_long_shots"))
import lslib  # noqa: E402  (read only; exact helpers of round 11)
import sympy  # noqa: E402

print("Written by an AI model, not read by a person.  Output of mod8.py")
ok = True


def gmod(a, m):
    return (a[0] % m, a[1] % m)


def gpowmod(a, n, m):
    r = (1, 0)
    b = gmod(a, m)
    while n:
        if n & 1:
            r = gmod(lslib.gmul(r, b), m)
        b = gmod(lslib.gmul(b, b), m)
        n >>= 1
    return r


def U_mod(K, AL, e1, e3, X, m):
    Xb = lslib.gconj(X)
    a = gpowmod(X, 4 * K, m)
    b = gpowmod(Xb, 4 * K, m)
    c = gmod(lslib.gmul(gpowmod(X, 2 * (K + AL), m), gpowmod(Xb, 2 * (K - AL), m)), m)
    return ((e1 * a[0] + b[0] + e3 * c[0]) % m, (e1 * a[1] + b[1] + e3 * c[1]) % m)


def odd_classes(m):
    return [(x, y) for x in range(m) for y in range(m) if (x + y) % 2 == 1]


# ---- part 1 ----
cl8 = odd_classes(8)
bad = [g for g in cl8 if gpowmod(g, 4, 8) != (1, 0)]
print(f"part 1: classes of odd norm modulo 8: {len(cl8)}; with gamma^4 != 1 (mod 8): {len(bad)}")
ok &= (len(cl8) == 32 and not bad)

# ---- part 2 ----
nfam = ncase = nbad = 0
for K in range(2, 17):
    for AL in range(1, K):
        for e1 in (1, -1):
            for e3 in (1, -1):
                nfam += 1
                want = ((1 + e1 + e3) % 8, 0)
                for X in cl8:
                    ncase += 1
                    if U_mod(K, AL, e1, e3, X, 8) != want:
                        nbad += 1
print(f"part 2: families (K <= 16): {nfam}; (family, class) cases: {ncase}; U != 1 + e1 + e3 (mod 8): {nbad}")
ok &= (nbad == 0)

# ---- part 3 ----
primes = lslib.primes_1mod4(2000)
ncase = nbad = 0
for K, AL in ((5, 4), (6, 5), (7, 6), (9, 8), (10, 9)):
    for e1 in (1, -1):
        for e3 in (1, -1):
            for p in primes:
                m, n = lslib.gauss_prime(p)
                for X in ((m, n), (m, -n), (n, m), (-n, m)):
                    U = lslib.U_value(K, AL, e1, e3, X)
                    ncase += 1
                    if (U[0] % 8, U[1] % 8) != ((1 + e1 + e3) % 8, 0):
                        nbad += 1
print(f"part 3: exact values of U on Gaussian primes above p < 2000 ({len(primes)} primes, 4 orientations, "
      f"5 pairs (K, AL), 4 sign pairs): {ncase} cases; failures: {nbad}")
ok &= (nbad == 0)

# ---- part 4 ----
# modulo 16: X, Y modulo 16 of odd norm (X^4 mod 16 depends on X mod 8, but we take 16), L in {1, 2}
cl16 = odd_classes(16)
print("part 4: U = 3 Y^{4L} (mod 16), e1 = e3 = +1, AL = K - 1")
for K in (5, 6):
    AL = K - 1
    rhs = {}
    for L in (1, 2):
        for Y in cl16:
            v = gpowmod(Y, 4 * L, 16)
            evy = Y[1] if Y[0] % 2 else Y[0]          # the even coordinate of Y
            rhs.setdefault(((3 * v[0]) % 16, (3 * v[1]) % 16), set()).add((L % 2, evy % 4))
    adm = {}
    for X in cl16:
        u = U_mod(K, AL, 1, 1, X, 16)
        ev = X[1] if X[0] % 2 else X[0]          # the even coordinate
        adm.setdefault(ev % 4, set()).add(u in rhs)
    # for the classes with a solution: which (L, even coordinate of Y mod 4) occur
    yl = set()
    for X in cl16:
        u = U_mod(K, AL, 1, 1, X, 16)
        if u in rhs:
            yl |= rhs[u]
    print(f"  K = {K}: even coordinate of X = 0 (mod 4): solvable {sorted(adm[0])};  = 2 (mod 4): solvable {sorted(adm[2])};"
          f"  (L mod 2, even coordinate of Y mod 4) that occur: {sorted(yl)}")
    ok &= (adm[0] == {True} and adm[2] == {False})
    ok &= (sorted(yl) == [(0, 0), (0, 2), (1, 0)])

# ---- part 5 ----
z = sympy.symbols("z")


def gcd_trivial(K, AL, e1, e3):
    P = e1 * z ** (2 * K) + e3 * z ** (K + AL) + 1
    Ps = z ** (2 * K) + e3 * z ** (K - AL) + e1
    return sympy.degree(sympy.gcd(sympy.Poly(P, z), sympy.Poly(Ps, z)), z) == 0


lists = [
    ("seven_cyclotomic/residual_k6_l6_round12.txt", HERE.parent / "seven_cyclotomic" / "residual_k6_l6_round12.txt"),
    ("hourglass_long_shots/input_residual_k10_l2.txt", HERE.parent / "hourglass_long_shots" / "input_residual_k10_l2.txt"),
    ("hourglass_long_shots/input_residual_k16_l1.txt", HERE.parent / "hourglass_long_shots" / "input_residual_k16_l1.txt"),
]
gcd_cache = {}
for name, path in lists:
    rows = lslib.read_residual(path)
    nsup = npat = nclosed = nsup_all = nleft_plus = 0
    out = []
    for k, l, vecs, family, pats in rows:
        side = [(eps, st) for eps, st in sorted(pats.items(), reverse=True) if st.strip().startswith("OPEN-side")]
        if not side:
            continue
        nsup += 1
        closed_here = 0
        for eps, st in side:
            npat += 1
            nf = lslib.side_normal_form(k, l, vecs, eps)
            assert nf is not None
            which, K, AL, e1, e3, swap, cs = nf
            key = (K, AL, e1, e3)
            if key not in gcd_cache:
                gcd_cache[key] = gcd_trivial(*key)
            if e1 == 1 and e3 == -1 and gcd_cache[key]:
                nclosed += 1
                closed_here += 1
                tag = "CLOSED 7G-M-1a (mu = 1 mod 8)"
            elif e1 == 1 and e3 == 1 and gcd_cache[key]:
                nleft_plus += 1
                tag = "open, now mu = +3^j (j odd)"
            else:
                tag = "open (not covered: e1 = -1 or gcd(P, P*) != 1)"
            if name.startswith("seven_cyclotomic"):
                out.append(f"  {k} {l} | {vecs[0]} {vecs[1]} {vecs[2]} | signs {eps} | "
                           f"{'sigma' if which == 1 else 'pi'}-side (K, AL, e1, e3) = ({K}, {AL}, {e1:+d}, {e3:+d}) | {tag}")
        if closed_here == len(side):
            nsup_all += 1
    print(f"part 5: {name}: supports with an open side pattern: {nsup}; open side sign patterns: {npat}; "
          f"removed by 7G-M-1a: {nclosed}; left with e3 = +1, gcd = 1: {nleft_plus}; supports with no open side pattern left: {nsup_all}")
    for line in out:
        print(line)
    if name.startswith("seven_cyclotomic"):
        ok &= (nsup == 20 and npat == 40 and nclosed == 20 and nleft_plus == 20 and nsup_all == 0)

# ---- part 6 ----
# 3-adic and quartic conditions for the families left (e1 = e3 = +1, AL = K - 1, K = 5, 6)
cl27 = [(x, y) for x in range(27) for y in range(27) if (x * x + y * y) % 3 == 1]
nb = 0
for K in (5, 6):
    for X in cl27:
        u = U_mod(K, K - 1, 1, 1, X, 9)
        nine = (X[0] % 9 == 0) or (X[1] % 9 == 0)
        if (u[1] == 0) != nine:
            nb += 1
cl9 = [(x, y) for x in range(9) for y in range(9) if (x * x + y * y) % 3 != 0]
nb2 = sum(1 for Y in cl9 for L in (1, 2, 3) if (3 * gpowmod(Y, 4 * L, 9)[1]) % 9 != 0)
print(f"part 6: classes X modulo 27 with norm = 1 (mod 3): {len(cl27)}; K = 5, 6: 'Im U = 0 (mod 9)' differs from "
      f"'9 | a0 or 9 | b0' in {nb} cases; classes Y modulo 9 prime to 3 with Im(3 Y^(4L)) != 0 (mod 9): {nb2}")
ok &= (nb == 0 and nb2 == 0)
ps = [p for p in lslib.primes_1mod4(200000) if p % 24 == 1]
nq = nbadq = nall = 0
for p in ps:
    m, n = lslib.gauss_prime(p)
    ev = n if n % 2 == 0 else m
    quartic = pow(3, (p - 1) // 4, p) == 1
    if quartic != (ev % 3 == 0):
        nbadq += 1
    if ev % 4:
        nbadq += 1                                   # p = 1 (mod 8) must give even coordinate = 0 (mod 4)
    if quartic and ((m % 9 == 0) or (n % 9 == 0)):
        nall += 1
    nq += 1
n4 = len(lslib.primes_1mod4(200000))
print(f"        primes p = 1 (mod 24), p < 200000: {nq}; '3 is a 4th power mod p' differs from '3 | even coordinate', "
      f"or even coordinate != 0 (mod 4): {nbadq} cases; primes meeting all local conditions of 7G-M-2: {nall} "
      f"of the {n4} primes = 1 (mod 4) below 200000")
ok &= (nbadq == 0)

print("# matches" if ok else "# DIFFERS")
