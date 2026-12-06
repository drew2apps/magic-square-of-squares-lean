# Written by an AI model (m3v), not read by a person.
# Item 1: regularity of omega_4 on the minimal resolution of V, from first principles, exact (PARI via cypari2).
# Own formulation: homogeneous form  omega_4 = Nt(x; w) / (E^2 * prod_8 cells),  w = x cross dx,
# derived from the brief's chart formula (identity checked below), then pulled back along explicit local
# parametrisations of V (double cover charts w^2 = f along each cell line; (w1^2, w2^2) at double points;
# blow-up chart A = t^2, B = t^2 s^2 of the node z3^2 = l*z1^2 + m*z2^2 at triple points).
import cypari2, itertools, sys
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
P = lambda s: pari(s)

# nine cells E + i*al + j*be ; index (i,j)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def cvec(ij): return [1, ij[0], ij[1]]

P('Nt(x,w) = my(E=x[1],al=x[2],be=x[3],w0=w[1],w1=w[2],w2=w[3]); '
  'E^2*w0^4 - al^2*w1^4 - be^2*w2^4 - 3*(al^2+be^2)*w1^2*w2^2 - 4*al*be*w1*w2*(w1^2+w2^2) + 3*E^2*w1^2*w2^2')
P('Den(x) = my(E=x[1],al=x[2],be=x[3]); E^2*prod(i=-1,1,prod(j=-1,1,if(i==0&&j==0,1,E+i*al+j*be)))')
P('cross(x,y) = [x[2]*y[3]-x[3]*y[2], x[3]*y[1]-x[1]*y[3], x[1]*y[2]-x[2]*y[1]]')

# --- 0. identity with the brief's chart formula (E=1, a, b) ---
P('u0 = a*db - b*da')
P('Nchart = u0^4 - a^2*db^4 - b^2*da^4 - 3*(a^2+b^2)*da^2*db^2 + 4*a*b*da*db*(da^2+db^2) + 3*da^2*db^2')
P('Dchart = (1-a^2)*(1-b^2)*(1-(a-b)^2)*(1-(a+b)^2)')
P('xc = [1,a,b]; dxc = [0,da,db]')
chk = P('Nt(xc, cross(xc,dxc))/Den(xc) - Nchart/Dchart')
print('0. homogeneous form restricted to chart E=1 equals brief formula:', chk == 0)
# weight check: Nt(l x, l^2 w) = l^10 Nt(x,w), Den(l x) = l^10 Den(x)
P('xg=[E,al,be]; wg=[w0,w1,w2]')
print('   weight check (Nt degree (2 in x, 4 in w), Den degree 10):',
      P('Nt(lam*xg, lam^2*wg) - lam^10*Nt(xg,wg)') == 0, P('Den(lam*xg) - lam^10*Den(xg)') == 0)
# dlam-terms cancel: cross(l x, d(l x)) = l^2 cross(x,dx)
print('   cross(lam x, lam dx + dlam x) = lam^2 cross(x,dx):',
      P('cross(lam*xg, lam*[dE,dal,dbe] + dlam*xg) - lam^2*cross(xg,[dE,dal,dbe])') == P('[0,0,0]'))

def pull(xexpr, vars2):
    """xexpr: GP vector string of x as functions of the two local variables vars2=(u,v).
    Returns list of 5 coefficients c_k of du^(4-k) dv^k of omega_4 pulled back."""
    u, v = vars2
    P(f'X = {xexpr}')
    P(f'dX = vector(3,i, deriv(X[i],{u})*d{u} + deriv(X[i],{v})*d{v})')
    P('NN = Nt(X, cross(X,dX)); DD = Den(X)')
    return [P(f'polcoef(polcoef(NN,{4-k},d{u}),{k},d{v})/DD') for k in range(5)]

def frame(c1, c2, c0):
    """Return GP matrix Minv with columns v0,v1,v2 so that c0.x=1, c1.x=A, c2.x=B for x = v0 + A v1 + B v2."""
    M = P(f'[{c0[0]},{c0[1]},{c0[2]}; {c1[0]},{c1[1]},{c1[2]}; {c2[0]},{c2[1]},{c2[2]}]')
    assert pari.matdet(M) != 0
    return pari.matsolve(M, pari.matid(3))

def xof(Minv, Aexpr, Bexpr):
    return f'(({Minv})*[1, {Aexpr}, {Bexpr}]~)~'

def val(f, var):
    return None if f == 0 else int(pari.valuation(f, P(var)))

