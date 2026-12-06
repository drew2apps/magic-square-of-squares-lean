"""Written by an AI model (z43), not read by a person.

Own test of LOCAL_STEP_SPEC.md section 3.1 (Lemma A: exclusion by residues, no Hensel) on the five Gaussian
classes of (195,28).  Written by z43 from the definitions of SECOND_DESCENT_CHAIN.md step 2/3 and
GAUSS_DESCENT.md section 1 as restated in LOCAL_STEP_SPEC.md section 2.1; no repository code used.

Integer form of the local condition (spec 2.2, third bullet): a tuple tau = (delta_j) is EXCLUDED at p^N if there
is no pair (u, v) mod p^N, not both divisible by p, with residues beta_j such that
    l_j(u, v) == delta_j * beta_j^2   (mod p^N, in Z[i]/p^N)   for all five j.
A true solution (u, v coprime, l_j(u, v) = delta_j * beta_j^2 in Z[i]) reduces to such residues for every N, so an
exclusion at any N is sound (Lemma A).  This script enumerates ALL primitive pairs (no normal form, no unit scaling
argument needed), except at 37^2 where it uses the split-prime component map Z[i]/37^2 = Z/37^2 x Z/37^2 and
enumerates all primitive pairs too (1.87e6, about a minute).

Prints the cumulative survivor counts per prime for chosen exponents, and an explicit excluded tuple with the
residue computation that excludes it.  Usage: python3 -I five_local.py [quick]
"""
import itertools, sys, time

m, n = 195, 28
S = m * m + n * n


def gmul(a, b, M):
    return ((a[0] * b[0] - a[1] * b[1]) % M, (a[0] * b[1] + a[1] * b[0]) % M)


def odd_sqfree_divisors(x):
    while x % 2 == 0:
        x //= 2
    ps, d, y = [], 3, x
    while d * d <= y:
        if y % d == 0:
            ps.append(d)
            while y % d == 0:
                y //= d
        d += 2
    if y > 1:
        ps.append(y)
    out = [1]
    for p in ps:
        out += [p * q for q in out]
    return sorted(out)


UNITS = [(1, 0), (0, 1)]          # i^a, a in {0, 1}
PI = (1, 1)                         # 1 + i


