"""Written by an AI model (g2), not read by a person.
Column-wise enumeration of odd-point configurations over a RATIONAL plane curve of degree d (independent of
configs.py; used for d >= 4 and cross-checked on d = 3).  For a fixed number b of odd points, choose u_c, a subset of
{0..b-1} for each cell, with
  |u_c| <= d, |u_c| = d mod 2                                   (N1)
  every row v_P (cells odd at P) is a singleton, a pair, or a grid triple, and every point lies in some u_c
  the Bezout bound (N2): |u_c| + 2 #{P : |v_P| >= 2, c not in v_P, c through the point S(v_P)} <= d
  at most 2^(d/2) cells with u_c empty when d >= 4 is even      (N3)
  (N6) Bezout on every line through >= 2 special points: #(odd points with |v_P| >= 2 located on it) <= d
  (N7) a special point carrying n odd points is a singular point with delta >= n(n-1)/2; sum <= (d-1)(d-2)/2
  (N5) a class of 2 (3) cells with common odd set of size k needs d >= k + 2 (k + 4) (Lemma C)
  affine F_2-rank of {u_c} <= rmax(b), where (b, r) ranges over the target set (N4), with pruning on partial rank.
Points are unlabeled: the final multiset {v_P} is canonicalised under D4 (cells) and S_b (points).
usage: configs2.py d bmin bmax genera(comma) [out.json]"""
import itertools, sys, json
from g2lib import CELLS, GRID, SPECIAL, D4, allowed_vsets, affine_rank, genus_from
NOLEMMA = '--nolemma' in sys.argv
S1ZERO = '--s1zero' in sys.argv
if S1ZERO: sys.argv.remove('--s1zero')
if NOLEMMA: sys.argv.remove('--nolemma')
AV = allowed_vsets(); AVI = {s: k for k, s in enumerate(AV)}
AVSET = set(AV)
SPECIAL_SETS = {frozenset(s): P for P, s in SPECIAL.items()}
# lines of the plane through >= 2 special points, each as the set of its special points (keyed by their cell sets)
def _special_lines():
    from g2lib import cross, normp
    pts = list(SPECIAL.items())
    lines = {}
    for (P1, s1), (P2, s2) in itertools.combinations(pts, 2):
        L = normp(cross(P1, P2))
        lines.setdefault(L, set())
    out = []
    for L in lines:
        on = frozenset(frozenset(s) for P, s in pts if sum(a * b for a, b in zip(L, P)) == 0)
        out.append(on)
    return out
SPECIAL_LINES = _special_lines()

def point_cells(vs):
    for P, s in SPECIAL.items():
        if vs <= s: return s
    return None

def canon(vsets):
    best = None
    for g in D4:
        key = tuple(sorted(AVI[frozenset(g(c) for c in vs)] for vs in vsets))
        if best is None or key < best: best = key
    return best

def enum_b(d, b, rmax, found, genus_ok):
    subsets = [m for m in range(1 << b) if bin(m).count('1') <= d and bin(m).count('1') % 2 == d % 2]
    order = CELLS  # fixed order
    rows = [frozenset() for _ in range(b)]
    chosen = []
    def rank_ok(vecs):
        return affine_rank(vecs) <= rmax
    def rec(k, rows, chosen, maxpt):
        if k == 9:
            if any(len(rw) == 0 for rw in rows): return
            vsets = list(rows)
            if any(vs not in AVSET for vs in vsets): return
            # N2
            extra = {c: 0 for c in CELLS}
            for vs in vsets:
                if len(vs) >= 2:
                    for c in point_cells(vs):
                        if c not in vs: extra[c] += 2
            if any(bin(chosen[i]).count('1') + extra[CELLS[i]] > d for i in range(9)): return
            if d % 2 == 0 and d >= 4 and sum(1 for m in chosen if m == 0) > 2 ** (d // 2): return
            if S1ZERO:
                # Gamma misses the eight triple points: no odd point there, and (Lemma C') no class of three
                # concurrent cells unless its odd set is empty and d = 0 mod 4 (else a branch passes through T)
                if any(len(vs) >= 2 and len(point_cells(vs)) == 3 for vs in vsets): return
                from collections import Counter as _C2
                for m_, mult in _C2(chosen).items():
                    cl = [CELLS[i] for i in range(9) if chosen[i] == m_]
                    if any(frozenset(tr) in set(GRID) for tr in itertools.combinations(cl, 3)):
                        if m_ != 0 or d % 4 != 0: return
            if not NOLEMMA:
                # N6 (Bezout on lines through >= 2 special points) and N7 (singular points of a rational curve)
                locs = {}
                for vs in vsets:
                    if len(vs) >= 2:
                        S = frozenset(point_cells(vs)); locs[S] = locs.get(S, 0) + 1
                for L in SPECIAL_LINES:
                    if sum(n for S, n in locs.items() if S in L) > d: return
                if sum(n * (n - 1) // 2 for n in locs.values()) > (d - 1) * (d - 2) // 2: return
                # N5 (Lemma C): two cells with the same u (k = |u|) need d >= k + 2; three need d >= k + 4
                from collections import Counter as _C
                for m, mult in _C(chosen).items():
                    k = bin(m).count('1')
                    if mult >= 2 and d < k + 2: return
                    if mult >= 3 and d < k + 4:
                        cl = [CELLS[i] for i in range(9) if chosen[i] == m]
                        if k > 0 or any(frozenset(tr) in set(GRID) for tr in itertools.combinations(cl, 3)): return
            r = affine_rank(chosen)
            g = genus_from(0, b, r)
            if g in genus_ok:
                key = canon(vsets)
                found.setdefault(key, (b, r, int(g)))
            return
        c = order[k]
        for m in subsets:
            # symmetry breaking on unlabeled points: new points must be introduced in order
            hi = m.bit_length()          # highest point used + 1
            if hi > maxpt + 1 + bin(m >> (maxpt + 1)).count('1') - 0 and False: pass
            # require: the set of points used so far is an initial segment {0..p-1}
            newpts = [i for i in range(b) if (m >> i) & 1 and i > maxpt]
            if newpts and newpts != list(range(maxpt + 1, maxpt + 1 + len(newpts))): continue
            ok = True
            nrows = list(rows)
            for i in range(b):
                if (m >> i) & 1:
                    nr = nrows[i] | {c}
                    if len(nr) > 3 or (len(nr) == 3 and nr not in AVSET): ok = False; break
                    nrows[i] = nr
            if not ok: continue
            nch = chosen + [m]
            if not rank_ok(nch): continue
            rec(k + 1, nrows, nch, max(maxpt, max(newpts) if newpts else maxpt))
    rec(0, rows, [], -1)

if __name__ == '__main__':
    d = int(sys.argv[1]); bmin, bmax = int(sys.argv[2]), int(sys.argv[3])
    genus_ok = {int(x) for x in sys.argv[4].split(',')}
    out = sys.argv[5] if len(sys.argv) > 5 else 'configs2_d%d.json' % d
    found = {}
    for b in range(bmin, bmax + 1):
        rs = [r for r in range(0, 9) if genus_from(0, b, r) in genus_ok]
        if not rs: continue
        n0 = len(found)
        enum_b(d, b, max(rs), found, genus_ok)
        print('d=%d b=%d (r <= %d): %d new configurations' % (d, b, max(rs), len(found) - n0)); sys.stdout.flush()
    from collections import Counter
    print('total up to D4: %d; by (b, r, g): %s' % (len(found), sorted(Counter(found.values()).items())))
    json.dump([[list(k), list(v)] for k, v in sorted(found.items())], open(out, 'w'))
