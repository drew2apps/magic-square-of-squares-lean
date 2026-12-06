# Written by an AI model (REV09-T), not read by a person.
# Independent check of delta_half/PROOF.md D2b (the correction to MS 8.3 recorded in the tier C row): at a root a of Q1
# (and of Q2), in K = Q(a): the five leading coefficients and t-discriminants are non-zero; {0,8}, {L,U} and {j,4} have no
# common root; each pair in {0,8} x {L,U} has exactly one common root t_ab in K, the other three forms are non-zero there,
# det(grad F_a, grad F_b) != 0 in (x, t); the four t_ab are distinct. PARI over number fields, own code.
import cypari2
pari = cypari2.Pari(); pari('t'); pari('w')
F = {'0': 'x^2 + t^2', '8': '1 + x^2*t^2', 'L': '(x+1)^2*(t-1)^2 + (x-1)^2*(t+1)^2',
     'U': '(x-1)^2*(t-1)^2 + (x+1)^2*(t+1)^2', '4': '2*(x^2+1)*(t^2+1)'}
ok = True
for name, Q in (('Q1', 'w^4+2*w^3+2*w^2-2*w+1'), ('Q2', 'w^4-2*w^3+2*w^2+2*w+1')):
    nf = pari.nfinit(pari(Q)); md = pari.Mod(1, pari(Q))
    f = {j: pari.lift(md * pari(v).subst('x', pari('w'))) for j, v in F.items()}
    dfx = {j: pari.lift(md * pari.deriv(pari(v), 'x').subst('x', pari('w'))) for j, v in F.items()}
    dft = {j: pari.lift(md * pari.deriv(pari(v), 't').subst('x', pari('w'))) for j, v in F.items()}
    for j in F:
        if pari.lift(md * pari.pollead(f[j], 't')) == 0 or pari.lift(md * pari.poldisc(f[j], 't')) == 0: ok = False; print('degenerate', name, j)
    def common(a, b):
        g = pari.nfgcd(f[a], f[b], nf) if hasattr(pari, 'nfgcd') else None
        return g
    for a, b in (('0', '8'), ('L', 'U'), ('0', '4'), ('8', '4'), ('L', '4'), ('U', '4')):
        if pari.poldegree(pari.gcd(md * f[a], md * f[b]), 't') > 0: ok = False; print('unexpected common root', name, a, b)
    roots = []
    for a in '08':
        for b in 'LU':
            g = pari.gcd(md * f[a], md * f[b])
            if pari.poldegree(g, 't') != 1: ok = False; print('not one common root', name, a, b, g); continue
            t0 = -pari.polcoef(g, 0, 't') / pari.polcoef(g, 1, 't')
            roots.append(t0)
            for c in '08LU4':
                if c not in (a, b) and pari.subst(md * f[c], 't', t0) == 0: ok = False; print('third form vanishes', name, a, b, c)
            det = pari.subst(md * (dfx[a] * dft[b] - dft[a] * dfx[b]), 't', t0)
            if det == 0: ok = False; print('not transversal', name, a, b)
    if len(set(str(pari.lift(r)) for r in roots)) != 4: ok = False; print('t_ab not distinct', name)
    print(f'{name}: four common roots t_ab distinct, transversal, other forms non-zero: {ok}')
print('RESULT', 'PASS' if ok else 'FAIL')
