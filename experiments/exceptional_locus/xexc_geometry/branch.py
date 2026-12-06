"""Written by an AI model, not read by a person.

X5 and X_exc as (Z/2)^k covers of P^1 x P^1 (x = m/n, t = u/v): the twelve branch curves, every point where two or
more of them meet, the singularities of the covers, and q, p_g, chi, K^2 of X5, X_exc and of the maximal
(Z/2)^10 cover X_max branched on the twelve curves separately (defined over Q(i)); the double-cover quotients Y_S;
the symmetry group of the branch configuration; the pencils of (1,1)-curves through two or more branch graphs.

Exact arithmetic in Q(zeta_24) (PARI).  Run from the repository root:
    python3 -I experiments/exceptional_locus/xexc_geometry/branch.py
Last line: '# matches' if every internal check passed, else '# DIFFERS'.
"""
import sys
import pathlib
import itertools
import collections
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from xg_common import (pari, Z, ONE, ZERO, I, LABELS, GRAPHS, graph_form, all_points, field_of, bidegree,  # noqa: E402
                       double_cover_invariants)

ok = True


def check(cond, msg):
    global ok
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        ok = False


pts = all_points()
print('## 1. Points where at least two of the twelve branch curves meet')
print('(completeness is asserted inside all_points(): two graphs meet in exactly 2 distinct points, a graph and a')
print(' fibre in exactly 1, an x-fibre and a t-fibre in 1; hence every crossing is transversal and every singular')
print(' point of the total branch curve is an ordinary multiple point)')
print('total number of such points:', len(pts))
bytype = collections.defaultdict(list)
for k, (xp, tp, labs) in pts.items():
    cls = tuple(sorted(set(l[0] for l in labs)))
    bytype[(len(labs), cls)].append((tuple(sorted(labs)), field_of(xp), field_of(tp)))
for (k, cls), lst in sorted(bytype.items(), key=lambda z: (-z[0][0], z[0][1])):
    print('multiplicity %d, divisors %s: %d points' % (k, '+'.join(cls), len(lst)))
    for labs, fx, ft in sorted(lst):
        print('     curves %-22s minpoly(x) = %-32s minpoly(t) = %s' % (','.join(labs), fx, ft))
mult = collections.Counter(len(v[2]) for v in pts.values())
check(dict(mult) == {3: 16, 2: 44}, 'multiplicities: 16 ordinary triple points and 44 nodes, nothing worse: %s' % dict(mult))

# ---------------------------------------------------------------------------------------------------------
print()
print('## 2. Covers.  A cover is given by its group of characters = a group of even subsets T of the 12 curves.')
PAIR = {'0': {'0+', '0-'}, '8': {'8+', '8-'}, 'L': {'L+', 'L-'}, 'U': {'U+', 'U-'}, 'x': {'x+', 'x-'},
        't': {'t+', 't-'}}


def span(gens):
    G = {frozenset()}
    for g in gens:
        G |= {frozenset(h ^ g) for h in G}
    return G


COVERS = {
    'X5': span([frozenset(PAIR[j]) for j in '08LU'] + [frozenset(PAIR['x'] | PAIR['t'])]),
    'X_exc': span([frozenset(PAIR[j]) for j in '08LUxt']),
    'X_max': span([frozenset({'0+', l}) for l in GRAPHS[1:]] + [frozenset(PAIR['x']), frozenset(PAIR['t']),
                  frozenset({'0+', 'x+', 't+'})]),
}
check(len(COVERS['X5']) == 32 and len(COVERS['X_exc']) == 64 and len(COVERS['X_max']) == 1024,
      'orders of the character groups: 32, 64, 1024')
for T in COVERS['X_max']:
    a2, b2 = bidegree(T)
    assert a2 % 2 == 0 and b2 % 2 == 0


def name_T(T):
    out = []
    for j in '08LUxt':
        if PAIR[j] <= T:
            out.append(j)
        elif PAIR[j] & T:
            out.append(sorted(PAIR[j] & T)[0])
    return '{' + ','.join(out) + '}'


