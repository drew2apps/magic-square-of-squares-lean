"""Written by an AI model, not read by a person.

Statement 7G-M-3: all three-term relations  c1*M1 + c2*M2 + c3*M3 = 0  (c_i non-zero constants) between pairwise
coprime monomials in the five polynomials

    z,  z - 1,  z + 1,  T(z) = z^{4k} - z^{4k-2} + 1,  T*(z) = z^{4k} - z^2 + 1          (k = 5, 6)

(the case a = -1, b = +1; the case a = +1 is the same after z -> i z, which sends z -+ i to i (z -+ 1) and
T_{+}, T*_{+} to T_{-}, T*_{-}).  By the Mason-Stothers theorem (cited, not proved here) a relation A + B = C
between pairwise coprime polynomials, not all constant, has max deg <= N0(ABC) - 1, N0 = number of distinct
roots; so the enumeration below is finite and complete:
  - every letter lies in at most one of the three monomials;
  - the two largest of the three degrees are equal (the leading terms cancel);
  - each degree is at most (number of roots of the letters used) - 1.
Each candidate triple is tested first modulo a prime at 4 points (a necessary condition for linear dependence),
then exactly (integer coefficient vectors, fraction-free elimination).

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_modular/unit_relation.py
Deterministic; no PARI.  Last line: # matches / # DIFFERS.
"""
import itertools
import sys
import sympy

MOD = (1 << 61) - 1
PTS = (3, 7, 12345, 99991)


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def ppow(a, n):
    r = [1]
    for _ in range(n):
        r = pmul(r, a)
    return r


def exact_dependent(vs):
    """Are the three integer coefficient vectors linearly dependent (rank <= 2)?"""
    n = max(len(v) for v in vs)
    rows = [list(v) + [0] * (n - len(v)) for v in vs]
    rank = 0
    col = 0
    while rank < 3 and col < n:
        piv = next((r for r in range(rank, 3) if rows[r][col] != 0), None)
        if piv is None:
            col += 1
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for r in range(rank + 1, 3):
            if rows[r][col] != 0:
                f1, f2 = rows[rank][col], rows[r][col]
                rows[r] = [f1 * x - f2 * y for x, y in zip(rows[r], rows[rank])]
        rank += 1
        col += 1
    return rank <= 2


