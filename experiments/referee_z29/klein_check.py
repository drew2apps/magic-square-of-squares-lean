# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person.
Own computation of the allowed label sets at good p = 1 (mod 4) (GOOD_PRIME.md s2), from the definition of local
solubility (point t of P^1(F_p), a vanishing component adjustable, common unit class c), pure Python, no numpy.
Prints s_p, loss by Klein type, empty sets, and checks invariance under sigma1, sigma2 of s2.2; also verifies the
eight identities of s2.2 symbolically."""
import sys
from sympy import symbols, I, expand, conjugate
def comps(m, n, u, v, iota, p):
    # gamma_j = (re, im); components re + s*iota*im
    g = [(m*v, n*u), (n*v, -m*u), ((m+n)*(u-v), (m-n)*(u+v)), ((m-n)*(u-v), (m+n)*(u+v))]
    return [((x + iota*y) % p, (x - iota*y) % p) for x, y in g]
def label_set(r, p):
    iota = next(x for x in range(2, p) if (x*x + 1) % p == 0)
    sq = set((x*x) % p for x in range(1, p))
    chi = lambda a: 0 if a in sq else 1
    pts = [(t, 1) for t in range(p)] + [(1, 0)]
    out = set()
    for u, v in pts:
        cs = comps(r, 1, u, v, iota, p)
        lab = []
        ok = True
        for a, b in cs:
            if a == 0 and b == 0: ok = False; break
            if a == 0: lab.append(chi(b))
            elif b == 0: lab.append(chi(a))
            elif chi(a) == chi(b): lab.append(chi(a))
            else: ok = False; break
        if not ok: continue
        e = sum(l << j for j, l in enumerate(lab))
        out.add(e); out.add(e ^ 15)          # common unit class
    return out
def good_res(p):
    return [r for r in range(p) if r not in (0, 1, p-1) and (r*r + 1) % p and (r**8 + 14*r**4 + 1) % p]
def main():
    # identities
    m, n, u, v = symbols('m n u v', real=True)
    g0 = lambda u, v: m*v + I*n*u; g8 = lambda u, v: n*v - I*m*u
    gL = lambda u, v: (m+n)*(u-v) + I*(m-n)*(u+v); gU = lambda u, v: (m-n)*(u-v) + I*(m+n)*(u+v)
    cj = lambda z: z.subs(I, -I)
    ids = [g0(v, u) - I*g8(u, v), g8(v, u) + I*g0(u, v), gL(v, u) + cj(gL(u, v)), gU(v, u) + cj(gU(u, v)),
           g0(-u, v) - cj(g0(u, v)), g8(-u, v) - cj(g8(u, v)), gL(-u, v) + I*cj(gU(u, v)), gU(-u, v) + I*cj(gL(u, v))]
    print('identities of s2.2:', [expand(x) == 0 for x in ids])
    allok = all(expand(x) == 0 for x in ids)
    want = {17: (0.1667, 1.0, 1.0, 0.6667, 8), 29: (0.2917, 0.8333, 0.6667, 0.6667, 0), 37: (0.3750, 0.8333, 0.3333, 0.6667, 0),
            41: (0.2639, 0.8333, 0.7778, 0.6667, 8), 53: (0.3750, 0.6667, 0.8333, 0.5, 0), 101: (0.4375, 0.6667, 0.5833, 0.5, 0)}
    for p in sorted(want):
        c = 1 if p % 8 == 5 else 0
        s1 = lambda e: ((e >> 1 & 1) ^ c) | (((e & 1) ^ c) << 1) | (e & 12)
        s2 = lambda e: (e & 3) | (((e >> 3 & 1) ^ c) << 2) | (((e >> 2 & 1) ^ c) << 3)
        sets = {r: label_set(r, p) for r in good_res(p)}
        inv = all(set(map(s1, S)) == S and set(map(s2, S)) == S for S in sets.values())
        s = sum(len(S) for S in sets.values())/16/len(sets)
        def typ(e): return ((e & 1) ^ (e >> 1 & 1) ^ c, (e >> 2 & 1) ^ (e >> 3 & 1) ^ c)
        loss = {}
        for t in ((0, 0), (1, 1), (0, 1)):
            es = [e for e in range(16) if typ(e) == t]
            loss[t] = sum(1 - sum(e in S for S in sets.values())/len(sets) for e in es)/len(es)
        empty = sum(1 for S in sets.values() if not S)
        got = (round(s, 4), round(loss[(0, 0)], 4), round(loss[(1, 1)], 4), round(loss[(0, 1)], 4), empty)
        print('p = %d: %d good residues; s_p %.4f, loss00 %.4f, loss11 %.4f, loss01 %.4f, empty %d; Klein-invariant: %s; good_model.txt: %s' % (
            p, len(sets), s, loss[(0, 0)], loss[(1, 1)], loss[(0, 1)], empty, inv, want[p]))
        allok &= inv and got == want[p]
    print('# matches' if allok else '# DIFFERS')
if __name__ == '__main__': main()