def surface_kind(a, b):
    if a < 2 or b < 2:
        return 'rational'
    if (a, b) == (2, 2):
        return 'K3'
    if a == 2 or b == 2:
        return 'properly elliptic (kappa = 1)'
    return 'general type'


for cname in ('X5', 'X_exc', 'X_max'):
    G = COVERS[cname]
    n = len(G)
    tot_pg = tot_q = 0
    kinds = collections.Counter()
    rows = []
    for T in G:
        if not T:
            continue
        a, b, chi, pg, q, nc = double_cover_invariants(set(T), pts)
        tot_pg += pg
        tot_q += q
        kinds[(a, b, chi, pg, q, surface_kind(a, b))] += 1
        rows.append((len(T), name_T(T), a, b, chi, pg, q, surface_kind(a, b)))
    # singular points of the normal cover: over a point p with curve set S_p, the local group is the image of
    # the characters restricted to S_p; the point is smooth iff the inertia elements of the curves through p are
    # linearly independent
    nodes = 0
    cmax = 0
    for k, (xp, tp, labs) in pts.items():
        # inertia element of a curve C = the functional T -> [C in T]; rank of the functionals of S_p on G
        vecs = {l: tuple(1 if l in T else 0 for T in sorted(G, key=sorted)) for l in labs}
        vs = set(vecs.values())
        # rank over F_2
        basis = []
        for v in vs:
            w = int(''.join(map(str, v)), 2)
            for bb in basis:
                w = min(w, w ^ bb)
            if w:
                basis.append(w)
        rk = len(basis)
        kp = len(labs)
        eps = 1 if any(len(T & labs) % 2 for T in G) else 0
        c = Fraction(kp - 2 - eps, 2) if kp >= 3 or len(vs) < kp else 0
        cmax = max(cmax, c)
        # the cover is smooth over p iff p lies on two curves with independent inertia elements.  Otherwise:
        # two curves with the same element (w^2 = ab), or three concurrent curves with independent elements
        # (z1^2 = a, z2^2 = b, z3^2 = a + b, i.e. z3^2 = z1^2 + z2^2): an A1 point in both cases.
        if kp == 3:
            assert rk == 3
        if rk < kp or kp == 3:
            nodes += n // (2 ** rk)
    K2 = n * 18
    print('%s: |G| = %d, characters != 1: %d' % (cname, n, n - 1))
    print('   sum over characters: p_g = %d, q = %d, chi(O) = %d' % (tot_pg, tot_q, 1 - tot_q + tot_pg))
    print('   K = pull-back of O(3,3) (no correction: max discrepancy coefficient c_p = %s), K^2 = %d' % (cmax, K2))
    print('   singular points of the normal cover: %d, all of type A1' % nodes)
    print('   c_2 of the minimal resolution by Noether: %d' % (12 * (1 - tot_q + tot_pg) - K2))
    print('   quotient double covers Y_T by type (a,b = half bidegree of the branch curve):')
    for (a, b, chi, pg, q, kd), cnt in sorted(kinds.items()):
        print('      (a,b)=(%d,%d) chi=%d p_g=%d q=%d  %-30s x %d' % (a, b, chi, pg, q, kd, cnt))
    if cname != 'X_max':
        for r in sorted(rows):
            print('      T=%-16s (a,b)=(%d,%d) chi=%d p_g=%d q=%d %s' % r[1:])
    if cname == 'X5':
        check((tot_pg, tot_q, K2, nodes) == (111, 0, 576, 256), 'X5: p_g = 111, q = 0, K^2 = 576, 256 nodes')
    if cname == 'X_exc':
        check((tot_pg, tot_q, K2, nodes) == (207, 0, 1152, 384), 'X_exc: p_g = 207, q = 0, K^2 = 1152, 384 nodes')
    if cname == 'X_max':
        check(nodes == 2048, 'X_max: 2048 nodes (over the 16 triple points)')
        check(tot_q == 0, 'X_max: q = 0 (so q = 0 for every (Z/2)^k cover branched on the twelve curves)')
        print('   X_max: p_g = %d' % tot_pg)

# ---------------------------------------------------------------------------------------------------------
print()
print('## 3. Symmetries of the branch configuration inside (PGL2 x PGL2) . 2')