def run(k):
    letters = {                        # name: (coefficient list low -> high, degree = number of roots)
        "z": [0, 1],
        "(z-1)": [-1, 1],
        "(z+1)": [1, 1],
        "T": [1] + [0] * (4 * k - 3) + [-1, 0, 1],
        "T*": [1, 0, -1] + [0] * (4 * k - 3) + [1],
    }
    assert len(letters["T"]) == 4 * k + 1 and len(letters["T*"]) == 4 * k + 1
    # T, T* squarefree, coprime to each other and to z (z^2 - 1)
    zz = sympy.symbols("z")
    Tp = sympy.Poly(zz ** (4 * k) - zz ** (4 * k - 2) + 1, zz)
    Ts = sympy.Poly(zz ** (4 * k) - zz ** 2 + 1, zz)
    assert sympy.gcd(Tp, Ts).degree() == 0 and sympy.gcd(Tp, Tp.diff()).degree() == 0
    assert sympy.gcd(Ts, Ts.diff()).degree() == 0
    assert sympy.gcd(Tp * Ts, sympy.Poly(zz * (zz ** 2 - 1), zz)).degree() == 0
    deg = {n: len(c) - 1 for n, c in letters.items()}
    val = {n: [sum(c * pow(x, i, MOD) for i, c in enumerate(cf)) % MOD for x in PTS] for n, cf in letters.items()}
    small = ["z", "(z-1)", "(z+1)"]

    def fingerprint(mono):
        v = [1, 1, 1, 1]
        for n, e in mono:
            for t in range(4):
                v[t] = v[t] * pow(val[n][t], e, MOD) % MOD
        return v

    def det3(a, b, c, idx):
        i, j, l = idx
        return (a[i] * (b[j] * c[l] - b[l] * c[j]) - a[j] * (b[i] * c[l] - b[l] * c[i])
                + a[l] * (b[i] * c[j] - b[j] * c[i])) % MOD

    def poly(mono):
        r = [1]
        for n, e in mono:
            r = pmul(r, ppow(letters[n], e))
        return r

    ncand = nfp = 0
    found = set()
    # configurations of the big letters: list of (slot, name, exponent)
    big_cfgs = [[]]
    big_cfgs += [[(0, "T", 1)], [(0, "T*", 1)]]
    big_cfgs += [[(0, "T", 1), (0, "T*", 1)]]
    big_cfgs += [[(0, "T", m), (1, "T*", m2)] for m in (1, 2) for m2 in (1, 2)]
    for big in big_cfgs:
        for assign in itertools.product((None, 0, 1, 2), repeat=3):
            used = [s for s, a in zip(small, assign) if a is not None]
            n0 = len(used) + sum(deg[n] for _, n, _ in big)
            cap = n0 - 1
            if cap < 1:
                continue
            base = [0, 0, 0]
            for s, n, e in big:
                base[s] += deg[n] * e
            if max(base) > cap:
                continue
            slots_of = [a for a in assign if a is not None]
            nu = len(used)

            def emit(exps):
                nonlocal ncand, nfp
                d = base[:]
                monos = [[], [], []]
                for s, n, e in big:
                    monos[s].append((n, e))
                for nme, sl, e in zip(used, slots_of, exps):
                    d[sl] += e
                    monos[sl].append((nme, e))
                ds = sorted(d)
                if ds[2] > cap or ds[1] != ds[2]:
                    return
                if sum(1 for m in monos if not m) >= 2:
                    return
                ncand += 1
                f = [fingerprint(m) for m in monos]
                if det3(f[0], f[1], f[2], (0, 1, 2)) or det3(f[0], f[1], f[2], (0, 1, 3)):
                    return
                nfp += 1
                if exact_dependent([poly(m) for m in monos]):
                    found.add(frozenset(tuple(sorted(m)) for m in monos))

            if nu == 0:
                emit(())
                continue
            # all but the last exponent free; the last one restricted by "two largest degrees equal"
            ranges = [range(1, cap + 1)] * (nu - 1)
            last_slot = slots_of[-1]
            for head in itertools.product(*ranges):
                d = base[:]
                for sl, e in zip(slots_of, head):
                    d[sl] += e
                if max(d) > cap:
                    continue
                o = [d[s] for s in range(3) if s != last_slot]
                cands = set()
                e_eq = max(o) - d[last_slot]
                if e_eq >= 1:
                    cands.add(e_eq)
                if o[0] == o[1]:
                    cands.update(range(1, o[0] - d[last_slot] + 1))
                for e in sorted(cands):
                    emit(head + (e,))
    return ncand, nfp, found


def show(rel):
    def m2s(m):
        return "*".join(n if e == 1 else f"{n}^{e}" for n, e in m) if m else "1"
    return "  {" + ",  ".join(sorted(m2s(m) for m in rel)) + "}"


print("Written by an AI model, not read by a person.  Output of unit_relation.py")
ok = True
for k in (5, 6):
    ncand, nfp, found = run(k)
    withT = [r for r in found if any(n in ("T", "T*") for m in r for n, _ in m)]
    without = [r for r in found if r not in withT]
    print(f"k = {k}: candidate triples (after the degree rules): {ncand}; passing the modular test: {nfp}; "
          f"dependent triples: {len(found)} ({len(without)} without T, T*; {len(withT)} with T or T*)")
    for r in sorted(without, key=show):
        print("  small letters only:", show(r))
    for r in sorted(withT, key=show):
        print("  with T or T*:      ", show(r))
    expect = {
        frozenset([(("T", 1),), (("(z+1)", 1), ("(z-1)", 1), ("z", 4 * k - 2)), ()]),
        frozenset([(("T*", 1),), (("(z+1)", 1), ("(z-1)", 1)), (("z", 4 * k),)]),
    }
    expect = {frozenset(tuple(sorted(m)) for m in r) for r in expect}
    ok &= (set(withT) == expect)
    # relations supported on {0, infinity} and the roots of T, T* only (no z -+ 1): none
    s0 = [r for r in found if not any(n in ("(z-1)", "(z+1)") for m in r for n, _ in m)]
    print(f"  relations not involving z - 1, z + 1 (units for S0 = {{0, inf}} + roots of T, T*): {len(s0)}")
    ok &= (len(s0) == 0)
print("# matches" if ok else "# DIFFERS")
sys.exit(0)
