# Written by an AI model (m3v), not read by a person.
# Item 1, controls for v1_regularity.py: (a) independent valuation routine (polcoef-based) re-run on omega_4;
# (b) positive/negative control omega_3 (character of the four corner cells), whose predicted behaviour is
# regular along lines and double points, simple poles exactly along the exceptional curves over the two triple
# points [0:1:1], [0:1:-1] (MOONSHOT_M3 10.4); (c) negative control omega_4 * E/(E+al) (pole along a line).
import cypari2, itertools
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
P = lambda s: pari(s)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
CORNERS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
def cvec(ij): return [1, ij[0], ij[1]]
P('cross(x,y) = [x[2]*y[3]-x[3]*y[2], x[3]*y[1]-x[1]*y[3], x[1]*y[2]-x[2]*y[1]]')
P('Nt4(x,w) = my(E=x[1],al=x[2],be=x[3],w0=w[1],w1=w[2],w2=w[3]); '
  'E^2*w0^4 - al^2*w1^4 - be^2*w2^4 - 3*(al^2+be^2)*w1^2*w2^2 - 4*al*be*w1*w2*(w1^2+w2^2) + 3*E^2*w1^2*w2^2')
P('Den4(x) = my(E=x[1],al=x[2],be=x[3]); E^2*prod(i=-1,1,prod(j=-1,1,if(i==0&&j==0,1,E+i*al+j*be)))')
P('Nt3(x,w) = x[1]*w[1]^3 + x[2]*w[2]^3 + x[3]*w[3]^3')
P('Den3(x) = my(E=x[1],al=x[2],be=x[3]); E*prod(i=-1,1,prod(j=-1,1,if(i==0&&j==0,1,E+i*al+j*be)))')
# omega_3 chart identity: Nt3 * sqrt(prod corners)/Den3 at E=1 equals brief formula (sqrt factor equal on both sides)
P('xc=[1,a,b]; dxc=[0,da,db]')
print('omega_3 homogenisation matches chart formula (without the common sqrt factor):',
      P('Nt3(xc,cross(xc,dxc))/Den3(xc) - ((a*db-b*da)^3 - a*db^3 + b*da^3)/((1-a^2)*(1-b^2)*(1-(a-b)^2)*(1-(a+b)^2))') == 0)

def ordv(f, v):
    """independent valuation: lowest power of v in numerator minus that in denominator (polcoef based)"""
    if f == 0: return None
    def ordpoly(g):
        k = 0
        while P(f'polcoef({g},{k},{v})') == 0: k += 1
        return k
    return ordpoly(pari.numerator(f)) - ordpoly(pari.denominator(f))

def pull(form, xexpr, u, v, m, extra='1'):
    P(f'X = {xexpr}')
    P(f'dX = vector(3,i, deriv(X[i],{u})*d{u} + deriv(X[i],{v})*d{v})')
    P(f'NN = Nt{form}(X, cross(X,dX)) * ({extra}); DD = Den{form}(X)')
    return [P(f'polcoef(polcoef(NN,{m-k},d{u}),{k},d{v})/DD') for k in range(m+1)]

def frame(c1, c2, c0):
    M = P(f'[{c0[0]},{c0[1]},{c0[2]}; {c1[0]},{c1[1]},{c1[2]}; {c2[0]},{c2[1]},{c2[2]}]')
    assert pari.matdet(M) != 0
    return pari.matsolve(M, pari.matid(3))
def xof(Minv, Ae, Be): return f'(({Minv})*[1, {Ae}, {Be}]~)~'
def det3(a, b, c):
    return pari.matdet(P(f'[{a[0]},{a[1]},{a[2]};{b[0]},{b[1]},{b[2]};{c[0]},{c[1]},{c[2]}]'))
triples = [t for t in itertools.combinations(CELLS, 3) if det3(cvec(t[0]), cvec(t[1]), cvec(t[2])) == 0]
inpair = set(p for t in triples for p in itertools.combinations(t, 2))
doubles = [p for p in itertools.combinations(CELLS, 2) if p not in inpair]
def aux(c1, c2):
    for c0 in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 2, 3]):
        if det3(c0, c1, c2) != 0: return c0

def root_factor(lines_local):
    """local square-root factor of prod(corners) up to a unit: product of the local roots of corner lines
    through the point. lines_local: dict cell -> local root expression"""
    out = '1'
    for c in CORNERS:
        if c in lines_local: out += f'*({lines_local[c]})'
    return out

# (a) omega_4 with the independent ord routine
print('\n(a) omega_4, independent ord routine:')
bad = 0
for ij in CELLS:
    Minv = frame(cvec(ij), [2, -11, 13], [3, 5, -7])
    vals = [ordv(cf, 'w') for cf in pull(4, xof(Minv, 'w^2', 's'), 'w', 's', 4)]
    bad += any(v is not None and v < 0 for v in vals)
for t in triples:
    l1, l2, l3 = t
    Minv = frame(cvec(l1), cvec(l2), aux(cvec(l1), cvec(l2)))
    vals = [ordv(cf, 't') for cf in pull(4, xof(Minv, 't^2', 't^2*s^2'), 't', 's', 4)]
    bad += any(v is not None and v < 0 for v in vals)
    print('   triple', t, vals)
print('   failures:', bad)

# (b) omega_3
print('\n(b) omega_3 (character = 4 corner cells):')
for ij in CELLS:
    Minv = frame(cvec(ij), [2, -11, 13], [3, 5, -7])
    extra = root_factor({ij: 'w'})
    vals = [ordv(cf, 'w') for cf in pull(3, xof(Minv, 'w^2', 's'), 'w', 's', 3, extra)]
    print(f'   line {ij} (corner: {ij in CORNERS}): ord_w {vals}')
for (l1, l2) in doubles:
    Minv = frame(cvec(l1), cvec(l2), aux(cvec(l1), cvec(l2)))
    extra = root_factor({l1: 'w1', l2: 'w2'})
    cfs = pull(3, xof(Minv, 'w1^2', 'w2^2'), 'w1', 'w2', 3, extra)
    reg = all(cf == 0 or P(f'subst(subst({pari.denominator(cf)},w1,0),w2,0)') != 0 for cf in cfs)
    print(f'   double {l1},{l2}: regular {reg}')
for t in triples:
    # order the lines so that corner lines come first (their roots are t, t*s)
    tl = sorted(t, key=lambda c: c not in CORNERS)
    l1, l2, l3 = tl
    assert l3 not in CORNERS
    Minv = frame(cvec(l1), cvec(l2), aux(cvec(l1), cvec(l2)))
    pt = P(f'(({Minv})*[1,0,0]~)~')
    extra = root_factor({l1: 't', l2: 't*s'})
    vals = [ordv(cf, 't') for cf in pull(3, xof(Minv, 't^2', 't^2*s^2'), 't', 's', 3, extra)]
    m = min(v for v in vals if v is not None)
    print(f'   triple {t} at {pt}: ord_t {vals}  -> pole order along E_p = {max(0,-m)}')

# (c) negative control: omega_4 * E/(E+al)
print('\n(c) negative control omega_4 * E/(E+al):')
for ij in [(1, 0), (0, 0)]:
    Minv = frame(cvec(ij), [2, -11, 13], [3, 5, -7])
    vals = [ordv(cf, 'w') for cf in pull(4, xof(Minv, 'w^2', 's'), 'w', 's', 4, 'X[1]/(X[1]+X[2])')]
    print(f'   line {ij}: ord_w {vals}')