def mat(a, b, c, d):
    return pari.matrix(2, 2, [a, b, c, d])


def proj_eq(M, N):
    # 2x2 matrices equal up to a scalar
    v = [M[i, j] for i in range(2) for j in range(2)]
    w = [N[i, j] for i in range(2) for j in range(2)]
    return all(v[i] * w[j] == v[j] * w[i] for i in range(4) for j in range(4))


gen_a = mat(I, ZERO, ZERO, ONE)            # x -> i x
gen_c = mat(ONE, -ONE, ONE, ONE)           # x -> (x-1)/(x+1)
octa = [mat(ONE, ZERO, ZERO, ONE)]
frontier = list(octa)
while frontier:
    new = []
    for g in frontier:
        for h in (gen_a, gen_c):
            gh = g * h
            if not any(proj_eq(gh, o) for o in octa):
                octa.append(gh)
                new.append(gh)
    frontier = new
check(len(octa) == 24, 'the group generated by x -> ix and c has order 24 (octahedral)')
forms = {g: mat(*graph_form(g)) for g in GRAPHS}
ivec = {'+': pari.matrix(2, 1, [I, ONE]), '-': pari.matrix(2, 1, [-I, ONE])}


def fixes_pm_i(al):
    for s in '+-':
        w = al * ivec[s]
        if not any(w[0, 0] * ivec[r][1, 0] == w[1, 0] * ivec[r][0, 0] for r in '+-'):
            return False
    return True


def moebius_str(al):
    return '[%s, %s; %s, %s]' % (al[0, 0], al[0, 1], al[1, 0], al[1, 1])


sym = []
for al in octa:
    if not fixes_pm_i(al):
        continue
    for be in octa:
        if not fixes_pm_i(be):
            continue
        for swap in (0, 1):
            good = True
            perm = {}
            for g in GRAPHS:
                # the curve {x^T M t = 0} is carried by (x,t) -> (al x, be t) to {x^T al^-T M be^-1 t = 0}
                N = (al ** -1).mattranspose() * forms[g] * (be ** -1)
                if swap:
                    N = N.mattranspose()
                hit = [h for h in GRAPHS if proj_eq(N, forms[h])]
                if len(hit) != 1:
                    good = False
                    break
                perm[g] = hit[0]
            if good:
                sym.append((al, be, swap, perm))
print('number of (alpha, beta, swap) with alpha, beta octahedral preserving {i,-i} and the eight graphs:', len(sym))
check(len(sym) == 64, 'the symmetry group of the branch configuration (inside octahedral x octahedral . 2) has order 64')
permD = collections.Counter()
for al, be, swap, perm in sym:
    pd = tuple(perm[j + '+'][0] for j in '08LU')
    for j in '08LU':
        assert perm[j + '+'][0] == perm[j + '-'][0]
    permD[(swap, pd)] += 1
print('induced permutations of (D0, D8, DL, DU), by swap flag, with multiplicities:')
for (swap, pd), cnt in sorted(permD.items()):
    print('   swap=%d  (0,8,L,U) -> %s   x %d' % (swap, pd, cnt))
print('image in Sym{0,8,L,U}: %d permutations' % len(set(pd for (_, pd) in permD)))

# ---------------------------------------------------------------------------------------------------------
print()
print('## 4. Pencils of (1,1)-curves containing at least two of the eight branch graphs')


def vec(M):
    return [M[i, j] for i in range(2) for j in range(2)]


lines = {}
for g, h in itertools.combinations(GRAPHS, 2):
    members = [k for k in GRAPHS
               if int(pari.matrank(pari.matrix(3, 4, vec(forms[g]) + vec(forms[h]) + vec(forms[k])))) == 2]
    lines[frozenset(members)] = (g, h)
