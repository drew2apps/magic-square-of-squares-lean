# Written with Claude (an AI model). Tier D. push3_cong: check of Corollary F's key step on actual Q(i)-points.
# For fixed tau (R + iS = tau^4), points (U:V) in Z[i]^2 (|coords| <= B) of C_1: y^2 = (R U^4 + 2 i S U^2 V^2 + R V^4)/2
# with y in Q(i) (class 1). On fibres closed by Corollary F (F_tau^{(+-1)} rank 0, Q(i)-torsion 8) only the trivial
# U/V in {+-1, +-i} may occur; on open fibres we expect non-trivial points sometimes.
import math, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
I = pari('I')
def core(n): return int(pari.core(abs(n)))
B = 8
G = [(x, y) for x in range(-B, B+1) for y in range(0, B+1) if (x, y) != (0, 0)]
closed = [tuple(t) for t in json.load(open('fibres_closed_corF.json'))]
R_all = {}
import glob
for g in glob.glob('fibre_close_*.jsonl'):
    for l in open(g):
        d = json.loads(l); R_all[tuple(d['tau'])] = d
openf = sorted(t for t, d in R_all.items() if not d['closed'] and d['kB'] == 0)[:25]
def nontrivial_points(r, s):
    t4 = (r + I*s)**4; R = int(pari.real(t4)); S = int(pari.imag(t4))
    seen = set(); nt = 0; tr = 0
    for U in G:
        for V in G:
            Ug = U[0] + I*U[1]; Vg = V[0] + I*V[1]
            z2 = R*Ug**4 + 2*I*S*Ug**2*Vg**2 + R*Vg**4   # = 2 * (class-1 target)
            X, Y = int(pari.real(z2)), int(pari.imag(z2)); w2 = X*X + Y*Y; w = math.isqrt(w2)
            if w2 == 0 or w*w != w2: continue
            c2 = core(2*(w + X)) if w + X else core(w)
            if core(2*c2) != 1: continue            # class of z2/2 must be 1
            key = str(Ug/Vg)
            if key in seen: continue
            seen.add(key)
            u = Ug/Vg
            if u**4 == 1: tr += 1
            else: nt += 1
    return tr, nt
rc = [(t, nontrivial_points(*t)) for t in closed[:25]]
ro = [(t, nontrivial_points(*t)) for t in openf]
print('closed fibres (25): trivial points', sum(x[1][0] for x in rc), ' NON-trivial points', sum(x[1][1] for x in rc))
print('open fibres with K_B trivial (25): trivial', sum(x[1][0] for x in ro), ' non-trivial', sum(x[1][1] for x in ro),
      ' fibres with a non-trivial point', sum(1 for x in ro if x[1][1]))
