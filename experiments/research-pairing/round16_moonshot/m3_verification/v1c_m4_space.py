# Written by an AI model (m3v), not read by a person.
# Side check of MOONSHOT_M3 10.1(4) ("regular along E_p iff nu >= m"): the "only if" is false in general (a
# tensor with nu < m can be regular, e.g. (xi1 dxi2 - xi2 dxi1) dxi1^2 on C^2/+-1, nu = 1 < m = 3). The scans
# M3-D (10.3, column "regular on V~") and M3-S (11.1) use nu >= m as the criterion, so their counts are counts of
# the nu >= m subspace. Here: the TRUE dimension of the subspace of H_4 (trivial character; the bundle's 6-element
# basis, sd_basis_m4.txt, parsed after a character whitelist) regular along all 256 exceptional curves, computed
# directly on the blow-up chart A = t^2, B = t^2 s^2 (as in v1_regularity.py) with exact power series in t.
import cypari2, itertools, re, random
pari = cypari2.Pari(); pari.allocatemem(4*10**9, silent=True)
P = lambda s: pari(s)
lines = open('bundle_data/sd_basis_m4.txt').read().split('\n')[1:]
lines = [l for l in lines if l.strip()]
assert all(re.fullmatch(r'[0-9XY+\-*/^() \[\],]*', l) for l in lines)
P('[t, s, X, Y]')
basis = [P(l) for l in lines]
print('basis tensors:', len(basis))
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def cvec(ij): return [1, ij[0], ij[1]]
def det3(a, b, c): return pari.matdet(P(f'[{a[0]},{a[1]},{a[2]};{b[0]},{b[1]},{b[2]};{c[0]},{c[1]},{c[2]}]'))
triples = [t for t in itertools.combinations(CELLS, 3) if det3(*(cvec(x) for x in t)) == 0]
def frame(c1, c2):
    for c0 in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 2, 3]):
        M = P(f'[{c0[0]},{c0[1]},{c0[2]}; {c1[0]},{c1[1]},{c1[2]}; {c2[0]},{c2[1]},{c2[2]}]')
        if pari.matdet(M) != 0: return pari.matsolve(M, pari.matid(3))
PREC = 40
def conditions(s0):
    """linear conditions (rows) on the 6 combination coefficients: all negative t-powers vanish, at s = s0."""
    rows = []
    for (l1, l2, l3) in triples:
        Minv = frame(cvec(l1), cvec(l2))
        P(f'xx = (({Minv})*[1, t^2, t^2*s^2]~)~')
        # bundle coordinates: Z0 = E + 3 al + 5 be, X = al/Z0, Y = be/Z0
        P('Z0 = xx[1] + 3*xx[2] + 5*xx[3]; XX = xx[2]/Z0; YY = xx[3]/Z0')
        P('Xt = deriv(XX,t); Xs = deriv(XX,s); Yt = deriv(YY,t); Ys = deriv(YY,s)')
        P('LL = prod(k=1,9, my(ij=[[-1,-1],[-1,0],[-1,1],[0,-1],[0,0],[0,1],[1,-1],[1,0],[1,1]][k]); 1 + (ij[1]-3)*XX + (ij[2]-5)*YY)^2')
        sub = {}
        for nm in ('XX', 'YY', 'Xt', 'Xs', 'Yt', 'Ys', 'LL'):
            P(f'{nm}0 = subst({nm}, s, {s0}) + O(t^{PREC})')
        # tensor = sum_j P_j dX^j dY^(4-j) / LL ; dX = Xt dt + Xs ds, dY = Yt dt + Ys ds ; coefficient of dt^(4-k) ds^k
        per = []
        for Pv in basis:
            P(f'PV = {Pv}')
            P('Pj = vector(5, j, subst(subst(PV[j], X, XX0), Y, YY0))')
            P('tens = sum(j=0,4, Pj[j+1] * (Xt0*dT + Xs0*dS)^j * (Yt0*dT + Ys0*dS)^(4-j)) / LL0')
            per.append([P(f'polcoef(polcoef(tens, {4-k}, dT), {k}, dS)') for k in range(5)])
        # polar parts: coefficients of t^n, n < 0
        vmin = min(int(pari.valuation(c, P('t'))) for cs in per for c in cs)
        prec_left = min(int(pari.serprec(c, P('t'))) for cs in per for c in cs)
        assert prec_left >= 1, prec_left
        for k in range(5):
            ser = [per[b][k] for b in range(len(basis))]
            for n in range(vmin, 0):
                rows.append([P(f'polcoef({sr}, {n}, t)') for sr in ser])
        print('   triple', (l1, l2, l3), 'min t-order over basis:', vmin, flush=True)
    return rows
random.seed(1)
allrows = []
for s0 in ('2/7', '-5/3', '11/13'):
    allrows += conditions(s0)
M = pari.matrix(len(allrows), len(basis), [x for r in allrows for x in r])
K = pari.matker(M)
print('conditions:', len(allrows), '; rank:', pari.matrank(M), '; dimension of the subspace regular on all exceptional curves (3 generic s values):', pari.matsize(K)[1])
print('kernel vector(s):', K)