print('distinct lines through >= 2 graphs:', len(lines))
check(all(len(m) == 2 for m in lines), 'no line of the P^3 of (1,1)-forms contains three of the eight graphs')
print('genus of the general fibre component: 2g-2 = |G| * (M.C)/ncomp with M.C = 6 - sum of c_p at the two base points')
for members, (g, h) in sorted(lines.items(), key=lambda z: sorted(z[0])):
    base = [v for v in pts.values() if g in v[2] and h in v[2]]
    out = []
    for cname in ('X5', 'X_exc'):
        G = COVERS[cname]
        MC = 6
        for xp, tp, labs in base:
            kp = len(labs)
            eps = 1 if any(len(T & labs) % 2 for T in G) else 0
            MC -= Fraction(kp - 2 - eps, 2)
        ncomp = sum(1 for T in G if T <= members and len(T) % 2 == 0)
        gen = 1 + Fraction(len(G)) * MC / ncomp / 2
        out.append('%s: M.C=%s ncomp=%d genus=%s' % (cname, MC, ncomp, gen))
    print('   pencil <%s,%s>  base points multiplicities %s   %s' % (g, h, [len(b[2]) for b in base], ' ; '.join(out)))
print('for comparison, the fibres x = const (or t = const): M.C = 3; X5: ncomp = 1, genus 49; X_exc: ncomp = 2, genus 49')


# ---------------------------------------------------------------------------------------------------------
print()
print('## 5. All pencils of (1,1)-curves with two base points among the 60 crossing points (not on one fibre)')
print('(the general member C is a smooth (1,1)-curve; a character T is trivial on C iff every graph of T is a member')
print(' of the pencil, every fibre of T passes through a base point, and at each base point the number of curves of T')
print(' through it is even; ncomp = number of such T)')
maxgraphs = max(len([l for l in v[2] if l in GRAPHS]) for v in pts.values())
check(maxgraphs == 2, 'at most two of the eight graphs pass through any point (so on the (y,w)-base of X_exc every '
      'singular point of the branch curve is a double point: nodes and tacnodes only)')
plist = list(pts.values())
dist = collections.Counter()
best = collections.defaultdict(list)
for (xp, tp, la), (xq, tq, lb) in itertools.combinations(plist, 2):
    if (str(xp[0]), str(xp[1])) == (str(xq[0]), str(xq[1])) or (str(tp[0]), str(tp[1])) == (str(tq[0]), str(tq[1])):
        continue
    members = frozenset(l for l in GRAPHS if l in la and l in lb)
    res = []
    for cname in ('X5', 'X_exc'):
        G = COVERS[cname]
        MC = Fraction(6)
        for labs in (la, lb):
            kp = len(labs)
            eps = 1 if any(len(T & labs) % 2 for T in G) else 0
            MC -= Fraction(kp - 2 - eps, 2)
        ncomp = sum(1 for T in G if all((l in members) for l in T if l in GRAPHS)
                    and all((l in la or l in lb) for l in T if l not in GRAPHS)
                    and len(T & la) % 2 == 0 and len(T & lb) % 2 == 0)
        res.append(int(1 + Fraction(len(G)) * MC / ncomp / 2))
    dist[tuple(res)] += 1
    if res[0] == 49:
        best[tuple(res)].append((tuple(sorted(la)), tuple(sorted(lb)), field_of(xp), field_of(tp), field_of(xq), field_of(tq)))
print('number of such pencils by (genus on X5, genus on X_exc):')
for k2, v2 in sorted(dist.items()):
    print('   genus %d on X5, %d on X_exc: %d pencils' % (k2[0], k2[1], v2))
for k2, lst in sorted(best.items()):
    for la, lb, f1, f2, f3, f4 in sorted(lst):
        print('   genus-49 pencil on X5 (genus %d on X_exc): base points on curves %s and %s; minimal polynomials of '
              'their coordinates: (%s, %s) and (%s, %s)' % (k2[1], la, lb, f1, f2, f3, f4))
n49 = sum(v2 for k2, v2 in dist.items() if k2[0] == 49)
check(n49 == 6 and min(k2[0] for k2 in dist) == 49 and min(k2[1] for k2 in dist) == 97,
      'six (1,1)-pencils of genus 49 on X5 (with the two rulings: eight fibrations of genus 49); '
      'on X_exc every (1,1)-pencil of this kind has genus >= 97, the two rulings have genus 49')

print('# matches' if ok else '# DIFFERS')
