# Written by an AI model (m3v), not read by a person.
# Item 3: genus of the components of the preimage in V (hence in V~) of every rational integral curve of the web
# of omega_4 and of every cell line. Method: explicit parametrisation x(S,T) over a number field K, the nine cell
# forms pulled back as binary forms, factored over K; parity vectors of valuations; b = number of geometric points
# with non-constant parity, r = F_2-rank of the ratio divisors; each component is a (Z/2)^r-cover of P^1 branched
# at b points with inertia Z/2, so g = 1 + 2^(r-2)(b-4) (Riemann-Hurwitz), number of components = deg/2^r.
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
P = lambda s: pari(s)
# canonical order of factors (PARI's order of multivariate factors differs between builds; CI compares text)
P('cfactor(x)=my(M=factor(x),n=#M~,v=vector(n,i,Str(M[i,1])),idx=vecsort(v,,1));matrix(n,2,i,j,M[idx[i],j])')
P('cnffactor(K,x)=my(M=nffactor(K,x),n=#M~,v=vector(n,i,Str(M[i,1])),idx=vecsort(v,,1));matrix(n,2,i,j,M[idx[i],j])')
P('[S, a, b, s]'); P('rr = varlower("rr")')
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]

def rank2(rows):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]: rows[i] = [x ^ y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def analyse(name, xS, Kpol=None, exclude=None, verbose=True):
    """xS: GP vector [E,al,be] of binary forms in S (T set to 1; the point T=0 handled by degree drop)."""
    P(f'XX = {xS}')
    d = max(int(P(f'poldegree(XX[{i}],S)')) for i in (1, 2, 3) if P(f'XX[{i}]') != 0)
    forms = []
    for ij in CELLS:
        if ij == exclude: continue
        f = P(f'XX[1] + ({ij[0]})*XX[2] + ({ij[1]})*XX[3]')
        assert f != 0, (name, ij)
        forms.append((ij, f))
    if Kpol: P(f'KK = nfinit({Kpol})')
    # collect irreducible factors over K of all forms (affine S), plus the point at infinity T=0
    facs = []   # list of (gp poly, degree)
    for ij, f in forms:
        if P(f'poldegree({f},S)') <= 0: continue
        fl = P(f'cnffactor(KK, {f})') if Kpol else P(f'cfactor({f})')
        for i in range(int(pari.matsize(fl)[0])):
            g = fl[i, 0]
            g = P(f'({g})/pollead({g},S)')
            if P(f'poldegree({g},S)') == 0: continue
            if not any(P(f'({g}) - ({h})') == 0 for h, _ in facs): facs.append((g, int(P(f'poldegree({g},S)'))))
    cols = []    # per factor: valuation vector
    for g, dg in facs:
        cols.append(([int(P(f'valuation({f}, {g})')) for ij, f in forms], dg))
    # point at infinity: valuation = d - deg_S(form)
    vinf = [d - int(P(f'poldegree({f},S)')) for ij, f in forms]
    cols.append((vinf, 1))
    b = 0; mat_cols = []
    for v, dg in cols:
        par = [x % 2 for x in v]
        rel = [(x - par[0]) % 2 for x in par]       # relative to the first form
        if any(rel): b += dg
        mat_cols.append(rel[1:])
    rows = [[c[k] for c in mat_cols] for k in range(len(forms) - 1)]
    r = rank2(rows)
    deg = 128 if exclude else 256
    g = 1 + (2 ** (r - 2)) * (b - 4) if r >= 2 else None
    ncomp = deg // (2 ** r)
    if verbose:
        print(f'{name}: parametrisation degree {d}; special points (factor degree: valuations of the {len(forms)} forms):')
        for (v, dg), (gg, _) in zip(cols, facs + [('T', 1)]):
            print(f'     {str(gg):>28s} (deg {dg}): {v}')
    print(f'   => b = {b}, r = {r}, genus of each component = {g}, number of components = {ncomp}')
    return b, r, g, ncomp

print('=== cell lines (reduced preimage; the other 8 forms) ===')
for ij in CELLS:
    # parametrise the line E + i al + j be = 0 by two points
    i, j = ij
    if (i, j) == (0, 0): xs = '[0, S, 1]'
    elif j != 0: xs = f'[S, 1, -(S + ({i}))/({j})]'          # E=S, al=1, be from the equation
    else: xs = f'[S, -S/({i}), 1]'
    P(f'XT = {xs}'); assert P(f'XT[1] + ({i})*XT[2] + ({j})*XT[3]') == 0
    analyse(f'cell line {ij}', xs, exclude=ij, verbose=(ij in [(1, 0), (1, 1), (0, 0)]))

print('\n=== non-cell rational leaves ===')
analyse('alpha = 0', '[S, 0, 1]')
analyse('beta = 0', '[S, 1, 0]')
for s1 in (1, -1):
    for s2 in (1, -1):
        # line a + s1 b = s2 sqrt3, i.e. al + s1 be = s2 sqrt3 E ; points (E, al, be) = (1, S, s1(s2 r - S))
        xs = f'[1, S, ({s1})*(({s2})*rr - S)]'
        analyse(f'a {"+" if s1>0 else "-"} b = {"+" if s2>0 else "-"}sqrt3 (over Q(sqrt3))', xs, Kpol='rr^2-3', verbose=(s1 == 1 and s2 == 1))

# conics Gamma_-+ : 4(a^2 -+ ab + b^2) = 3, rational points (1/2,-1/2), (1/2,1/2)
for sgn, (A0, B0) in (('-', ('1/2', '-1/2')), ('+', ('1/2', '1/2'))):
    P(f'Gm = 4*(a^2 {sgn} a*b + b^2) - 3')
    P(f'tt = subst(subst(Gm, a, {A0}+s), b, {B0}+S*s)/s')
    P('sv = -polcoef(tt,0,s)/polcoef(tt,1,s)')
    P(f'pa = {A0}+sv; pb = {B0}+S*sv; dd = denominator(content([pa,pb])*0+pa)')
    P('den = lcm(denominator(pa), denominator(pb))')
    xs = str(P('[den, pa*den, pb*den]'))
    assert P(f'subst(subst(Gm,a,pa),b,pb)') == 0
    analyse(f'conic 4(a^2 {sgn} ab + b^2) = 3', xs)

# negative control: a general line (not a leaf), expected b = 9, r = 8 -> genus 1 + 64*5 = 321
print('\n=== control: general line 2E + 3 al - 7 be = 0 (and 2E+3al-5be through the double point [1,1,1]) ===')
analyse('general line', '[S, 1, (2*S+3)/7]', verbose=False); analyse('line through double point [1,1,1]', '[S, 1, (2*S+3)/5]', verbose=False)
