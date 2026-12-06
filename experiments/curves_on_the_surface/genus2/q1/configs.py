"""Written by an AI model (g2), not read by a person.
Enumerate odd-point configurations for a curve C of genus 2..4 over a RATIONAL plane curve Gamma of degree d
(h = 0).  A configuration = multiset {v_P : P odd point} of allowed sets (singleton, any pair, grid triple).
Necessary conditions imposed (each a consequence of the definitions; see G2.md):
  (N1) |u_c| = #{P : c in v_P} <= d and |u_c| = d mod 2  (l_c o phi has degree d);
  (N2) if |v_P| >= 2, phi(P) is the special point S of v_P; every other cell line through S has even order >= 2
       at P, so |u_c| + 2 #{P : |v_P| >= 2, c not in v_P, S(v_P) on L_c} <= d   (Bezout on L_c);
  (N3) for even d >= 4 at most 2^(d/2) cells have u_c empty (finite intersection of the plane of linear forms with
       the variety of squares, degree 2^(d/2); cf. G1C 3.4 (b));
  (N4) (b, r) with 1 + 2^(r-2)(b-4) in {2, 3, 4}  (r = affine rank of the u_c).
Output: canonical representatives up to D4 (and permutations of the odd points)."""
import itertools, sys, json
from g2lib import CELLS, IDX, GRID, SPECIAL, D4, allowed_vsets, affine_rank, genus_from

AV = allowed_vsets()
AVI = {s: k for k, s in enumerate(AV)}
def point_of(vs):
    if len(vs) < 2: return None
    for P, s in SPECIAL.items():
        if vs <= s: return P
    raise ValueError
THROUGH = {P: s for P, s in SPECIAL.items()}

TARGETS = {(b, r) for b in range(5, 11) for r in range(2, 4) if genus_from(0, b, r) in (2, 3, 4)}   # r = 1 treated separately (Lemma R1)

def canon(ms):
    best = None
    for g in D4:
        key = tuple(sorted(AVI[frozenset(g(c) for c in AV[k])] for k in ms))
        if best is None or key < best: best = key
    return best

def enumerate_configs(d, bmax=10):
    found = {}
    nA = len(AV)
    def rec(start, ms, cnt, extra):
        b = len(ms)
        if b >= 5:
            # check final conditions
            if all(cnt[c] % 2 == d % 2 for c in CELLS):
                if d % 2 == 0 and d >= 4 and sum(1 for c in CELLS if cnt[c] == 0) > 2 ** (d // 2):
                    pass
                else:
                    u = {c: 0 for c in CELLS}
                    for k, i in enumerate(ms):
                        for c in AV[i]: u[c] |= 1 << k
                    r = affine_rank([u[c] for c in CELLS])
                    if (b, r) in TARGETS:
                        key = canon(ms)
                        if key not in found:
                            found[key] = (b, r, int(genus_from(0, b, r)))
        if b == bmax: return
        for i in range(start, nA):
            vs = AV[i]
            S = point_of(vs)
            ok = True
            newcnt = dict(cnt); newextra = dict(extra)
            for c in vs:
                newcnt[c] += 1
            if S is not None:
                for c in THROUGH[S]:
                    if c not in vs: newextra[c] += 2
            for c in CELLS:
                if newcnt[c] + newextra[c] > d: ok = False; break
            if ok:
                rec(i, ms + [i], newcnt, newextra)
    rec(0, [], {c: 0 for c in CELLS}, {c: 0 for c in CELLS})
    return found

if __name__ == '__main__':
    d = int(sys.argv[1]); bmax = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    found = enumerate_configs(d, bmax)
    from collections import Counter
    print('d = %d: %d configurations up to D4 (b <= %d)' % (d, len(found), bmax))
    print('  by (b, r, g):', sorted(Counter(found.values()).items()))
    json.dump([[list(k), list(v)] for k, v in sorted(found.items())], open('configs_d%d.json' % d, 'w'))