ok_all = True
# --- 1. general point of each cell line: x = v0 + f v1 + s v2, f = w^2 ---
print('\n1. General point of each of the nine cell lines (w^2 = cell, s transversal param on the line):')
aux0, aux2 = [3, 5, -7], [2, -11, 13]
for ij in CELLS:
    c = cvec(ij)
    Minv = frame(c, aux2, aux0)
    coeffs = pull(xof(Minv, 'w^2', 's'), ('w', 's'))
    vals = [val(cf, 'w') for cf in coeffs]
    good = all(v is None or v >= 0 for v in vals)
    ok_all &= good
    print(f'   cell {ij}: ord_w of coeff of dw^(4-k) ds^k, k=0..4: {vals}  regular: {good}')

# --- 2. triple and double points ---
# triple points: grid lines of the 3x3 index set
trip = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pass
def concurrent(a, b, c):
    return pari.matdet(P(f'[{cvec(a)[0]},{cvec(a)[1]},{cvec(a)[2]};{cvec(b)[0]},{cvec(b)[1]},{cvec(b)[2]};{cvec(c)[0]},{cvec(c)[1]},{cvec(c)[2]}]')) == 0
triples = [t for t in itertools.combinations(CELLS, 3) if concurrent(*t)]
print(f'\n2. {len(triples)} concurrent triples of cell lines (expected 8); no 4 concurrent:',
      all(not concurrent(a, b, d) for t in triples for (a, b) in [t[:2]] for d in CELLS if d not in t))
pairs_in_triples = set()
for t in triples:
    for p2 in itertools.combinations(t, 2): pairs_in_triples.add(p2)
doubles = [p2 for p2 in itertools.combinations(CELLS, 2) if p2 not in pairs_in_triples]
print(f'   {len(doubles)} pairs not in a triple (double points, expected 12)')

def find_aux(c1, c2):
    for c0 in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 2, 3], [1, -2, 5]):
        M = P(f'[{c0[0]},{c0[1]},{c0[2]}; {c1[0]},{c1[1]},{c1[2]}; {c2[0]},{c2[1]},{c2[2]}]')
        if pari.matdet(M) != 0:
            # make sure no other cell line passes through the point v0 (= c1 x c2) -- by construction for doubles
            return c0

print('\n   Double points (A = w1^2, B = w2^2; V smooth there): each coefficient regular at (0,0)?')
for (l1, l2) in doubles:
    c1, c2 = cvec(l1), cvec(l2)
    Minv = frame(c1, c2, find_aux(c1, c2))
    coeffs = pull(xof(Minv, 'w1^2', 'w2^2'), ('w1', 'w2'))
    good = True
    for cf in coeffs:
        if cf == 0: continue
        den = pari.denominator(cf)
        if P(f'subst(subst({den},w1,0),w2,0)') == 0: good = False
    ok_all &= good
    pt = P(f'(({Minv})*[1,0,0]~)~')
    print(f'   lines {l1},{l2} at point {pt}: regular {good}')

print('\n   Triple points: blow-up chart z1=t, z2=t*s, z3=t*r (A=t^2, B=t^2 s^2); exceptional curve t=0.')
print('   ord_t of coefficients of dt^(4-k) ds^k (>=0 means regular along E_p), both charts (A<->B):')
for (l1, l2, l3) in triples:
    c1, c2 = cvec(l1), cvec(l2)
    c0 = find_aux(c1, c2)
    Minv = frame(c1, c2, c0)
    pt = P(f'(({Minv})*[1,0,0]~)~')
    res = []
    for (Ae, Be) in (('t^2', 't^2*s^2'), ('t^2*s^2', 't^2')):
        coeffs = pull(xof(Minv, Ae, Be), ('t', 's'))
        vals = [val(cf, 't') for cf in coeffs]
        res.append(vals)
        ok_all &= all(v is None or v >= 0 for v in vals)
    # leading homogeneous degree delta in (A,B) of the coefficients in dA, dB (for comparison with nu = 4 delta + 3m)
    coeffsAB = pull(xof(Minv, 'A', 'B'), ('A', 'B'))
    degs = []
    for cf in coeffsAB:
        if cf == 0: degs.append(None); continue
        h = P(f'subst(subst({cf}, A, h*A), B, h*B)')
        degs.append(int(pari.valuation(h, P('h'))))
    delta = min(d for d in degs if d is not None)
    print(f'   triple {l1},{l2},{l3} at {pt}: chart1 {res[0]}, chart2 {res[1]};  '
          f'delta(min ord of dA,dB coeffs) = {delta}, nu = 4*delta+12 = {4*delta+12}')

print('\nALL REGULARITY CHECKS PASS:', ok_all)