def gm_int(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


D0 = [gm_int(u, (d, 0)) for d in odd_sqfree_divisors(m * n) for u in UNITS]
D8 = list(D0)
v2S = (S & -S).bit_length() - 1
b4 = (1 + v2S) % 2
D4 = [gm_int(u, PI if b4 else (1, 0)) for u in UNITS]
DL = [gm_int(gm_int(u, PI), (d, 0)) for d in odd_sqfree_divisors(m * m - n * n) for u in UNITS]
DU = list(DL)
DS = [D0, D8, D4, DL, DU]


def forms(u, v):
    # alpha0 = mv + i nu, alpha8 = nv + i mu, gamma4 = u + iv,
    # gammaL = (m+in)u - i(m-in)v = (mu - nv) + i(nu - mv), gammaU = (m+in)u + i(m-in)v = (mu + nv) + i(nu + mv)
    return [(m * v, n * u), (n * v, m * u), (u, v), (m * u - n * v, n * u - m * v), (m * u + n * v, n * u + m * v)]


def fmt(z):
    a, b = z
    if b == 0:
        return str(a)
    if a == 0:
        return f'{b}i' if b != 1 else 'i'
    return f'{a}{"+" if b > 0 else "-"}{abs(b) if abs(b) != 1 else ""}i'


def boxes_generic(p, N):
    M = p ** N
    sq = set()
    for x in range(M):
        for y in range(M):
            sq.add(((x * x - y * y) % M, (2 * x * y) % M))
    dsq = [[set(gmul((d[0] % M, d[1] % M), s, M) for s in sq) for d in D] for D in DS]
    boxes = set()
    for u in range(M):
        for v in range(M):
            if u % p == 0 and v % p == 0:
                continue
            box = []
            for j, z in enumerate(forms(u, v)):
                zz = (z[0] % M, z[1] % M)
                box.append(sum(1 << k for k in range(len(DS[j])) if zz in dsq[j][k]))
            boxes.add(tuple(box))
    return boxes


def boxes_split(p, N):
    """p = 1 mod 4: Z[i]/p^N = (Z/p^N)^2 by a + bi -> (a + b rho, a - b rho), rho^2 = -1.  delta_j are units mod p
    here (asserted).  z in delta*Sq iff each component of z/delta is a square mod p^N."""
    M = p ** N
    rho = next(r for r in range(M) if (r * r + 1) % M == 0)
    issq = [False] * M
    for y in range(M):
        issq[(y * y) % M] = True
    comps = []
    for D in DS:
        row = []
        for d in D:
            c1, c2 = (d[0] + d[1] * rho) % M, (d[0] - d[1] * rho) % M
            assert c1 % p and c2 % p
            row.append((pow(c1, -1, M), pow(c2, -1, M)))
        comps.append(row)
    # coefficients of the forms in (u, v): component = A u + B v
    def coef(fu, fv):  # form value = fu*u + fv*v with fu, fv Gaussian
        return [((fu[0] + fu[1] * rho) % M, (fv[0] + fv[1] * rho) % M),
                ((fu[0] - fu[1] * rho) % M, (fv[0] - fv[1] * rho) % M)]
    F = [coef((0, n), (m, 0)), coef((0, m), (n, 0)), coef((1, 0), (0, 1)), coef((m, n), (-n, -m)),
         coef((m, n), (n, m))]
    # per form j, and per component class pair, the bitmask; class of a residue x: depends on x only via
    # the set {k : inv_k * x is a square}.  Cache by (x1, x2) would be big; cache per component value instead.
    cache = []
    for j, D in enumerate(DS):
        t1 = [0] * M
        t2 = [0] * M
        for x in range(M):
            b1 = b2 = 0
            for k, (i1, i2) in enumerate(comps[j]):
                if issq[(i1 * x) % M]:
                    b1 |= 1 << k
                if issq[(i2 * x) % M]:
                    b2 |= 1 << k
            t1[x] = b1
            t2[x] = b2
        cache.append((t1, t2))
    boxes = set()
    for u in range(M):
        for v in range(M):
            if u % p == 0 and v % p == 0:
                continue
            box = []
            for j in range(5):
                (A1, B1), (A2, B2) = F[j]
                t1, t2 = cache[j]
                box.append(t1[(A1 * u + B1 * v) % M] & t2[(A2 * u + B2 * v) % M])
            boxes.add(tuple(box))
    return boxes


def survivors_after(boxes, current):
    if current is None:
        out = set()
        for b in boxes:
            lists = [[k for k in range(len(DS[j])) if b[j] >> k & 1] for j in range(5)]
            out.update(itertools.product(*lists))
        return out
    return {t for t in current if any(all(b[j] >> t[j] & 1 for j in range(5)) for b in boxes)}


def name(t):
    return '(' + ', '.join(fmt(DS[j][t[j]]) for j in range(5)) + ')'


if __name__ == '__main__':
    quick = len(sys.argv) > 1
    t0 = time.time()
    print(__doc__.splitlines()[0])
    print(f'({m},{n}) S = {S}; |D_j| = {[len(D) for D in DS]}; tuples = {len(D0)*len(D8)*len(D4)*len(DL)*len(DU)}')
    plans = {'spec exponents': [(2, 6), (3, 2), (5, 2), (7, 2), (17, 1), (37, 2)],
             'all N = 1 (2: N = 3)': [(2, 3), (3, 1), (5, 1), (7, 1), (17, 1), (37, 1)],
             'spec, but 37^1': [(2, 6), (3, 2), (5, 2), (7, 2), (17, 1), (37, 1)]}
    if quick:
        plans.pop('spec exponents')
    allb = {}
    for label, plan in plans.items():
        cur = None
        line = []
        for (p, N) in plan:
            if (p, N) not in allb:
                allb[(p, N)] = boxes_split(p, N) if (p % 4 == 1 and N >= 2 and (m * n * (m * m - n * n)) % p) else boxes_generic(p, N)
            cur = survivors_after(allb[(p, N)], cur)
            line.append(f'{p}^{N}:{len(cur)}')
        print(f'  {label}: ' + ' '.join(line) + f'  survivors: {sorted(name(t) for t in cur)}')
        sys.stdout.flush()
    # an explicit exclusion by residues: a tuple alive after 2^6 and killed at 3^2
    after2 = survivors_after(allb.get((2, 6)) or boxes_generic(2, 6), None)
    b3 = allb.get((3, 2)) or boxes_generic(3, 2)
    killed = sorted(t for t in after2 if not any(all(b[j] >> t[j] & 1 for j in range(5)) for b in b3))
    t = killed[0]
    print(f'  example: tuple {name(t)} survives 2^6 and is excluded at 3^2: for none of the 72 primitive pairs'
          f' (u, v) mod 9 is every l_j(u, v) in delta_j * (Z[i]/9)^2 (exhaustive; {len(killed)} such tuples).')
    # print, for that tuple, for each pair, the first form that fails
    M = 9
    sq = set(((x * x - y * y) % M, (2 * x * y) % M) for x in range(M) for y in range(M))
    fails = {}
    for u in range(M):
        for v in range(M):
            if u % 3 == 0 and v % 3 == 0:
                continue
            Fs = forms(u, v)
            js = [j for j in range(5) if (Fs[j][0] % M, Fs[j][1] % M) not in
                  set(gmul((DS[j][t[j]][0] % M, DS[j][t[j]][1] % M), s, M) for s in sq)]
            assert js, (u, v)
            fails[js[0]] = fails.get(js[0], 0) + 1
    print(f'    first failing form over the 72 pairs (index j: count): {dict(sorted(fails.items()))}')
    print(f'# time {time.time() - t0:.1f} s')
